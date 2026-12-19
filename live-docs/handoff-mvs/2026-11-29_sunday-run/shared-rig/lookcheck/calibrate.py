#!/usr/bin/env python3
"""Calibrate lookcheck's Claude measurers against Antigravity's per-video Rick table (EXT_REPORT.md, ids 01-25).
Usage: python3 calibrate.py RICK_INDEX_DIR EXT_REPORT.md OUT/CALIBRATION.json
Fits: Sobel threshold (Sobel60 %), colour-blind dE threshold (Tritan %), red-bleed candidate + scale (RedBleed Cr p90);
prints lap1080 agreement, Rick's own grain / ink / thumb / black-floor values so bands can be checked against Rick."""
import sys, json, re, numpy as np
idx_dir, rep_md, out = sys.argv[1:4]
rows = [json.loads(l) for l in open(f'{idx_dir}/index.jsonl')]
T = {}
for line in open(rep_md):
    m = re.match(r"\|\s*`(\d\d)`\s*\|", line)
    if not m: continue
    c = [x.strip().strip('`') for x in line.strip().strip('|').split('|')]
    T[c[0]] = dict(lap=float(c[7]), sobel=float(c[8]), vig=float(c[9]), red=float(c[14]), wcag=float(c[17]), tritan=float(c[19]), luma=float(c[4]))
vids = sorted(set(r['vid'] for r in rows) & set(T))
by = {v: [r for r in rows if r['vid'] == v] for v in vids}
def med(v, f): return float(np.median([f(r) for r in by[v]]))
def corr(a, b):
    a, b = np.argsort(np.argsort(a)), np.argsort(np.argsort(b)); return float(np.corrcoef(a, b)[0, 1])
res = {'videos': vids, 'n_frames': len(rows)}
# lap
ours = [med(v, lambda r: r['lap1080']) for v in vids]; ag = [T[v]['lap'] for v in vids]
res['lap1080'] = dict(ratio_median=float(np.median(np.array(ours) / np.array(ag))), rank_corr=corr(ours, ag))
# luma / vig sanity
res['luma'] = dict(ratio_median=float(np.median([med(v, lambda r: r['luma']) / T[v]['luma'] for v in vids])))
res['vig'] = dict(ratio_median=float(np.median([med(v, lambda r: r['vig']) / T[v]['vig'] for v in vids])))
# sobel threshold
best = None
for t in ('60', '120', '240', '480'):
    o = [100 * med(v, lambda r: r['sobel_raw'][t]) for v in vids]; e = float(np.median(np.abs(np.log(np.maximum(o, 1e-3) / np.array([T[v]['sobel'] for v in vids])))))
    if best is None or e < best[1]: best = (t, e, corr(o, [T[v]['sobel'] for v in vids]))
# lookcore.sobel_share divides the raw magnitude by 4, so raw threshold t = 4 * sobel_thr
res['sobel'] = dict(raw_threshold=int(best[0]), sobel_thr=int(best[0]) / 4, median_abs_log_err=best[1], rank_corr=best[2])
# colour-blind dE threshold
bins = np.arange(0, 80.5, 0.5)
def share(r, k, de):
    h = np.array(r['cb_hist'][k]); i = int(de / 0.5); return h[i:].sum() / max(h.sum(), 1)
bt = None
for de in np.arange(2, 60, 0.5):
    o = [100 * med(v, lambda r: share(r, 'tritan', de)) for v in vids]
    e = float(np.median(np.abs(np.array(o) - np.array([T[v]['tritan'] for v in vids]))))
    if bt is None or e < bt[1]: bt = (float(de), e, corr(o, [T[v]['tritan'] for v in vids]), float(np.median(o)))
res['cb'] = dict(cb_de=bt[0], median_abs_err_pts=bt[1], rank_corr=bt[2], rick_tritan_median_ours=bt[3], rick_tritan_median_ag=float(np.median([T[v]['tritan'] for v in vids])))
# red bleed candidate
br = None
for k in ('hp_edge_p90', 'hp_all_p90', 'hp_all_p99', 'grad_edge_p90'):
    o = np.array([med(v, lambda r: r['red_cand'][k]) for v in vids]); a = np.array([T[v]['red'] for v in vids])
    sc = float(np.median(a / np.maximum(o, 1e-3))); c = corr(o, a)
    if br is None or c > br[2]: br = (k, sc, c)
res['red'] = dict(red_key=br[0], red_scale=br[1], rank_corr=br[2])
# Rick's own values for INFERRED bands
res['rick_values'] = dict(
    grain_pct=dict(p50=float(np.median([r['grain'] for r in rows])), p90=float(np.percentile([r['grain'] for r in rows], 90))),
    thumb_ratio_median=float(np.median([r['thumb'] for r in rows])),
    ink_width_median=float(np.median([r['ink']['width'] for r in rows if r['ink']['coverage'] > 0.004])),
    black_floor_tinted_share=float(np.mean([(r['black']['chroma'] >= 6) for r in rows if r['luma'] < 0.30])),
    pure_black_share_median=float(np.median([r['black']['pure_black'] for r in rows])),
    sky_pass_share=float(np.mean([(r['sky']['hue_shift'] >= 15 or r['sky']['luma_step'] >= 0.10) for r in rows])),
    p98_peak_share_ge_093=float(np.mean([r['p98'] >= 0.93 for r in rows])),
    clip_br250_median=float(np.median([r['red']['clip_br250'] for r in rows])))
cal = dict(sobel_thr=res['sobel']['sobel_thr'], cb_de=res['cb']['cb_de'], red_key=res['red']['red_key'], red_scale=res['red']['red_scale'],
           red_note=f"{res['red']['red_key']} x{res['red']['red_scale']:.2f}, rank corr {res['red']['rank_corr']:.2f} vs Antigravity",
           ink_scale=1.0, grain_inked_max=round(max(0.6, res['rick_values']['grain_pct']['p90']), 2), fit=res)
json.dump(cal, open(out, 'w'), indent=1); print(json.dumps(res, indent=1))
