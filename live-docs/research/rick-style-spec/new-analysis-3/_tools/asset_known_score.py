#!/usr/bin/env python3
"""asset_known_score.py RESULT.json OUT.json - methods A and B vs truth, per field, v3 and v4 tolerances; blur threshold sweep
(the threshold is chosen here, on known answers only, before any real use)."""
import sys, json
from collections import defaultdict
sys.path.insert(0, '/root/work/tools4'); import asset_score as SC
R = json.load(open(sys.argv[1])); out = {}
import os
_td = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'truth_def.json')
if os.path.exists(_td):
    TD = {t['id']: t for t in json.load(open(_td))}
    for r in R: r['truth'] = TD[r['id']]
def truthdict(t):
    return dict(start_f=t['start_f'], end_f=t['end_f'], easing=t['easing'], **{'class': t['cls']}, travel_px=t['travel_px'] if t['travel_px'] >= 20 else None,
                rot_deg_per_f=t['rot_deg_per_f'], bounces=t['bounces'], blur=t['blur'], loop_f=t['loop_f'], g_Hps2=t['g_Hps2'],
                overshoot=t['overshoot'], on_twos=t['on_twos'])
for ver in ('v3', 'v4'):
    S = defaultdict(lambda: [0, 0]); miss = []
    for r in R:
        T = truthdict(r['truth'])
        for m in [x for x in 'ABC' if x in r]:
            o = r[m]
            if 'fail' in o: S[m+'.found'][1] += 1; miss.append((r['id'], m, 'found', None, None)); continue
            o = dict(o); o['travel_px'] = o.get('travel_px') if T['travel_px'] is not None else None
            c = SC.compare(o, T, ver, T['end_f']-T['start_f']+1)
            for f, ok in c.items():
                if ok is None: continue
                S[m+'.'+f][1] += 1; S[m+'.'+f][0] += bool(ok)
                if not ok: miss.append((r['id'], m, f, o.get(f), T.get(f)))
    out[ver] = {k: dict(ok=v[0], n=v[1], rate=round(100*v[0]/v[1], 1)) for k, v in sorted(S.items())}
    for m in [x for x in 'ABC' if x in R[0]]:
        ok = sum(v[0] for k, v in S.items() if k.startswith(m+'.')); n = sum(v[1] for k, v in S.items() if k.startswith(m+'.'))
        out[ver][m+'.ALL'] = dict(ok=ok, n=n, rate=round(100*ok/n, 1))
    out[ver+'_misses'] = miss
# blur ratio sweep
br = [(r[m].get('blur_ratio'), r['truth']['blur'], r['id'], m) for r in R for m in 'ABC' if m in r and r[m].get('blur_ratio') is not None]
out['blur_ratios'] = sorted(br, key=lambda x: x[0])
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for ver in ('v3', 'v4'):
    print('==', ver); [print(f'  {k:22s} {v["ok"]:3d}/{v["n"]:3d} {v["rate"]}') for k, v in out[ver].items()]
print('blur ratios (ratio, truth):', [(round(a, 2), b) for a, b, c, d in out['blur_ratios'] if b or a > 1.3])
