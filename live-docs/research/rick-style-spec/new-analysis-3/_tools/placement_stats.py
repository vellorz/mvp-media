#!/usr/bin/env python3
"""placement_stats.py PLACEMENT_RAW.json OUTDIR - tables, agreement and rule statements for join placement.
Groups: cut (hard + hidden cut), push-through, iris/wipe, match dissolve, dissolve; dissolve length bands
short <= 6 f, mid 7-10 f, long >= 11 f (fixed before results). Chance baselines from the transcripts:
share of narration frames within +-3 f of any word start / of a sentence first word / a comma-clause first word."""
import sys, os, json, csv, re
import numpy as np
from scipy import stats
sys.path.insert(0, '/root/work/tools4')
import placement as pl

raw = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
J = []
for vid, v in raw.items():
    for p in v['joins']:
        p = dict(p); p['video'] = vid; p['N'] = v['frames']; J.append(p)


def band(p):
    if 'dissolve' not in p['kind']: return None
    return 'short<=6' if p['len'] <= 6 else ('long>=11' if p['len'] >= 11 else 'mid7-10')


for p in J:
    p['band'] = band(p)
    p['anchor_cat'] = p['cat_start'] if p['kind'] in ('cut',) else p['cat_mid']

# ---- chance baselines
base = {}
for vid in raw:
    W, S = pl.words(vid)
    f0, f1 = int(W[0]['f']), int(W[-1]['e'] * 30 + 1)
    fr = np.arange(f0, f1 + 1)
    wf = np.array([x['f'] for x in W]); sf = np.array([x['f'] for x in W if x['first']]); cf = np.array([x['f'] for x in W if x['after_comma']])
    near = lambda arr: np.array([np.abs(arr - f).min() <= 3 if len(arr) else False for f in fr])
    nw = near(wf); ns = near(sf); nc = near(cf)
    base[vid] = dict(word=float(nw.mean()), sentence=float(ns.mean()), comma=float((nc & ~ns).mean()), frames=len(fr),
                     off_0_to_2=float(np.mean([0 <= (f - wf[np.argmin(np.abs(wf - f))]) <= 2 for f in fr])))
B = {k: float(np.mean([b[k] for b in base.values()])) for k in ('word', 'sentence', 'comma', 'off_0_to_2')}

# ---- agreement P1 vs P2 (first-measurer log) and timing W1 vs W2 (vocal onsets), cam A vs B
def agree(name, pairs, test):
    ok = sum(1 for a, b in pairs if a is not None and b is not None and test(a, b)); return dict(field=name, n=len(pairs), agree=ok, rate=round(100 * ok / max(len(pairs), 1), 2))
A = []
g = lambda p, k: (p['P2'] or {}).get(k)
A.append(agree('place.off_start_within_1f', [(p['off_start'], g(p, 'off_start')) for p in J], lambda a, b: abs(a - b) <= 1))
A.append(agree('place.off_start_within_2f', [(p['off_start'], g(p, 'off_start')) for p in J], lambda a, b: abs(a - b) <= 2))
A.append(agree('place.off_mid_within_1f', [(p['off_mid'], g(p, 'off_mid')) for p in J], lambda a, b: abs(a - b) <= 1))
A.append(agree('place.off_mid_within_2f', [(p['off_mid'], g(p, 'off_mid')) for p in J], lambda a, b: abs(a - b) <= 2))
for k in ('cat_start', 'cat_mid', 'sent_third_start', 'sent_third_mid', 'vid_third', 'section', 'kind'):
    A.append(agree('place.' + k, [(p[k], g(p, k)) for p in J], lambda a, b: a == b))
A.append(agree('timing.word_tsv_vs_vocal_onset_start_within_2f', [(p['off_start'], p['off_start_vocal_onset']) for p in J], lambda a, b: abs(a - b) <= 2))
A.append(agree('timing.word_tsv_vs_vocal_onset_start_within_1f', [(p['off_start'], p['off_start_vocal_onset']) for p in J], lambda a, b: abs(a - b) <= 1))
A.append(agree('camera.moving_out_A_vs_B', [(p['camA_out'], p['camB_out']) for p in J], lambda a, b: a == b))
A.append(agree('camera.moving_in_A_vs_B', [(p['camA_in'], p['camB_in']) for p in J], lambda a, b: a == b))

# ---- groups
def summ(G, label):
    if not G: return None
    os_ = np.array([p['off_start'] for p in G]); om = np.array([p['off_mid'] for p in G])
    cnt = lambda key: {c: sum(1 for p in G if p[key] == c) for c in sorted({str(p[key]) for p in G}, key=str)} if False else \
        dict(sorted(((str(c), sum(1 for p in G if str(p[key]) == str(c))) for c in {p[key] for p in G}), key=lambda x: x[0]))
    return dict(group=label, n=len(G), len_median=float(np.median([p['len'] for p in G])),
                off_start_median=float(np.median(os_)), off_start_iqr=[float(np.percentile(os_, 25)), float(np.percentile(os_, 75))],
                off_start_0_to_2=int(((os_ >= 0) & (os_ <= 2)).sum()), off_start_abs_le3=int((np.abs(os_) <= 3).sum()),
                off_mid_median=float(np.median(om)), off_mid_abs_le3=int((np.abs(om) <= 3).sum()),
                cat_start=cnt('cat_start'), cat_mid=cnt('cat_mid'), sent_third_mid=cnt('sent_third_mid'), vid_third=cnt('vid_third'), section=cnt('section'),
                camA_out_moving=sum(1 for p in G if p['camA_out']), camA_in_moving=sum(1 for p in G if p['camA_in']),
                camB_out_moving=sum(1 for p in G if p['camB_out']), camB_in_moving=sum(1 for p in G if p['camB_in']),
                bridge=cnt('bridge'), videos=cnt('video'))
groups = {}
for lab, f in [('all', lambda p: True), ('cut (hard+hidden)', lambda p: p['kind'] == 'cut'), ('hard cut only', lambda p: p['kind'] == 'cut' and 'hidden' not in p['type']),
               ('push-through', lambda p: p['kind'] == 'push-through'), ('iris/wipe', lambda p: p['kind'] == 'iris/wipe'),
               ('match dissolve', lambda p: p['kind'] == 'match dissolve'), ('dissolve (plain)', lambda p: p['kind'] == 'dissolve'),
               ('all dissolves', lambda p: 'dissolve' in p['kind']), ('dissolve short<=6', lambda p: p['band'] == 'short<=6'),
               ('dissolve mid7-10', lambda p: p['band'] == 'mid7-10'), ('dissolve long>=11', lambda p: p['band'] == 'long>=11')]:
    groups[lab] = summ([p for p in J if f(p)], lab)

# ---- dissolve length drivers (within-video: len minus the video's median dissolve length)
D = [p for p in J if 'dissolve' in p['kind']]
med = {v: float(np.median([p['len'] for p in D if p['video'] == v])) for v in raw}
for p in D: p['z'] = p['len'] - med[p['video']]
drivers = {}
for key in ('section', 'cat_mid', 'sent_third_mid', 'vid_third', 'sent_type', 'kind', 'bridge', 'camA_out', 'camA_in'):
    lv = sorted({str(p[key]) for p in D})
    grp = {l: [p['z'] for p in D if str(p[key]) == l] for l in lv}
    grp = {l: x for l, x in grp.items() if len(x) >= 1}
    test = [x for x in grp.values() if len(x) >= 3]
    pval = float(stats.kruskal(*test).pvalue) if len(test) >= 2 else None
    drivers[key] = dict(levels={l: dict(n=len(x), median_z=float(np.median(x)), mean_z=round(float(np.mean(x)), 2),
                                         median_len=float(np.median([p['len'] for p in D if str(p[key]) == l]))) for l, x in grp.items()},
                        kruskal_p=None if pval is None else round(pval, 4))
for key in ('shot_out_f', 'shot_in_f'):
    r = stats.spearmanr([p[key] for p in D], [p['z'] for p in D])
    drivers[key] = dict(spearman_rho=round(float(r.statistic), 3), p=round(float(r.pvalue), 4), n=len(D))
r = stats.spearmanr([p['mid'] / p['N'] for p in D], [p['z'] for p in D])
drivers['position_in_video'] = dict(spearman_rho=round(float(r.statistic), 3), p=round(float(r.pvalue), 4), n=len(D))
drivers['video_medians'] = med
vk = stats.kruskal(*[[p['len'] for p in D if p['video'] == v] for v in raw])
drivers['video_effect_kruskal_p'] = float(vk.pvalue)

json.dump(dict(baseline_per_video=base, baseline_mean=B, agreement=A, groups=groups, drivers=drivers), open(os.path.join(out, 'placement_stats.json'), 'w'), indent=1)
keys = ['video', 'idx', 'start', 'len', 'type', 'kind', 'band', 'mid', 'off_start', 'off_mid', 'off_start_vocal_onset', 'cat_start', 'cat_mid',
        'sent_third_start', 'sent_third_mid', 'sent_type', 'vid_third', 'section', 'shot_out_f', 'shot_in_f', 'camA_out', 'camA_in', 'camB_out', 'camB_in', 'bridge']
with open(os.path.join(out, 'placement_table.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, keys + ['P2_start', 'P2_len', 'P2_off_start', 'P2_cat_mid'], extrasaction='ignore'); w.writeheader()
    for p in J:
        q = dict(p); P2 = p['P2'] or {}
        q.update(P2_start=P2.get('start'), P2_len=P2.get('len'), P2_off_start=P2.get('off_start'), P2_cat_mid=P2.get('cat_mid'))
        w.writerow(q)
print(json.dumps(B)); [print(a) for a in A]
for k, gq in groups.items():
    if gq: print(k, {x: gq[x] for x in ('n', 'len_median', 'off_start_median', 'off_start_iqr', 'off_start_0_to_2', 'off_start_abs_le3', 'off_mid_abs_le3', 'cat_start', 'cat_mid', 'vid_third', 'section', 'camA_out_moving', 'camA_in_moving', 'bridge')})
print(json.dumps(drivers, indent=0)[:3000])
