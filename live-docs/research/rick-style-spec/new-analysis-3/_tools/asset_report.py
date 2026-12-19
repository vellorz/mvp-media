#!/usr/bin/env python3
"""asset_report.py AGREE.json KNOWN_AB.json KNOWN_C.json OUT.json - per field: n, agree (ok), rate_v3, rate_v4 for every pair
(A_M1, A_M2, B_M1, B_M2, C_M1, C_M2, A_B, A_C, M1_M2) plus known-answer rates; status from the best method-vs-measurer v4 rate
(v3 where the field has no v4 rule): >=99 rule, 75-98.9 guidance, else uncertain (three methods tried)."""
import sys, json
AG, KA, KC = (json.load(open(p)) for p in sys.argv[1:4])
FIELDS = ['start_f', 'end_f', 'easing', 'class', 'travel_px', 'rot_deg_per_f', 'bounces', 'overshoot', 'loop_f', 'g_Hps2', 'blur', 'on_twos']
PAIRS = ['A_M1', 'A_M2', 'B_M1', 'B_M2', 'C_M1', 'C_M2', 'A_B', 'A_C', 'B_C', 'M1_M2']
rows = []
for f in FIELDS:
    r = dict(field=f, pairs={})
    for p in PAIRS:
        d = {}
        for ver in ('v3', 'v4'):
            x = AG[ver].get(f'{p}.{f}')
            if x: d[ver] = dict(n=x['n'], agree=x['ok'], rate=x['rate'])
        if d: r['pairs'][p] = d
    r['known'] = {}
    for m, K in (('A', KA), ('B', KA), ('C', KC)):
        for ver in ('v3', 'v4'):
            x = K[ver].get(f'{m}.{f}')
            if x: r['known'].setdefault(m, {})[ver] = dict(n=x['n'], agree=x['ok'], rate=x['rate'])
    ver = 'v4' if any('v4' in d for d in r['pairs'].values()) else 'v3'
    cands = [(d[ver]['rate'], p) for p, d in r['pairs'].items() if p[0] in 'ABC' and p.endswith(('M1', 'M2')) and ver in d and d[ver]['rate'] is not None]
    nmax = max([d[ver]['n'] for p, d in r['pairs'].items() if ver in d] or [0])
    cands = [(rt, p) for rt, p in cands if r['pairs'][p][ver]['n'] >= 0.9*nmax]   # only pairs measured on (nearly) all items
    best = max(cands) if cands else (None, None)
    r['status_basis'] = dict(version=ver, best_pair=best[1], best_rate=best[0])
    r['status'] = 'uncertain' if best[0] is None or best[0] < 75 else ('rule' if best[0] >= 99 else 'guidance')
    a = r['pairs'].get('A_M1', {})
    r['n'] = (a.get('v4') or a.get('v3') or {}).get('n'); r['agree'] = (a.get('v4') or a.get('v3') or {}).get('agree')
    r['rate_v3'] = a.get('v3', {}).get('rate'); r['rate_v4'] = a.get('v4', {}).get('rate')
    rows.append(r)
tot = {p: {ver: AG[ver].get(p+'.ALL') for ver in ('v3', 'v4')} for p in PAIRS}
json.dump(dict(note='n/agree/rate_v3/rate_v4 at top level = method A vs first measurer (M1); all pairs under pairs; known = synthetic known-answer clips (46).',
               fields=rows, overall=tot), open(sys.argv[4], 'w'), indent=1)
for r in rows:
    P = r['pairs']; g = lambda p, v: (P.get(p, {}).get(v) or {}).get('rate')
    print(f"{r['field']:14s} n={r['n']} A-M1 {g('A_M1','v3')}/{g('A_M1','v4')} A-M2 {g('A_M2','v3')}/{g('A_M2','v4')} B-M1 {g('B_M1','v3')}/{g('B_M1','v4')} C-M1 {g('C_M1','v3')}/{g('C_M1','v4')} A-B {g('A_B','v3')}/{g('A_B','v4')} M1-M2 {g('M1_M2','v3')}/{g('M1_M2','v4')} -> {r['status']} {r['status_basis']}")
for p in PAIRS: print(p, tot[p])
