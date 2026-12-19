# Verification round 2 - 24_aD73kaL_PtY

Sampled shots (random.Random(20261120+N).sample, N = 20): [1, 3, 18]

Summary: counted 47, agree 46, 97.9 %.

Method: strict_design.py used unchanged (copied from _tools/ because /root/work/tools lacked it). Values measured blind on the recorded frame; I chose head boxes and --exclude scans after viewing debug images and zoom crops. Boundaries from frame strips plus clean-frame projection weights (w.py, 0.03-0.97).

Blindness caveats: (1) for 24 shot 1 I printed the whole record entry (incl. values) while looking up start/end/frame, so that shot's fields were not blind; (2) I printed joins.verified.csv before measuring boundaries (needed to find shot ranges), so boundary values were seen, but my start/length numbers come from my own strips and weights and differ from the record in several places; (3) I viewed the record notes only after my values were written to mine.json.

| shot | field | recorded | re-measured | tolerance | agree |
|---|---|---|---|---|---|
| 1 | cap_height_px | 54.0 | 54.0 | +/-2 px | yes |
| 1 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 1 | caption_text | the road | the road | exact | yes |
| 1 | caption_words | 2 | 2 | exact | yes |
| 1 | head_outer_pctW | 12.87 | 11.57 | +/-1.5 %W | yes |
| 1 | outline_median | 6.0 | unreadable | +/-2 px; both unreadable agree | **NO** |
| 1 | mean_luma | 0.497 | 0.4974 | +/-0.01 | yes |
| 1 | cam_fast_moves | 4 | 4 | +/-1 | yes |
| 1 | cam_all_moves | 7 | 7 | +/-2 | yes |
| 1 | cam_longest_static_f | 47 | 47 | +/-6 f | yes |
| 1 | cam_static_gt45 | True | True | exact | yes |
| 1 | boundary_end_start | 284 | 283 | +/-2 f | yes |
| 1 | boundary_end_len | 3 | 4 | +/-2 f | yes |
| 1 | boundary_end_type | dissolve | dissolve | exact | yes |
| 3 | cap_height_px | 54.5 | 54.5 | +/-2 px | yes |
| 3 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 3 | caption_text | nobody | nobody | exact | yes |
| 3 | caption_words | 1 | 1 | exact | yes |
| 3 | head_outer_pctW | 12.31 | 12.31 | +/-1.5 %W | yes |
| 3 | outline_median | unreadable | unreadable | +/-2 px; both unreadable agree | yes |
| 3 | mean_luma | 0.467 | 0.4671 | +/-0.01 | yes |
| 3 | cam_fast_moves | 4 | 4 | +/-1 | yes |
| 3 | cam_all_moves | 7 | 7 | +/-2 | yes |
| 3 | cam_longest_static_f | 6 | 6 | +/-6 f | yes |
| 3 | cam_static_gt45 | False | False | exact | yes |
| 3 | boundary_start_start | 362 | 362 | +/-2 f | yes |
| 3 | boundary_start_len | 8 | 7 | +/-2 f | yes |
| 3 | boundary_start_type | dissolve | dissolve | exact | yes |
| 3 | boundary_end_start | 517 | 517 | +/-2 f | yes |
| 3 | boundary_end_len | 6 | 5 | +/-2 f | yes |
| 3 | boundary_end_type | dissolve | dissolve | exact | yes |
| 18 | cap_height_px | 54.0 | 54.0 | +/-2 px | yes |
| 18 | baseline_pctH | 71.67 | 71.67 | +/-0.3 | yes |
| 18 | caption_text | slowly | slowly | exact | yes |
| 18 | caption_words | 1 | 1 | exact | yes |
| 18 | head_outer | no character | no character | both no character | yes |
| 18 | mean_luma | 0.199 | 0.1991 | +/-0.01 | yes |
| 18 | cam_fast_moves | 1 | 1 | +/-1 | yes |
| 18 | cam_all_moves | 3 | 3 | +/-2 | yes |
| 18 | cam_longest_static_f | 1 | 1 | +/-6 f | yes |
| 18 | cam_static_gt45 | False | False | exact | yes |
| 18 | boundary_start_start | 1639 | 1639 | +/-2 f | yes |
| 18 | boundary_start_len | 0 | 0 | +/-2 f | yes |
| 18 | boundary_start_type | hard | hard | exact | yes |
| 18 | boundary_end_start | 1742 | 1742 | +/-2 f | yes |
| 18 | boundary_end_len | 3 | 3 | +/-2 f | yes |
| 18 | boundary_end_type | wiper wipe | wiper wipe | exact | yes |

## Disagreements

- Shot 1, outline_median: recorded 6.0, re-measured unreadable. borderline: record = scans 3 (left) and 9 (right), top excluded -> median 6 (2 scans). I judged the right scan unclean: it lies on the dark hair mass behind the head (crescent, ~9 px vs 3 px elsewhere; see c24_142.png and z_24_142.png), leaving 1 clean scan -> unreadable. I believe my reading, but it is a judgment call about hair vs outline.

## Other notes

- Shot 3: two heads of similar size (hard-hat official, fill 133 px = 12.31 %; ladder worker fill 109 px, derived outer 131 px). Chose the hard-hat official as largest by fill, same as the record; both heads' outlines are mostly unreadable (left/right run into door/ladder, top on helmet brim, excluded).
- Shot 18: only dashboard, steering wheel and gloved hands, no head: 'no character' on both sides, outline not counted.
- Boundary 1742 (wiper wipe): blade reveals the new scene over 1742-1744 (s24_1742c.png); I count 3 frames, same as the record.
- Boundary 284: weights 0.05 at 283 (faintly washed), 0.27, 0.57, 0.85 at 286, clean 287; I count 283-286 (4 f) vs record 284/3. Within tolerance.
- Camera fields are produced by the same deterministic tool and frame range, so they reproduce exactly; luma and caption fields likewise.

Evidence (scratch, /root/work/verify2/): cap_24_*.png, h_24_142.png, h_24_443a.png, h_24_443b.png, c24_142.png, z_24_142.png, cam_24_*.txt, s24_284.png, s24_362.png, s24_517.png, s24_1639.png, s24_1742.png, s24_1742c.png, mine.json.
