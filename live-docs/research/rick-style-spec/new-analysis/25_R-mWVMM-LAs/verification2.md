# Verification round 2, video 25_R-mWVMM-LAs

Sampled shots (random.Random(20261120+N).sample): [2, 5, 6]. Counted 48, agree 48, 100.0 %.

Method: strict_design.py unchanged (cap, head, luma, camera), caption crops and head debug images viewed, own head boxes. Outline median NOT measured (excluded by instruction). Head compared as FILL-ONLY % W on the record head frame. Boundaries by consecutive-frame difference series, frame strips and blend-weight projection (/root/work/verify2/bw.py, bw2.py).

Blindness: values were written to /root/work/verify2/mine.json before the records were loaded. Caveat: the "notes" field of design_fields_strict.json printed with my head-frame lookup leaked the recorded head bboxes, cap glyph heights and some head sizes for several shots, and I had printed joins.verified.csv lengths and types when looking for approximate times; I still chose bboxes by eye from the frames and measured boundaries from frames, but independence is partial for those fields.

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
| 2 | cap_height_px | 54.0 | 54 | +/-2 px | yes | cap frame 157 |
| 2 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 2 | caption_text | 10,000 | 10,000 | exact | yes | text compared on the record's frame 145 (cap height frame 157 shows 'Samurai') |
| 2 | caption_words | 1 | 1 | exact | yes |  |
| 2 | head_fill_pctW | no character | no character | +/-1.5 %W (fill only, head frame) | yes |  |
| 2 | mean_luma | 0.26 | 0.2604 | +/-0.01 | yes |  |
| 2 | cam_fast_moves | 5 | 5 | +/-1 | yes |  |
| 2 | cam_all_moves | 8 | 8 | +/-2 | yes |  |
| 2 | cam_longest_static_f | 45 | 45 | +/-6 f | yes |  |
| 2 | cam_static_gt45 | False | False | exact | yes |  |
| 2 | boundary_start_f | 26 | 26 | +/-2 f | yes | join 26 |
| 2 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 2 | boundary_start_type | hard | hard cut | exact | yes |  |
| 2 | boundary_end_f | 266 | 266 | +/-2 f | yes | join 266 |
| 2 | boundary_end_len | 10 | 9 | +/-2 f | yes | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 2 | boundary_end_type | dissolve | dissolve | exact | yes |  |
| 5 | cap_height_px | 53.0 | 53 | +/-2 px | yes | cap frame 508 |
| 5 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 5 | caption_text | captain | captain | exact | yes |  |
| 5 | caption_words | 1 | 1 | exact | yes |  |
| 5 | head_fill_pctW | 20.46 | 20.46 | +/-1.5 %W (fill only, head frame) | yes |  |
| 5 | mean_luma | 0.385 | 0.385 | +/-0.01 | yes |  |
| 5 | cam_fast_moves | 2 | 2 | +/-1 | yes |  |
| 5 | cam_all_moves | 2 | 2 | +/-2 | yes |  |
| 5 | cam_longest_static_f | 18 | 18 | +/-6 f | yes |  |
| 5 | cam_static_gt45 | False | False | exact | yes |  |
| 5 | boundary_start_f | 474 | 474 | +/-2 f | yes | join 474 |
| 5 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 5 | boundary_start_type | hard | hard cut | exact | yes |  |
| 5 | boundary_end_f | 543 | 544 | +/-2 f | yes | join 543 |
| 5 | boundary_end_len | 6 | 4 | +/-2 f | yes | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 5 | boundary_end_type | dissolve | dissolve | exact | yes |  |
| 6 | cap_height_px | 54.0 | 54 | +/-2 px | yes | cap frame 560 |
| 6 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 6 | caption_text | the gate | the gate | exact | yes |  |
| 6 | caption_words | 2 | 2 | exact | yes |  |
| 6 | head_fill_pctW | 21.2 | 21.2 | +/-1.5 %W (fill only, head frame) | yes |  |
| 6 | mean_luma | 0.294 | 0.2945 | +/-0.01 | yes |  |
| 6 | cam_fast_moves | 1 | 1 | +/-1 | yes |  |
| 6 | cam_all_moves | 1 | 1 | +/-2 | yes |  |
| 6 | cam_longest_static_f | 0 | 0 | +/-6 f | yes |  |
| 6 | cam_static_gt45 | False | False | exact | yes |  |
| 6 | boundary_start_f | 543 | 544 | +/-2 f | yes | join 543 ; same boundary as shot 5 end (counted again per shot) |
| 6 | boundary_start_len | 6 | 4 | +/-2 f | yes | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 6 | boundary_start_type | dissolve | dissolve | exact | yes |  |
| 6 | boundary_end_f | 573 | 574 | +/-2 f | yes | join 573 |
| 6 | boundary_end_len | 6 | 6 | +/-2 f | yes | blend weight 0.03-0.97 (project on clean P/Q frames) |
| 6 | boundary_end_type | dissolve | dissolve | exact | yes |  |

## Disagreements

None.

## Notes
- Dissolve boundaries on 25 (266, 543, 573) have new-shot motion that biases the projection; my starts/lengths there (266/9, 544/4 [alt 543/6], 574/6 [alt 573/7]) are [uncertain] by 1-2 f but within tolerance.
- Head fill widths matched the record to 0.00 %W on every measured shot (same tool, same fill); a first run on 21 shot 18, 23 shots 7 and 25 shot 5 used boxes that were too small (flagged leak) and were re-run with larger boxes after checking row scans.
- Camera and luma use the same tool/frames as the record, so exact agreement is expected, not independent evidence.
