#!/usr/bin/env python3
"""asset_agree.py OUTDIR - agreement per field under v3 and v4 for the pairs A-B (methods), A-M1 (first measurer, merged.json),
A-M2 (second measurer, measurerB_motion.json), B-M1, B-M2 and M1-M2 (baseline), over all 7 videos.
Reads /root/work/scratch_assets/real/<vid>.json (asset_run.py output)."""
import sys, json, os
from collections import defaultdict
sys.path.insert(0, '/root/work/tools4'); import asset_score as SC; from asset_track import g_fit
OUT = sys.argv[1]; RUN = sys.argv[2] if len(sys.argv) > 2 else '/root/work/scratch_assets/real'
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
V = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
def meas(d):
    o = dict(d); g = None
    fs = d.get('fall_samples') or []
    if len(fs) >= 5:
        try:
            gg, r2, _ = g_fit([p[0] for p in fs], [p[1] for p in fs])
            if gg is not None and gg > 0 and r2 >= 0.98: g = round(gg, 2)
        except Exception: pass
    o['g_Hps2'] = g; return o
S = {v: defaultdict(lambda: [0, 0]) for v in ('v3', 'v4')}
CC = {}
for _v in V:
    _p = f'{RUN}/{_v}_C.json'
    if os.path.exists(_p): CC[_v] = json.load(open(_p)); per = []; miss = defaultdict(list)
for vid in V:
    p = f'{RUN}/{vid}.json'
    M1x = json.load(open(N2+vid+'/merged.json'))['assets']
    R = json.load(open(p)) if os.path.exists(p) else {str(i): {} for i in range(len(M1x))}
    M1 = json.load(open(N2+vid+'/merged.json'))['assets']; M2 = {b['id']: b for b in json.load(open(N2+vid+'/measurerB_motion.json'))['assets']}
    for k, r in R.items():
        i = int(k); m1 = meas(M1[i]); m2 = M2.get(i); m2 = meas(m2) if (m2 and m2.get('found')) else None
        rc = CC.get(vid, {}).get(k, {}).get('C'); C = rc if rc and 'fail' not in rc else None
        A = r.get('A') if r.get('A') and 'fail' not in r.get('A', {}) else None; B = r.get('B') if r.get('B') and 'fail' not in r.get('B', {}) else None
        L = (m1.get('end_f') or 0) - (m1.get('start_f') or 0) + 1   # v3 tolerance length from the logged item
        pairs = dict(A_B=(A, B), A_M1=(A, m1), A_M2=(A, m2), B_M1=(B, m1), B_M2=(B, m2), M1_M2=(m1, m2), A_C=(A, C), B_C=(B, C), C_M1=(C, m1), C_M2=(C, m2))
        for ver in ('v3', 'v4'):
            for pn, (x, y) in pairs.items():
                if x is None or y is None:
                    # cannot measure: v4 counts it as a disagreement on every field the other side gives; v3 lists it (found)
                    S[ver][pn+'.found'][1] += 1; continue
                S[ver][pn+'.found'][0] += 1; S[ver][pn+'.found'][1] += 1
                c = SC.compare(x, y, ver, L)
                for f, ok in c.items():
                    if ok is None: continue
                    S[ver][pn+'.'+f][1] += 1; S[ver][pn+'.'+f][0] += bool(ok)
                    if not ok and ver == 'v4' and pn in ('A_B', 'A_M1', 'A_M2'): miss[pn+'.'+f].append(dict(vid=vid, id=i, obj=m1['object'][:50], a=x.get(f), b=y.get(f)))
def tab(ver):
    return {k: dict(ok=v[0], n=v[1], rate=round(100*v[0]/v[1], 1) if v[1] else None) for k, v in sorted(S[ver].items())}
res = dict(v3=tab('v3'), v4=tab('v4'))
for ver in ('v3', 'v4'):
    for pn in ('A_B', 'A_M1', 'A_M2', 'B_M1', 'B_M2', 'M1_M2', 'A_C', 'B_C', 'C_M1', 'C_M2'):
        ok = sum(v[0] for k, v in S[ver].items() if k.startswith(pn+'.') and not k.endswith('.found')); n = sum(v[1] for k, v in S[ver].items() if k.startswith(pn+'.') and not k.endswith('.found'))
        res[ver][pn+'.ALL'] = dict(ok=ok, n=n, rate=round(100*ok/n, 1) if n else None)
res['misses_v4'] = {k: v[:400] for k, v in miss.items()}
json.dump(res, open(OUT, 'w'), indent=1)
for ver in ('v3', 'v4'):
    print('==', ver)
    for k, v in res[ver].items(): print(f'  {k:28s} {v["ok"]:5d}/{v["n"]:5d}  {v["rate"]}')
