# RICK_HEAD_TEMPLATE (2026-12-05) - PARTIAL, n=3 (asked for 10)
Outer silhouette incl. ink, traced from single frames of D:\AI\rick-reference with rick_head_trace2.py (Blender python/numpy). Data: RICK_HEAD_TEMPLATE.json (51 width samples per head, crown to chin, fraction of max width; median + min/max per row).

## Heads used (overlays checked by eye)
| head | outer H/W | widest row (from top) |
|---|---|---|
| v25_28.0s_samurai | 0.965 | 0.42 |
| v07_34.0s_bald_cowboy_left | 0.980 | 0.51 |
| v05_60.0s_bald_glasses_left | 0.940 | 0.50 |
Median template: H/W 0.965, widest row 0.50. Compare Antigravity T008 (n=7): H/W 0.93, widest 0.48.

51 median samples (crown to chin): 0.059 0.265 0.358 0.429 0.497 0.556 0.607 0.629 0.675 0.729 0.766 0.802 0.833 0.830 0.822 0.824 0.868 0.914 0.938 0.955 0.960 0.966 0.967 0.975 0.975 0.992 0.987 0.974 0.957 0.969 0.958 0.938 0.929 0.915 0.895 0.876 0.849 0.822 0.801 0.774 0.740 0.706 0.667 0.627 0.590 0.542 0.492 0.424 0.353 0.223 0.065

Per-row min / max over the 3 heads are in the JSON (samples: min, max).

## Not done / why
- Only 3 reliable heads, not 10. Most Rick heads in the frames I sampled wear hats or hair that covers the crown, and bright backgrounds (e.g. video 31) leak through the outline, so the auto trace is only trustworthy on dark/contrasty backgrounds with a visible cream face. v31 (beach man) is in the JSON but excluded from the median (outline leaked into the tree above his head). 4 further candidates (v28 bald man, others) failed at seed.
- Method is automatic per-row, so ink thickness and the chin are +/- a few px. Treat the template as a rough check against the round disc, not a final outline.
- To reach 10: pick frames per video with a plain background and a clean crown (or let Antigravity name 10 frames with timecodes and head boxes), then rerun trace2.
