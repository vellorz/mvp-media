#!/usr/bin/env python3
"""agree_three.py DISSOLVE_THREE_METHODS.json OUT.json - pairwise and consensus agreement of the three dissolve-length
methods and the three curve readings, per video and total. Tolerances fixed in definitions v3 (+-2 f) and v4 (+-1 f)."""
import sys, json
from collections import defaultdict
rows = [r for r in json.load(open(sys.argv[1])) if 'dissolve' in r['type'].lower()]
F = defaultdict(lambda: [0, 0]); P = defaultdict(lambda: defaultdict(lambda: [0, 0]))
def add(v, k, ok):
    F[k][1] += 1; F[k][0] += bool(ok); P[v][k][1] += 1; P[v][k][0] += bool(ok)
for r in rows:
    v = r['video']; L = {'M1': r.get('m1_len'), 'M2': r.get('m2_len'), 'M3': r.get('m3_len')}; S = {'M1': r.get('m1_start'), 'M2': r.get('m2_start'), 'M3': r.get('m3_start')}
    for a, b in (('M1', 'M2'), ('M1', 'M3'), ('M2', 'M3')):
        for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
            # a missing value = cannot measure = disagreement (definitions v4)
            ok = L[a] is not None and L[b] is not None and abs(L[a] - L[b]) <= tol
            add(v, 'len_%s.%s_vs_%s' % (lab, a, b), ok)
            if r.get('m1_flag') == 'ok':
                add(v, 'len_%s.%s_vs_%s.M1flag_ok' % (lab, a, b), ok)
            oks = S[a] is not None and S[b] is not None and abs(S[a] - S[b]) <= tol
            add(v, 'start_%s.%s_vs_%s' % (lab, a, b), oks)
    for m in ('M1', 'M2', 'M3'):
        for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
            add(v, 'len_%s.%s_vs_consensus' % (lab, m), L[m] is not None and r['consensus_len'] is not None and abs(L[m] - r['consensus_len']) <= tol)
    for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
        vals = [x for x in L.values() if x is not None]
        add(v, 'len_%s.all_three_within_tol' % lab, len(vals) == 3 and max(vals) - min(vals) <= tol)
        add(v, 'len_%s.at_least_two_within_tol' % lab, len(vals) >= 2 and any(abs(x - y) <= tol for i, x in enumerate(vals) for y in vals[i + 1:]))
    C = {'C1': r.get('c1_shape'), 'C3': r.get('m3_shape'), 'C0': r.get('c0_shape')}
    for a, b in (('C1', 'C3'), ('C1', 'C0'), ('C3', 'C0')):
        add(v, 'curve.%s_vs_%s' % (a, b), C[a] is not None and C[a] == C[b])
    add(v, 'curve.all_three', len({C['C1'], C['C3'], C['C0']}) == 1 and C['C1'] is not None)
    # coarse curve: symmetric (linear | smoothstep) vs asymmetric (ease-in | ease-out)
    cc = {k: (None if x is None else ('asym' if x in ('ease-in', 'ease-out') else x)) for k, x in C.items()}
    add(v, 'curve_coarse.C1_vs_C3', cc['C1'] is not None and cc['C1'] == cc['C3'])
out = dict(n_dissolves=len(rows), total={k: dict(ok=x[0], n=x[1], rate=round(100 * x[0] / x[1], 2)) for k, x in sorted(F.items())},
           per_video={v: {k: dict(ok=x[0], n=x[1], rate=round(100 * x[0] / x[1], 2)) for k, x in sorted(d.items())} for v, d in P.items()})
from collections import Counter
out['curve_counts'] = {c: dict(Counter(r.get(k) for r in rows)) for c, k in (('C1', 'c1_shape'), ('C3', 'm3_shape'), ('C0', 'c0_shape'))}
cons = [r['consensus_len'] for r in rows if r['consensus_len'] is not None]
import numpy as np
out['consensus_len_stats'] = dict(n=len(cons), median=float(np.median(cons)), p10=float(np.percentile(cons, 10)), p90=float(np.percentile(cons, 90)),
                                  per_video={v: float(np.median([r['consensus_len'] for r in rows if r['video'] == v and r['consensus_len'] is not None])) for v in P})
json.dump(out, open(sys.argv[2], 'w'), indent=1)
for k, x in out['total'].items(): print(k, x)
print(out['curve_counts']); print(out['consensus_len_stats'])
