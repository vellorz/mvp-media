#!/usr/bin/env python3
"""cam4_results.py AGG.json OUT_results.json - results table (field, n, agree, rate_v3, rate_v4, status) for the camera track."""
import sys, json
A = json.load(open(sys.argv[1])); F = A['totals_fixed']; O = A['totals_own_v4']; V3 = A['totals_own_v3_cam_agree']
def st(r):
    if r is None: return 'n/a'
    return 'rule' if r >= 99 else ('guidance' if r >= 75 else 'uncertain')
rows = []
def add(name, src, key, pair, note=''):
    o = src.get(pair, {}).get(key)
    if not o: return
    r4 = o['rate_v4']; r3 = o['rate_v3']; rows.append(dict(field=name, pair=pair, n=o['n4'] or o['n3'], agree_v4=o['ok4'], rate_v3=r3, rate_v4=r4, status=st(r4 if r4 is not None else r3), note=note))
main = 'L-D'
for lay, lab in (('T3', 'camera (far band T, method 3)'), ('M3', 'character plane (band M, method 3)'), ('B3', 'near band (B, method 3)')):
    for f in ('scale', 'pan', 'tilt', 'roll'): add(f'{lab}.{f}', F, f'{lay}.{f}', main, 'fixed v3 move list')
for f, lab in (('type.T3', 'type (v3 rule on band T)'), ('peak_f', 'peak speed frame +-2 f'), ('ease', 'ease class'), ('profile_r', 'speed profile r >= 0.9'), ('layer_rank', 'layer ranking (band moving most)')):
    add(lab, F, f, main, 'fixed v3 move list')
for f in ('start', 'end', 'hold_share', 'n_moves', 'T3.scale', 'T3.pan', 'T3.tilt', 'ease'):
    add(f'own-segmentation {f}', O, f, main + '.T3', 'each tracker segments its own band-T track (camstats)')
# three methods for the camera size fields (L vs D), plus old A vs new
three = {}
for lay, m in (('BG', 'method 1 slowest layer'), ('T', 'method 2 band T, own sampling'), ('T3', 'method 3 band T, shared sampling + continuity')):
    three[m] = {f: (F[main][f'{lay}.{f}']['rate_v3'], F[main][f'{lay}.{f}']['rate_v4'], F[main][f'{lay}.{f}']['n4']) for f in ('scale', 'pan', 'tilt', 'roll')}
old = {pr: {f: (F[pr][f'T3.{f}']['rate_v3'], F[pr][f'T3.{f}']['rate_v4']) for f in ('scale', 'pan', 'tilt', 'roll')} for pr in F if pr.startswith('A-')}
json.dump(dict(rows=rows, three_methods_camera_size_LD=three, old_A_vs_new_bandT3=old, v3_cam_agree_own=V3), open(sys.argv[2], 'w'), indent=1)
for r in rows: print(f"{r['field']:<55} n={r['n']:<4} v3={r['rate_v3']} v4={r['rate_v4']} {r['status']}")
print(json.dumps(three, indent=0)); print(json.dumps(old))
