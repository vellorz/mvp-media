# Verification round 2, video 23_TRUkQ1wbV2E

Sampled shots (random.Random(20261120+N).sample): [7, 10, 16, 23]. Counted 61, agree 60, 98.4 %.

Method: strict_design.py unchanged (cap, head, luma, camera), caption crops and head debug images viewed, own head boxes. Outline median NOT measured (excluded by instruction). Head compared as FILL-ONLY % W on the record head frame. Boundaries by consecutive-frame difference series, frame strips and blend-weight projection (/root/work/verify2/bw.py, bw2.py).

Blindness: values were written to /root/work/verify2/mine.json before the records were loaded. Caveat: the "notes" field of design_fields_strict.json printed with my head-frame lookup leaked the recorded head bboxes, cap glyph heights and some head sizes for several shots, and I had printed joins.verified.csv lengths and types when looking for approximate times; I still chose bboxes by eye from the frames and measured boundaries from frames, but independence is partial for those fields.

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
| 7 | cap_height_px | 55.0 | 55 | +/-2 px | yes | cap frame 690 |
| 7 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 7 | caption_text | beam. | beam. | exact | yes |  |
| 7 | caption_words | 1 | 1 | exact | yes |  |
| 7 | head_fill_pctW | 19.72 | 19.72 | +/-1.5 %W (fill only, head frame) | yes |  |
| 7 | mean_luma | 0.478 | 0.4779 | +/-0.01 | yes |  |
| 7 | cam_fast_moves | 2 | 2 | +/-1 | yes |  |
| 7 | cam_all_moves | 3 | 3 | +/-2 | yes |  |
| 7 | cam_longest_static_f | 4 | 4 | +/-6 f | yes |  |
| 7 | cam_static_gt45 | False | False | exact | yes |  |
| 7 | boundary_start_f | 645 | 645 | +/-2 f | yes | join 645 |
| 7 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 7 | boundary_start_type | hard | hard cut | exact | yes |  |
| 7 | boundary_end_f | 737 | 737 | +/-2 f | yes | join 737 |
| 7 | boundary_end_len | 0 | 0 | +/-2 f | yes |  |
| 7 | boundary_end_type | hard | hard cut | exact | yes |  |
| 10 | cap_height_px | 53.0 | 53 | +/-2 px | yes | cap frame 898 |
| 10 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 10 | caption_text | spin to | spin to | exact | yes |  |
| 10 | caption_words | 2 | 2 | exact | yes |  |
| 10 | head_fill_pctW | no character | no character | +/-1.5 %W (fill only, head frame) | yes |  |
| 10 | mean_luma | 0.403 | 0.4031 | +/-0.01 | yes |  |
| 10 | cam_fast_moves | 1 | 1 | +/-1 | yes |  |
| 10 | cam_all_moves | 2 | 2 | +/-2 | yes |  |
| 10 | cam_longest_static_f | 0 | 0 | +/-6 f | yes |  |
| 10 | cam_static_gt45 | False | False | exact | yes |  |
| 10 | boundary_start_f | 867 | 867 | +/-2 f | yes | join 867 |
| 10 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 10 | boundary_start_type | hard | hard cut | exact | yes |  |
| 10 | boundary_end_f | 931 | 931 | +/-2 f | yes | join 931 |
| 10 | boundary_end_len | 0 | 0 | +/-2 f | yes |  |
| 10 | boundary_end_type | hard | hard cut | exact | yes |  |
| 16 | cap_height_px | 53.5 | 53.5 | +/-2 px | yes | cap frame 1374 |
| 16 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 16 | caption_text | the money, | the money, | exact | yes |  |
| 16 | caption_words | 2 | 2 | exact | yes |  |
| 16 | head_fill_pctW | 20.19 | 20.19 | +/-1.5 %W (fill only, head frame) | yes |  |
| 16 | mean_luma | 0.479 | 0.4791 | +/-0.01 | yes |  |
| 16 | cam_fast_moves | 1 | 1 | +/-1 | yes |  |
| 16 | cam_all_moves | 1 | 1 | +/-2 | yes |  |
| 16 | cam_longest_static_f | 0 | 0 | +/-6 f | yes |  |
| 16 | cam_static_gt45 | False | False | exact | yes |  |
| 16 | boundary_start_f | 1361 | 1361 | +/-2 f | yes | join 1361 |
| 16 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 16 | boundary_start_type | hard | hard cut | exact | yes |  |
| 16 | boundary_end_f | 1388 | 1388 | +/-2 f | yes | join 1388 |
| 16 | boundary_end_len | 0 | 0 | +/-2 f | yes |  |
| 16 | boundary_end_type | hard | hard cut | exact | yes |  |
| 23 | cap_height_px | 54.0 | 54 | +/-2 px | yes | cap frame 1746 |
| 23 | baseline_pct | 71.67 | 71.67 | +/-0.3 %H | yes |  |
| 23 | caption_text | as your | as your | exact | yes | text compared on the record's frame 1752 (cap height frame 1746 shows 'thick') |
| 23 | caption_words | 2 | 2 | exact | yes |  |
| 23 | head_fill_pctW | 41.11 | 41.11 | +/-1.5 %W (fill only, head frame) | yes |  |
| 23 | mean_luma | 0.426 | 0.4258 | +/-0.01 | yes |  |
| 23 | cam_fast_moves | 3 | 3 | +/-1 | yes |  |
| 23 | cam_all_moves | 6 | 6 | +/-2 | yes |  |
| 23 | cam_longest_static_f | 9 | 9 | +/-6 f | yes |  |
| 23 | cam_static_gt45 | False | False | exact | yes |  |
| 23 | boundary_start_f | 1672 | 1672 | +/-2 f | yes | join 1672 |
| 23 | boundary_start_len | 0 | 0 | +/-2 f | yes |  |
| 23 | boundary_start_type | wipe hidden behind foreground dust cloud | hard cut (0-frame cut under the dust cloud; frame 1671 partial dust, 1672 full dust, 1673 new scene) | exact | **NO** | label difference only: both record len 0 at 1672 |

## Disagreements

- shot 23 boundary_start_type: recorded 'wipe hidden behind foreground dust cloud', remeasured 'hard cut (0-frame cut under the dust cloud; frame 1671 partial dust, 1672 full dust, 1673 new scene)'. Both agree on frame 1672 and length 0; frame 1671 has a partial dust cloud, 1672 is full dust, 1673 already new scene [uncertain whether it is a wipe or a cut]. Cause: definition/vocabulary (type label), not a measurement difference. Evidence: /root/work/verify2/s23_1672.png.

## Notes
- Dissolve boundaries on 25 (266, 543, 573) have new-shot motion that biases the projection; my starts/lengths there (266/9, 544/4 [alt 543/6], 574/6 [alt 573/7]) are [uncertain] by 1-2 f but within tolerance.
- Head fill widths matched the record to 0.00 %W on every measured shot (same tool, same fill); a first run on 21 shot 18, 23 shots 7 and 25 shot 5 used boxes that were too small (flagged leak) and were re-run with larger boxes after checking row scans.
- Camera and luma use the same tool/frames as the record, so exact agreement is expected, not independent evidence.
