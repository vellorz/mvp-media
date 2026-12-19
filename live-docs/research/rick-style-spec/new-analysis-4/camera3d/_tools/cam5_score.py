#!/usr/bin/env python3
"""cam5_score.py OUT.json TOOL CLIPDIR... - score a tool on the known-answer clips against the pre-registered marks.
Expects CLIPDIR/truth.json, CLIPDIR/labels.npz, CLIPDIR/<TOOL>.json"""
import sys, json, numpy as np
outp, tool, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
rows = []
for cd in clips:
    T = json.load(open(cd + '/truth.json')); lab = np.load(cd + '/labels.npz')['labels']; R = json.load(open(cd + '/%s.json' % tool))
    byw = {(r['a'], r['b']): r for r in R}
    for m in T['moves']:
        r = byw.get((m['start_f'], m['end_f'])); ok = r is not None and r.get('status') == 'ok'; e = dict(clip=cd.rstrip('/').split('/')[-1], type=m['type'], a=m['start_f'], b=m['end_f'], status=r.get('status') if r else 'missing')
        def chk(name, val, cond):
            e[name] = bool(cond) if ok else False; e[name + '_val'] = val
        tl = m['layers']
        if ok:
            chk('scale', [r['scale_ratio'], m['scale_ratio']], abs(r['scale_ratio']/m['scale_ratio'] - 1) <= 0.05)
            chk('roll', [r['roll'], m['roll']], abs(r['roll'] - m['roll']) <= 0.5)
            chk('pan', [r['pan'], m['pan']], abs(r['pan'] - m['pan']) <= 5)
            chk('tilt', [r['tilt'], m['tilt']], abs(r['tilt'] - m['tilt']) <= 5)
            for L in ('far', 'char', 'near'):
                g, t = r['layers'][L], tl[L]
                chk(L + '.dx', [g['dx'], t['dx']], abs(g['dx'] - t['dx']) <= 5); chk(L + '.dy', [g['dy'], t['dy']], abs(g['dy'] - t['dy']) <= 5)
                chk(L + '.scale', [g['scale'], t['scale']], abs(g['scale']/t['scale'] - 1) <= 0.05)
            if m['far_path'] >= 0.3:
                ps = r.get('parallax_screen'); chk('parallax', [ps, m['parallax_screen']], ps is not None and abs(ps/m['parallax_screen'] - 1) <= 0.10)
            if m['rank_scored']:
                dr = r.get('depth_ratio'); chk('depth_ratio', [dr, m['depth_ratio']], dr is not None and abs(dr/m['depth_ratio'] - 1) <= 0.20)
                good = True; det = {}
                if not any((r['members'][L]['pts'] if isinstance(r['members'][L], dict) else r['members'][L]) for L in ('far', 'char', 'near')):
                    # band-only tool (S3): truth band label = depth name of the majority plane in each band at frame a-1
                    lm = lab[m['start_f'] - 2]; tb = {}
                    for bk, (y0, y1) in (('T', (0, .30)), ('M', (.30, .655)), ('B', (.745, 1.0))):
                        v = lm[int(y0*lm.shape[0]):int(y1*lm.shape[0])].ravel(); v = v[v > 0]
                        tb[bk] = {1: 'far', 2: 'char', 3: 'near'}[int(np.bincount(v).argmax())] if len(v) else None
                    chk('ranking', [r['band_labels'], tb], r['band_labels'] == tb); rows.append(e); continue
                for L, want in (('far', 1), ('char', 2), ('near', 3)):
                    mem = r['members'][L]; off = 0
                    if isinstance(mem, dict): off, mem = mem['frame_offset'], mem['pts']
                    fidx = m['start_f'] - 2 + off; lm = lab[fidx]
                    vals = [int(lm[min(int(y*2/8), lm.shape[0]-1), min(int(x*2/8), lm.shape[1]-1)]) for x, y in mem]
                    vals = [v for v in vals if v > 0]
                    maj = max(set(vals), key=vals.count) if vals else None; det[L] = maj
                    if maj != want and m['cover'][L] >= 0.03: good = False
                chk('ranking', det, good)
        else:
            for k in ['scale', 'roll', 'pan', 'tilt'] + [L + f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')]: e[k] = False
            if m['far_path'] >= 0.3: e['parallax'] = False
            if m['rank_scored']: e['ranking'] = False; e['depth_ratio'] = False
        rows.append(e)
MARK = {'scale': 90, 'roll': 90, 'pan': 90, 'tilt': 90, 'ranking': 90}
fields = ['scale', 'roll', 'pan', 'tilt', 'ranking'] + [L + f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')] + ['parallax', 'depth_ratio']
summ = {}
for f in fields:
    v = [r[f] for r in rows if f in r]; rate = 100*sum(v)/len(v) if v else None
    summ[f] = dict(n=len(v), ok=int(sum(v)), rate=round(rate, 1) if rate is not None else None, mark=90, mark_source='definitions v5' if f in MARK else 'added (PREREG_camera3d, amendment T1-a)',
                   passed=bool(rate is not None and rate >= 90))
bytype = {}
for r in rows:
    d = bytype.setdefault(r['type'], {f: [0, 0] for f in fields})
    for f in fields:
        if f in r: d[f][0] += int(r[f]); d[f][1] += 1
json.dump(dict(tool=tool, n_moves=len(rows), summary=summ, by_type=bytype, rows=rows), open(outp, 'w'), indent=1)
print(tool, len(rows)); [print('  %-12s n=%3d ok=%3d rate=%5s pass=%s' % (f, s['n'], s['ok'], s['rate'], s['passed'])) for f, s in summ.items()]
