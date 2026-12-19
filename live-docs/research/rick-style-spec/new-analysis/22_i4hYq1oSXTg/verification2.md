# Verification round 2 - 22_i4hYq1oSXTg

Sampled shots (random.Random(20261120+N).sample, N = 19): [1, 7, 9]

Summary: counted 48, agree 44, 91.7 %.

Method: strict_design.py used unchanged (copied from _tools/ because /root/work/tools lacked it). Values measured blind on the recorded frame; I chose head boxes and --exclude scans after viewing debug images and zoom crops. Boundaries from frame strips plus clean-frame projection weights (w.py, 0.03-0.97).

Blindness caveats: (1) for 24 shot 1 I printed the whole record entry (incl. values) while looking up start/end/frame, so that shot's fields were not blind; (2) I printed joins.verified.csv before measuring boundaries (needed to find shot ranges), so boundary values were seen, but my start/length numbers come from my own strips and weights and differ from the record in several places; (3) I viewed the record notes only after my values were written to mine.json.

| shot | field | recorded | re-measured | tolerance | agree |
|---|---|---|---|---|---|
| 1 | cap_height_px | 55.0 | 55.0 | +/-2 px | yes |
| 1 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 1 | caption_text | because | because | exact | yes |
| 1 | caption_words | 1 | 1 | exact | yes |
| 1 | head_outer_pctW | 5.09 | 4.26 | +/-1.5 %W | yes |
| 1 | outline_median | 2.0 | unreadable | +/-2 px; both unreadable agree | **NO** |
| 1 | mean_luma | 0.445 | 0.4453 | +/-0.01 | yes |
| 1 | cam_fast_moves | 2 | 2 | +/-1 | yes |
| 1 | cam_all_moves | 5 | 5 | +/-2 | yes |
| 1 | cam_longest_static_f | 9 | 9 | +/-6 f | yes |
| 1 | cam_static_gt45 | False | False | exact | yes |
| 1 | boundary_end_start | 140 | 141 | +/-2 f | yes |
| 1 | boundary_end_len | 9 | 7 | +/-2 f | yes |
| 1 | boundary_end_type | dissolve | dissolve | exact | yes |
| 7 | cap_height_px | 54.0 | 54.0 | +/-2 px | yes |
| 7 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 7 | caption_text | like a | like a | exact | yes |
| 7 | caption_words | 2 | 2 | exact | yes |
| 7 | head_outer_pctW | 18.43 | 16.76 | +/-1.5 %W | **NO** |
| 7 | outline_median | 9.0 | unreadable | +/-2 px; both unreadable agree | **NO** |
| 7 | mean_luma | 0.236 | 0.2357 | +/-0.01 | yes |
| 7 | cam_fast_moves | 3 | 3 | +/-1 | yes |
| 7 | cam_all_moves | 7 | 7 | +/-2 | yes |
| 7 | cam_longest_static_f | 6 | 6 | +/-6 f | yes |
| 7 | cam_static_gt45 | False | False | exact | yes |
| 7 | boundary_start_start | 866 | 866 | +/-2 f | yes |
| 7 | boundary_start_len | 10 | 9 | +/-2 f | yes |
| 7 | boundary_start_type | dissolve | dissolve | exact | yes |
| 7 | boundary_end_start | 1100 | 1101 | +/-2 f | yes |
| 7 | boundary_end_len | 10 | 9 | +/-2 f | yes |
| 7 | boundary_end_type | dissolve | dissolve | exact | yes |
| 9 | cap_height_px | 54.0 | 54.0 | +/-2 px | yes |
| 9 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 9 | caption_text | charges. | charges. | exact | yes |
| 9 | caption_words | 1 | 1 | exact | yes |
| 9 | head_outer_pctW | 11.94 | 11.94 | +/-1.5 %W | yes |
| 9 | outline_median | unreadable | unreadable | +/-2 px; both unreadable agree | yes |
| 9 | mean_luma | 0.452 | 0.4521 | +/-0.01 | yes |
| 9 | cam_fast_moves | 1 | 1 | +/-1 | yes |
| 9 | cam_all_moves | 1 | 1 | +/-2 | yes |
| 9 | cam_longest_static_f | 0 | 0 | +/-6 f | yes |
| 9 | cam_static_gt45 | False | False | exact | yes |
| 9 | boundary_start_start | 1171 | 1171 | +/-2 f | yes |
| 9 | boundary_start_len | 5 | 5 | +/-2 f | yes |
| 9 | boundary_start_type | dissolve | dissolve | exact | yes |
| 9 | boundary_end_start | 1210 | 1211 | +/-2 f | yes |
| 9 | boundary_end_len | 9 | 6 | +/-2 f | **NO** |
| 9 | boundary_end_type | dissolve | dissolve | exact | yes |

## Disagreements

- Shot 1, outline_median: recorded 2.0, re-measured unreadable. borderline: record = left 2 and right 2 -> median 2. I excluded the left scan because it lies on a mortar line of the wall next to the helmet, not on the head outline (z_22_70.png); right scan (2 px, helmet outline) is clean, so only 1 clean scan -> unreadable. I believe my reading (the helmet is grey on a grey wall, left edge is not an ink outline). Judgment call on a tiny background head (helmet ~44 px wide).
- Shot 7, head_outer_pctW: recorded 18.43, re-measured 16.76. consequence of the outline disagreement: with 'unreadable' the outer width falls back to fill only (181 px, 16.76 %); with the record's derived 181+2*9=199 px it is 18.43 %. Same head, same fill. Judgment call (scan exclusion), not a tool error.
- Shot 7, outline_median: recorded 9.0, re-measured unreadable. borderline: record = scans 13 (left) and 5 (top) -> median 9 (2 scans). I excluded the top scan (stroke under a headband, read as headwear) and the right scan (hairline/collar notch), leaving 1 clean scan -> unreadable. On re-reading the convention in the tool docstring a top scan on a LIGHT headband underside line is kept; my zoom (z_22_987.png) shows a light grey band above the stroke, so the record's reading is probably right and my exclusion was a judgment error. Counted as disagree because the blind value was recorded first. [uncertain]
- Shot 9, boundary_end_len: recorded 9, re-measured 6. Mine: blend frames 1211-1216 (6 f; clean 1210 and 1217); record: 1210 len 9. Projection weights w.py (A=1210,B=1217) rise linearly 0.14,0.30,0.45,0.60,0.74,0.88 over 1211-1216 (step ~0.15 = 1/7), which is a 6-frame dissolve; visually 1212-1216 carry ghosts, 1211 very faint. Frame 1217/1218 show no ghost (s22_1210b.png). The shot has fast camera motion, so the clean-frame projection in the record is probably polluted at the ends (weights of 0.07 at 1209 and 0.99 at 1219 in my own run); I believe 6 f. Cause: definition (blend-weight projection is unreliable under fast camera motion), not the tool. [uncertain]

## Other notes

- Shot 1 head: only tiny background figures; helmeted figure on the wall measured (fill 46 px = 4.26 %, tool outer 55 px included a left scan on a mortar line). Visual helmet width about 44 px, consistent with the fill. Both numbers are within tolerance of each other. [uncertain: tiny head]
- Shot 9 head: general (fill 129) is larger than the front soldier (fill 120), as in the record; outline unreadable on both sides.
- If the top scan of shot 7 is kept (convention for a light headband line), my values become outline 9 and outer 199 px = 18.43 %, i.e. identical to the record, giving 46/48 = 95.8 % for this video. The reported 91.7 % keeps the blind first-pass choice. [uncertain]
- Boundary 866 (blend 866-874, 9 f), boundary 1100 (I see the first ghost at 1101; 1100 has w 0.09 but that is mostly camera motion) are within tolerance of the record.
- Camera fields are produced by the same deterministic tool and frame range, so they reproduce exactly; luma and caption fields likewise.

Evidence (scratch, /root/work/verify2/): cap_22_*.png, h_22_70_796.png, z_22_70.png, h_22_987.png, z_22_987.png, h_22_1192_1..4.png, cam_22_*.txt, s22_140.png, s22_866.png, s22_866b.png, s22_866c.png, s22_1100.png, s22_1171.png, s22_1210.png, s22_1210b.png, mine.json.
