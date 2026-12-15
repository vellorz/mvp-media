"""facedrift (faces thread, Dec 15 2026, video-generator pivot): checks a GENERATED clip (start/end keyframe -> AI video) for
face and costume drift against its two Blender keyframes, per character.

  python3 facedrift.py CLIP.mp4 KEY_START.png KEY_END.png CHARS.json OUT_DIR [--fps-sample 2]

CHARS.json (written by kf_export.py from the keyframe blend, or by hand):
  {"chars": {"S04_guard": {"start": {"body": [x0,y0,x1,y1], "head": [x0,y0,x1,y1]}, "end": {...}}, ...}}
  boxes in keyframe pixels; the clip may be smaller/larger (scaled to the keyframe size first).

Per sampled frame (~6/s) and character (head found by multi-scale template match of the nearer keyframe head, tracked
from the previous frame; body box follows the head's offset and scale):
  PAL   costume/skin palette drift: weighted symmetric Lab distance between the 6-colour palettes of key and clip body crops
  EYES  dark compact blobs in the head's eye band (brows/eyes/mouth): FAIL if the count differs by >= 2 or drops to 0
  INK   outline crispness at the face-disk rim (gradient / contrast) as a ratio to the keyframe; < .7 median = WARN soft
  SSIM  head crop structure vs the BETTER of the two keys (128 px, light blur): low = face matches neither key (morph)
  FLIP  start/end swaps of the better-matching key over time (>= 2 = expression flicker; Rick swaps a face once)
  MERGE two characters' tracked boxes overlapping > 50 % (identity swap / merge)
FAIL limits (env): FD_PAL 10 dE, FD_SSIM .45, FD_INK .35 x keyframe (each on > 15 % of frames), EYES on > 20 % (FD_EYEFRAC).
Calibrated Dec 15 on the v8 S04 guard (camera push, 1.5 s): clean PASS, sigma 2.5 soft PASS (+WARN-free), hue +80 deg FAIL PAL,
sigma 9 blur FAIL INK/EYES, eyes+brows erased FAIL EYES.
Writes OUT_DIR/facedrift.json (per frame, per char, verdict + reasons) and OUT_DIR/facedrift_sheet.jpg (worst frames beside keys)."""
import sys, os, json, math
import numpy as np, cv2

E = lambda k, d: float(os.environ.get(k, d))
LIM_PAL, LIM_SSIM, LIM_INK, LIM_EYE = E('FD_PAL', 10), E('FD_SSIM', .45), E('FD_INK', .35), E('FD_EYEFRAC', .20)
LIM_FLIP, LIM_FLIPM = E('FD_FLIP', 2), E('FD_FLIPM', .08)


def lab(img): return cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32) * np.array([100 / 255, 1, 1], np.float32) - np.array([0, 128, 128], np.float32)


def palette(crop, k=6):
    px = lab(crop).reshape(-1, 3)
    if len(px) > 6000: px = px[np.random.default_rng(0).choice(len(px), 6000, replace=False)]
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, .5)
    _, lb, c = cv2.kmeans(px, k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    w = np.bincount(lb.ravel(), minlength=k) / len(lb)
    return c, w


def pal_drift(ref, crop):
    """weighted symmetric distance between the keyframe palette and the clip crop palette (Lab dE)"""
    c0, w0 = ref; c1, w1 = palette(crop)
    d = np.sqrt(((c0[:, None, :] - c1[None, :, :]) ** 2).sum(2))
    return float(.5 * ((d.min(1) * w0).sum() + (d.min(0) * w1).sum()))


def eyes(head):
    head = cv2.GaussianBlur(cv2.resize(head, (160, int(160 * head.shape[0] / max(1, head.shape[1])))), (3, 3), 0)
    g = cv2.cvtColor(head, cv2.COLOR_BGR2GRAY); h, w = g.shape
    band = g[int(h * .30):int(h * .70), int(w * .12):int(w * .88)]
    if band.size == 0: return 0
    dark = (band < 60).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(dark, 8)
    a0 = (w * .02) ** 2; a1 = (w * .2) ** 2; out = 0
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if a0 <= a <= a1 and bw <= w * .25 and bh <= h * .25: out += 1
    return out


def ink(head):
    """outline crispness: gradient at the face-disk rim / face contrast (1 px step ~ .5+, soft glow ~ .1).
    Works on dark and light backgrounds; the verdict uses the ratio to the keyframe."""
    head = cv2.resize(head, (160, int(160 * head.shape[0] / max(1, head.shape[1]))))
    g = cv2.cvtColor(head, cv2.COLOR_BGR2GRAY).astype(np.float32)
    lo, hi = np.percentile(g, 5), np.percentile(g, 95)
    if hi - lo < 30: return 0.0
    br = (g > (lo + hi) / 2).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(br, 8)
    if n < 2: return 0.0
    disk = cv2.morphologyEx((lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    rim = cv2.dilate(disk, np.ones((5, 5), np.uint8)) - cv2.erode(disk, np.ones((5, 5), np.uint8))
    gm = np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)) / 8
    return float(np.percentile(gm[rim > 0], 75) / (hi - lo)) if rim.any() else 0.0


def ssim(a, b):
    a = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32); b = cv2.cvtColor(b, cv2.COLOR_BGR2GRAY).astype(np.float32)
    a = cv2.GaussianBlur(cv2.resize(a, (128, 128)), (5, 5), 0); b = cv2.GaussianBlur(cv2.resize(b, (128, 128)), (5, 5), 0)
    C1, C2 = 6.5, 58.5; k = (7, 7)
    mu_a, mu_b = cv2.blur(a, k), cv2.blur(b, k)
    va = cv2.blur(a * a, k) - mu_a ** 2; vb = cv2.blur(b * b, k) - mu_b ** 2; cv = cv2.blur(a * b, k) - mu_a * mu_b
    s = ((2 * mu_a * mu_b + C1) * (2 * cv + C2)) / ((mu_a ** 2 + mu_b ** 2 + C1) * (va + vb + C2))
    return float(s.mean())


def crop(img, b):
    x0, y0, x1, y1 = [int(round(v)) for v in b]; H, W = img.shape[:2]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    return img[y0:y1, x0:x1] if x1 > x0 + 4 and y1 > y0 + 4 else None


def track(frame, tmpl, hb, prev, win=.6, scales=(.8, .87, .93, 1.0, 1.07, 1.15, 1.25), ds=.5):
    """find the head: multi-scale template match of the keyframe head around the previous centre.
    hb = expected head box (lerped), prev = previous found centre (or None). Returns (box, score, scale)."""
    x0, y0, x1, y1 = hb; w, h = x1 - x0, y1 - y0; H, W = frame.shape[:2]
    cx, cy = prev if prev else ((x0 + x1) / 2, (y0 + y1) / 2)
    g = cv2.cvtColor(cv2.resize(frame, None, fx=ds, fy=ds), cv2.COLOR_BGR2GRAY)
    tg = cv2.cvtColor(tmpl, cv2.COLOR_BGR2GRAY); best = (-2, None, 1.0)
    for sc in scales:
        tw, th = int(w * sc * ds), int(h * sc * ds)
        if tw < 8 or th < 8: continue
        t = cv2.resize(tg, (tw, th))
        sx0, sy0 = int(max(0, (cx - w * sc * (.5 + win)) * ds)), int(max(0, (cy - h * sc * (.5 + win)) * ds))
        sx1, sy1 = int(min(W * ds, (cx + w * sc * (.5 + win)) * ds)), int(min(H * ds, (cy + h * sc * (.5 + win)) * ds))
        area = g[sy0:sy1, sx0:sx1]
        if area.shape[0] <= th or area.shape[1] <= tw: continue
        r = cv2.matchTemplate(area, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        if mv > best[0]:
            bx0, by0 = (sx0 + ml[0]) / ds, (sy0 + ml[1]) / ds
            best = (mv, (bx0, by0, bx0 + w * sc, by0 + h * sc), sc)
    if best[1] is None: return hb, 0.0, 1.0
    return best[1], float(best[0]), best[2]


def body_from_head(hk, bk, hn):
    """map keyframe body box bk through the head move hk -> hn (offset + scale)"""
    s = (hn[2] - hn[0]) / max(1, hk[2] - hk[0])
    return [hn[0] + (bk[0] - hk[0]) * s, hn[1] + (bk[1] - hk[1]) * s, hn[0] + (bk[2] - hk[0]) * s, hn[1] + (bk[3] - hk[1]) * s]


def lerp(a, b, t): return [x + (y - x) * t for x, y in zip(a, b)]


def run(clip, k0p, k1p, cj, out, step=None):
    os.makedirs(out, exist_ok=True)
    K0, K1 = cv2.imread(k0p), cv2.imread(k1p); H, W = K0.shape[:2]
    C = json.load(open(cj))['chars']
    cap = cv2.VideoCapture(clip); fps = cap.get(cv2.CAP_PROP_FPS) or 24; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    step = step or max(1, int(round(fps / 6)))
    ref = {}
    for ch, d in C.items():
        r = {}
        for side, K in (('start', K0), ('end', K1)):
            bb, hb = crop(K, d[side]['body']), crop(K, d[side]['head'])
            r[side] = dict(pal=palette(bb), eyes=eyes(hb), ink=ink(hb), head=hb, body=bb)
        ref[ch] = r
    rows = []; worst = {}; prev = {}
    for f in range(0, n, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, fr = cap.read()
        if not ok: break
        fr = cv2.resize(fr, (W, H)); t = f / max(1, n - 1); side = 'start' if t < .5 else 'end'
        boxes = {}
        for ch, d in C.items():
            R = ref[ch][side]
            hl = lerp(d['start']['head'], d['end']['head'], t); bl = lerp(d['start']['body'], d['end']['body'], t)
            hb, score, _ = track(fr, R['head'], hl, prev.get(ch))
            if score < .35: hb, score2, _ = track(fr, R['head'], hl, None, win=1.2)
            prev[ch] = ((hb[0] + hb[2]) / 2, (hb[1] + hb[3]) / 2)
            bb = body_from_head(hl, bl, hb)
            B, Hc = crop(fr, bb), crop(fr, hb)
            if B is None or Hc is None: rows.append(dict(f=f, ch=ch, gone=True)); continue
            m = dict(f=f, ch=ch, match=round(score, 3), pal=round(pal_drift(R['pal'], B), 1), eyes=eyes(Hc), eyes_key=R['eyes'],
                     ink=round(ink(Hc) / max(1e-3, R['ink']), 2))
            # a planned expression swap between the keys is not drift: score the face against BOTH keys, keep the better
            s0, s1 = ssim(ref[ch]['start']['head'], Hc), ssim(ref[ch]['end']['head'], Hc)
            m['ssim'] = round(max(s0, s1), 3); m['ssim01'] = [round(s0, 3), round(s1, 3)]
            e0, e1 = ref[ch]['start']['eyes'], ref[ch]['end']['eyes']
            m['eyes_key'] = e0 if abs(m['eyes'] - e0) <= abs(m['eyes'] - e1) else e1
            m['bad'] = [k for k, v in (('PAL', m['pal'] > LIM_PAL), ('SSIM', m['ssim'] < LIM_SSIM), ('INK', m['ink'] < LIM_INK),
                                       ('EYES', abs(m['eyes'] - m['eyes_key']) >= 2 or (m['eyes'] == 0 < m['eyes_key']))) if v]
            rows.append(m); boxes[ch] = bb
            sev = m['pal'] / LIM_PAL + LIM_SSIM / max(.05, m['ssim']) + LIM_INK / max(.05, m['ink'])
            if sev > worst.get(ch, (0,))[0]: worst[ch] = (sev, f, fr.copy(), bb, hb)
        ks = list(boxes)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                a, b = boxes[ks[i]], boxes[ks[j]]
                ix = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
                if ix > .5 * min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])): rows.append(dict(f=f, ch=ks[i] + '+' + ks[j], bad=['MERGE']))
    verdict = {}
    for ch in C:
        R = [r for r in rows if r.get('ch') == ch and 'pal' in r]
        if not R: verdict[ch] = dict(result='FAIL', why=['not found']); continue
        why = []
        for k in ('PAL', 'SSIM', 'INK'):
            frac = sum(1 for r in R if k in r['bad']) / len(R)
            if frac > .15: why.append(('face matches neither key (morph) on %.0f%% of frames' if k == 'SSIM' else k + ' %.0f%% of frames') % (100 * frac))
        ef = sum(1 for r in R if 'EYES' in r['bad']) / len(R)
        if ef > LIM_EYE: why.append('EYES count changed on %.0f%% of frames' % (100 * ef))
        # Rick swaps a face ONCE (hard cut between drawings); a generator that flips back and forth start<->end is morphing
        seq = [0 if r['ssim01'][0] > r['ssim01'][1] else 1 for r in R if abs(r['ssim01'][0] - r['ssim01'][1]) > LIM_FLIPM]
        flips = sum(1 for a, b in zip(seq, seq[1:]) if a != b)
        if flips >= LIM_FLIP: why.append('expression flicker (%d start/end swaps, Rick swaps once)' % flips)
        if any(r.get('gone') for r in rows if r.get('ch') == ch): why.append('lost')
        if any('MERGE' in r.get('bad', []) and ch in r['ch'] for r in rows): why.append('MERGE with another character')
        warn = ['outline softer than keyframe (ink p50 %.2f x)' % np.median([r['ink'] for r in R])] if np.median([r['ink'] for r in R]) < .7 else []
        verdict[ch] = dict(result='FAIL' if why else 'PASS', why=why, warn=warn, flips=flips, pal_p90=float(np.percentile([r['pal'] for r in R], 90)),
                           ssim_p10=float(np.percentile([r['ssim'] for r in R], 10)), ink_p10=float(np.percentile([r['ink'] for r in R], 10)))
    allpass = all(v['result'] == 'PASS' for v in verdict.values())
    json.dump(dict(clip=clip, result='PASS' if allpass else 'FAIL', chars=verdict, frames=rows), open(os.path.join(out, 'facedrift.json'), 'w'), indent=1)
    tiles = []
    for ch, (sev, f, fr, bb, hb) in worst.items():
        a = ref[ch]['start']['body']; b = crop(fr, bb); c = ref[ch]['end']['body']
        hh = 240; row = [cv2.resize(x, (int(x.shape[1] * hh / x.shape[0]), hh)) for x in (a, b, c)]
        r = np.hstack(row); cv2.putText(r, '%s f%d %s' % (ch, f, verdict[ch]['result']), (4, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 255), 1)
        tiles.append(r)
    if tiles:
        w = max(t.shape[1] for t in tiles); sheet = np.vstack([np.pad(t, ((0, 0), (0, w - t.shape[1]), (0, 0)), constant_values=255) for t in tiles])
        cv2.imwrite(os.path.join(out, 'facedrift_sheet.jpg'), sheet)
    print('FACEDRIFT', 'PASS' if allpass else 'FAIL', {k: (v['result'], v['why']) for k, v in verdict.items()})
    return allpass


if __name__ == '__main__':
    a = sys.argv[1:]
    sys.exit(0 if run(*a[:5]) else 2)
