#!/usr/bin/env python3
"""mot_amend_M2.py - AMENDMENT M2 (post hoc, requested by the orchestrator AFTER results were seen).
Status of everything here: 'guidance with stated window', never rule.  No earlier number or tolerance is changed;
results.json gets a new key 'M2' only.
(1) agreement-vs-tolerance curves (start/end/travel; tol 1,2,3,4,6 f, plus 8,10,15,20 only to locate the 75 % point) for
    M1-M2, A-B, A-M1, A-M2 (non-hold items; one-sided 'not found' = disagreement, as in v4) and for the consensus
    'at least two of the four sources within tol of the median of the sources that found the item'.
(2) consensus start/end/travel per item = median of the sources within 3 f of the all-source median (needs >= 2);
    summarised per action label and per video, n stated.
(3) items where M1 and M2 agree within 3 f on start AND end; guidance per v4 class from those items only
    (travel = mean of M1, M2; cycle if either human says cycle; overshoot/anticipation from M1 and M2 both > 0 = yes,
    rate over items where both gave a value); hold lengths from the human logs (M1 logged window of hold items, and the
    subset where M2 also says none).
(4) smallest tolerance at which each pair / the consensus reaches 75 %."""
import json, re, datetime
import numpy as np
M = '/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-3/motion/'
P = json.load(open(M + 'per_item_motion.json'))
TOLS = [1, 2, 3, 4, 6]; EXTRA = [8, 10, 15, 20]
PAIRS = [('M1', 'M2'), ('A', 'B'), ('A', 'M1'), ('A', 'M2')]
F = ['start', 'end', 'travel']
def c4(tr, cyc=False): return 'cycle' if cyc else ('snap' if tr <= 4 else ('tween' if tr <= 21 else 'slow'))
def lab(s): return re.sub(r'\s*[\(:].*', '', s).strip().split(' - ')[0]
mov = [it for it in P if not it['hold_item']]
curves = {}
for p, q in PAIRS:
    for f in F:
        row = {}
        for t in TOLS + EXTRA:
            ok = n = 0
            for it in mov:
                S = it['src']
                if p not in S or q not in S: continue
                x, y = S[p], S[q]
                if not x.get('found') and not y.get('found'): continue
                n += 1
                if x.get('found') and y.get('found') and x.get(f) is not None and y.get(f) is not None and abs(x[f] - y[f]) <= t: ok += 1
            row[str(t)] = [ok, n, round(100 * ok / n, 1) if n else None]
        curves[f'{p}-{q}.{f}'] = row
for f in F:
    row = {}
    for t in TOLS + EXTRA:
        ok = n = 0
        for it in mov:
            v = [s[f] for s in it['src'].values() if s.get('found') and s.get(f) is not None]
            if len(v) < 2: continue
            n += 1; med = np.median(v); ok += int(sum(abs(a - med) <= t for a in v) >= 2)
        row[str(t)] = [ok, n, round(100 * ok / n, 1)]
    curves[f'consensus2of4.{f}'] = row
min_tol = {k: next((int(t) for t, v in r.items() if v[2] is not None and v[2] >= 75), '>20') for k, r in curves.items()}
# (2) consensus values
cons = []
for it in mov:
    c = {}
    for f in F:
        v = [s[f] for s in it['src'].values() if s.get('found') and s.get(f) is not None]
        if len(v) < 2: c[f] = None; continue
        med = np.median(v); w = [a for a in v if abs(a - med) <= 3]
        c[f] = float(np.median(w)) if len(w) >= 2 else None
    cons.append(dict(key=it['key'], vid=it['vid'][:2], label=lab(it['cls']), logged=it['logged'], **c,
                     start_off=None if c['start'] is None else c['start'] - it['logged'][0], end_off=None if c['end'] is None else c['end'] - it['logged'][1]))
def csum(rs):
    tr = [r['travel'] for r in rs if r['travel'] is not None]; so = [r['start_off'] for r in rs if r['start_off'] is not None]; eo = [r['end_off'] for r in rs if r['end_off'] is not None]
    return dict(n_items=len(rs), n_start=len(so), n_end=len(eo), n_travel=len(tr),
                travel_median=float(np.median(tr)) if tr else None, travel_p10=float(np.percentile(tr, 10)) if tr else None, travel_p90=float(np.percentile(tr, 90)) if tr else None,
                start_minus_logged_median=float(np.median(so)) if so else None, end_minus_logged_median=float(np.median(eo)) if eo else None)
by_label = {l: csum([r for r in cons if r['label'] == l]) for l in sorted(set(r['label'] for r in cons)) if sum(r['label'] == l for r in cons) >= 3}
by_video = {v: csum([r for r in cons if r['vid'] == v]) for v in sorted(set(r['vid'] for r in cons))}
# (3) M1-M2 agreeing items
both = [it for it in mov if 'M2' in it['src'] and it['src']['M1'].get('found') and it['src']['M2'].get('found')]
ag = [it for it in both if abs(it['src']['M1']['start'] - it['src']['M2']['start']) <= 3 and abs(it['src']['M1']['end'] - it['src']['M2']['end']) <= 3]
nm2 = sum(1 for it in mov if 'M2' in it['src'])
gi = []
for it in ag:
    a, b = it['src']['M1'], it['src']['M2']; tr = (a['travel'] + b['travel']) / 2
    ov = None if a.get('ov3') is None or b.get('ov3') is None else (a['ov3'] > 0 and b['ov3'] > 0)
    an = None if a.get('anti') is None or b.get('anti') is None else (a['anti'] > 0 and b['anti'] > 0)
    gi.append(dict(key=it['key'], label=lab(it['cls']), travel=tr, cls=c4(tr, a.get('mt3') == 'cycle' or b.get('mt3') == 'cycle'), overshoot=ov, anticipation=an))
def gsum(rs):
    tr = np.array([r['travel'] for r in rs]); ov = [r['overshoot'] for r in rs if r['overshoot'] is not None]; an = [r['anticipation'] for r in rs if r['anticipation'] is not None]
    return dict(n=len(rs), travel_median=float(np.median(tr)), travel_p10=float(np.percentile(tr, 10)), travel_p90=float(np.percentile(tr, 90)),
                overshoot_rate_pct=round(100 * float(np.mean(ov)), 1) if ov else None, n_overshoot=len(ov),
                anticipation_rate_pct=round(100 * float(np.mean(an)), 1) if an else None, n_anticipation=len(an))
g_cls = {c: gsum([r for r in gi if r['cls'] == c]) for c in ('snap', 'tween', 'slow', 'cycle') if any(r['cls'] == c for r in gi)}
holds = [it for it in P if it['hold_item']]
hl = [it['logged'][1] - it['logged'][0] + 1 for it in holds]
hl2 = [it['logged'][1] - it['logged'][0] + 1 for it in holds if it['src'].get('M2', {}).get('hold') is True]
def q(v): return dict(n=len(v), median=float(np.median(v)), p10=float(np.percentile(v, 10)), p90=float(np.percentile(v, 90))) if v else dict(n=0)
ts = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
note = ('AMENDMENT M2, ' + ts + ': added AFTER seeing results at the orchestrator\'s request. Status of every number here = '
        '"guidance with stated window", never rule. No earlier number or tolerance changed. Tolerances 8-20 f are only used to locate the 75 % point.')
G = dict(amendment='M2', timestamp=ts, note=note, method=__doc__,
         m1m2_agree_within3=dict(n_agree=len(ag), n_both_found=len(both), n_with_M2=nm2, share_of_both_found_pct=round(100 * len(ag) / len(both), 1),
                                 share_of_items_with_M2_pct=round(100 * len(ag) / nm2, 1)),
         guidance_by_v4_class_from_M1M2_agreeing_items=g_cls, all_agreeing=gsum(gi) if gi else None,
         hold_lengths_human_logs=dict(M1_all=q(hl), M1_where_M2_also_none=q(hl2), n_hold_items=len(holds)),
         consensus_by_action_label=by_label, consensus_by_video=by_video, consensus_items=cons, agreeing_items=gi)
json.dump(G, open(M + 'guidance_motion_M2.json', 'w'), indent=1)
R = json.load(open(M + 'results.json'))
R['M2'] = dict(note=note, status='guidance with stated window (never rule)', tolerance_curves=curves, smallest_tol_for_75pct=min_tol,
               m1m2_agree_within3=G['m1m2_agree_within3'], guidance_file='guidance_motion_M2.json')
s = json.dumps(R, indent=1); open(M + 'results.json', 'w').write(s)
json.dump(dict(amendment='M2', timestamp=ts, note=note, tool='_tools/mot_amend_M2.py', outputs=['results.json (key M2)', 'guidance_motion_M2.json']),
          open(M + 'amendment_M2_log.json', 'w'), indent=1)
for k, r in curves.items(): print(f"{k:24s}", {t: v[2] for t, v in r.items()}, 'min75:', min_tol[k])
print(G['m1m2_agree_within3']); [print(c, v) for c, v in g_cls.items()]; print('holds', G['hold_lengths_human_logs'])
print('by_video', {v: (s['n_travel'], s['travel_median']) for v, s in by_video.items()})
