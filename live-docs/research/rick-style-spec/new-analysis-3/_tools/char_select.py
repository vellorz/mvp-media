#!/usr/bin/env python3
"""char_select.py - choose, BEFORE measuring, the frames on which each character item is measured.

Rule (pre-registered in new-analysis-3/characters/PREREGISTRATION.md):
  item list = merged.json 'characters' (first measurer) of the 7 videos.
  shot = pacing.json shot containing measure_frame; dissolve frames excluded.
  every 2nd frame of the shot is decoded at 540x960; heads by chartools.detect_heads.
  identity at measure_frame (or the nearest decoded frame): the head minimising
     |w - H1/2|/(H1/2)  (H1 = first measurer H_px; term dropped if null; then "largest")
   + |cx - xB|/100      (xB = centre of the 'x a-b' fill range in the second measurer's note,
                         used for identity only; term dropped if absent)
  tracking: frame to frame (step 2) nearest centre within max(12 px, 0.35 w) and width ratio 0.8..1.25 (half res).
  eligible frame: head bbox >= 4 px (half res) from every edge; body box (head top .. head top + 3.6 w,
     centre +- 1.2 w) inside the frame; no other head overlaps the body box by > 15 % of that head;
     no caption pixels inside the body box.
  frame 1 = eligible frame with the largest head width (ties: nearest to the shot middle);
  frame 2 = best eligible frame >= 12 f away from frame 1.
  No eligible frame: best frame by head width, flagged with the failed tests ("partial body").
  No head at all: "not selectable".
Output: selected_frames.json (track folder) and scratch copy.
"""
import sys, json, re, os, math
sys.path.insert(0, '/root/work/tools4')
import numpy as np
import chartools as ct

OUT = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/characters/'
SCR = '/root/work/scratch_characters/'
HW, HH = 540, 960


def body_tests(h, heads, cap):
    fails = []
    m = 4
    if h['x0'] < m or h['y0'] < m or h['x1'] > HW - m or h['y1'] > HH - m:
        fails.append('head touches frame edge')
    w = h['w']
    bx0, bx1 = h['cx'] - 1.2 * w, h['cx'] + 1.2 * w
    by0, by1 = h['y0'], h['y0'] + 3.6 * w
    if bx0 < 0 or bx1 > HW or by1 > HH:
        fails.append('body box leaves frame')
    for o in heads:
        if o is h:
            continue
        ix = max(0, min(o['x1'], bx1) - max(o['x0'], bx0)); iy = max(0, min(o['y1'], by1) - max(o['y0'], by0))
        if ix * iy > 0.15 * o['w'] * o['h'] and not (o['cy'] < h['cy'] and o['w'] < 0.5 * w):
            fails.append('other head in body box'); break
    X0, X1 = int(max(0, bx0)), int(min(HW, bx1)); Y0, Y1 = int(max(0, by0)), int(min(HH, by1))
    capf = cap[Y0:Y1, X0:X1].mean() if (Y1 > Y0 and X1 > X0) else 0.0
    if capf > 0.05:
        fails.append('caption covers > 5 %% of body box (%.0f %%)' % (100 * capf))
    return fails


def run_video(vid, items):
    shots = ct.shots(vid)
    res = []
    cache = {}
    for it in items:
        mf = it['mf']
        rec = dict(video=vid, id=it['id'], label=it['label'], measure_frame=mf, H1=it['H'])
        sh = [s for s in shots if s['start_f'] <= mf <= s['end_f']] if mf else []
        if not sh:
            rec.update(status='not selectable', why='no measure_frame/shot'); res.append(rec); continue
        s = sh[0]
        rec['shot'] = dict(n=s['n'], start_f=s['start_f'], end_f=s['end_f'])
        key = s['n']
        if key not in cache:
            fr = ct.read_range(vid, s['start_f'], s['end_f'], 1)
            fr = {n: im for n, im in fr.items() if (n - s['start_f']) % 2 == 0 and n not in s['blend']}
            dets = {}
            for n, im in fr.items():
                hs = ct.detect_heads(im)
                dets[n] = (hs, ct.caption_mask(im, hs))
            cache = {key: dets}
        dets = cache[key]
        if not dets:
            rec.update(status='not selectable', why='shot has only dissolve frames'); res.append(rec); continue
        ns = sorted(dets)
        n0 = min(ns, key=lambda n: abs(n - mf))
        hs0 = dets[n0][0]
        xb = None
        mm = re.search(r'x\s*~?\s*(\d+)\s*-\s*(\d+)', it.get('Bnote') or '')
        if mm:
            xb = (int(mm.group(1)) + int(mm.group(2))) / 4.0  # half res centre
        if not hs0:
            # nearest frame with any head
            near = [n for n in sorted(ns, key=lambda n: abs(n - mf)) if dets[n][0]][:1]
            if not near:
                rec.update(status='not selectable', why='no head disc detected in shot'); res.append(rec); continue
            n0 = near[0]; hs0 = dets[n0][0]

        Href = it['H'] or it.get('BH')

        def cost(h):
            c = 0.0
            if Href:
                c += abs(h['w'] - Href / 2.0) / (Href / 2.0)
            else:
                c += -h['w'] / 1000.0
            if xb is not None:
                c += abs(h['cx'] - xb) / 100.0
            return c
        h0 = min(hs0, key=cost)
        idok = (not Href) or (0.67 <= 2 * h0['w'] / Href <= 1.5)
        rec['identity'] = dict(frame=n0, cost=round(cost(h0), 3), w_half=h0['w'], cx_half=round(h0['cx'], 1), used_xB=xb is not None,
                               H_ref=Href, ok=bool(idok))
        track = {n0: h0}
        for direction in (1, -1):
            cur = h0
            seq = [n for n in ns if (n > n0 if direction > 0 else n < n0)]
            seq = seq if direction > 0 else seq[::-1]
            for n in seq:
                best = None
                for h in dets[n][0]:
                    d = math.hypot(h['cx'] - cur['cx'], h['cy'] - cur['cy'])
                    if d <= max(12, 0.35 * cur['w']) and 0.8 <= h['w'] / cur['w'] <= 1.25:
                        if best is None or d < best[0]:
                            best = (d, h)
                if best is None:
                    break
                cur = best[1]; track[n] = cur
        cands = []
        mid = 0.5 * (s['start_f'] + s['end_f'])
        for n, h in track.items():
            f = body_tests(h, dets[n][0], dets[n][1])
            cands.append(dict(frame=n, w_half=h['w'], box_full=[2 * h['x0'], 2 * h['y0'], 2 * h['x1'], 2 * h['y1']], fails=f,
                              dmid=abs(n - mid)))
        el = [c for c in cands if not c['fails']]
        pool = el if el else cands
        pool.sort(key=lambda c: (-c['w_half'], c['dmid']))
        f1 = pool[0]
        f2 = next((c for c in pool[1:] if abs(c['frame'] - f1['frame']) >= 12), None)
        rec.update(status='full body' if el else 'partial body', tracked_frames=len(track),
                   eligible_frames=len(el), frame1=f1, frame2=f2,
                   rule='largest tracked head among eligible frames of the shot (eligible = head inside frame, body box 3.6H x 2.4H inside frame, no other head or caption in it)' if el else
                   'no eligible frame: largest tracked head; failed tests listed')
        res.append(rec)
        print(vid[:2], it['id'], rec['status'], f1['frame'], f1['w_half'] * 2, f1['fails'], flush=True)
    return res


if __name__ == '__main__':
    items = json.load(open(SCR + 'items.json'))
    vids = sys.argv[1:] or ct.VIDS
    allres = []
    for v in vids:
        its = sorted([i for i in items if i['video'] == v], key=lambda i: (i['mf'] or 0))
        r = run_video(v, its)
        json.dump(r, open(SCR + 'sel_%s.json' % v, 'w'), indent=1)
        allres += r
    if len(vids) == len(ct.VIDS):
        json.dump(dict(rule=__doc__, items=allres), open(SCR + 'selected_frames.json', 'w'), indent=1)
