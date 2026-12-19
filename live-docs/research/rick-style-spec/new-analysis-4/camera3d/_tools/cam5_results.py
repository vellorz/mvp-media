#!/usr/bin/env python3
"""cam5_results.py OUTDIR - assemble Track 1 results: known-answer pass/fail per tool and field, S1 vs S2 (and S3) agreement,
status per field, per-move CSV, per-video summary, recipe table. Inputs in /root/work/scratch_camera3d/."""
import sys, json, os, csv, glob, numpy as np
OUT = sys.argv[1]; SC = '/root/work/scratch_camera3d/'
FIELDS = ['scale', 'roll', 'pan', 'tilt', 'ranking'] + [L+f for L in ('far', 'char', 'near') for f in ('.dx', '.dy', '.scale')] + ['parallax', 'depth_ratio']
known = {t: json.load(open(SC + 'known_%s.json' % t)) for t in ('s1', 's2', 's3') if os.path.exists(SC + 'known_%s.json' % t)}
agree = {os.path.basename(p)[6:-5]: json.load(open(p)) for p in sorted(glob.glob(SC + 'agree_*.json'))}
passed = {t: {f: k['summary'][f]['passed'] for f in FIELDS} for t, k in known.items()}
def status(rate, n, both_passed):
    if rate is None: return 'not measured'
    if not both_passed: return 'UNCERTAIN (a tool failed its known-answer mark)'
    if rate >= 99 and n >= 20: return 'RULE'
    if rate >= 75: return 'GUIDANCE'
    return 'UNCERTAIN'
rows = []
for f in FIELDS:
    r = dict(field=f, known={t: dict(n=k['summary'][f]['n'], ok=k['summary'][f]['ok'], rate=k['summary'][f]['rate'], passed=k['summary'][f]['passed'], mark_source=k['summary'][f]['mark_source']) for t, k in known.items()})
    for pr, A in agree.items():
        a, b = A['pair']; n5, ok5, r5 = A['totals'][f]['v5']; n3, ok3, r3 = A['totals'][f]['v3']; n4, ok4, r4 = A['totals'][f]['v4']
        bp = passed.get(a, {}).get(f, False) and passed.get(b, {}).get(f, False)
        r[pr] = dict(n=n5, agree=ok5, rate_v5=r5, rate_v3=r3, rate_v4=r4, both_tools_passed_known=bp, status=status(r5, n5, bp))
    rows.append(r)
# ---- per-move CSV and recipe table from S1/S2 real outputs
R = {}
for t in ('s1', 's2', 's3'):
    for p in glob.glob(SC + 'real/*_%s.json' % t):
        vid = os.path.basename(p)[:-len('_%s.json' % t)]
        for m in json.load(open(p)): R.setdefault((vid, m['a'], m['b']), {})[t] = m
AGG = json.load(open('/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/camera/aggregate.json'))
CLS = {(m['video'], m['start_f'], m['end_f']): m['class'] for m in AGG['moves']}
AG12 = {(r['video'], r['a'], r['b']): r for r in agree.get('s1_s2', {}).get('rows', [])}
cols = ['video', 'start_f', 'end_f', 'length_f', 'class']
tf = ['status', 'scale_ratio', 'pan', 'tilt', 'roll', 'far_dx', 'far_dy', 'far_scale', 'char_dx', 'char_dy', 'char_scale', 'near_dx', 'near_dy', 'near_scale', 'parallax_screen', 'depth_ratio', 'nlayers', 'bands_TMB']
for t in ('s1', 's2', 's3'): cols += ['%s_%s' % (t, x) for x in tf]
cols += ['agree_v5_' + f for f in FIELDS]
lines = []
for (vid, a, b), d in sorted(R.items()):
    row = dict(video=vid, start_f=a, end_f=b, length_f=b-a+1, **{'class': CLS.get((vid, a, b))})
    for t in ('s1', 's2', 's3'):
        m = d.get(t)
        if m is None: continue
        row[t+'_status'] = m.get('status')
        if m.get('status') != 'ok': continue
        for x in ('scale_ratio', 'pan', 'tilt', 'roll', 'parallax_screen', 'depth_ratio', 'nlayers'):
            v = m.get(x); row['%s_%s' % (t, x)] = round(v, 5) if isinstance(v, float) else v
        for L in ('far', 'char', 'near'):
            for k in ('dx', 'dy', 'scale'): row['%s_%s_%s' % (t, L, k)] = round(m['layers'][L][k], 5)
        row[t+'_bands_TMB'] = '/'.join(str(m['band_labels'].get(k)) for k in 'TMB')
    ag = AG12.get((vid, a, b))
    if ag:
        for f in FIELDS: row['agree_v5_'+f] = ag[f]['v5']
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
    for t in ('s1', 's2'):
        e[t+'_scale_ratio'] = pct([r.get(t+'_scale_ratio') for r in rs]); e[t+'_far_scale'] = pct([r.get(t+'_far_scale') for r in rs])
        e[t+'_parallax_near_far'] = pct([r.get(t+'_parallax_screen') for r in rs]); e[t+'_depth_ratio_far_near'] = pct([r.get(t+'_depth_ratio') for r in rs])
        e[t+'_abs_pan_pctW'] = pct([abs(r[t+'_pan']) if r.get(t+'_pan') is not None else None for r in rs])
    both = [np.exp((np.log(r['s1_scale_ratio']) + np.log(r['s2_scale_ratio']))/2) for r in rs if r.get('s1_scale_ratio') and r.get('s2_scale_ratio')]
    e['logmean_s1_s2_scale_ratio'] = pct(both)
    e['agree_v5_scale'] = [sum(1 for r in rs if r.get('agree_v5_scale')), sum(1 for r in rs if r.get('agree_v5_scale') is not None)]
    e['agree_v5_parallax'] = [sum(1 for r in rs if r.get('agree_v5_parallax')), sum(1 for r in rs if r.get('agree_v5_parallax') is not None)]
    recipe[c] = e
pervid = {}
for v in sorted(set(r['video'] for r in lines)):
    rs = [r for r in lines if r['video'] == v]; e = dict(n_moves=len(rs))
    for t in ('s1', 's2'):
        e[t+'_ok'] = sum(1 for r in rs if r.get(t+'_status') == 'ok')
        e[t+'_scale_ratio'] = pct([r.get(t+'_scale_ratio') for r in rs]); e[t+'_parallax_near_far'] = pct([r.get(t+'_parallax_screen') for r in rs])
        e[t+'_abs_roll_deg'] = pct([abs(r[t+'_roll']) if r.get(t+'_roll') is not None else None for r in rs])
    e['agree_v5_s1_s2'] = agree['s1_s2']['per_video'].get(v) if 's1_s2' in agree else None
    pervid[v] = e
res = dict(track='camera3d (Track 1, definitions v5)', written='2026-11-21', prereg='PREREG_camera3d.md (+ amendment T1-a in definitions_v5, amendment A1 in PREREG)',
           known_answer=dict(clips=4, moves=known['s1']['n_moves'] if 's1' in known else None, per_tool={t: k['summary'] for t, k in known.items()}),
           rows=rows, recipes=recipe, per_video=pervid, n_real_moves=len(lines))
json.dump(res, open(OUT + '/results.json', 'w'), indent=1)
print('rows', len(rows), 'moves', len(lines))
for r in rows:
    print('%-12s' % r['field'], {t: (v['rate'], v['passed']) for t, v in r['known'].items()}, {pr: (r[pr]['n'], r[pr]['rate_v5'], r[pr]['rate_v3'], r[pr]['rate_v4'], r[pr]['status']) for pr in agree})
