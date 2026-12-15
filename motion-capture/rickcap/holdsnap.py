"""holdsnap.py - hold/snap run lengths from changes.json (per-zone change scores, changes.py).
active frame = limbs>LT or body>BT or head>HT (calibrated on v34_462: hand-to-ear snap 463-468, hold 469-482, drop ~487).
usage: python3 holdsnap.py [LT BT HT] -> prints per-span runs and pooled stats; writes /home/user/cap/holdsnap.json"""
import json, glob, os, sys, numpy as np
LT, BT, HT = (float(x) for x in sys.argv[1:4]) if len(sys.argv) > 3 else (0.2, 0.1, 0.12)
out = {}; H = {}; S = {}
for f in sorted(glob.glob('/home/user/cap/b/*/changes.json')):
    sid = f.split('/')[-2]; lab = sid.split('_')[2]
    d = json.load(open(f)); ks = sorted(d, key=int)
    act = [int(d[k]['limbs'] > LT or d[k]['body'] > BT or d[k]['head'] > HT) for k in ks]
    runs = []; cur = act[0]; n = 0
    for a in act:
        if a == cur: n += 1
        else: runs.append(('snap' if cur else 'hold', n)); cur = a; n = 1
    runs.append(('snap' if cur else 'hold', n))
    inner = runs[1:-1] if len(runs) > 2 else runs   # edge runs are cut by the span limits
    out[sid] = dict(label=lab, frames=len(ks), runs=runs, active_frac=round(float(np.mean(act)), 2))
    H.setdefault(lab, []).extend(n for k, n in inner if k == 'hold'); S.setdefault(lab, []).extend(n for k, n in inner if k == 'snap')
    print(sid, out[sid]['active_frac'], ' '.join(f"{k[0]}{n}" for k, n in runs))
allH = sum(H.values(), []); allS = sum(S.values(), [])
def st(v): return dict(n=len(v), med=float(np.median(v)) if v else None, p25=float(np.percentile(v, 25)) if v else None, p75=float(np.percentile(v, 75)) if v else None)
summ = dict(thresholds=[LT, BT, HT], hold=st(allH), snap=st(allS), per_label={l: dict(hold=st(H[l]), snap=st(S.get(l, []))) for l in H})
print(json.dumps({k: summ[k] for k in ('hold', 'snap')}))
json.dump(dict(spans=out, summary=summ), open('/home/user/cap/holdsnap.json', 'w'), indent=1)
