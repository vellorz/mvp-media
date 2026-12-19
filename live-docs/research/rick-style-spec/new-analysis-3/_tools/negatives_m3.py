#!/usr/bin/env python3
"""negatives_m3.py OUT.json SEED - known 'no join' windows for the found test of blendtemporal: 24-frame windows inside
shots of the 7 real videos, at least 12 f away from every verified join, every first-measurer join and every
measurer-B join (so no candidate join of anyone is inside). Known answer: no join."""
import sys, os, csv, json
import numpy as np
sys.path.insert(0, '/root/work/tools4')
import blendtemporal as bt
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
out, seed = sys.argv[1], int(sys.argv[2]); rng = np.random.default_rng(seed)
res = []
for vid in VIDS:
    N = len(os.listdir('/root/work/%s/f' % vid))
    busy = np.zeros(N + 2, bool)
    J = [(int(r['start_frame']), int(r['len_f'])) for r in csv.DictReader(open(N2 + vid + '/joins.verified.csv'))]
    J += [(j['first_blend_frame'], j['len_f']) for j in json.load(open(N2 + vid + '/merged.json'))['joins']]
    J += [(j['first_blend_frame'], j['len_f']) for j in json.load(open(N2 + vid + '/measurerB_joins.json'))['joins']]
    for s, L in J:
        busy[max(0, s - 12):min(N + 1, s + max(L, 1) + 12)] = True
    ok = [a for a in range(1, N - 24) if not busy[a:a + 24].any()]
    for a in rng.choice(ok, 6, replace=False):
        a = int(a); r = bt.run_window('/root/work/%s/f' % vid, a, a + 23)
        r.update(vid=vid, window=[a, a + 23])
        print(vid, a, '->', r['start'], r['len'], r['shape'], r['D'], r['ramp_share'], flush=True)
        res.append(r)
json.dump(res, open(out, 'w'), indent=1)
