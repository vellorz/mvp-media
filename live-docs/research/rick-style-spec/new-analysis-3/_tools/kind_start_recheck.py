#!/usr/bin/env python3
"""kind_start_recheck.py THRESH OUT.json - part (c): re-check join found / kind / start of the v3 A-vs-B comparison
(new-analysis-2/<id>/agreement_joins_captions.json rows; 129 items = A joins + B joins, matched within 8 f)
with the third method blendtemporal (M3).
Per item: window = candidate start (A's if present, else B's) -8 .. candidate end +8, clipped to the neighbouring
items' frames. M3 found = ramp_share >= THRESH (threshold fixed from the known-answer sets BEFORE this run).
M3 kind (coarse, the only kind M3 can see) = 'cut' if fitted blend length <= 1 f else 'dissolve'.
v3 kind mapping as join_agree.py: 'cut' if 'cut' in type, 'dissolve' if 'dissolve' in type, else the type string.
v4 coarse kind: instant (cut types, or length <= 1) vs gradual (everything else) - compared for all three readings."""
import sys, os, json, csv
import numpy as np
sys.path.insert(0, '/root/work/tools4')
import blendtemporal as bt
N2 = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-2/'
VIDS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
TH = float(sys.argv[1]); OUT = sys.argv[2]


def k3(t):
    return 'cut' if 'cut' in t else ('dissolve' if 'dissolve' in t else t)


def coarse(t, L):
    return 'instant' if ('cut' in t.lower() and 'hidden' not in t.lower()) or L <= 1 else 'gradual'


items = []
for vid in VIDS:
    a = json.load(open(N2 + vid + '/agreement_joins_captions.json'))
    V = [(int(r['start_frame']), int(r['len_f']), r['type']) for r in csv.DictReader(open(N2 + vid + '/joins.verified.csv'))]
    rows = a['joins']['rows']
    cand = []
    for r in rows:
        A = r[0] if r[0] not in (None, 'None') else None
        B = r[1] if r[1] not in (None, 'None') else None
        ref = A or B
        cand.append(dict(vid=vid, A=A, B=B, s=int(ref[0]), L=int(ref[1])))
    cand.sort(key=lambda c: c['s'])
    N = len(os.listdir('/root/work/%s/f' % vid))
    for k, c in enumerate(cand):
        e = c['s'] + max(c['L'], 1) - 1
        lo = cand[k - 1]['s'] + max(cand[k - 1]['L'], 1) if k > 0 else 1
        hi = cand[k + 1]['s'] - 1 if k + 1 < len(cand) else N
        a_, b_ = max(lo, c['s'] - bt.PAD), min(hi, e + bt.PAD)
        if b_ - a_ < 6:
            a_, b_ = max(1, c['s'] - 6), min(N, e + 6)
        r = bt.run_window('/root/work/%s/f' % vid, a_, b_)
        c['window'] = [a_, b_]
        c['m3'] = dict(start=r['start'], len=r['len'], D=r['D'], shape=r['shape'], ramp_share=r['ramp_share'])
        c['m3_found'] = r['ramp_share'] >= TH
        c['m3_kind_v3'] = 'cut' if r['len'] <= 1 else 'dissolve'
        c['in_verified'] = any(abs(v[0] - c['s']) <= 3 for v in V)
        print(vid, c['A'], c['B'], '->', c['m3'], c['m3_found'], 'verified' if c['in_verified'] else 'REJECTED', flush=True)
        items.append(c)

F = {}
def add(k, ok):
    F.setdefault(k, [0, 0]); F[k][1] += 1; F[k][0] += bool(ok)
for c in items:
    A, B, m = c['A'], c['B'], c['m3']
    # found
    add('found.A_vs_B', A is not None and B is not None)
    add('found.M3_vs_A', c['m3_found'] == (A is not None))
    add('found.M3_vs_B', c['m3_found'] == (B is not None))
    add('found.M3_vs_verified', c['m3_found'] == c['in_verified'])
    votes = [A is not None, B is not None, c['m3_found']]
    add('found.majority_equals_verified', (sum(votes) >= 2) == c['in_verified'])
    if A is not None and B is not None:
        # kind v3
        add('kind_v3.A_vs_B', k3(A[2]) == k3(B[2]))
        add('kind_v3.M3_vs_A', k3(A[2]) == c['m3_kind_v3'])
        add('kind_v3.M3_vs_B', k3(B[2]) == c['m3_kind_v3'])
        # kind v4 coarse
        ca, cb = coarse(A[2], A[1]), coarse(B[2], B[1]); cm = 'instant' if m['len'] <= 1 else 'gradual'
        add('kind_v4coarse.A_vs_B', ca == cb); add('kind_v4coarse.M3_vs_A', cm == ca); add('kind_v4coarse.M3_vs_B', cm == cb)
        add('kind_v4coarse.two_of_three', ca == cb or cm == ca or cm == cb)
        # start
        for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
            add('start_%s.A_vs_B' % lab, abs(A[0] - B[0]) <= tol)
            add('start_%s.M3_vs_A' % lab, m['start'] is not None and abs(A[0] - m['start']) <= tol)
            add('start_%s.M3_vs_B' % lab, m['start'] is not None and abs(B[0] - m['start']) <= tol)
            add('start_%s.two_of_three' % lab, abs(A[0] - B[0]) <= tol or (m['start'] is not None and (abs(A[0] - m['start']) <= tol or abs(B[0] - m['start']) <= tol)))
res = dict(threshold=TH, fields={k: dict(ok=v[0], n=v[1], rate=round(100 * v[0] / v[1], 2)) for k, v in sorted(F.items())}, items=items)
json.dump(res, open(OUT, 'w'), indent=1, default=str)
for k, v in res['fields'].items(): print(k, v)
