#!/usr/bin/env python3
"""score_known.py M3.json M1.json NEG.json OUT.json - known-answer scores for the joins track.
Pass rule (COMMON_RULES / v3 s5 style): the tool is used for a field only if it gets >= 99 % of that field right
on the known-answer set at the field's tolerance; between 75 and 99 % it is used with that rate printed; under 75 % not used."""
import sys, json
import numpy as np
m3 = json.load(open(sys.argv[1])); m1 = json.load(open(sys.argv[2])) if sys.argv[2] != '-' else []
neg = json.load(open(sys.argv[3])) if sys.argv[3] != '-' else []
S = {}
def add(k, ok): S.setdefault(k, [0, 0]); S[k][1] += 1; S[k][0] += bool(ok)
miss = []
for r in m3:
    tl, ts, kind = r['true_len'], r['true_start'], r['true_kind']
    for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
        add('M3.len_%s' % lab, abs(r['len'] - tl) <= tol)
        add('M3.start_%s' % lab, r['start'] is not None and abs(r['start'] - ts) <= tol)
        if kind != 'cut':
            add('M3.len_%s.dissolves_only' % lab, abs(r['len'] - tl) <= tol)
    add('M3.cut_vs_dissolve', (r['len'] <= 1) == (kind == 'cut'))
    if kind != 'cut':
        add('M3.curve_4class', r['shape'] == kind)
        sym = lambda k: 'asym' if k in ('ease-in', 'ease-out') else k
        add('M3.curve_coarse', sym(r['shape']) == sym(kind))
        add('M3.curve_4class.true_len>=6', r['shape'] == kind) if tl >= 6 else None
    if abs(r['len'] - tl) > 1:
        miss.append((r['clip'], kind, ts, tl, r['start'], r['len'], r['shape'], r['ramp_share']))
for r in m1:
    if 'skipped' in r: continue
    for tol, lab in ((2, 'v3_2f'), (1, 'v4_1f')):
        add('M1.len_%s' % lab, r['auto_len'] is not None and abs(r['auto_len'] - r['true_len']) <= tol)
        add('M1.start_%s' % lab, r['auto_start'] is not None and abs(r['auto_start'] - r['true_start']) <= tol)
pos = [r['ramp_share'] for r in m3]
negv = [r['ramp_share'] for r in neg]
best = None
for th in np.arange(0.5, 0.99, 0.005):
    acc = (sum(p >= th for p in pos) + sum(n < th for n in negv)) / max(len(pos) + len(negv), 1)
    if best is None or acc > best[1]: best = (round(float(th), 3), acc)
out = dict(fields={k: dict(ok=v[0], n=v[1], rate=round(100 * v[0] / v[1], 2)) for k, v in sorted(S.items())}, misses_len_gt1=miss,
           found=dict(pos_ramp_share=sorted(pos), neg_ramp_share=sorted(negv), best_threshold=best[0] if best else None,
                      best_accuracy=round(100 * best[1], 2) if best else None))
json.dump(out, open(sys.argv[4], 'w'), indent=1)
for k, v in out['fields'].items(): print(k, v)
print('misses', miss); print('found', out['found']['best_threshold'], out['found']['best_accuracy'])
