#!/usr/bin/env python3
"""char_m2.py - post-hoc amendment M2 (added AFTER per-item results were seen; status at most
'population-level guidance', never rule). Per field and source (A, A2, B on frame1 of each item;
first and second vision measurers on their own measure frames): median, P10, P90, n, bootstrap 95 %
interval of the median (2000 resamples, seed 2026112004); pairwise median differences tested against
the v4 tolerance (strict line); per-item 'at least two of A, A2, B agree' rate and consensus value."""
import sys, json, itertools
sys.path.insert(0, '/root/work/tools4')
import numpy as np
import chartools as ct
from char_agree import classes, from_first, b_fields, tol, FIELDS, CLS
SCR = '/root/work/scratch_characters/'
NUM = [f for f in FIELDS if f not in CLS]
CONS = ['torso_h_H', 'torso_w_H', 'leg_len_H', 'total_h_H', 'outline_lit_px', 'outline_shaded_px', 'eye_size_pct_H',
        'eye_spacing_pct_H', 'hand_pct_H', 'foot_pct_H', 'arm_thick_px']
rng = np.random.default_rng(2026112004)
M = json.load(open(SCR + 'measure_AA2.json'))
B = {(x['item_key'], int(x['frame'])): b_fields(x) for x in json.load(open(SCR + 'measurerB_characters.json'))['items']}
first, second = {}, {}
for v in ct.VIDS:
    for i, c in enumerate(json.load(open(ct.NA2 + v + '/merged.json'))['characters']):
        first[(v, i)] = from_first(c)
    for c in json.load(open(ct.NA2 + v + '/measurerB_motion.json'))['characters']:
        second[(v, c['id'])] = from_first(c)
per_item = []
for r in M:
    if not r['frames']:
        continue
    f1 = r['frames'][0]
    a, a2 = classes(f1['A']), classes(f1['A2'])
    b = B.get(('%s#%d' % (r['video'], r['id']), f1['frame']), {})
    per_item.append(dict(key=(r['video'], r['id']), A=a if a.get('status') == 'ok' else {}, A2=a2 if a2.get('status') == 'ok' else {}, B=b))
src_vals = {s: {f: [] for f in NUM} for s in ('A', 'A2', 'B', 'first', 'second')}
for it in per_item:
    for s in ('A', 'A2', 'B'):
        for f in NUM:
            v = it[s].get(f)
            if v is not None:
                src_vals[s][f].append(100.0 * v / 1080 if f == 'H_px' else float(v))
for s, D in (('first', first), ('second', second)):
    for k, d in D.items():
        for f in NUM:
            v = d.get(f)
            if v:  # 0 / null = not measured
                src_vals[s][f].append(100.0 * v / 1080 if f == 'H_px' else float(v))


def boot(x):
    x = np.asarray(x)
    meds = np.median(rng.choice(x, (2000, len(x)), replace=True), axis=1)
    return [round(float(np.percentile(meds, 2.5)), 3), round(float(np.percentile(meds, 97.5)), 3)]


def tol_pop(f, a, b):
    if f == 'H_px':  # % of W here; same 10 % relative rule
        return abs(a - b) <= 0.10 * max(a, b)
    if f in ('arm_thick_px', 'leg_thick_px'):
        return abs(a - b) <= max(1.5, 0.10 * max(a, b))
    return tol(f, a, b, 100, 'v4')


pop = {}
for f in NUM:
    e = {}
    for s in src_vals:
        x = src_vals[s][f]
        e[s] = dict(n=len(x)) if len(x) < 3 else dict(n=len(x), median=round(float(np.median(x)), 3), p10=round(float(np.percentile(x, 10)), 3),
                                                       p90=round(float(np.percentile(x, 90)), 3), ci95_median=boot(x))
    pairs = {}
    for s1, s2 in itertools.combinations(src_vals, 2):
        if 'median' in e[s1] and 'median' in e[s2]:
            pairs['%s-%s' % (s1, s2)] = dict(diff=round(e[s1]['median'] - e[s2]['median'], 3), within_v4=bool(tol_pop(f, e[s1]['median'], e[s2]['median'])))
    e['pairwise_median_diff'] = pairs
    np_ = [p['within_v4'] for p in pairs.values()]
    e['pairs_within_v4'] = '%d/%d' % (sum(np_), len(np_))
    if f == 'H_px':
        e['unit'] = '% of frame width'
    pop[f] = e
cons = {}
for f in CONS:
    n_cmp = n_ok = 0; vals = []; pairs_ok = {'A-A2': 0, 'A-B': 0, 'A2-B': 0}
    for it in per_item:
        v = {s: it[s].get(f) for s in ('A', 'A2', 'B')}
        have = {s: x for s, x in v.items() if x is not None}
        if len(have) < 2:
            continue
        n_cmp += 1
        Href = it['A'].get('H_px') or it['B'].get('H_px') or 100
        ag = [(s1, s2) for s1, s2 in itertools.combinations(have, 2) if tol(f, have[s1], have[s2], Href, 'v4')]
        for s1, s2 in ag:
            pairs_ok['%s-%s' % (s1, s2)] += 1
        if ag:
            n_ok += 1
            members = sorted(set(s for p in ag for s in p))
            vals.append(float(np.median([have[s] for s in members])))
    cons[f] = dict(n_items_with_2plus_values=n_cmp, two_of_three_agree=n_ok, rate=round(100 * n_ok / n_cmp, 1) if n_cmp else None,
                   agreeing_pair_counts=pairs_ok,
                   consensus_median=round(float(np.median(vals)), 3) if vals else None,
                   consensus_p10=round(float(np.percentile(vals, 10)), 3) if len(vals) >= 3 else None,
                   consensus_p90=round(float(np.percentile(vals, 90)), 3) if len(vals) >= 3 else None, n_consensus=len(vals))
out = dict(amendment='M2', added='2026-11-20 ~20:30 UTC, AFTER per-item results (A, A2, B, first, second) were seen',
           status_rule='population-level guidance at most; never rule', doc=__doc__, population=pop, two_of_three=cons)
json.dump(out, open(SCR + 'm2_population.json', 'w'), indent=1)
for f in NUM:
    e = pop[f]
    print('%-18s' % f, ' '.join('%s %s[%s]' % (s, e[s].get('median'), e[s]['n']) for s in src_vals), e['pairs_within_v4'])
for f, c in cons.items():
    print('2of3 %-18s %s/%s %s%% cons %s (%s..%s)' % (f, c['two_of_three_agree'], c['n_items_with_2plus_values'], c['rate'], c['consensus_median'], c['consensus_p10'], c['consensus_p90']))
