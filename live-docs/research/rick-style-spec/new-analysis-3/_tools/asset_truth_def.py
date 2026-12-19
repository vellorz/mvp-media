#!/usr/bin/env python3
"""asset_truth_def.py ROOT - truth fields BY DEFINITION (PREREGISTERED_derivations.md) computed from the true sprite poses
(no image measurement): easing (template fit of the true cumulative corner path), travel, overshoot, bounces. Writes truth_def.json.
Scenario labels (e.g. 'ease-in-out' for a sine bob) are kept as label_easing for reference only."""
import sys, json, math, numpy as np
sys.path.insert(0, '/root/work/tools4'); import asset_track as AT
R = sys.argv[1]; T0 = {t['id']: t for t in json.load(open(R+'/truth.json'))}; D = {t['id']: t for t in json.load(open(R+'/truth_dry.json'))}
out = []
for k, t in T0.items():
    P = np.array(D[k]['poses']); n = len(P); hs = t['size_px']*0.85
    T = dict(frames=np.arange(1, n+1), X=P[:, :2] - P[0, :2], LS=np.log(P[:, 2]), TH=P[:, 3], hw=hs, hh=hs, a=np.zeros(n), c=P[:, :2],
             F=lambda f: None, method='truth', S=np.ones(n), THi=np.zeros(n))
    o = AT.derive(T)
    tt = dict(t); tt['label_easing'] = t['easing']
    # easing by definition over the TRUE start/end
    si, ei = t['start_f']-1, t['end_f']-1
    m = np.zeros(n)
    diag = math.hypot(hs, hs)
    for i in range(1, n):
        m[i] = math.sqrt(np.sum((T['X'][i]-T['X'][i-1])**2) + (diag*(T['LS'][i]-T['LS'][i-1]))**2 + (diag*math.radians(T['TH'][i]-T['TH'][i-1]))**2)
    if t['easing'] == 'n/a': tt['easing'] = 'n/a'
    elif t['end_f'] - t['start_f'] <= 4: tt['easing'] = 'snap'
    else:
        cu = np.concatenate([[0], np.cumsum(m[si+1:ei+1])]); u = cu/cu[-1]; x = np.linspace(0, 1, len(u))
        e = {kk: float(np.sqrt(((f(x)-u)**2).mean())) for kk, f in AT.TEMPL.items()}; tt['easing'] = min(e, key=e.get)
    tt['overshoot'] = bool(o['overshoot']) if t['easing'] != 'n/a' else False
    tt['bounces'] = int(o['bounces']); out.append(tt)
    print(k, tt['label_easing'], '->', tt['easing'], 'os', tt['overshoot'], 'b', tt['bounces'])
json.dump(out, open(R+'/truth_def.json', 'w'), indent=1)
