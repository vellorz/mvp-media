#!/usr/bin/env python3
"""mot_known.py build|score  - known-answer test of mot_measure.py on the synthetic clips known/s*/ .
build: extracts 540x960 grey frames and writes jobs (box by part type: face kinds -> head box, hat -> head+hat box, others ->
whole character; box jittered by up to 10 % of its size; logged window = truth +- up to 2 f, seeded) .
score: per method, per field error vs truth under the v4 tolerances (found, start +-2, end +-2, travel +-2, class, overshoot, settle +-1)."""
import sys, json, glob, os, subprocess, numpy as np
K = '/root/work/scratch_motion/known/'
if sys.argv[1] == 'build':
    jobs = []; rng = np.random.default_rng(7)
    for d in sorted(glob.glob(K + 's*/')):
        if not os.path.exists(d + 'truth.json'): continue
        T = json.load(open(d + 'truth.json')); g = d + 'frames.gray'
        if not os.path.exists(g):
            subprocess.run(['ffmpeg', '-v', 'error', '-i', d + 'clip.mp4', '-vf', 'scale=540:960:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', g], check=True)
        nfr = os.path.getsize(g) // (540 * 960)
        for i, a in enumerate(T['actions']):
            x0, y0, x1, y1 = a['box']; w, h = x1 - x0, y1 - y0
            if a['kind'] in ('blink', 'mouth', 'turn_redraw'): b = [x0 + .26 * w, y0 + .32 * h, x0 + .74 * w, y0 + .58 * h]
            elif a['kind'] == 'hat': b = [x0 + .15 * w, y0, x0 + .85 * w, y0 + .58 * h]
            else: b = [x0, y0, x1, y1]
            bw, bh = b[2] - b[0], b[3] - b[1]; j = rng.uniform(-.1, .1, 4) * [bw, bh, bw, bh]
            b = [int(v) for v in np.array(b) + j]
            jobs.append(dict(key=f"{os.path.basename(d[:-1])}_{i:02d}_{a['kind']}", frames=g, nfr=nfr, box=b, box_f=a['start_f'], shot=[1, nfr],
                             logged=[int(a['start_f'] + rng.integers(-2, 3)), int(a['end_f'] + rng.integers(-2, 3))], truth=a))
    json.dump(jobs, open(K + 'jobs.json', 'w')); print(len(jobs))
else:
    jobs = {j['key']: j for j in json.load(open(K + 'jobs.json'))}; R = json.load(open(sys.argv[2]))
    S = {}; rows = []
    for k, r in R.items():
        t = jobs[k]['truth']
        for m in ('A', 'B'):
            x = r.get(m, {}); f = x.get('found', False)
            chk = dict(found=f)
            if f:
                chk.update(start=abs(x['start_f'] - t['start_f']) <= 2, end=abs(x['end_f'] - t['end_f']) <= 2, travel=abs(x['travel_f'] - t['travel_f']) <= 2,
                           cls=x['cls_v4'] == t['cls_v4'])
                if m == 'A':
                    chk['overshoot'] = bool(x.get('overshoot')) == bool(t['overshoot'])
                    chk['settle'] = abs((x.get('settle_f') or 0) - t['settle_f']) <= 1
                chk['start_exact1'] = abs(x['start_f'] - t['start_f']) <= 1; chk['end_exact1'] = abs(x['end_f'] - t['end_f']) <= 1
            else:
                for q in ('start', 'end', 'travel', 'cls'): chk[q] = False
            for q, v in chk.items():
                S.setdefault(m + '.' + q, [0, 0]); S[m + '.' + q][0] += bool(v); S[m + '.' + q][1] += 1
            rows.append(dict(key=k, method=m, truth=[t['start_f'], t['end_f'], t['cls_v4'], t['overshoot'], t['settle_f']],
                             got=[x.get('start_f'), x.get('end_f'), x.get('cls_v4'), x.get('overshoot'), x.get('settle_f')], ok=chk))
    out = dict(fields={k: dict(ok=v[0], n=v[1], rate=round(100 * v[0] / v[1], 1)) for k, v in sorted(S.items())}, rows=rows)
    json.dump(out, open(sys.argv[3], 'w'), indent=1)
    for k, v in out['fields'].items(): print(f'{k:20s} {v["ok"]}/{v["n"]} {v["rate"]}')
    for r in rows:
        if not all(r['ok'].values()): print(r['key'], r['method'], 'truth', r['truth'], 'got', r['got'], [q for q, v in r['ok'].items() if not v])
