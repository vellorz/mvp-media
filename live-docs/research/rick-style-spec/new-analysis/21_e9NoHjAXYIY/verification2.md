# Verification round 2, video 21_e9NoHjAXYIY

Sampled shots (random.Random(20261120+N).sample): [1, 3, 18]. Counted 45, agree 44, 97.8 %.

Method: strict_design.py unchanged (cap, head, luma, camera), caption crops and head debug images viewed, own head boxes. Outline median NOT measured (excluded by instruction). Head compared as FILL-ONLY % W on the record head frame. Boundaries by consecutive-frame difference series, frame strips and blend-weight projection (/root/work/verify2/bw.py, bw2.py).

Blindness: values were written to /root/work/verify2/mine.json before the records were loaded. Caveat: the "notes" field of design_fields_strict.json printed with my head-frame lookup leaked the recorded head bboxes, cap glyph heights and some head sizes for several shots, and I had printed joins.verified.csv lengths and types when looking for approximate times; I still chose bboxes by eye from the frames and measured boundaries from frames, but independence is partial for those fields.

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
| 1 | cap_height_px | 54.0 | 54 | +/-2 px | yes | cap frame 19 |
| 1 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 1 | caption_text | the | the | exact | yes |  |
| 1 | caption_words | 1 | 1 | exact | yes |  |
| 1 | head_fill_pctW | 32.13 | 32.13 | +/-1.5 %W (fill only, head frame) | yes |  |
| 1 | mean_luma | 0.335 | 0.3347 | +/-0.01 | yes |  |
| 1 | cam_fast_moves | 1 | 1 | +/-1 | yes |  |
| 1 | cam_all_moves | 1 | 1 | +/-2 | yes |  |
| 1 | cam_longest_static_f | 0 | 0 | +/-6 f | yes |  |
| 1 | cam_static_gt45 | False | False | exact | yes |  |
| 1 | boundary_end_f | 38 | 38 | +/-2 f | yes | join 38 |
| 1 | boundary_end_len | 0 | 0 | +/-2 f | yes |  |
| 1 | boundary_end_type | hard | hard cut | exact | yes |  |
| 3 | cap_height_px | 54.0 | 54 | +/-2 px | yes | cap frame 121 |
| 3 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 3 | caption_text | into his bumper. | into his bumper. | exact | yes |  |
| 3 | caption_words | 3 | 3 | exact | yes |  |
| 3 | head_fill_pctW | 15.46 | 15.46 | +/-1.5 %W (fill only, head frame) | yes |  |
| 3 | mean_luma | 0.501 | 0.5008 | +/-0.01 | yes |  |
| 3 | cam_fast_moves | 1 | 1 | +/-1 | yes |  |
| 3 | cam_all_moves | 1 | 1 | +/-2 | yes |  |
| 3 | cam_longest_static_f | 16 | 16 | +/-6 f | yes |  |
| 3 | cam_static_gt45 | False | False | exact | yes |  |
| 3 | boundary_start_f | 100 | 100 | +/-2 f | yes | join 100 |
| 3 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 3 | boundary_start_type | hard | hard cut | exact | yes |  |
| 3 | boundary_end_f | 143 | 143 | +/-2 f | yes | join 143 |
| 3 | boundary_end_len | 7 | 8 | +/-2 f | yes | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 3 | boundary_end_type | dissolve | dissolve | exact | yes |  |
| 18 | cap_height_px | 55.0 | 55 | +/-2 px | yes | cap frame 1677 |
| 18 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 18 | caption_text | a camera | a camera | exact | yes | text compared on the record's frame 1671 (cap height frame 1677 shows 'and') |
| 18 | caption_words | 2 | 2 | exact | yes |  |
| 18 | head_fill_pctW | 57.59 | 57.59 | +/-1.5 %W (fill only, head frame) | yes |  |
| 18 | mean_luma | 0.406 | 0.406 | +/-0.01 | yes |  |
| 18 | cam_fast_moves | 0 | 0 | +/-1 | yes |  |
| 18 | cam_all_moves | 0 | 0 | +/-2 | yes |  |
| 18 | cam_longest_static_f | 27 | 27 | +/-6 f | yes |  |
| 18 | cam_static_gt45 | False | False | exact | yes |  |
| 18 | boundary_start_f | 1658 | 1658 | +/-2 f | yes | join 1658 |
| 18 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 18 | boundary_start_type | hard | hard cut | exact | yes |  |
| 18 | boundary_end_f | 1686 | 1686 | +/-2 f | yes | join 1686 |
| 18 | boundary_end_len | 12 | 15 | +/-2 f | **NO** | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 18 | boundary_end_type | dissolve | dissolve | exact | yes |  |

## Disagreements

- shot 18 boundary_end_len: recorded 12, remeasured 15. Weight projection with P=1683..1685 and Q=1701/1704 always gives blend frames 1686-1700 (weights 0.94-0.95 on 1698-1700). The visible dissolve is 1687-1697; the tail above 0.9 is the new shot's own motion/brightening, so the length is 12 to 15 depending on where the tail is cut. I believe the record (12) is the visually sensible value, my 15 follows the literal 0.97 threshold. Cause: definition (threshold sensitive to new-shot drift). Evidence: /root/work/verify2/s21_1686.png, /root/work/verify2/bw.py.

## Notes
- Dissolve boundaries on 25 (266, 543, 573) have new-shot motion that biases the projection; my starts/lengths there (266/9, 544/4 [alt 543/6], 574/6 [alt 573/7]) are [uncertain] by 1-2 f but within tolerance.
- Head fill widths matched the record to 0.00 %W on every measured shot (same tool, same fill); a first run on 21 shot 18, 23 shots 7 and 25 shot 5 used boxes that were too small (flagged leak) and were re-run with larger boxes after checking row scans.
- Camera and luma use the same tool/frames as the record, so exact agreement is expected, not independent evidence.
