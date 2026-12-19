# Re-measurement of original #10 "What the Grave Bell Really Meant" (1785 frames, 59.5 s)


Analysis only. Same tools as the newer videos: ffmpeg scene detect, a calibrated join detector (auto candidates), pacing.py, audio.py, rea-video with an image review by sonnet-agent. Every number below comes from a tool run in this session (pacing.json, audio.json, joins.verified.csv, rea-video package) or from frames I viewed; anything not measured is marked [uncertain]. Nothing was copied out of /root/work or posted.


## 1. Verified join table

Convention: start_frame = first blended frame (1-based); hard cut = len_f 0 with start_frame = first frame of the new shot. Sources compared: frame-log shot tables (Nov 17, every-frame), auto candidates (/root/work/joins/*.auto.csv), ffmpeg scene>0.25 and >0.08, a per-frame histogram-distance profile I computed (135x240 gray, 32 bins), and frames I viewed in 20-30 frame tiles.

**18 verified joins: 17 dissolves (6-14 f, median 11 f) + 1 push-through with a 2-frame micro-dissolve; 0 hard cuts.**

| start_frame (first blended, 1-based) | len_f | type | frame-log (Nov 17) | auto candidate (start / len) | decision and reason |
|---|---|---|---|---|---|
| 96 | 11 | dissolve | 97-106 (10) | 94 / 10 | Frames 90-113 viewed: first tint of the new layer at f95-96, clean by f106. Log start moved 97 to 96, length 10 to 11; auto 2 early. |
| 299 | 11 | dissolve | 299-309 (~11) | 294 / 12 | Histogram-distance ramp starts f299. Log kept; auto 5 frames early. |
| 394 | 14 | dissolve | 394-407 (14) | 389 / 12 | Frames 387-410 viewed: ghost from f393-394, bed fully clear f406-407. Log kept; auto 5 early. |
| 514 | 13 | dissolve | 514-526 (13) | 520 / 4 | Histogram ramp f516-525. Log kept; auto 6 late and 9 frames too short. |
| 562 | 14 | dissolve | 562-575 (14) | 565 / 4 and 572 / 2 | Frames 558-581 viewed: one continuous blend f563-575. The two auto rows are fragments of this one dissolve: merged, auto rows rejected. |
| 655 | 13 | dissolve | 655-667 (13) | 656 / 6 | Histogram ramp f654-666. Log kept; auto length 6 too short. |
| 710 | 13 | dissolve | 710-722 (12-13) | 712 / 4 | Histogram ramp f709-722. Log kept; auto length 4 too short. |
| 814 | 13 | dissolve | 814-826 (13) | 802 / 20 | Frames 800-829 viewed: doctor shot is clean until f814-815, blend f816-826, house clean by f827. Auto start 12 early and 7 frames too long: rejected, log kept. |
| 870 | 12 | dissolve | 869-881 (13) | none (missed) | Frames 866-889 viewed: window ghost from f871, interior clean at f881. Added; log start 869 to 870 and length 13 to 12. |
| 1116 | 9 | dissolve | 1116-1124 (9) | 1116 / 4 | Histogram ramp f1116-1128. Log kept; auto length 4 too short. |
| 1181 | 2 | push-through + micro-dissolve | push-through + 2 f micro-dissolve at f1182 | none (missed) | Frames 1176-1190 viewed: camera passes through the window glass (f1176-1181), porch post ghosts at f1182. ffmpeg scene>0.08 flags f1181 and f1183 (scene>0.25 finds nothing). Added as a 2-frame join; counts as fast/hard in pacing.py (len<=3). |
| 1205 | 6 | dissolve | 1205-1211 (7) | 1205 / 2 | Frames 1202-1225 viewed: certificate clean at f1210. Length 7 to 6; auto length 2 too short. |
| 1237 | 8 | dissolve | 1237-1244 (8) | 1240 / 2 | Histogram ramp f1236-1245. Log kept; auto 3 late and length 2. |
| 1386 | 13 | dissolve | 1386-1398 (13) | 1384 / 8 | Histogram ramp f1385-1398. Log kept; auto length 8 too short. |
| 1435 | 8 | dissolve | 1435-1442 (8) | 1432 / 10 | Histogram ramp f1435-1443. Log kept; auto 3 early. |
| 1468 | 6 | dissolve | 1468-1473 (6) | none (missed) | Frames 1464-1483 viewed: ghost f1469-1470, clean f1474. Added (log). |
| 1538 | 8 | dissolve | 1538-1545 (8) | 1537 / 10 | Histogram ramp f1538-1546. Log kept. |
| 1578 | 8 | dissolve | 1578-1585 (8) | 1578 / 12 | Frames 1556-1593 viewed: ghost f1579, clean f1585-1586. Log kept; auto length 12 too long. |

**Rejected or merged candidates and checks**

- auto 1560 / 8: frames 1556-1577 viewed, a smooth night-to-dawn colour ramp on one continuous shot (the log also calls it a grade ramp). Not a join.
- auto 802 / 20: replaced by the real dissolve at f814 (above).
- auto 565 / 4 and 572 / 2: merged into the single dissolve at f562.
- f369/370 (ffmpeg scene>0.08 hit): frames 364-375 viewed, framing continuous, the roof snow-puff layer is removed in one frame. Not a cut (the log said the same).
- ffmpeg scene>0.25 returned no frame; no hard cut exists in the video.

**joins.verified.csv as written**

| start_frame | len_f | type (from csv) | bridge | source |
|---|---|---|---|---|
| 96 | 11 | dissolve (3D bell-post close-up to flat 2D cross-section diagram) | bell post string and bell sit at the same screen position in both layers | frame-log (start moved 97 to 96 after frame view) |
| 299 | 11 | dissolve (diagram to snowy night graveyard) | vertical string/tube of the diagram to vertical bell post and string; camera keeps moving up | frame-log |
| 394 | 14 | dissolve (night graveyard to neighbour's attic bedroom) | lit house window to bedroom window; warm light bridges | frame-log |
| 514 | 13 | dissolve (bedroom window push-through to snowy street) | window mullion cross and snowy fence to street | frame-log |
| 562 | 14 | dissolve (street porches to porch interior with three characters) | right-hand porch with figures to porch interior | frame-log |
| 655 | 13 | dissolve (porch to wide street with doctor dragged) | doctor's shop-sign porch bridges | frame-log |
| 710 | 13 | dissolve (doctor lying on snow to doctor seated) | doctor body in same screen spot; warm lamp bridges | frame-log |
| 814 | 13 | dissolve (warm porch to blue house exterior at night) | none (warm to cold palette shift) | frame-log (auto 802/20 was a false long blend) |
| 870 | 12 | dissolve (exterior bay window to interior parlour) | window rectangle to interior window behind the wife (shape-matched push-through) | frame-log (start 869 to 870 after frame view) |
| 1116 | 9 | dissolve (night bedroom bell wall to open coffin with hand bell) | wall bell to hand bell (loose); night blue to warm day | frame-log |
| 1181 | 2 | push-through plus 2-frame micro-dissolve (coffin room window glass to exterior creditor queue) | camera passes through window glass; porch post ghosts at 1182 | frame-log + scene-detect (1181/1183 flagged; auto missed) |
| 1205 | 6 | dissolve (creditor queue garden bed to death-certificate close-up) | clipboard rectangle lands on garden-bed rectangle | frame-log (length 7 to 6 after frame view; auto 1205/2 length too short) |
| 1237 | 8 | dissolve (head in coffin to head buried in soil) | same head at same screen spot | frame-log (auto 1240/2 too short and late) |
| 1386 | 13 | dissolve (day garden shovel to night door with shovel) | shovel at same screen x (~50 %) | frame-log |
| 1435 | 8 | dissolve (wife in rocking chair medium wide to close-up) | head at the same screen x (scale-matched) | frame-log (auto 1432/10 early) |
| 1468 | 6 | dissolve (close-up of wife to medium-wide pull-back) | big head to small head at same x | frame-log (auto missed) |
| 1538 | 8 | dissolve (medium shot to high-angle wide parlour) | medium head ghosts over the window area | frame-log |
| 1578 | 8 | dissolve (parlour wife to snowy dawn bell post) | wife's round head to the round gold bell at same screen position | frame-log |


## 2. Shot list

| shot | start frame | end frame | start | end | duration s | join in |
|---|---|---|---|---|---|---|
| 1 | 1 | 100 | 0:00.000 | 0:03.350 | 3.35 | video start |
| 2 | 101 | 304 | 0:03.350 | 0:10.117 | 6.767 | dissolve 11 f (first blend f96) |
| 3 | 305 | 400 | 0:10.117 | 0:13.333 | 3.217 | dissolve 11 f (first blend f299) |
| 4 | 401 | 520 | 0:13.333 | 0:17.317 | 3.983 | dissolve 14 f (first blend f394) |
| 5 | 521 | 568 | 0:17.317 | 0:18.933 | 1.617 | dissolve 13 f (first blend f514) |
| 6 | 569 | 660 | 0:18.933 | 0:22.017 | 3.083 | dissolve 14 f (first blend f562) |
| 7 | 661 | 716 | 0:22.017 | 0:23.850 | 1.833 | dissolve 13 f (first blend f655) |
| 8 | 717 | 820 | 0:23.850 | 0:27.317 | 3.467 | dissolve 13 f (first blend f710) |
| 9 | 821 | 875 | 0:27.317 | 0:29.167 | 1.85 | dissolve 13 f (first blend f814) |
| 10 | 876 | 1120 | 0:29.167 | 0:37.317 | 8.15 | dissolve 12 f (first blend f870) |
| 11 | 1121 | 1181 | 0:37.317 | 0:39.367 | 2.05 | dissolve 9 f (first blend f1116) |
| 12 | 1182 | 1207 | 0:39.367 | 0:40.233 | 0.867 | fast join (len 2) (first blend f1181) |
| 13 | 1208 | 1240 | 0:40.233 | 0:41.333 | 1.1 | dissolve 6 f (first blend f1205) |
| 14 | 1241 | 1392 | 0:41.333 | 0:46.383 | 5.05 | dissolve 8 f (first blend f1237) |
| 15 | 1393 | 1438 | 0:46.383 | 0:47.933 | 1.55 | dissolve 13 f (first blend f1386) |
| 16 | 1439 | 1470 | 0:47.933 | 0:49.000 | 1.067 | dissolve 8 f (first blend f1435) |
| 17 | 1471 | 1541 | 0:49.000 | 0:51.367 | 2.367 | dissolve 6 f (first blend f1468) |
| 18 | 1542 | 1581 | 0:51.367 | 0:52.700 | 1.333 | dissolve 8 f (first blend f1538) |
| 19 | 1582 | 1785 | 0:52.700 | 0:59.500 | 6.8 | dissolve 8 f (first blend f1578) |

Shot boundaries are join midpoints (pacing.py): midpoint = (start_frame - 1 + len_f/2) / 30 s. Last shot ends at the final frame.

## 3. Pacing (pacing.py on joins.verified.csv)

### Joins

| field | value |
|---|---|
| n | 18 |
| per_10s | 3.03 |
| dissolves | 17 |
| fast_or_hard | 1 |
| dissolve_len_median_f | 11.0 |

### Shot-length statistics (all shots)

| group | n | ASL s | median s | mode (0.5 s bin) | min s | max s | P10 | P90 | share <1 s | share <2 s | share >4 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all shots | 19 | 3.132 | 2.367 | 1.0 | 0.867 | 8.15 | 1.093 | 6.774 | 0.053 | 0.421 | 0.211 |

shots per minute: **19.16**

### Sections: cut rate

| section | window s | joins | cuts per min | seconds per cut | shots overlapping | mean visible shot time s |
|---|---|---|---|---|---|---|
| hook_0-3s | [0, 3.0] | 0 | 0.0 | None | 1 | 3.0 |
| 3-15s | [3.0, 15.0] | 3 | 15.0 | 4.0 | 4 | 3.0 |
| body | [15.0, 53.88] | 15 | 23.15 | 2.592 | 16 | 2.43 |
| payoff | [53.88, 59.37] | 0 | 0.0 | None | 1 | 5.49 |
| outro | [59.37, 59.5] | 0 | 0.0 | None | 1 | 0.13 |

### Sections: shot-length stats (shots starting in the section)

| group | n | ASL s | median s | mode (0.5 s bin) | min s | max s | P10 | P90 | share <1 s | share <2 s | share >4 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hook_0-3s | 1 | 3.35 | 3.35 | 3.5 | 3.35 | 3.35 | 3.35 | 3.35 | 0.0 | 0.0 | 0.0 |
| 3-15s | 3 | 4.656 | 3.983 | 3.0 | 3.217 | 6.767 | 3.37 | 6.21 | 0.0 | 0.0 | 0.333 |
| body | 15 | 2.812 | 1.85 | 1.0 | 0.867 | 8.15 | 1.08 | 6.1 | 0.067 | 0.533 | 0.2 |
| payoff | - | - | - | - | - | - | - | - | - | - | - |
| outro | - | - | - | - | - | - | - | - | - | - | - |

### Caption dwell (caption band swaps)

| swaps | swaps per s | dwell mean s | median | P10 | P90 | max | caption on share |
|---|---|---|---|---|---|---|---|
| 169 | 2.84 | 0.351 | 0.333 | 0.167 | 0.577 | 0.8 | 0.999 |

### Cut rate and visual-change rate

| field | value |
|---|---|
| joins | 18 |
| camera_events | 62 |
| object_events | 67 |
| caption_swaps | 169 |
| changes_per_min_no_captions | 148.2 |
| changes_per_min_all | 318.7 |
| mean_gap_between_changes_s_no_captions | 0.405 |
| camera_moving_share | 0.756 |
| camera_speed_median | 0.421 |
| camera_speed_p90 | 3.748 |
| object_motion_median | 0.536 |
| still_frame_share | 0.006 |
| longest_still_run_f | 6 |
| still_runs_over_15f | 0 |

### Narration alignment

| field | value |
|---|---|
| words | 220 |
| words_per_s | 3.71 |
| sentences | 16 |
| phrases | 40 |
| punctuation_in_transcript | True |
| cuts_per_sentence | 1.12 |
| cuts_per_phrase | 0.45 |
| sentences_with_0_cuts | 7 |
| max_cuts_in_one_sentence | 5 |
| seconds_per_sentence | 3.71 |
| seconds_per_phrase | 1.48 |
| join_start_within_2f_of_word_onset | 0.556 |
| join_start_within_3f_of_phrase_onset | 0.222 |
| join_start_within_6f_of_phrase_onset | 0.444 |
| join_start_within_6f_of_sentence_onset | 0.278 |
| chance_within_2f_of_word_onset | 0.618 |
| join_mid_within_3f_of_word_onset | 0.556 |
| join_mid_within_3f_of_phrase_onset | 0.056 |
| join_mid_within_6f_of_phrase_onset | 0.333 |
| join_mid_within_6f_of_sentence_onset | 0.056 |
| last_word_start_s | 58.92 |
| end_after_last_word_start_s | 0.58 |
| payoff_start_s | 53.88 |

### Per-join alignment to speech (frames; + = word starts after the join)

| first blend f | len f | mid s | start to word onset | start to phrase onset | start to sentence onset | mid to word onset | mid to phrase onset | mid to sentence onset |
|---|---|---|---|---|---|---|---|---|
| 96 | 11 | 3.35 | 1.0 | -1.4 | -1.4 | 3.9 | 3.9 | -6.9 |
| 299 | 11 | 10.117 | 3.2 | 3.2 | 3.2 | -2.3 | -2.3 | -2.3 |
| 394 | 14 | 13.333 | -0.6 | -9.0 | 64.2 | -0.4 | -16.0 | 57.2 |
| 514 | 13 | 17.317 | -0.6 | -12.6 | -55.8 | -3.5 | -19.1 | -62.3 |
| 562 | 14 | 18.933 | -7.8 | 21.0 | 48.6 | 0.8 | 14.0 | 41.6 |
| 655 | 13 | 22.017 | -4.8 | -4.8 | -4.8 | -1.7 | -11.3 | -11.3 |
| 710 | 13 | 23.85 | 0.2 | -4.6 | 43.4 | -6.3 | 8.1 | 36.9 |
| 814 | 13 | 27.317 | 0.6 | -3.0 | -3.0 | 0.1 | -9.5 | -9.5 |
| 870 | 12 | 29.167 | 3.4 | -3.8 | -3.8 | -2.6 | -9.8 | -9.8 |
| 1116 | 9 | 37.317 | -7.4 | -7.4 | -7.4 | 3.7 | 3.7 | -11.9 |
| 1181 | 2 | 39.367 | -0.4 | 17.6 | -29.2 | -1.4 | 16.6 | -30.2 |
| 1205 | 6 | 40.233 | 0.8 | -6.4 | -53.2 | -2.2 | -9.4 | -56.2 |
| 1237 | 8 | 41.333 | 0.0 | 0.0 | -85.2 | 0.8 | -4.0 | -89.2 |
| 1386 | 13 | 46.383 | -8.6 | -8.6 | -8.6 | 4.1 | 4.1 | -15.1 |
| 1435 | 8 | 47.933 | -6.0 | -38.4 | -57.6 | 3.2 | -42.4 | -61.6 |
| 1468 | 6 | 49.0 | -1.8 | 16.2 | -90.6 | -4.8 | 13.2 | -93.6 |
| 1538 | 8 | 51.367 | -5.8 | -32.2 | 79.4 | 5.8 | 35.8 | 75.4 |
| 1578 | 8 | 52.7 | -0.2 | -0.2 | 39.4 | -0.6 | -4.2 | 35.4 |

Cuts per sentence (list in sentence order): 0, 1, 2, 2, 0, 2, 0, 0, 1, 1, 0, 0, 1, 3, 5, 0

### Pacing curve, 10 equal deciles

| window s | joins | cuts per min | camera events | object events | caption swaps | changes per s (no captions) | changes per s (all) | camera speed | object motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.95 | 1 | 10.1 | 6 | 6 | 18 | 2.18 | 5.21 | 3.004 | 1.18 |
| 5.95-11.9 | 1 | 10.1 | 6 | 6 | 20 | 2.18 | 5.55 | 0.698 | 0.713 |
| 11.9-17.85 | 2 | 20.2 | 8 | 9 | 16 | 3.19 | 5.88 | 1.244 | 0.765 |
| 17.85-23.8 | 2 | 20.2 | 4 | 8 | 16 | 2.35 | 5.04 | 0.248 | 0.583 |
| 23.8-29.75 | 3 | 30.3 | 5 | 8 | 17 | 2.69 | 5.55 | 1.219 | 0.679 |
| 29.75-35.7 | 0 | 0.0 | 6 | 5 | 15 | 1.85 | 4.37 | 1.818 | 0.745 |
| 35.7-41.65 | 4 | 40.3 | 6 | 6 | 15 | 2.69 | 5.21 | 2.396 | 1.459 |
| 41.65-47.6 | 1 | 10.1 | 9 | 7 | 20 | 2.86 | 6.22 | 1.143 | 1.016 |
| 47.6-53.55 | 4 | 40.3 | 4 | 7 | 16 | 2.52 | 5.21 | 0.284 | 0.281 |
| 53.55-59.5 | 0 | 0.0 | 8 | 5 | 16 | 2.18 | 4.87 | 0.318 | 0.696 |

### Pacing curve, 5 s bins

| window s | joins | cuts per min | camera events | object events | caption swaps | changes per s (no captions) | changes per s (all) | camera speed | object motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.0 | 1 | 12.0 | 6 | 6 | 16 | 2.6 | 5.8 | 3.625 | 1.413 |
| 5.0-10.0 | 0 | 0.0 | 2 | 3 | 15 | 1.0 | 4.0 | 0.511 | 0.255 |
| 10.0-15.0 | 2 | 24.0 | 8 | 7 | 16 | 3.4 | 6.6 | 0.883 | 1.094 |
| 15.0-20.0 | 2 | 24.0 | 5 | 8 | 14 | 3.0 | 5.8 | 1.1 | 0.723 |
| 20.0-25.0 | 2 | 24.0 | 4 | 5 | 11 | 2.2 | 4.4 | 0.199 | 0.513 |
| 25.0-30.0 | 2 | 24.0 | 4 | 8 | 16 | 2.8 | 6.0 | 1.502 | 0.817 |
| 30.0-35.0 | 0 | 0.0 | 5 | 4 | 12 | 1.8 | 4.2 | 1.752 | 0.716 |
| 35.0-40.0 | 2 | 24.0 | 6 | 5 | 12 | 2.6 | 5.0 | 2.097 | 1.27 |
| 40.0-45.0 | 2 | 24.0 | 7 | 7 | 16 | 3.2 | 6.4 | 1.713 | 1.168 |
| 45.0-50.0 | 3 | 36.0 | 5 | 6 | 15 | 2.8 | 5.8 | 0.673 | 0.753 |
| 50.0-55.0 | 2 | 24.0 | 4 | 4 | 15 | 2.0 | 5.0 | 0.344 | 0.539 |
| 55.0-59.5 | 0 | 0.0 | 6 | 4 | 11 | 2.22 | 4.67 | 0.309 | 0.575 |

### Event frames (1-based)

- camera events (62): [20, 30, 73, 110, 120, 133, 243, 263, 319, 325, 340, 353, 366, 372, 413, 429, 456, 463, 504, 531, 581, 609, 673, 702, 741, 758, 764, 834, 860, 902, 931, 955, 1015, 1038, 1060, 1100, 1130, 1150, 1170, 1189, 1218, 1257, 1283, 1296, 1309, 1320, 1344, 1352, 1363, 1404, 1446, 1479, 1590, 1606, 1636, 1644, 1661, 1667, 1677, 1715, 1732, 1756]
- object events (67): [13, 25, 68, 86, 122, 128, 225, 257, 265, 320, 344, 351, 369, 413, 424, 442, 454, 462, 496, 506, 535, 545, 582, 589, 604, 616, 624, 644, 673, 758, 776, 789, 797, 809, 833, 858, 887, 902, 953, 973, 1039, 1058, 1100, 1130, 1172, 1188, 1217, 1228, 1254, 1295, 1318, 1336, 1349, 1364, 1407, 1451, 1463, 1480, 1486, 1515, 1531, 1566, 1616, 1664, 1685, 1692, 1750]
- caption swaps (169): [2, 8, 20, 28, 44, 48, 64, 75, 78, 92, 96, 106, 116, 132, 144, 146, 156, 164, 180, 185, 199, 206, 212, 218, 227, 243, 257, 259, 271, 274, 287, 301, 315, 321, 325, 333, 343, 352, 361, 364, 383, 393, 400, 408, 422, 427, 442, 457, 473, 481, 500, 505, 517, 527, 541, 548, 551, 554, 570, 581, 595, 608, 629, 635, 649, 660, 673, 686, 703, 711, 723, 737, 752, 759, 771, 782, 784, 792, 808, 816, 831, 841, 848, 865, 872, 882, 884, 897, 903, 916, 935, 943, 961, 967, 978, 988, 999, 1021, 1026, 1041, 1053, 1056, 1074, 1085, 1107, 1124, 1134, 1140, 1151, 1171, 1173, 1197, 1207, 1221, 1225, 1235, 1243, 1255, 1261, 1268, 1279, 1298, 1310, 1313, 1325, 1338, 1343, 1348, 1358, 1366, 1371, 1377, 1396, 1403, 1408, 1416, 1423, 1441, 1452, 1460, 1467, 1485, 1490, 1506, 1512, 1521, 1527, 1533, 1548, 1557, 1578, 1585, 1600, 1616, 1621, 1631, 1638, 1645, 1664, 1685, 1692, 1704, 1712, 1720, 1727, 1732, 1739, 1752, 1769]

## 4. Audio (audio.py)

Music described by attributes only (tempo, key, band energy shares, onset density, structure, loop length); no title or artist is claimed. The two stems named music.wav are music + SFX + ambience together. Note: music stem integrated loudness is -28.58 LUFS in both videos and the music dB while VO is -36.46 in both, although the stems are different files with correlation near zero; probably a normalisation step in the stem separation [uncertain].

File duration (audio) 59.559 s; tool audio.py (pyloudnorm BS.1770, ffmpeg ebur128, librosa 1.0.1).

### Loudness per stem

| stem | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix (original.wav) | -14.0 | 2.3 | -1.9 |
| vocals stem | -14.25 | - | - |
| music stem (music + SFX + ambience) | -28.58 | - | - |

### Music-to-VO gap (VO LUFS minus music LUFS, 3 s windows)

| mean dB | median | min | max | std | by integrated |
|---|---|---|---|---|---|
| 15.88 | 17.11 | 5.72 | 21.94 | 3.76 | 14.33 |

Gap curve (window centre: dB), every 1 s:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: 13.5 | 2.5 s: 16.6 | 3.5 s: 17.4 | 4.5 s: 21.9 | 5.5 s: 21.9 | 6.5 s: 19.8 |
| 7.5 s: 17.1 | 8.5 s: 17.5 | 9.5 s: 17.5 | 10.5 s: 5.7 | 11.5 s: 7.2 | 12.5 s: 7.1 |
| 13.5 s: 15.5 | 14.5 s: 16.0 | 15.5 s: 11.6 | 16.5 s: 11.8 | 17.5 s: 12.7 | 18.5 s: 18.2 |
| 19.5 s: 17.7 | 20.5 s: 15.2 | 21.5 s: 14.9 | 22.5 s: 18.3 | 23.5 s: 18.4 | 24.5 s: 17.0 |
| 25.5 s: 17.3 | 26.5 s: 16.9 | 27.5 s: 18.3 | 28.5 s: 20.3 | 29.5 s: 21.2 | 30.5 s: 21.8 |
| 31.5 s: 16.8 | 32.5 s: 9.4 | 33.5 s: 8.6 | 34.5 s: 10.9 | 35.5 s: 19.9 | 36.5 s: 17.5 |
| 37.5 s: 16.9 | 38.5 s: 17.5 | 39.5 s: 17.4 | 40.5 s: 20.0 | 41.5 s: 16.9 | 42.5 s: 15.1 |
| 43.5 s: 14.3 | 44.5 s: 17.0 | 45.5 s: 17.8 | 46.5 s: 17.8 | 47.5 s: 17.7 | 48.5 s: 8.9 |
| 49.5 s: 8.5 | 50.5 s: 9.4 | 51.5 s: 14.6 | 52.5 s: 16.1 | 53.5 s: 16.6 | 54.5 s: 19.2 |
| 55.5 s: 18.0 | 56.5 s: 17.9 | 57.5 s: 17.8 |  |  |  |

### Level curves (LUFS, 3 s windows, every 1 s)

Music stem:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: -27.4 | 2.5 s: -31.3 | 3.5 s: -31.3 | 4.5 s: -35.7 | 5.5 s: -36.6 | 6.5 s: -35.6 |
| 7.5 s: -33.3 | 8.5 s: -33.2 | 9.5 s: -32.6 | 10.5 s: -20.2 | 11.5 s: -20.8 | 12.5 s: -20.9 |
| 13.5 s: -30.1 | 14.5 s: -31.1 | 15.5 s: -26.8 | 16.5 s: -26.3 | 17.5 s: -26.9 | 18.5 s: -32.1 |
| 19.5 s: -32.2 | 20.5 s: -29.9 | 21.5 s: -29.8 | 22.5 s: -32.6 | 23.5 s: -32.6 | 24.5 s: -31.7 |
| 25.5 s: -32.2 | 26.5 s: -31.6 | 27.5 s: -32.6 | 28.5 s: -33.7 | 29.5 s: -34.7 | 30.5 s: -34.6 |
| 31.5 s: -30.3 | 32.5 s: -22.6 | 33.5 s: -22.6 | 34.5 s: -24.9 | 35.5 s: -35.2 | 36.5 s: -34.3 |
| 37.5 s: -32.0 | 38.5 s: -31.5 | 39.5 s: -31.5 | 40.5 s: -34.2 | 41.5 s: -30.2 | 42.5 s: -28.6 |
| 43.5 s: -28.2 | 44.5 s: -31.4 | 45.5 s: -32.5 | 46.5 s: -32.5 | 47.5 s: -31.6 | 48.5 s: -23.1 |
| 49.5 s: -22.1 | 50.5 s: -22.8 | 51.5 s: -27.9 | 52.5 s: -30.6 | 53.5 s: -31.2 | 54.5 s: -33.4 |
| 55.5 s: -32.0 | 56.5 s: -32.3 | 57.5 s: -32.6 |  |  |  |

VO stem:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: -13.9 | 2.5 s: -14.7 | 3.5 s: -13.9 | 4.5 s: -13.8 | 5.5 s: -14.7 | 6.5 s: -15.9 |
| 7.5 s: -16.2 | 8.5 s: -15.7 | 9.5 s: -15.1 | 10.5 s: -14.4 | 11.5 s: -13.5 | 12.5 s: -13.7 |
| 13.5 s: -14.5 | 14.5 s: -15.1 | 15.5 s: -15.2 | 16.5 s: -14.5 | 17.5 s: -14.2 | 18.5 s: -13.9 |
| 19.5 s: -14.5 | 20.5 s: -14.6 | 21.5 s: -14.9 | 22.5 s: -14.4 | 23.5 s: -14.2 | 24.5 s: -14.7 |
| 25.5 s: -14.8 | 26.5 s: -14.7 | 27.5 s: -14.3 | 28.5 s: -13.4 | 29.5 s: -13.6 | 30.5 s: -12.8 |
| 31.5 s: -13.5 | 32.5 s: -13.2 | 33.5 s: -14.0 | 34.5 s: -14.0 | 35.5 s: -15.3 | 36.5 s: -16.8 |
| 37.5 s: -15.0 | 38.5 s: -14.1 | 39.5 s: -14.1 | 40.5 s: -14.3 | 41.5 s: -13.4 | 42.5 s: -13.5 |
| 43.5 s: -13.9 | 44.5 s: -14.4 | 45.5 s: -14.7 | 46.5 s: -14.7 | 47.5 s: -13.9 | 48.5 s: -14.2 |
| 49.5 s: -13.6 | 50.5 s: -13.4 | 51.5 s: -13.3 | 52.5 s: -14.5 | 53.5 s: -14.6 | 54.5 s: -14.2 |
| 55.5 s: -14.0 | 56.5 s: -14.4 | 57.5 s: -14.8 |  |  |  |

### Music level stability

| field | value |
|---|---|
| std_dB | 4.03 |
| range_dB | 16.67 |
| max_step_per_0p5s_dB | 9.86 |

### Ducking

| field | value |
|---|---|
| vo_active_share | 0.936 |
| music_dB_while_vo | -36.46 |
| music_dB_in_vo_gaps | -35.77 |
| envelope_correlation_vo_vs_music | -0.059 |
| duck_depth_dB | 0.69 |
| note | duck_depth > +3 dB with negative correlation = audible ducking/pumping; near 0 = constant bed. On separated stems, VO bleed into the music stem biases depth toward 0 or negative [uncertain +/-2 dB]. |

### Tempo (BPM)

| beat_track | tempogram mean | half time | double time | beats | inter-beat std ms |
|---|---|---|---|---|---|
| 99.4 | 99.4 | 49.7 | 198.8 | 96 | 38.6 |

BPM per 10 s: 0s: 103.4, 10s: 103.4, 20s: 99.4, 30s: 112.3, 40s: 99.4, 50s: 99.4

see bpm_per_10s (may be octave jumps of the estimator) [uncertain]. octave ambiguity (x2 / /2) is inherent; the pulse felt is the value nearest 80-160

### Key

| best | score | second | score | confidence |
|---|---|---|---|---|
| D minor | 0.847 | D major | 0.599 | ok |

Chroma profile: C 0.324, C# 0.377, D 1.0, D# 0.332, E 0.824, F 0.717, F# 0.386, G 0.617, G# 0.352, A 0.931, A# 0.724, B 0.304

### Timbre (energy shares)

| sub <60 Hz | bass 60-250 | low-mid 250-1k | mid 1-4k | high >4k | centroid Hz | percussive/harmonic | flatness |
|---|---|---|---|---|---|---|---|
| 0.052 | 0.231 | 0.192 | 0.325 | 0.201 | 1895.0 | 0.182 | 0.0057 |

instrument names cannot be measured from these numbers; instrumentation lines in the reports are [uncertain] unless stated otherwise

### Onsets

| field | value |
|---|---|
| n | 215 |
| per_s | 3.61 |
| strong_n | 43 |
| strong_per_10s | 7.22 |

### SFX candidates [heuristic]

| field | value |
|---|---|
| strong_onsets_off_16th_grid | 7 |
| per_10s | 1.18 |
| times_s | [15.14, 33.2, 43.54, 49.57, 49.71, 50.18, 52.71] |
| tag | [heuristic] music and SFX share one stem; listen-check needed |

### Heuristic events [heuristic]

| field | value |
|---|---|
| low_impacts_n | 0 |
| low_impacts_s | [] |
| risers_end_s | [2.97, 7.69, 10.94, 16.14, 24.26, 27.35, 30.28, 32.23, 38.89, 42.63, 47.18, 49.62, 51.73, 56.29] |
| noise_bursts_whoosh_candidates_s | [38.66] |
| breaks_start_dur_s | [] |
| silence_share_music_below_minus12dB_rel | 0.006 |
| tag | [heuristic] |

### Structure sections

| start s | end s | mean dB | onsets per s |
|---|---|---|---|
| 0.12 | 10.08 | -38.6 | 3.31 |
| 10.08 | 28.05 | -35.4 | 4.4 |
| 28.05 | 36.9 | -36.9 | 2.71 |
| 36.9 | 56.54 | -35.5 | 3.51 |
| 56.54 | 57.14 | -34.7 | 4.97 |
| 57.14 | 59.56 | -37.0 | 2.48 |

### Loop [heuristic]

| lag (beats) | similarity |
|---|---|
| 12 | 1.741 |
| 24 | 1.711 |
| 32 | 1.141 |
| 16 | 1.139 |
| 8 | 1.128 |
| 4 | 1.114 |

most likely loop: 12 beats = 7.24 s

### First 3 s

| field | value |
|---|---|
| music_dB_0-0.25s | -43.2 |
| music_dB_0.25-0.5s | -37.0 |
| music_dB_0.5-1s | -29.0 |
| music_dB_1-2s | -38.0 |
| music_dB_2-3s | -35.3 |
| music_median_dB_whole | -36.8 |
| first_music_onset_s | 0.093 |
| time_music_reaches_median_minus3dB_s | 0.046 |
| first_strong_onset_s | 0.093 |
| vo_first_sound_s | 0.08 |

### Sync lift table

+/-2 frames (0.067 s); lift = hit share / chance share (200 random time shifts); lift ~1 = no sync

| pair | n | within 2 f | chance | lift | median abs offset f |
|---|---|---|---|---|---|
| join_mid_to_beat | 18 | 0.167 | 0.211 | 0.79 | 4.6 |
| join_start_to_beat | 18 | 0.222 | 0.217 | 1.02 | 6.0 |
| join_mid_to_strong_onset | 18 | 0.111 | 0.097 | 1.15 | 14.4 |
| join_start_to_strong_onset | 18 | 0.111 | 0.094 | 1.19 | 16.2 |
| join_mid_to_any_onset | 18 | 0.556 | 0.453 | 1.23 | 1.9 |
| camera_event_to_strong_onset | 62 | 0.145 | 0.103 | 1.42 | 15.8 |
| camera_event_to_beat | 62 | 0.306 | 0.214 | 1.43 | 4.2 |
| object_event_to_strong_onset | 67 | 0.104 | 0.097 | 1.07 | 13.3 |
| caption_swap_to_beat | 169 | 0.195 | 0.216 | 0.91 | 4.4 |
| caption_swap_to_strong_onset | 169 | 0.101 | 0.095 | 1.06 | 14.3 |
| join_mid_to_sfx_candidate | 18 | 0.056 | 0.014 | 4.08 | 106.5 |
| join_mid_to_low_impact | - | - | - | - | - |

Per-second energy curves, beat times (96) and strong onset times (43) are in audio.json.

## 5. rea-video fields (walk-through, no field skipped)

Package: /root/work/out/10_GM9UKnZ6JFw (copied to rea-video/ beside this file). Pipeline: decompose --no-vlm (earlier), my image review of every shot (contact sheets, storyboard, audio.png, first and last frames), apply-review --by sonnet-agent --lang en. Before review rea-video said live action 95 % + 3D 5 %, confidence 0.375, because pixel statistics on a transcoded stream cannot tell rendered cartoons from footage; after review: see below.

### VIDEO.md front matter (every field)

| field | value in VIDEO.md | meaning | agree? |
|---|---|---|---|
| videomd | 1 | format version of the package | n/a (metadata) |
| name | 10-gm9uknz6jfw | slug made from the file name | agree: file-name slug, not the video title |
| description | 'Made with (inferred): 3D render 83%, 2D animation 17%' | one-line made-with mix by duration | partly agree: both main labels are rendered-cartoon labels, but the cg_3d / anim_2d split is a per-shot judgement of one style (flat 2D bean-head characters in painted 3D sets); I would call it one look, 3D-rendered world + 2D character cards |
| source.file / sha256 | 10_GM9UKnZ6JFw.mp4 / 4b0a505ca7509eb74f3594fc85d615c1cb382f3baeed01d2d05343d911854145 | input identity | agree (file name matches; sha256 not recomputed here) |
| source.duration | 59.5 | seconds | agree: 1785 frames / 30 fps = 59.500 s (audio file 59.559 s) |
| source.size / fps / aspect | 1080x1920 / 30.0 / '9:16' | format | agree (1080x1920, 30 fps, 9:16 from ffprobe in pacing.py) |
| shots | 11 | rea-video shot count | DISAGREE: verified count is 19 shots (18 joins). rea-video has 11; it has 10 cuts of which 10 match a verified join (within 0.3 s), 0 are not joins, and 8 verified joins are hidden inside its shots (see timeline section) |
| lang | en | report language | agree |
| made_mix |    cg_3d: 0.8342;   anim_2d: 0.1658;  | share of duration per production class | partly agree, see description; before my review it was live_action 95 % / cg_3d 5 % (pixel statistics on a YouTube transcode), which I reject: no live footage |
| confidence | 0.744 | overall confidence (was 0.375 before review) | agree it rose; it reflects my image review, not extra measurement |
| readers | tools, agent | who contributed (tools first, then my review) | agree |
| open_questions | 3 | count of open items | agree (listed below) |
| generator | rea-video 0.1.0 | tool and version | n/a |

### VIDEO.md body headings

| heading | value | my verdict |
|---|---|---|
| Verdict | Mixed production: 3D render 83% + 2D animation 17%; overlays: styled text, text labels, subtitles, title (composited in code / an editor); audio: voice + music 152.0BPM (to confirm, leaning stock library music) + 27 sound effects; packaging: styled text ×4, text labels ×209, 22 sound effects land on text / sticker pops | agree on 3D render / 2D animation; agree overlays are subtitles + text labels; the "styled text" and "title" overlays are mostly in-scene prop text (plaques, signs, forms) mis-read as overlays: disagree on those counts |
| Narrative | #01 grab attention → #02 add information → #03-04 set the scene → #05 show evidence → #06 turn → #07 deliver the conclusion → #08-10 set the mood → #11 deliver the conclusion | partly agree: the job labels follow the story (hook, explanation, escalation, evidence, turn at "Wait, practiced?", payoff); my own role labels are in review_answers.json. Because rea-video merged scenes, the steps are coarser than the real beats |
| Made with | 3D render 83%, 2D animation 17% | see description |
| Remake | 10 3D render shots + 1 2D animation shot → 4 generation units, 5 Seedance 2.0 calls | agree that every shot is a generation / 3D job; unit grouping follows its merged shots, so a real remake should plan from the verified shot list instead |
| Real material to collect | (absent after review; before review: "9 shots (95%) live footage") | agree it is gone: there is no live footage to collect, everything is generated art |
| Next steps | run remake / AI shots / paid generation: ask first | agree; I did not run any paid or remake step (analysis only) |
| Open questions | Shot #2 (3.3–13.2s): 2D animation rests on a single image reader (the tools cannot measure this class): 2D animation is easily confused with code-driven motion … | No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ… | music source to confirm: most likely stock library music (60%); how to check is under “Sound” | agree these are the real unknowns: the music source (cannot be confirmed from audio alone), TTS versus human VO (not listened to by an AI reviewer; waveform inference only); shot 2 is a single-reader call on 2D animation - the flat cross-section diagram is a stable-line 2D diagram, I agree |
| Map | list of package files with token sizes | agree; all files present and copied to rea-video/ |
| How to read | legend of the timeline keys (story, seen, act, camera, overlay, made~, material~, remake, flag) | agree; keys ending in ~ are inferences and are not evidence |

### video/timeline.md

Header keys: story, seen, act, camera, transition, overlay, made~, material~, remake, flag. Per-shot values below (rea-video value, then nearest verified join).

| shot | time s | rea-video transition | nearest verified join | made~ (after review) | flag |
|---|---|---|---|---|---|
| #01 | 0.0-3.3 | - | - | 3D render 67% · runner-up 2D animation 25% | - |
| #02 | 3.3-13.2 | dissolve 0.3 s | f96 len 11 (mid 3.35 s) | 2D animation 70% · runner-up 3D render 29% | to confirm |
| #03 | 13.2-22.0 | zoom 2.8 s | f394 len 14 (mid 13.33 s) | 3D render 76% · runner-up 2D animation 22% | - |
| #04 | 22.0-23.7 | wipe 1.8 s | f655 len 13 (mid 22.02 s) | 3D render 80% · runner-up 2D animation 20% | - |
| #05 | 23.7-27.2 | dissolve 0.4 s | f710 len 13 (mid 23.85 s) | 3D render 74% · runner-up 2D animation 22% | - |
| #06 | 27.2-46.4 | zoom 2.8 s | f814 len 13 (mid 27.32 s) | 3D render 77% · runner-up 2D animation 27% | - |
| #07 | 46.4-47.8 | - | f1386 len 13 (mid 46.38 s) | 3D render 81% · runner-up 2D animation 20% | - |
| #08 | 47.8-49.0 | dissolve 0.2 s | f1435 len 8 (mid 47.93 s) | 3D render 74% · runner-up 2D animation 22% | - |
| #09 | 49.0-51.3 | dissolve 1.0 s | f1468 len 6 (mid 49.00 s) | 3D render 68% · runner-up 2D animation 24% | - |
| #10 | 51.3-52.6 | dissolve 0.4 s | f1538 len 8 (mid 51.37 s) | 3D render 75% · runner-up 2D animation 22% | - |
| #11 | 52.6-59.5 | dissolve 0.4 s | f1578 len 8 (mid 52.70 s) | 3D render 74% · runner-up 2D animation 23% | - |

Verified joins with no rea-video cut within 0.3 s (hidden inside its shots): f299 len 11 (mid 10.12 s), f514 len 13 (mid 17.32 s), f562 len 14 (mid 18.93 s), f870 len 12 (mid 29.17 s), f1116 len 9 (mid 37.32 s), f1181 len 2 (mid 39.37 s), f1205 len 6 (mid 40.23 s), f1237 len 8 (mid 41.33 s).

Key by key: **story** = my role/point text (agree, mine); **seen** = my description (agree, mine); **act** = my performance note (agree; characters are drawn, so 'acting' means face-swap drawings and lip-flap); **camera smooth move** on every shot: agree it is always moving, but it is a virtual camera, not a gimbal; **transition**: rea-video labels 'zoom' and 'wipe' on some shots, those are camera moves around dissolves, every verified join is a dissolve (or a hard cut / push-through where listed in the join table), and its durations (for example 1.0 s, 1.8 s, 2.8 s) are longer than the measured blends; **overlay** lists subtitle / text / title / styled text: subtitle = the word-by-word captions (agree), text/title/styled = mostly in-scene prop text (disagree); **made~** now cartoon labels (agree); **material~** 'rendered by the creator' (agree); **remake** AI generation / 3D render (agree); **flag** 'to confirm' only where a single reader decided (agree).

### video/content.md

- **Narrative line** table (time, shots, job, what it says): agree, taken from my review; step boundaries follow rea-video shots.
- **Script** table (time, who, line, delivery): lines come from local speech recognition and contain errors (for example 'B's twitch' for 'Bodies twitch', 'Bgest army' for 'biggest army', 'cityja' for 'city, jar'); disagree on wording, use the word-time TSV for exact words. 'who' = narration (agree, single off-screen narrator). 'delivery' words per second (3.4-4.4) are consistent with pacing.py narration words per s 3.71 (agree).

### video/cast.md

Cast table (id, name, kind, look, role, voice, shots), Scenes table (scene, where, when, set/light, shots) and Props list: all filled by my review (agree, they are my entries). Before review the file only said no cast was extracted.

### video/sound.md

| field | value in sound.md | my verdict |
|---|---|---|
| loudness line | -17.0 dBFS, peak -2.1 dBFS; sound runs across cuts, laid in post as one bed (background changes 5.4dB at cuts vs 6.4dB within shots) | dBFS peak/average; audio.py gives K-weighted LUFS: mix -14.0 LUFS, VO -14.25, music -28.58; agree they are different scales, use audio.py numbers |
| Sources line | Video type: voice-over / talking head + music → voice: TTS voice-over; music: stock library music (leaning, to confirm); SFX: added in post from an SFX library / editor (leaning, to confirm) | agree with the framing: VO + music bed + SFX added in post; the voice-source guess changed from human to TTS after my review changed the video type; neither is verified (nobody listened) [uncertain] |
| Voice: share of duration, pitch | 71% of the duration; pitch about 176.4Hz (gender unclear) | share is rea-video voice-activity; audio.py ducking.vo_active_share = 0.936 (agree within a few points) |
| Voice: source (TTS / human / native) | TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%) | [uncertain] a waveform-only inference; I cannot confirm TTS vs human from the numbers |
| Voice: remake / lines | record or TTS; lines are in content.md | agree |
| Music: tempo / key / presence / sections / ending | 152.0 BPM (or 76.0/304.0); key A minor (confidence 0.825); 28% of the duration (0.0–57.5s); section changes at 28.5s, 35.5s, 49.0s, 53.0s; ending: ends_early | DISAGREE with audio.py: BPM 99.4 (beat_track), key D minor (0.847); 152 and 139.7 are not octave multiples of the audio.py values (ratio 1.53), so the pulse reading is [uncertain] either way. Section times differ too (audio.py structure_sections in the audio chapter) |
| Music: cuts vs beat | 0% of cuts land on a beat (chance: about 10%) | agree: audio.py sync lift for join-to-beat is 1.02 (start) and 0.79 (mid), about 1 = no beat sync |
| Music: source | stock library 60% / AI 20% / well-known 20% | [uncertain]; prior only, no tag or song-ID run (not allowed to upload anything). Describe by attributes: see audio chapter |
| Sound effects table | 27 hits, 16 distinct sounds (F1...), each with type (ding/pop/click), times, and the text pop it lands on | partly agree: most hits sit on caption/label pops, but they come from the separated music+SFX stem, so music onsets can be counted as hits [heuristic]; audio.py lists only 7 strong off-grid onsets as SFX candidates |
| Separated stems line | original.wav, vocals.wav, music.wav (+ effects.wav) | agree; the music stem still contains SFX and ambience; audio.py stems used as given |

### video/rhythm.md

Header (30 fps; @number = frame from 0) and the section 'Key frames per shot' (first frame of each rea-video shot, then 'change' frames about every 0.5 s). Agree the timing is frame-accurate where it names shot starts, but those starts are only 10 of the 18 verified joins, and 'change' marks are a 0.5 s sampler, not editing events. Use the join table above for rhythm.

### video/look.md

| field | value | my verdict |
|---|---|---|
| Visual style | my one-line style | agree (mine) |
| Framing | shot size medium close-up 100%; subject is the in-focus region (no face; shot size is an estimate) | weak: measured on the in-focus region of a drawn frame; shot size labels do not apply to cartoon cards; no faces were detected by rea-video except two shots |
| Camera | moving camera (gimbal / handheld pan) 100%; typical move push-in | partly agree: the camera is a virtual camera that moves in every shot (pacing.py camera_moving_share 0.756 of frames above the speed threshold), not a gimbal or handheld |
| Lighting | soft frontal light (flat light). Key light frontal (from the camera side; both sides of the subject about equally bright), at subject height; lighting ratio about 1.2:1 (0.3 stops); medium-soft; colou | disagree as a lighting plan: painted/rendered light; the note says it is for generation prompts only |
| Grade | natural (close to the original colours); high saturation, normal contrast, normal blacks, overall cool | partly agree: saturation is high, overall tone swaps warm/cold per scene |
| Editing | 10.1 cuts per minute, 5.41s average shot; no live-action shots | DISAGREE on numbers: verified 18 joins in 59.5 s, 19.16 shots per minute, ASL 3.132 s (pacing.py), rea-video counts fewer shots |
| Format (before review) | handheld product shots (unboxing / selling / POV) | disagree, a cartoon explainer; line removed after review |
| Per-item table (aspect / item / verdict / source) | measured vs agent review rows | agree with the agent-review rows (mine); measured rows are weak for rendered art |
| Note (measurement caveat) | platform transcode crushes shadows | agree |

### video/packaging.md

| field | value | my verdict |
|---|---|---|
| styled text | ×4: "S.HOLT 1849 - ", "PHYSIC TEETH", "MARYELLEN", "SELOVED" | DISAGREE: these are OCR reads of in-scene props (plaque, shop sign, gravestone text) or junk glyphs, not designed overlay text |
| text label | ×209 (1 of them follow an object) | partly agree: the word-by-word captions are the one real overlay; pacing.py counts 169 caption swaps, 2.84 per s, dwell mean 0.351 s |
| SFX hits on | text label in ×21, styled text in ×1 | [uncertain] depends on the stem split |
| Exports | packaging/overlays.ass, packaging/timeline.json | agree they exist (not copied here, large) |
| text timeline (120 rows) | Time / Kind / Text / Style / In-out / SFX per text event | agree for caption rows (white text, black outline, line height about 5 %, hard in/out); OCR misreads such as "upina", "thed ies" are noise |
| Remake line | burn with overlays.ass or rebuild in an editor | agree |

### video/remake.md

| field | value | my verdict |
|---|---|---|
| Step by step (9 steps) | write content / collect material / AI shots / voice / edit / subtitles / music / SFX / assemble | agree as a generic plan; step 5 transition count is rea-video's, use the verified joins |
| Generation units table | G1 shots #1, #2 0.0–13.2s (13.2s) ; G2 shots #3–#5 13.2–27.2s (14.0s) ; G3 shots #6 27.2–46.4s (19.2s (2 calls)) ; G4 shots #7–#11 46.4–59.5s (13.1s) | partly agree: units follow merged shots; plan around the verified shot list |
| per-unit Inputs table + draft prompt | text prompt + reference video; draft prompt is the review video_prompt per shot | agree these are my prompts (cartoon, no negative sentences); not run (paid) |
| Acting and emotion | per-shot performance lines | agree (mine) |

### video/shots/NN.md (every shot file)

Each file has front matter (shot, time, camera, overlays, inferred.made / p / alternatives / decided_by / real_material, flags, transition_in, keyframes, frames, tokens) and body sections: title line, **Visible on screen** (Picture, Acting, Camera / lighting, Text on objects, Text tracks, [sonnet-agent review] evidence lines, split suggestion), **How it was made, as inferred by the tools** (Inference, Material, Basis), **Remake**. Values per shot:

| shot | time s | inferred.made | p | alternatives | decided_by | real_material | flags | transition_in | first text tracks |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 0.00-3.30 | cg_3d | 0.668 | anim_2d 0.2491, ai_video 0.153 | agent | false | none | - | subtitle/bottom: buried / a man / alive / a bell; subtitle/middle: S.HOLT / 1849-1894 |
| 02 | 3.30-13.20 | anim_2d | 0.7 | cg_3d 0.29, ai_video 0.1357 | agent | false | none | dissolve 3.20-3.47 s | subtitle/bottom: people / were so / scared / upina; subtitle/middle: S.HOLT / 1849-1894 / J.DOYLE / MARYELLEN |
| 03 | 13.20-22.00 | cg_3d | 0.763 | anim_2d 0.2161, ai_video 0.1088 | agent | false | none | zoom 11.80-14.63 s | subtitle/bottom: decdes / probably / the wind. / Then it; text/middle: n |
| 04 | 22.00-23.70 | cg_3d | 0.8 | anim_2d 0.2026, ai_video 0.0957 | agent | false | none | wipe 21.07-22.87 s | subtitle/bottom: drags / the doctor / out of bed / goes,; subtitle/middle: PHYSIC / TEETH |
| 05 | 23.70-27.20 | cg_3d | 0.745 | anim_2d 0.2172, ai_video 0.1264 | agent | false | none | dissolve 23.60-23.97 s | subtitle/bottom: Bodies / twitch. / He's / I signed; text/middle: 天 |
| 06 | 27.20-46.40 | cg_3d | 0.771 | anim_2d 0.2737, ai_video 0.1021 | agent | false | none | zoom 25.83-28.67 s | subtitle/bottom: isn't / porch. / sitting / the dark; subtitle/bottom: Jun 23- / 30 / 23 / Oct. 21, 1894 |
| 07 | 46.40-47.80 | cg_3d | 0.807 | anim_2d 0.2026, ai_video 0.0866 | agent | false | none | - | subtitle/bottom: just / there / all night |
| 08 | 47.80-49.00 | cg_3d | 0.735 | anim_2d 0.2192, ai_video 0.1318 | agent | false | none | dissolve 47.83-48.07 s | subtitle/bottom: listening / ring |
| 09 | 49.00-51.30 | cg_3d | 0.68 | anim_2d 0.2378, ai_video 0.1612 | agent | false | none | dissolve 48.47-49.50 s | subtitle/bottom: fast / slow / then / every |
| 10 | 51.30-52.60 | cg_3d | 0.749 | anim_2d 0.2187, ai_video 0.1145 | agent | false | none | dissolve 51.07-51.47 s | subtitle/bottom: until / sunrise / when it / S. HOLT; text/middle: H |
| 11 | 52.60-59.50 | cg_3d | 0.74 | anim_2d 0.2297, ai_video 0.1138 | agent | false | none | dissolve 52.40-52.80 s | subtitle/bottom: finally / S. HOLT / 1849 - 1894 / 'toops; text/bottom: AEITA TRA |

Verdict on shot files: **made / p / alternatives / decided_by**: agree with the final labels (cartoon 3D/2D) except where the fusion kept the tools' label; **real_material false** agree; **transition_in** types and times: see the timeline verdict (some 'zoom'/'wipe'/'jump_cut' are not joins); **keyframes** agree as a sampler only; **Text tracks** mix captions with OCR of prop text (partly agree); **[sonnet-agent review] lines** and **Remake** prompts are mine (agree); **Basis** lines (noise sigma, temporal noise, 24 fps duplicate test) measure the YouTube-transcoded stream and are not valid evidence of live action here (disagree with the earlier tool conclusion); the 30 fps native / no pulldown line is reliable and consistent with a rendered video.
