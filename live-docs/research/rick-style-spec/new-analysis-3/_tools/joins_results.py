#!/usr/bin/env python3
"""joins_results.py SCRATCH OUT.json - collect the joins-track results table (field, n, agree, rate_v3, rate_v4, status)."""
import sys, json, os
S = sys.argv[1]
a = json.load(open(os.path.join(S, 'out/agree_three.json')))['total']
c = json.load(open(os.path.join(S, 'out/kind_start_recheck.json')))['fields']
p = {x['field']: x for x in json.load(open(os.path.join(S, 'out/placement_stats.json')))['agreement']}
k3 = json.load(open(os.path.join(S, 'known_score_m3.json')))['fields']
k1 = json.load(open(os.path.join(S, 'known_score_m1.json')))['fields'] if os.path.exists(os.path.join(S, 'known_score_m1.json')) else {}
def st(r, n):
    return 'rule' if r >= 99 and n >= 20 else ('guidance' if r >= 75 else 'uncertain')
rows = []
def add(field, n, ok, r3, r4, note=''):
    best = r4 if r4 is not None else r3
    rows.append(dict(field=field, n=n, agree=ok, rate_v3=r3, rate_v4=r4, status=st(best, n) if best is not None else 'n/a', note=note))
for pair in ('M1_vs_M2', 'M1_vs_M3', 'M2_vs_M3', 'M1_vs_consensus', 'M2_vs_consensus', 'M3_vs_consensus', 'all_three_within_tol', 'at_least_two_within_tol'):
    x2, x1 = a['len_v3_2f.' + pair], a['len_v4_1f.' + pair]
    add('dissolve_len.' + pair, x2['n'], '%d (2f) / %d (1f)' % (x2['ok'], x1['ok']), x2['rate'], x1['rate'], 'v3 = within 2 f, v4 = within 1 f')
for pair in ('M1_vs_M2', 'M1_vs_M3', 'M2_vs_M3'):
    x2, x1 = a['start_v3_2f.' + pair], a['start_v4_1f.' + pair]
    add('dissolve_start.' + pair, x2['n'], '%d / %d' % (x2['ok'], x1['ok']), x2['rate'], x1['rate'])
for k in ('curve.C1_vs_C3', 'curve.C1_vs_C0', 'curve.C3_vs_C0', 'curve.all_three'):
    add('dissolve_' + k, a[k]['n'], a[k]['ok'], a[k]['rate'], a[k]['rate'], 'same definition v3/v4 (v3 had no curve field)')
for k in ('found.A_vs_B', 'found.M3_vs_verified', 'found.majority_equals_verified'):
    add('join_' + k, c[k]['n'], c[k]['ok'], c[k]['rate'], c[k]['rate'])
for base in ('A_vs_B', 'M3_vs_A', 'M3_vs_B'):
    add('join_kind.' + base, c['kind_v3.' + base]['n'], '%d / %d' % (c['kind_v3.' + base]['ok'], c['kind_v4coarse.' + base]['ok']),
        c['kind_v3.' + base]['rate'], c['kind_v4coarse.' + base]['rate'], 'v3 = type string (cut/dissolve/other); v4 = instant vs gradual')
    add('join_start.' + base, c['start_v3_2f.' + base]['n'], '%d / %d' % (c['start_v3_2f.' + base]['ok'], c['start_v4_1f.' + base]['ok']),
        c['start_v3_2f.' + base]['rate'], c['start_v4_1f.' + base]['rate'])
add('join_start.two_of_three', c['start_v3_2f.two_of_three']['n'], c['start_v3_2f.two_of_three']['ok'], c['start_v3_2f.two_of_three']['rate'], c['start_v4_1f.two_of_three']['rate'], 'consensus statistic, not pairwise')
for k in ('place.off_start_within_1f', 'place.off_start_within_2f', 'place.off_mid_within_1f', 'place.off_mid_within_2f', 'place.cat_start', 'place.cat_mid',
          'place.sent_third_mid', 'place.vid_third', 'place.section', 'timing.word_tsv_vs_vocal_onset_start_within_2f', 'timing.word_tsv_vs_vocal_onset_start_within_1f',
          'camera.moving_out_A_vs_B', 'camera.moving_in_A_vs_B'):
    x = p[k]; add(k, x['n'], x['agree'], x['rate'], x['rate'], 'placement: verified+consensus vs first-measurer log; timing: transcript vs vocal-stem onset; camera: tracker A vs B')
for k, x in k3.items():
    add('known_answer.' + k, x['n'], x['ok'], x['rate'], x['rate'], 'vs truth on 63 synthetic clips')
for k, x in k1.items():
    add('known_answer.' + k, x['n'], x['ok'], x['rate'], x['rate'], 'vs truth on synthetic clips with guess len > 3')
json.dump(rows, open(sys.argv[2], 'w'), indent=1)
for r in rows: print(r['field'], r['n'], r['agree'], r['rate_v3'], r['rate_v4'], r['status'])
