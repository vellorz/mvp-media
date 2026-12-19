#!/usr/bin/env python3
"""cam6_results.py OUTDIR - assemble the v6 camera results: known-answer pass/fail per solver and field, S1 vs S2 agreement (v6, loop-3,
v3, v4) beside the loop-3 numbers, status per field, per-move CSV, per-video summary, speed-curve classes, locked regions, recipe table."""
import sys, json, os, csv, glob, numpy as np
OUT = sys.argv[1]; SC = '/root/work/scratch_camera6/'
FIELDS = ['scale', 'roll', 'pan', 'tilt', 'ranking', 'parallax']
known = {t: json.load(open(SC + 'known_%s.json' % t)) for t in ('s1', 's2') if os.path.exists(SC + 'known_%s.json' % t)}
AG = json.load(open(SC + 'agree_s1_s2.json'))
LOOP3 = dict(scale=47.4, roll=46.4, pan=27.6, tilt=27.6, ranking=12.5, parallax=15.6)   # new-analysis-4/camera3d/REPORT.md (v5 definition)
LOOP3_LEN = {'<=30': dict(scale=75.8, roll=69.7, pan=47.0, tilt=48.5), '31-60': dict(scale=44.3, pan=23.0), '>60': dict(scale=21.5, pan=12.3)}
passed = {t: {f: k['summary'][f]['passed'] for f in k['summary']} for t, k in known.items()}
def status(rate, n, bp):
    if rate is None: return 'not measured'
    if not bp: return 'UNCERTAIN (a solver failed its known-answer mark)'
    if rate >= 99 and n >= 20: return 'RULE'
    if rate >= 75: return 'GUIDANCE'
    return 'UNCERTAIN'
table = []
for f in FIELDS + ['ease']:
    n6, k6, r6 = AG['totals'][f]['v6']; l3 = AG['totals'][f]['loop3']
    bp = passed.get('s1', {}).get(f, False) and passed.get('s2', {}).get(f, False)
    table.append(dict(field=f, known={t: dict(n=k['summary'][f]['n'], ok=k['summary'][f]['ok'], rate=k['summary'][f]['rate'], passed=k['summary'][f]['passed'], mark_source=k['summary'][f]['mark_source']) for t, k in known.items()},
                      real=dict(n=n6, agree=k6, rate_v6=r6, rate_loop3_def=l3[2], n_loop3_def=l3[0], rate_v3=AG['totals'][f]['v3'][2], rate_v4=AG['totals'][f]['v4'][2],
                                rate_both_ok_v6=AG['totals_both_ok_v6'][f][2], loop3_result=LOOP3.get(f)), both_tools_passed_known=bp, status=status(r6, n6, bp)))
# per-move CSV
R = {}
for t in ('s1', 's2'):
    for p in glob.glob(SC + 'real/*_%s.json' % t):
        vid = os.path.basename(p)[:-len('_%s.json' % t)]
        for m in json.load(open(p)): R.setdefault((vid, m['a'], m['b']), {})[t] = m
AGR = {(r['video'], r['a'], r['b']): r for r in AG['rows']}
cols = ['video', 'start_f', 'end_f', 'length_f', 'class']
tf = ['status', 'scale_ratio', 'pan', 'tilt', 'roll', 'far_dx', 'far_dy', 'far_scale', 'char_dx', 'char_dy', 'char_scale', 'near_dx', 'near_dy', 'near_scale', 'parallax_screen', 'nlayers', 'bands_TMB', 'ease', 'focal_W', 'n_segments', 'n_cut', 'n_whip_or_global']
for t in ('s1', 's2'): cols += ['%s_%s' % (t, x) for x in tf]
cols += ['agree_v6_' + f for f in FIELDS + ['ease']] + ['scale_ratio_used', 'scale_used_from']
lines = []
for (vid, a, b), d in sorted(R.items()):
    ag = AGR.get((vid, a, b)); row = dict(video=vid, start_f=a, end_f=b, length_f=b-a+1, **{'class': ag['cls'] if ag else None})
    for t in ('s1', 's2'):
        m = d.get(t)
        if m is None: continue
        row[t+'_status'] = m.get('status')
        if m.get('status') != 'ok': continue
        for x in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'nlayers', 'ease', 'focal_W', 'n_segments', 'n_cut'):
            v = m.get(x); row['%s_%s' % (t, x)] = round(v, 5) if isinstance(v, float) else v
        row[t+'_n_whip_or_global'] = m.get('n_global', m.get('n_whip'))
        for L in ('far', 'char', 'near'):
            for k in ('dx', 'dy', 'scale'): row['%s_%s_%s' % (t, L, k)] = round(m['layers'][L][k], 5)
        row[t+'_bands_TMB'] = '/'.join(str(m['band_labels'].get(k)) for k in 'TMB')
    if ag:
        for f in FIELDS + ['ease']: row['agree_v6_'+f] = ag[f]['v6']
    sp = [t for t in ('s1', 's2') if passed.get(t, {}).get('scale') and row.get(t+'_scale_ratio')]
    if len(sp) == 2: row['scale_ratio_used'] = round(float(np.exp((np.log(row['s1_scale_ratio']) + np.log(row['s2_scale_ratio']))/2)), 5); row['scale_used_from'] = 'logmean s1 s2 (both passed)'
    elif len(sp) == 1: row['scale_ratio_used'] = row[sp[0]+'_scale_ratio']; row['scale_used_from'] = sp[0] + ' (only solver that passed the scale mark)'
    else: row['scale_used_from'] = 'none passed'
    lines.append(row)
os.makedirs(OUT, exist_ok=True)
with open(OUT + '/per_move.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); [w.writerow(r) for r in lines]
def pct(x):
    x = np.array([v for v in x if v is not None and np.isfinite(v)], float)
    return None if len(x) == 0 else dict(n=int(len(x)), p10=round(float(np.percentile(x, 10)), 3), median=round(float(np.median(x)), 3), p90=round(float(np.percentile(x, 90)), 3))
recipe = {}
for c in sorted(set(str(r['class']) for r in lines)):
    rs = [r for r in lines if str(r['class']) == c]; e = dict(n=len(rs))
    e['scale_ratio_used'] = pct([r.get('scale_ratio_used') for r in rs]); e['scale_used_from'] = sorted(set(r['scale_used_from'] for r in rs))
    for t in ('s1', 's2'):
        e[t+'_scale_ratio'] = pct([r.get(t+'_scale_ratio') for r in rs]); e[t+'_abs_pan_pctW'] = pct([abs(r[t+'_pan']) if r.get(t+'_pan') is not None else None for r in rs])
        if passed.get(t, {}).get('parallax'): e[t+'_parallax_near_far'] = pct([r.get(t+'_parallax_screen') for r in rs])
        e[t+'_ease_counts'] = {k: sum(1 for r in rs if r.get(t+'_ease') == k) for k in ('linear', 'ease-in', 'ease-out', 'ease-in-out', 'still')}
    e['agree_v6_scale'] = [sum(1 for r in rs if r.get('agree_v6_scale')), sum(1 for r in rs if r.get('agree_v6_scale') is not None)]
    e['parallax_status'] = 'reported' if any(passed.get(t, {}).get('parallax') for t in ('s1', 's2')) else 'not reported: no solver passed the parallax mark'
    recipe[c] = e
pervid = {}
for v in sorted(set(r['video'] for r in lines)):
    rs = [r for r in lines if r['video'] == v]; e = dict(n_moves=len(rs))
    for t in ('s1', 's2'):
        e[t+'_ok'] = sum(1 for r in rs if r.get(t+'_status') == 'ok'); e[t+'_scale_ratio'] = pct([r.get(t+'_scale_ratio') for r in rs])
        e[t+'_abs_roll_deg'] = pct([abs(r[t+'_roll']) if r.get(t+'_roll') is not None else None for r in rs])
    e['s1_focal_W'] = next((r.get('s1_focal_W') for r in rs if r.get('s1_focal_W')), None)
    e['agree_v6'] = AG['per_video'].get(v)
    pervid[v] = e
locked = {}
if os.path.exists(SC + 'locked_known.json'): locked['known'] = json.load(open(SC + 'locked_known.json'))['summary']
LR = {}
for p in sorted(glob.glob(SC + 'real/*_locked.json')):
    vid = os.path.basename(p)[:-len('_locked.json')]; LR[vid] = json.load(open(p))
locked['real_per_shot'] = {v: [dict(frames=[s['a'], s['b']], L1=s['L1'], L2=s['L2'], locked_share_L1=s['locked_share_L1'], locked_share_L2=s['locked_share_L2'], cell_agree=s['cell_agree']) for s in ss] for v, ss in LR.items()}
allsh = [s for ss in LR.values() for s in ss]
if allsh:
    locked['real_summary'] = dict(n_shots=len(allsh), median_cell_agree=float(np.median([s['cell_agree'] for s in allsh if s['cell_agree'] is not None])),
                                  shots_with_any_locked_cell_L1=sum(1 for s in allsh if '1' in s['L1']), shots_with_any_locked_cell_L2=sum(1 for s in allsh if '1' in s['L2']),
                                  locked_share_L1=pct([s['locked_share_L1'] for s in allsh]), locked_share_L2=pct([s['locked_share_L2'] for s in allsh]))
res = dict(definitions='new-analysis-5/_agent-prompts/definitions_v6_2026-11-20.md section 7 + PREREG_camera_v6.md (amendments A1-A3, C7-a)', n_real_moves=AG['n_moves'],
           fields=table, known_answer={t: dict(summary=k['summary'], focal=k['focal'], by_group=k['by_group'], by_type=k['by_type']) for t, k in known.items()},
           agreement=dict(totals=AG['totals'], both_ok_v6=AG['totals_both_ok_v6'], per_length=AG['per_length'], loop3_per_length=LOOP3_LEN, per_class=AG['per_class']),
           per_video=pervid, recipe=recipe, locked_regions=locked)
json.dump(res, open(OUT + '/results.json', 'w'), indent=1)
for r in table: print(r['field'], {t: (v['rate'], v['passed']) for t, v in r['known'].items()}, r['real'], r['status'])
