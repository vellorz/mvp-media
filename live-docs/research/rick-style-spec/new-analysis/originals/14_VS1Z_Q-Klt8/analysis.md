# Re-measurement of original #14 "The Ancient Jar That Warned an Empire" (1945 frames, 64.8 s)


Analysis only. Same tools as the newer videos: ffmpeg scene detect, a calibrated join detector (auto candidates), pacing.py, audio.py, rea-video with an image review by sonnet-agent. Every number below comes from a tool run in this session (pacing.json, audio.json, joins.verified.csv, rea-video package) or from frames I viewed; anything not measured is marked [uncertain]. Nothing was copied out of /root/work or posted.


## 1. Verified join table

Convention: start_frame = first blended frame (1-based); hard cut = len_f 0 with start_frame = first frame of the new shot. Sources compared: frame-log shot tables (Nov 17, every-frame), auto candidates (/root/work/joins/*.auto.csv), ffmpeg scene>0.25 and >0.08, a per-frame histogram-distance profile I computed (135x240 gray, 32 bins), and frames I viewed in 20-30 frame tiles.

**20 verified joins: 18 dissolves (4-10 f, median 6 f) + 2 hard cuts (f93 and a cut hidden under a whip at f161).**

| start_frame (first blended, 1-based) | len_f | type | frame-log (Nov 17) | auto candidate (start / len) | decision and reason |
|---|---|---|---|---|---|
| 93 | 0 | hard cut | hard cut f92 to f93 | 92 / 2 | ffmpeg scene>0.25 returns one frame, t = 3.067 s = frame 93 (histogram jump 0.22, per-frame diff 45). Hard cut starts at f93; auto 1 early. |
| 161 | 0 | hard cut | hidden cut f160 to f161 under a whip f158-165 | none (missed) | Frames 154-177 viewed: f160 is a blurred scholar close-up, f161 a blurred throne-hall view, whip blur f158-165. Added as a hard cut at f161; whip kept as bridge. |
| 223 | 6 | dissolve | 223-228 (6) | 217 / 10 | Histogram ramp f222-228. Log kept; auto 6 early and 4 too long. |
| 404 | 8 | dissolve | 404-411 (8) | 403 / 6 | Histogram jump at f404, ramp to f411. Log kept. |
| 534 | 7 | dissolve | 534-540 (7) | 535 / 4 | Histogram ramp f534-540. Log kept; auto length 4 too short. |
| 611 | 5 | dissolve | 609-617 (8-9) | none (missed) | Frames 603-626 viewed: f610 clean frog, ghost of the bowl f611-614, clean at f615. Added; log start 609 to 611 and length 9 to 5 (2 frames from each side). Disagrees with the log by more than 2 on length: visual evidence preferred. |
| 675 | 6 | dissolve | 675-680 (6) | 676 / 8 | Histogram ramp f675-680. Log kept. |
| 721 | 6 | dissolve | 721-726 (6) | 719 / 6 | Histogram ramp f721-727. Log kept. |
| 806 | 4 | dissolve | 806-809 (4) | 799 / 10 | Frames 800-815 viewed: new scene starts f806, clean f810. Auto 7 early and 6 too long: rejected, log kept. |
| 890 | 7 | dissolve | 890-896 (7) | 890 / 4 | Histogram ramp f888-896. Log kept. |
| 952 | 7 | dissolve | 952-958 (7) | 955 / 6 | Frames 948-963 viewed: faint ghost f953, jar ghost lingers to f959. Log kept. |
| 992 | 6 | dissolve | 992-997 (6) | 992 / 4 | Histogram ramp f991-998. Log kept. |
| 1116 | 5 | dissolve | 1116-1120 (5) | 1111 / 10 | Histogram ramp f1116-1121. Log kept; auto 5 early and too long. |
| 1213 | 6 | dissolve | 1213-1218 (6) | 1212 / 10 | Histogram ramp f1213-1218. Log kept; auto length 10 too long. |
| 1308 | 6 | dissolve | 1308-1313 (6) | 1307 / 8 | Histogram ramp f1307-1313. Log kept. |
| 1380 | 7 | dissolve | 1380-1386 (7) | 1378 / 8 | Histogram ramp f1379-1386. Log kept. |
| 1454 | 10 | dissolve | 1454-1463 (10) | 1460 / 4 | Frames 1450-1473 viewed: smoke column fades from f1455, interior clean by f1462-1463. Log kept; auto 6 late and 6 too short. |
| 1666 | 6 | dissolve | 1666-1671 (6) after a glow lift 1659-1665 | 1663 / 2 and 1668 / 8 | Frames 1658-1677 viewed: f1659-1665 is only a luma lift on the lamp, dragon ghost first appears f1666-1667, clean f1672. The two auto rows are fragments: merged into one join at 1666/6. |
| 1750 | 6 | dissolve | 1750-1755 (6) | 1746 / 16 | Histogram ramp f1749-1756. Log kept; auto 4 early and 10 too long. |
| 1849 | 9 | dissolve | 1849-1857 (~9) | none (missed) | Frames 1845-1862 viewed: dust haze from f1848-1849, jar ghost until f1857; the pedestal-down into the strata (f1858-1866) is a camera move. Added (log). |

**Rejected or merged candidates and checks**

- Log f1561-1945 mentions "transition at f1420-1426" for the shot that starts about f1427. Frames 1414-1431 viewed: one continuous camera push-in toward the collapsing palace, no blend. Not a join (the f1153-1560 log gives the real dissolve at f1454-1463).
- ffmpeg scene>0.08 also flagged f151, f158, f160, f162, f166, f184 (whip and speed-line camera moves; f160/161 is the one real cut), f570, f1189 (frames 567-572 and 1187-1192 viewed: in-shot expression change and a continuous gate shot), f1405, f1415, f1420 (tower collapse and crash push-in; histogram change at most 0.10). Not joins. f184 was not viewed (histogram change under 0.05).
- f98-109 viewed after a histogram bump (0.10-0.12 at f102-106): scholar gestures inside one shot, no join.
- auto 1460 / 4 and 1663 / 2 + 1668 / 8: replaced as above.

**joins.verified.csv as written**

| start_frame | len_f | type (from csv) | bridge | source |
|---|---|---|---|---|
| 93 | 0 | hard cut (bookend return to the opening framing) | same set-up as frame 1; caption holds across it | frame-log + scene-detect (auto had 92/2: 1 frame early) |
| 161 | 0 | hard cut hidden inside a whip/swish (scholar close-up to blurred throne hall; whip blur spans 158-165) | jar edge on the right bridges the whip | frame-log + frames viewed (auto missed) |
| 223 | 6 | dissolve (jar-hall to wide of bronze jar) | centred throne/emperor block to centred jar | frame-log (auto 217/10 too early and long) |
| 404 | 8 | dissolve (jar close-up to emperor on balcony) | none (S-curve cross-dissolve) | frame-log |
| 534 | 7 | dissolve (balcony to throne hall interior) | none | frame-log |
| 611 | 5 | dissolve (frog mouth with gold ball to round wine bowl) | round frog mouth to round wine bowl; push-in carries through | frame-log moved to frame view (log 609/9; auto missed) |
| 675 | 6 | dissolve (wine bowl macro to banquet table) | none | frame-log |
| 721 | 6 | dissolve (banquet to wide emperor on throne) | none | frame-log |
| 806 | 4 | dissolve (emperor at throne to city gate) | emperor's round head over the round gate arch | frame-log (auto 799/10 false long blend) |
| 890 | 7 | dissolve (gate to hill climb silhouette) | jar-on-cart to jar-on-cart at left-centre | frame-log |
| 952 | 7 | dissolve (hill climb to hilltop camp) | warm to warm; head lands where the sun disc was | frame-log |
| 992 | 6 | dissolve (day camp to night camp) | jar stays at right of frame in both | frame-log |
| 1116 | 5 | dissolve (night camp to city gate through portcullis) | jar dome to arched portcullis | frame-log (auto 1111/10 early) |
| 1213 | 6 | dissolve (gate to wall walk with guards) | none | frame-log |
| 1308 | 6 | dissolve (wall walk to road) | none | frame-log |
| 1380 | 7 | dissolve (night road to day panorama) | luma ramp starts 1380 | frame-log |
| 1454 | 10 | dissolve (orange dust cloud to orange-lit jar interior) | dust cloud to interior glow with pendulum at frame centre | frame-log (auto 1460/4 late and short) |
| 1666 | 6 | dissolve (white wall-lamp oval to dragon snout; 7-frame glow lift 1659-1665 before it) | lamp oval maps onto the dragon's snout | frame-log (auto 1663/2 plus 1668/8 were fragments) |
| 1750 | 6 | dissolve (jar-wall dragon close-up to mountain in peach haze) | loose: mountain peak lands near the dragon head | frame-log (auto 1746/16 too early and long) |
| 1849 | 9 | dissolve (jar in garden to cobblestone street with glowing crack) | garden cracks map onto the street crack | frame-log (auto missed) |


## 2. Shot list

| shot | start frame | end frame | start | end | duration s | join in |
|---|---|---|---|---|---|---|
| 1 | 1 | 92 | 0:00.000 | 0:03.067 | 3.067 | video start |
| 2 | 93 | 160 | 0:03.067 | 0:05.333 | 2.267 | hard cut (first blend f93) |
| 3 | 161 | 225 | 0:05.333 | 0:07.500 | 2.167 | hard cut (first blend f161) |
| 4 | 226 | 407 | 0:07.500 | 0:13.567 | 6.067 | dissolve 6 f (first blend f223) |
| 5 | 408 | 536 | 0:13.567 | 0:17.883 | 4.317 | dissolve 8 f (first blend f404) |
| 6 | 537 | 612 | 0:17.883 | 0:20.417 | 2.533 | dissolve 7 f (first blend f534) |
| 7 | 613 | 677 | 0:20.417 | 0:22.567 | 2.15 | dissolve 5 f (first blend f611) |
| 8 | 678 | 723 | 0:22.567 | 0:24.100 | 1.533 | dissolve 6 f (first blend f675) |
| 9 | 724 | 807 | 0:24.100 | 0:26.900 | 2.8 | dissolve 6 f (first blend f721) |
| 10 | 808 | 892 | 0:26.900 | 0:29.750 | 2.85 | dissolve 4 f (first blend f806) |
| 11 | 893 | 954 | 0:29.750 | 0:31.817 | 2.067 | dissolve 7 f (first blend f890) |
| 12 | 955 | 994 | 0:31.817 | 0:33.133 | 1.317 | dissolve 7 f (first blend f952) |
| 13 | 995 | 1118 | 0:33.133 | 0:37.250 | 4.117 | dissolve 6 f (first blend f992) |
| 14 | 1119 | 1215 | 0:37.250 | 0:40.500 | 3.25 | dissolve 5 f (first blend f1116) |
| 15 | 1216 | 1310 | 0:40.500 | 0:43.667 | 3.167 | dissolve 6 f (first blend f1213) |
| 16 | 1311 | 1382 | 0:43.667 | 0:46.083 | 2.417 | dissolve 6 f (first blend f1308) |
| 17 | 1383 | 1458 | 0:46.083 | 0:48.600 | 2.517 | dissolve 7 f (first blend f1380) |
| 18 | 1459 | 1668 | 0:48.600 | 0:55.600 | 7.0 | dissolve 10 f (first blend f1454) |
| 19 | 1669 | 1752 | 0:55.600 | 0:58.400 | 2.8 | dissolve 6 f (first blend f1666) |
| 20 | 1753 | 1852 | 0:58.400 | 1:01.750 | 3.35 | dissolve 6 f (first blend f1750) |
| 21 | 1853 | 1945 | 1:01.750 | 1:04.833 | 3.083 | dissolve 9 f (first blend f1849) |

Shot boundaries are join midpoints (pacing.py): midpoint = (start_frame - 1 + len_f/2) / 30 s. Last shot ends at the final frame.

## 3. Pacing (pacing.py on joins.verified.csv)

### Joins

| field | value |
|---|---|
| n | 20 |
| per_10s | 3.08 |
| dissolves | 18 |
| fast_or_hard | 2 |
| dissolve_len_median_f | 6.0 |

### Shot-length statistics (all shots)

| group | n | ASL s | median s | mode (0.5 s bin) | min s | max s | P10 | P90 | share <1 s | share <2 s | share >4 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all shots | 21 | 3.087 | 2.8 | 3.0 | 1.317 | 7.0 | 2.067 | 4.317 | 0.0 | 0.095 | 0.19 |

shots per minute: **19.43**

### Sections: cut rate

| section | window s | joins | cuts per min | seconds per cut | shots overlapping | mean visible shot time s |
|---|---|---|---|---|---|---|
| hook_0-3s | [0, 3.0] | 0 | 0.0 | None | 1 | 3.0 |
| 3-15s | [3.0, 15.0] | 4 | 20.0 | 3.0 | 5 | 2.4 |
| body | [15.0, 60.28] | 15 | 19.88 | 3.019 | 16 | 2.83 |
| payoff | [60.28, 65.01] | 1 | 12.68 | 4.73 | 2 | 2.276 |

### Sections: shot-length stats (shots starting in the section)

| group | n | ASL s | median s | mode (0.5 s bin) | min s | max s | P10 | P90 | share <1 s | share <2 s | share >4 s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hook_0-3s | 1 | 3.067 | 3.067 | 3.0 | 3.067 | 3.067 | 3.067 | 3.067 | 0.0 | 0.0 | 0.0 |
| 3-15s | 4 | 3.704 | 3.292 | 2.0 | 2.167 | 6.067 | 2.197 | 5.542 | 0.0 | 0.0 | 0.5 |
| body | 15 | 2.925 | 2.8 | 3.0 | 1.317 | 7.0 | 1.747 | 3.81 | 0.0 | 0.133 | 0.133 |
| payoff | 1 | 3.083 | 3.083 | 3.0 | 3.083 | 3.083 | 3.083 | 3.083 | 0.0 | 0.0 | 0.0 |

### Caption dwell (caption band swaps)

| swaps | swaps per s | dwell mean s | median | P10 | P90 | max | caption on share |
|---|---|---|---|---|---|---|---|
| 175 | 2.7 | 0.37 | 0.367 | 0.167 | 0.533 | 0.967 | 1.0 |

### Cut rate and visual-change rate

| field | value |
|---|---|
| joins | 20 |
| camera_events | 85 |
| object_events | 78 |
| caption_swaps | 175 |
| changes_per_min_no_captions | 169.4 |
| changes_per_min_all | 331.3 |
| mean_gap_between_changes_s_no_captions | 0.354 |
| camera_moving_share | 0.741 |
| camera_speed_median | 0.378 |
| camera_speed_p90 | 2.202 |
| object_motion_median | 0.366 |
| still_frame_share | 0.012 |
| longest_still_run_f | 4 |
| still_runs_over_15f | 0 |

### Narration alignment

| field | value |
|---|---|
| words | 237 |
| words_per_s | 3.65 |
| sentences | 21 |
| phrases | 34 |
| punctuation_in_transcript | True |
| cuts_per_sentence | 0.95 |
| cuts_per_phrase | 0.59 |
| sentences_with_0_cuts | 3 |
| max_cuts_in_one_sentence | 2 |
| seconds_per_sentence | 3.1 |
| seconds_per_phrase | 1.91 |
| join_start_within_2f_of_word_onset | 0.5 |
| join_start_within_3f_of_phrase_onset | 0.3 |
| join_start_within_6f_of_phrase_onset | 0.65 |
| join_start_within_6f_of_sentence_onset | 0.65 |
| chance_within_2f_of_word_onset | 0.608 |
| join_mid_within_3f_of_word_onset | 0.75 |
| join_mid_within_3f_of_phrase_onset | 0.2 |
| join_mid_within_6f_of_phrase_onset | 0.45 |
| join_mid_within_6f_of_sentence_onset | 0.3 |
| last_word_start_s | 64.56 |
| end_after_last_word_start_s | 0.273 |
| payoff_start_s | 60.28 |

### Per-join alignment to speech (frames; + = word starts after the join)

| first blend f | len f | mid s | start to word onset | start to phrase onset | start to sentence onset | mid to word onset | mid to phrase onset | mid to sentence onset |
|---|---|---|---|---|---|---|---|---|
| 93 | 0 | 3.067 | 4.0 | 49.6 | 64.0 | 4.0 | 49.6 | 64.0 |
| 161 | 0 | 5.333 | 0.8 | -4.0 | -4.0 | 0.8 | -4.0 | -4.0 |
| 223 | 6 | 7.5 | -3.6 | -6.0 | -6.0 | 5.4 | 5.4 | -9.0 |
| 404 | 8 | 13.567 | 1.4 | -2.2 | -2.2 | 1.0 | -6.2 | -6.2 |
| 534 | 7 | 17.883 | -3.8 | -3.8 | -3.8 | 2.3 | -7.3 | -7.3 |
| 611 | 5 | 20.417 | -0.4 | -0.4 | -0.4 | 1.9 | -2.9 | -2.9 |
| 675 | 6 | 22.567 | 2.8 | -6.8 | -6.8 | -0.2 | -9.8 | -9.8 |
| 721 | 6 | 24.1 | 3.6 | 3.6 | 3.6 | 0.6 | 0.6 | 0.6 |
| 806 | 4 | 26.9 | -2.2 | 51.8 | 79.4 | 0.6 | 49.8 | 77.4 |
| 890 | 7 | 29.75 | 1.4 | 1.4 | -4.6 | -2.1 | -2.1 | -8.1 |
| 952 | 7 | 31.817 | 0.6 | 31.8 | 31.8 | -2.9 | 28.3 | 28.3 |
| 992 | 6 | 33.133 | 6.2 | 6.2 | -8.2 | 3.2 | 3.2 | -11.2 |
| 1116 | 5 | 37.25 | -0.2 | -5.0 | -5.0 | -2.7 | -7.5 | -7.5 |
| 1213 | 6 | 40.5 | 0.0 | 0.0 | 0.0 | -3.0 | -3.0 | -3.0 |
| 1308 | 6 | 43.667 | -1.4 | -5.0 | -5.0 | -4.4 | -8.0 | -8.0 |
| 1380 | 7 | 46.083 | -2.6 | -5.0 | -5.0 | 1.1 | -8.5 | -8.5 |
| 1454 | 10 | 48.6 | 1.4 | 1.4 | 1.4 | -3.6 | -3.6 | -3.6 |
| 1666 | 6 | 55.6 | 0.6 | -11.4 | 81.0 | -2.4 | -14.4 | 78.0 |
| 1750 | 6 | 58.4 | -3.0 | -3.0 | -3.0 | 2.4 | -6.0 | -6.0 |
| 1849 | 9 | 61.75 | 2.4 | -39.6 | -39.6 | -2.1 | -44.1 | -44.1 |

Cuts per sentence (list in sentence order): 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1

### Pacing curve, 10 equal deciles

| window s | joins | cuts per min | camera events | object events | caption swaps | changes per s (no captions) | changes per s (all) | camera speed | object motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-6.48 | 2 | 18.5 | 13 | 12 | 15 | 4.16 | 6.48 | 2.356 | 1.609 |
| 6.48-12.97 | 1 | 9.3 | 7 | 10 | 19 | 2.78 | 5.71 | 1.076 | 0.959 |
| 12.97-19.45 | 2 | 18.5 | 7 | 5 | 19 | 2.16 | 5.09 | 0.79 | 0.897 |
| 19.45-25.93 | 3 | 27.8 | 12 | 7 | 17 | 3.39 | 6.02 | 1.09 | 1.099 |
| 25.93-32.42 | 3 | 27.8 | 5 | 7 | 19 | 2.31 | 5.24 | 0.256 | 0.289 |
| 32.42-38.9 | 2 | 18.5 | 4 | 11 | 16 | 2.62 | 5.09 | 0.84 | 0.474 |
| 38.9-45.38 | 2 | 18.5 | 7 | 4 | 19 | 2.01 | 4.94 | 0.196 | 0.397 |
| 45.38-51.87 | 2 | 18.5 | 10 | 9 | 13 | 3.24 | 5.24 | 1.792 | 1.114 |
| 51.87-58.35 | 1 | 9.3 | 13 | 8 | 18 | 3.39 | 6.17 | 1.051 | 1.258 |
| 58.35-64.83 | 2 | 18.5 | 7 | 5 | 20 | 2.16 | 5.24 | 1.529 | 0.977 |

### Pacing curve, 5 s bins

| window s | joins | cuts per min | camera events | object events | caption swaps | changes per s (no captions) | changes per s (all) | camera speed | object motion |
|---|---|---|---|---|---|---|---|---|---|
| 0.0-5.0 | 1 | 12.0 | 9 | 7 | 12 | 3.4 | 5.8 | 1.884 | 1.33 |
| 5.0-10.0 | 2 | 24.0 | 5 | 11 | 13 | 3.6 | 6.2 | 1.981 | 1.442 |
| 10.0-15.0 | 1 | 12.0 | 8 | 5 | 14 | 2.8 | 5.6 | 1.072 | 1.199 |
| 15.0-20.0 | 1 | 12.0 | 7 | 4 | 15 | 2.4 | 5.4 | 0.828 | 0.621 |
| 20.0-25.0 | 3 | 36.0 | 10 | 7 | 14 | 4.0 | 6.8 | 1.15 | 1.381 |
| 25.0-30.0 | 2 | 24.0 | 2 | 4 | 14 | 1.6 | 4.4 | 0.303 | 0.239 |
| 30.0-35.0 | 2 | 24.0 | 6 | 6 | 14 | 2.8 | 5.6 | 0.688 | 0.393 |
| 35.0-40.0 | 1 | 12.0 | 4 | 9 | 13 | 2.8 | 5.4 | 0.578 | 0.425 |
| 40.0-45.0 | 2 | 24.0 | 4 | 3 | 14 | 1.8 | 4.6 | 0.144 | 0.461 |
| 45.0-50.0 | 2 | 24.0 | 7 | 7 | 10 | 3.2 | 5.2 | 1.445 | 0.958 |
| 50.0-55.0 | 0 | 0.0 | 10 | 5 | 12 | 3.0 | 5.4 | 1.547 | 1.305 |
| 55.0-60.0 | 2 | 24.0 | 9 | 6 | 16 | 3.4 | 6.6 | 1.711 | 1.678 |
| 60.0-64.83 | 1 | 12.4 | 4 | 4 | 14 | 1.86 | 4.76 | 0.957 | 0.419 |

### Event frames (1-based)

- camera events (85): [4, 19, 29, 47, 53, 63, 101, 139, 146, 155, 166, 182, 190, 234, 332, 342, 349, 355, 377, 383, 399, 436, 465, 492, 526, 548, 572, 588, 600, 623, 634, 642, 662, 670, 685, 694, 711, 734, 744, 819, 885, 901, 911, 963, 1003, 1022, 1042, 1069, 1174, 1185, 1191, 1227, 1234, 1252, 1266, 1390, 1407, 1423, 1434, 1449, 1476, 1493, 1516, 1539, 1549, 1572, 1582, 1593, 1605, 1613, 1631, 1650, 1688, 1698, 1706, 1715, 1726, 1738, 1775, 1781, 1789, 1813, 1824, 1843, 1868]
- object events (78): [26, 44, 52, 64, 102, 122, 147, 156, 166, 180, 186, 194, 234, 245, 274, 280, 287, 295, 342, 349, 372, 382, 423, 498, 508, 546, 572, 604, 636, 670, 689, 702, 737, 747, 792, 827, 841, 869, 912, 918, 970, 980, 1025, 1034, 1054, 1069, 1085, 1107, 1127, 1134, 1156, 1165, 1188, 1248, 1299, 1331, 1369, 1400, 1410, 1423, 1432, 1449, 1478, 1514, 1551, 1588, 1614, 1628, 1655, 1700, 1706, 1717, 1726, 1789, 1823, 1843, 1863, 1871]
- caption swaps (175): [5, 11, 24, 38, 54, 66, 80, 97, 102, 118, 127, 137, 155, 181, 194, 199, 215, 219, 228, 235, 240, 249, 265, 277, 286, 302, 313, 326, 335, 343, 357, 364, 379, 388, 399, 405, 421, 428, 443, 451, 470, 476, 488, 497, 507, 509, 513, 530, 540, 553, 567, 577, 583, 595, 609, 615, 623, 636, 641, 654, 667, 679, 694, 705, 723, 739, 747, 749, 763, 770, 789, 802, 808, 817, 820, 833, 842, 856, 869, 873, 881, 897, 910, 914, 923, 936, 951, 957, 964, 982, 996, 1005, 1016, 1029, 1043, 1049, 1062, 1071, 1091, 1094, 1109, 1124, 1130, 1137, 1148, 1168, 1172, 1187, 1189, 1211, 1224, 1230, 1242, 1254, 1260, 1274, 1279, 1290, 1303, 1316, 1326, 1340, 1349, 1360, 1373, 1397, 1416, 1423, 1441, 1453, 1482, 1488, 1500, 1516, 1522, 1535, 1546, 1557, 1572, 1590, 1602, 1610, 1623, 1634, 1641, 1655, 1666, 1678, 1681, 1693, 1701, 1711, 1720, 1729, 1745, 1756, 1764, 1770, 1783, 1788, 1795, 1808, 1818, 1828, 1834, 1837, 1851, 1864, 1882, 1887, 1897, 1909, 1914, 1925, 1938]

## 4. Audio (audio.py)

Music described by attributes only (tempo, key, band energy shares, onset density, structure, loop length); no title or artist is claimed. The two stems named music.wav are music + SFX + ambience together. Note: music stem integrated loudness is -28.58 LUFS in both videos and the music dB while VO is -36.46 in both, although the stems are different files with correlation near zero; probably a normalisation step in the stem separation [uncertain].

File duration (audio) 64.9 s; tool audio.py (pyloudnorm BS.1770, ffmpeg ebur128, librosa 1.0.1).

### Loudness per stem

| stem | integrated LUFS | LRA LU | true peak dBTP |
|---|---|---|---|
| mix (original.wav) | -14.1 | 2.1 | -2.2 |
| vocals stem | -14.29 | - | - |
| music stem (music + SFX + ambience) | -28.58 | - | - |

### Music-to-VO gap (VO LUFS minus music LUFS, 3 s windows)

| mean dB | median | min | max | std | by integrated |
|---|---|---|---|---|---|
| 16.26 | 16.81 | 6.07 | 21.96 | 3.79 | 14.29 |

Gap curve (window centre: dB), every 1 s:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: 15.9 | 2.5 s: 15.8 | 3.5 s: 18.8 | 4.5 s: 17.0 | 5.5 s: 17.1 | 6.5 s: 17.6 |
| 7.5 s: 17.8 | 8.5 s: 19.2 | 9.5 s: 21.4 | 10.5 s: 21.2 | 11.5 s: 20.0 | 12.5 s: 19.8 |
| 13.5 s: 15.5 | 14.5 s: 16.0 | 15.5 s: 16.2 | 16.5 s: 20.0 | 17.5 s: 18.3 | 18.5 s: 13.8 |
| 19.5 s: 13.6 | 20.5 s: 17.9 | 21.5 s: 20.5 | 22.5 s: 18.3 | 23.5 s: 17.3 | 24.5 s: 17.9 |
| 25.5 s: 20.3 | 26.5 s: 14.6 | 27.5 s: 13.3 | 28.5 s: 12.7 | 29.5 s: 15.7 | 30.5 s: 16.0 |
| 31.5 s: 17.5 | 32.5 s: 18.1 | 33.5 s: 15.7 | 34.5 s: 14.6 | 35.5 s: 11.0 | 36.5 s: 12.4 |
| 37.5 s: 15.0 | 38.5 s: 16.4 | 39.5 s: 16.4 | 40.5 s: 17.6 | 41.5 s: 19.1 | 42.5 s: 21.2 |
| 43.5 s: 21.6 | 44.5 s: 21.6 | 45.5 s: 12.3 | 46.5 s: 6.5 | 47.5 s: 8.4 | 48.5 s: 13.3 |
| 49.5 s: 19.4 | 50.5 s: 21.6 | 51.5 s: 20.1 | 52.5 s: 15.5 | 53.5 s: 15.8 | 54.5 s: 17.6 |
| 55.5 s: 19.7 | 56.5 s: 18.2 | 57.5 s: 16.5 | 58.5 s: 14.4 | 59.5 s: 14.1 | 60.5 s: 9.6 |
| 61.5 s: 6.1 | 62.5 s: 7.0 |  |  |  |  |

### Level curves (LUFS, 3 s windows, every 1 s)

Music stem:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: -29.9 | 2.5 s: -30.3 | 3.5 s: -33.7 | 4.5 s: -32.3 | 5.5 s: -32.0 | 6.5 s: -32.7 |
| 7.5 s: -32.9 | 8.5 s: -33.9 | 9.5 s: -36.2 | 10.5 s: -35.5 | 11.5 s: -34.5 | 12.5 s: -34.2 |
| 13.5 s: -30.1 | 14.5 s: -30.5 | 15.5 s: -30.4 | 16.5 s: -35.0 | 17.5 s: -32.9 | 18.5 s: -28.6 |
| 19.5 s: -28.7 | 20.5 s: -32.1 | 21.5 s: -34.8 | 22.5 s: -32.0 | 23.5 s: -32.1 | 24.5 s: -32.3 |
| 25.5 s: -34.9 | 26.5 s: -28.8 | 27.5 s: -27.7 | 28.5 s: -27.1 | 29.5 s: -30.5 | 30.5 s: -31.3 |
| 31.5 s: -32.6 | 32.5 s: -33.2 | 33.5 s: -31.0 | 34.5 s: -29.1 | 35.5 s: -24.8 | 36.5 s: -25.3 |
| 37.5 s: -27.6 | 38.5 s: -29.1 | 39.5 s: -30.2 | 40.5 s: -31.8 | 41.5 s: -33.5 | 42.5 s: -35.1 |
| 43.5 s: -35.3 | 44.5 s: -35.9 | 45.5 s: -26.6 | 46.5 s: -22.2 | 47.5 s: -24.0 | 48.5 s: -28.1 |
| 49.5 s: -33.6 | 50.5 s: -35.9 | 51.5 s: -35.1 | 52.5 s: -30.2 | 53.5 s: -29.5 | 54.5 s: -30.8 |
| 55.5 s: -32.7 | 56.5 s: -31.8 | 57.5 s: -30.8 | 58.5 s: -28.3 | 59.5 s: -27.9 | 60.5 s: -24.2 |
| 61.5 s: -20.9 | 62.5 s: -20.8 |  |  |  |  |

VO stem:

|  |  |  |  |  |  |
|---|---|---|---|---|---|
| 1.5 s: -14.1 | 2.5 s: -14.5 | 3.5 s: -14.9 | 4.5 s: -15.3 | 5.5 s: -14.9 | 6.5 s: -15.1 |
| 7.5 s: -15.1 | 8.5 s: -14.7 | 9.5 s: -14.7 | 10.5 s: -14.3 | 11.5 s: -14.5 | 12.5 s: -14.4 |
| 13.5 s: -14.7 | 14.5 s: -14.4 | 15.5 s: -14.2 | 16.5 s: -15.0 | 17.5 s: -14.6 | 18.5 s: -14.8 |
| 19.5 s: -15.1 | 20.5 s: -14.2 | 21.5 s: -14.3 | 22.5 s: -13.8 | 23.5 s: -14.8 | 24.5 s: -14.4 |
| 25.5 s: -14.6 | 26.5 s: -14.2 | 27.5 s: -14.4 | 28.5 s: -14.4 | 29.5 s: -14.8 | 30.5 s: -15.3 |
| 31.5 s: -15.0 | 32.5 s: -15.1 | 33.5 s: -15.3 | 34.5 s: -14.5 | 35.5 s: -13.8 | 36.5 s: -12.9 |
| 37.5 s: -12.6 | 38.5 s: -12.7 | 39.5 s: -13.8 | 40.5 s: -14.2 | 41.5 s: -14.4 | 42.5 s: -14.0 |
| 43.5 s: -13.7 | 44.5 s: -14.3 | 45.5 s: -14.4 | 46.5 s: -15.7 | 47.5 s: -15.6 | 48.5 s: -14.7 |
| 49.5 s: -14.2 | 50.5 s: -14.2 | 51.5 s: -14.9 | 52.5 s: -14.7 | 53.5 s: -13.7 | 54.5 s: -13.2 |
| 55.5 s: -13.0 | 56.5 s: -13.6 | 57.5 s: -14.2 | 58.5 s: -14.0 | 59.5 s: -13.8 | 60.5 s: -14.6 |
| 61.5 s: -14.8 | 62.5 s: -13.8 |  |  |  |  |

### Music level stability

| field | value |
|---|---|
| std_dB | 3.76 |
| range_dB | 15.52 |
| max_step_per_0p5s_dB | 8.79 |

### Ducking

| field | value |
|---|---|
| vo_active_share | 0.931 |
| music_dB_while_vo | -36.46 |
| music_dB_in_vo_gaps | -35.32 |
| envelope_correlation_vo_vs_music | -0.055 |
| duck_depth_dB | 1.14 |
| note | duck_depth > +3 dB with negative correlation = audible ducking/pumping; near 0 = constant bed. On separated stems, VO bleed into the music stem biases depth toward 0 or negative [uncertain +/-2 dB]. |

### Tempo (BPM)

| beat_track | tempogram mean | half time | double time | beats | inter-beat std ms |
|---|---|---|---|---|---|
| 95.7 | 95.7 | 47.9 | 191.4 | 106 | 43.2 |

BPM per 10 s: 0s: 117.5, 10s: 95.7, 20s: 99.4, 30s: 136.0, 40s: 99.4, 50s: 95.7, 60s: 103.4

see bpm_per_10s (may be octave jumps of the estimator) [uncertain]. octave ambiguity (x2 / /2) is inherent; the pulse felt is the value nearest 80-160

### Key

| best | score | second | score | confidence |
|---|---|---|---|---|
| D minor | 0.835 | F major | 0.533 | ok |

Chroma profile: C 0.712, C# 0.443, D 1.0, D# 0.438, E 0.416, F 0.559, F# 0.373, G 0.491, G# 0.362, A 0.668, A# 0.571, B 0.361

### Timbre (energy shares)

| sub <60 Hz | bass 60-250 | low-mid 250-1k | mid 1-4k | high >4k | centroid Hz | percussive/harmonic | flatness |
|---|---|---|---|---|---|---|---|
| 0.242 | 0.426 | 0.213 | 0.11 | 0.009 | 1607.0 | 0.759 | 0.0044 |

instrument names cannot be measured from these numbers; instrumentation lines in the reports are [uncertain] unless stated otherwise

### Onsets

| field | value |
|---|---|
| n | 230 |
| per_s | 3.54 |
| strong_n | 46 |
| strong_per_10s | 7.09 |

### SFX candidates [heuristic]

| field | value |
|---|---|
| strong_onsets_off_16th_grid | 4 |
| per_10s | 0.62 |
| times_s | [6.5, 28.26, 37.62, 38.94] |
| tag | [heuristic] music and SFX share one stem; listen-check needed |

### Heuristic events [heuristic]

| field | value |
|---|---|
| low_impacts_n | 0 |
| low_impacts_s | [] |
| risers_end_s | [5.09, 46.7, 52.55, 54.98] |
| noise_bursts_whoosh_candidates_s | [] |
| breaks_start_dur_s | [] |
| silence_share_music_below_minus12dB_rel | 0.018 |
| tag | [heuristic] |

### Structure sections

| start s | end s | mean dB | onsets per s |
|---|---|---|---|
| 0.09 | 40.38 | -36.8 | 3.72 |
| 40.38 | 47.25 | -37.1 | 2.47 |
| 47.25 | 48.46 | -29.4 | 3.31 |
| 48.46 | 59.58 | -37.5 | 3.51 |
| 59.58 | 64.23 | -27.0 | 3.88 |
| 64.23 | 64.9 | -39.8 | 1.49 |

### Loop [heuristic]

| lag (beats) | similarity |
|---|---|
| 16 | 1.981 |
| 32 | 1.9 |
| 4 | 1.816 |
| 24 | 1.813 |
| 8 | 1.645 |
| 12 | 1.623 |

most likely loop: 16 beats = 10.03 s

### First 3 s

| field | value |
|---|---|
| music_dB_0-0.25s | -37.5 |
| music_dB_0.25-0.5s | -37.6 |
| music_dB_0.5-1s | -37.2 |
| music_dB_1-2s | -35.2 |
| music_dB_2-3s | -36.6 |
| music_median_dB_whole | -36.8 |
| first_music_onset_s | 0.07 |
| time_music_reaches_median_minus3dB_s | 0.023 |
| first_strong_onset_s | 2.136 |
| vo_first_sound_s | 0.11 |

### Sync lift table

+/-2 frames (0.067 s); lift = hit share / chance share (200 random time shifts); lift ~1 = no sync

| pair | n | within 2 f | chance | lift | median abs offset f |
|---|---|---|---|---|---|
| join_mid_to_beat | 20 | 0.25 | 0.208 | 1.2 | 4.4 |
| join_start_to_beat | 20 | 0.3 | 0.208 | 1.45 | 3.6 |
| join_mid_to_strong_onset | 20 | 0.25 | 0.094 | 2.66 | 23.6 |
| join_start_to_strong_onset | 20 | 0.2 | 0.102 | 1.96 | 26.4 |
| join_mid_to_any_onset | 20 | 0.55 | 0.46 | 1.19 | 1.9 |
| camera_event_to_strong_onset | 85 | 0.059 | 0.093 | 0.63 | 14.0 |
| camera_event_to_beat | 85 | 0.212 | 0.221 | 0.96 | 4.5 |
| object_event_to_strong_onset | 78 | 0.128 | 0.095 | 1.36 | 12.7 |
| caption_swap_to_beat | 175 | 0.217 | 0.216 | 1.0 | 4.4 |
| caption_swap_to_strong_onset | 175 | 0.109 | 0.096 | 1.13 | 11.8 |
| join_mid_to_sfx_candidate | 20 | 0.0 | 0.007 | 0.0 | 138.2 |
| join_mid_to_low_impact | - | - | - | - | - |

Per-second energy curves, beat times (106) and strong onset times (46) are in audio.json.

## 5. rea-video fields (walk-through, no field skipped)

Package: /root/work/out/14_VS1Z_Q-Klt8 (copied to rea-video/ beside this file). Pipeline: decompose --no-vlm (earlier), my image review of every shot (contact sheets, storyboard, audio.png, first and last frames), apply-review --by sonnet-agent --lang en. Before review rea-video said live action 95 % + 3D 5 %, confidence 0.494, because pixel statistics on a transcoded stream cannot tell rendered cartoons from footage; after review: see below.

### VIDEO.md front matter (every field)

| field | value in VIDEO.md | meaning | agree? |
|---|---|---|---|
| videomd | 1 | format version of the package | n/a (metadata) |
| name | 14-vs1z-q-klt8 | slug made from the file name | agree: file-name slug, not the video title |
| description | 'Made with (inferred): 3D render 98%, live action 2%' | one-line made-with mix by duration | partly agree: both main labels are rendered-cartoon labels, but the cg_3d / anim_2d split is a per-shot judgement of one style (flat 2D bean-head characters in painted 3D sets); I would call it one look, 3D-rendered world + 2D character cards |
| source.file / sha256 | 14_VS1Z_Q-Klt8.mp4 / 084b7cf770a79fd01bd01cace22185df41c7dc3221745740777876193eac50cf | input identity | agree (file name matches; sha256 not recomputed here) |
| source.duration | 64.833 | seconds | agree: 1945 frames / 30 fps = 64.833 s (audio file 64.900 s) |
| source.size / fps / aspect | 1080x1920 / 30.0 / '9:16' | format | agree (1080x1920, 30 fps, 9:16 from ffprobe in pacing.py) |
| shots | 22 | rea-video shot count | DISAGREE: verified count is 21 shots (20 joins). rea-video has 22; it has 21 cuts of which 17 match a verified join (within 0.3 s), 4 are not joins, and 3 verified joins are hidden inside its shots (see timeline section) |
| lang | en | report language | agree |
| made_mix |    cg_3d: 0.981;   live_action: 0.019;  | share of duration per production class | partly agree, see description; before my review it was live_action 95 % / cg_3d 5 % (pixel statistics on a YouTube transcode), which I reject: no live footage |
| confidence | 0.713 | overall confidence (was 0.494 before review) | agree it rose; it reflects my image review, not extra measurement |
| readers | tools, agent | who contributed (tools first, then my review) | agree |
| open_questions | 3 | count of open items | agree (listed below) |
| generator | rea-video 0.1.0 | tool and version | n/a |

### VIDEO.md body headings

| heading | value | my verdict |
|---|---|---|
| Verdict | Mixed production: 3D render 98% + live action 2%; overlays: styled text, text labels, subtitles (composited in code / an editor); real material used: live footage (1.2s); audio: voice + music 139.7BPM (to confirm, leaning stock library music) + 25 sound effects; packaging: styled text ×4, text labels ×132, 17 sound effects land on text / sticker pops | agree on 3D render / 2D animation; agree overlays are subtitles + text labels; the "styled text" and "title" overlays are mostly in-scene prop text (plaques, signs, forms) mis-read as overlays: disagree on those counts |
| Narrative | #01-02 grab attention → #03 set the scene → #04 add information → #05 turn → #06-07 set the scene → #08 show evidence → #09 turn → #10 set the mood → #11-12 turn → #13 set the mood → #14 set the scene → #15-17 turn → #18 set the mood → #19 deliver the conclusion → #20-21 add information → #22 deliver the conclusion | partly agree: the job labels follow the story (hook, explanation, escalation, evidence, turn at "Wait, practiced?", payoff); my own role labels are in review_answers.json. Because rea-video merged scenes, the steps are coarser than the real beats |
| Made with | 3D render 98%, live action 2% | see description |
| Remake | 21 3D render shots → 6 generation units, 6 Seedance 2.0 calls; live action 1 shot → 1 scene, 1 camera setup | agree that every shot is a generation / 3D job; unit grouping follows its merged shots, so a real remake should plan from the verified shot list instead |
| Real material to collect | (absent after review; before review: "9 shots (95%) live footage") | agree it is gone: there is no live footage to collect, everything is generated art |
| Next steps | run remake / AI shots / paid generation: ask first | agree; I did not run any paid or remake step (analysis only) |
| Open questions | Shot #14 (31.8–33.1s): Tools say live action, the image review says 3D render; on the AI / live-action axis the fusion follows the tools (eval-calibrated): chec… | No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ… | music source to confirm: most likely stock library music (60%); how to check is under “Sound” | agree these are the real unknowns: the music source (cannot be confirmed from audio alone), TTS versus human VO (not listened to by an AI reviewer; waveform inference only); for #14 shot 14 the fusion kept the tools' live-action label against my review - I disagree, the frame is the same cartoon hilltop camp as its neighbours |
| Map | list of package files with token sizes | agree; all files present and copied to rea-video/ |
| How to read | legend of the timeline keys (story, seen, act, camera, overlay, made~, material~, remake, flag) | agree; keys ending in ~ are inferences and are not evidence |

### video/timeline.md

Header keys: story, seen, act, camera, transition, overlay, made~, material~, remake, flag. Per-shot values below (rea-video value, then nearest verified join).

| shot | time s | rea-video transition | nearest verified join | made~ (after review) | flag |
|---|---|---|---|---|---|
| #01 | 0.0-0.9 | - | - | 3D render 70% · runner-up 2D animation 23% | - |
| #02 | 0.9-3.1 | - | none within 0.3 s (rea-video cut at 0.90 s is not a verified join) | 3D render 69% · runner-up 2D animation 24% | - |
| #03 | 3.1-3.4 | - | f93 len 0 (mid 3.07 s) | 3D render 69% · runner-up 2D animation 23% | - |
| #04 | 3.4-4.0 | dissolve 0.2 s | none within 0.3 s (rea-video cut at 3.40 s is not a verified join) | 3D render 69% · runner-up 2D animation 24% | - |
| #05 | 4.0-7.4 | wipe 0.6 s | none within 0.3 s (rea-video cut at 4.00 s is not a verified join) | 3D render 70% · runner-up 2D animation 23% | - |
| #06 | 7.4-13.5 | dissolve 0.5 s | f223 len 6 (mid 7.50 s) | 3D render 70% · runner-up 2D animation 24% | - |
| #07 | 13.5-17.8 | - | f404 len 8 (mid 13.57 s) | 3D render 68% · runner-up 2D animation 25% | - |
| #08 | 17.8-19.0 | dissolve 1.0 s | f534 len 7 (mid 17.88 s) | 3D render 63% · runner-up 2D animation 27% | - |
| #09 | 19.0-22.6 | jump | none within 0.3 s (rea-video cut at 19.00 s is not a verified join) | 3D render 70% · runner-up 2D animation 24% | - |
| #10 | 22.6-24.0 | dissolve | f675 len 6 (mid 22.57 s) | 3D render 72% · runner-up 2D animation 23% | - |
| #11 | 24.0-26.9 | dissolve 1.9 s | f721 len 6 (mid 24.10 s) | 3D render 71% · runner-up 2D animation 23% | - |
| #12 | 26.9-29.7 | - | f806 len 4 (mid 26.90 s) | 3D render 74% · runner-up 2D animation 22% | - |
| #13 | 29.7-31.8 | - | f890 len 7 (mid 29.75 s) | 3D render 76% · runner-up 2D animation 21% | - |
| #14 | 31.8-33.1 | dissolve 0.3 s | f952 len 7 (mid 31.82 s) | live action 72% · runner-up AI-generated video 14% | disputed |
| #15 | 33.1-37.2 | dissolve 0.4 s | f992 len 6 (mid 33.13 s) | 3D render 70% · runner-up 2D animation 23% | - |
| #16 | 37.2-40.5 | dissolve | f1116 len 5 (mid 37.25 s) | 3D render 75% · runner-up 2D animation 22% | - |
| #17 | 40.5-43.6 | dissolve 0.2 s | f1213 len 6 (mid 40.50 s) | 3D render 76% · runner-up 2D animation 21% | - |
| #18 | 43.6-46.1 | dissolve 0.2 s | f1308 len 6 (mid 43.67 s) | 3D render 74% · runner-up 2D animation 22% | - |
| #19 | 46.1-48.7 | - | f1380 len 7 (mid 46.08 s) | 3D render 69% · runner-up 2D animation 24% | - |
| #20 | 48.7-55.4 | zoom 1.7 s | f1454 len 10 (mid 48.60 s) | 3D render 74% · runner-up 2D animation 22% | - |
| #21 | 55.4-58.4 | zoom 0.9 s | f1666 len 6 (mid 55.60 s) | 3D render 78% · runner-up 2D animation 21% | - |
| #22 | 58.4-64.8 | - | f1750 len 6 (mid 58.40 s) | 3D render 67% · runner-up 2D animation 31% | - |

Verified joins with no rea-video cut within 0.3 s (hidden inside its shots): f161 len 0 (mid 5.33 s), f611 len 5 (mid 20.42 s), f1849 len 9 (mid 61.75 s).

Key by key: **story** = my role/point text (agree, mine); **seen** = my description (agree, mine); **act** = my performance note (agree; characters are drawn, so 'acting' means face-swap drawings and lip-flap); **camera smooth move** on every shot: agree it is always moving, but it is a virtual camera, not a gimbal; **transition**: rea-video labels 'zoom' and 'wipe' on some shots, those are camera moves around dissolves, every verified join is a dissolve (or a hard cut / push-through where listed in the join table), and its durations (for example 1.0 s, 1.8 s, 2.8 s) are longer than the measured blends; **overlay** lists subtitle / text / title / styled text: subtitle = the word-by-word captions (agree), text/title/styled = mostly in-scene prop text (disagree); **made~** now cartoon labels (agree); **material~** 'rendered by the creator' (agree); **remake** AI generation / 3D render (agree); **flag** 'to confirm' only where a single reader decided (agree).

### video/content.md

- **Narrative line** table (time, shots, job, what it says): agree, taken from my review; step boundaries follow rea-video shots.
- **Script** table (time, who, line, delivery): lines come from local speech recognition and contain errors (for example 'B's twitch' for 'Bodies twitch', 'Bgest army' for 'biggest army', 'cityja' for 'city, jar'); disagree on wording, use the word-time TSV for exact words. 'who' = narration (agree, single off-screen narrator). 'delivery' words per second (3.4-4.4) are consistent with pacing.py narration words per s 3.65 (agree).

### video/cast.md

Cast table (id, name, kind, look, role, voice, shots), Scenes table (scene, where, when, set/light, shots) and Props list: all filled by my review (agree, they are my entries). Before review the file only said no cast was extracted.

### video/sound.md

| field | value in sound.md | my verdict |
|---|---|---|
| loudness line | -16.8 dBFS, peak -2.5 dBFS; sound runs across cuts, laid in post as one bed (background changes 7.3dB at cuts vs 7.6dB within shots) | dBFS peak/average; audio.py gives K-weighted LUFS: mix -14.1 LUFS, VO -14.29, music -28.58; agree they are different scales, use audio.py numbers |
| Sources line | Video type: voice-over / talking head + music → voice: TTS voice-over; music: stock library music (leaning, to confirm); SFX: added in post from an SFX library / editor (leaning, to confirm) | agree with the framing: VO + music bed + SFX added in post; the voice-source guess changed from human to TTS after my review changed the video type; neither is verified (nobody listened) [uncertain] |
| Voice: share of duration, pitch | 64% of the duration; pitch about 201.4Hz (female-leaning) | share is rea-video voice-activity; audio.py ducking.vo_active_share = 0.931 (agree within a few points) |
| Voice: source (TTS / human / native) | TTS voice-over (TTS voice-over 64%, human recording 27%, native dialogue from the AI video model 9%) | [uncertain] a waveform-only inference; I cannot confirm TTS vs human from the numbers |
| Voice: remake / lines | record or TTS; lines are in content.md | agree |
| Music: tempo / key / presence / sections / ending | 139.7 BPM (or 69.8/279.3); key F major (confidence 0.766); 26% of the duration (8.5–58.5s); section changes at 4.5s, 8.5s, 15.5s, 27.0s, 31.0s, 36.0s, 40.0s, 52.5s; ending: ends_early | DISAGREE with audio.py: BPM 95.7 (beat_track), key D minor (0.835); 152 and 139.7 are not octave multiples of the audio.py values (ratio 1.46), so the pulse reading is [uncertain] either way. Section times differ too (audio.py structure_sections in the audio chapter) |
| Music: cuts vs beat | 0% of cuts land on a beat (chance: about 9%) | agree: audio.py sync lift for join-to-beat is 1.45 (start) and 1.2 (mid), about 1 = no beat sync |
| Music: source | stock library 60% / AI 20% / well-known 20% | [uncertain]; prior only, no tag or song-ID run (not allowed to upload anything). Describe by attributes: see audio chapter |
| Sound effects table | 25 hits, 11 distinct sounds (F1...), each with type (ding/pop/click), times, and the text pop it lands on | partly agree: most hits sit on caption/label pops, but they come from the separated music+SFX stem, so music onsets can be counted as hits [heuristic]; audio.py lists only 4 strong off-grid onsets as SFX candidates |
| Separated stems line | original.wav, vocals.wav, music.wav (+ effects.wav) | agree; the music stem still contains SFX and ambience; audio.py stems used as given |

### video/rhythm.md

Header (30 fps; @number = frame from 0) and the section 'Key frames per shot' (first frame of each rea-video shot, then 'change' frames about every 0.5 s). Agree the timing is frame-accurate where it names shot starts, but those starts are only 21 of the 20 verified joins, and 'change' marks are a 0.5 s sampler, not editing events. Use the join table above for rhythm.

### video/look.md

| field | value | my verdict |
|---|---|---|
| Visual style | my one-line style | agree (mine) |
| Framing | shot size medium close-up 100%; subject is the in-focus region (no face; shot size is an estimate) | weak: measured on the in-focus region of a drawn frame; shot size labels do not apply to cartoon cards; no faces were detected by rea-video except two shots |
| Camera | moving camera (gimbal / handheld pan) 100%; typical move push-in | partly agree: the camera is a virtual camera that moves in every shot (pacing.py camera_moving_share 0.741 of frames above the speed threshold), not a gimbal or handheld |
| Lighting | coloured ambient light (RGB lights / neon). Key light frame left, three-quarter front, from above (ceiling light / street lamp / high source); lighting ratio about 1.4:1 (0.4 stops); unclear; colour t | disagree as a lighting plan: painted/rendered light; the note says it is for generation prompts only |
| Grade | natural (close to the original colours); normal saturation, normal contrast, lifted blacks (greyish shadows), overall neutral | partly agree: saturation is high, overall tone swaps warm/cold per scene |
| Editing | 19.4 cuts per minute, 1.23s average live-action shot; 1 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 98% | DISAGREE on numbers: verified 20 joins in 64.8 s, 19.43 shots per minute, ASL 3.087 s (pacing.py), rea-video counts fewer shots |
| Format (before review) | handheld product shots (unboxing / selling / POV) | disagree, a cartoon explainer; line removed after review |
| Per-item table (aspect / item / verdict / source) | measured vs agent review rows | agree with the agent-review rows (mine); measured rows are weak for rendered art |
| Note (measurement caveat) | platform transcode crushes shadows | agree |

### video/packaging.md

| field | value | my verdict |
|---|---|---|
| styled text | ×4: "口", "LB", "Z", "U" | DISAGREE: these are OCR reads of in-scene props (plaque, shop sign, gravestone text) or junk glyphs, not designed overlay text |
| text label | ×132 (2 of them follow an object) | partly agree: the word-by-word captions are the one real overlay; pacing.py counts 175 caption swaps, 2.7 per s, dwell mean 0.37 s |
| SFX hits on | text label in ×14, styled text in ×3, cut ×1 | [uncertain] depends on the stem split |
| Exports | packaging/overlays.ass, packaging/timeline.json | agree they exist (not copied here, large) |
| text timeline (120 rows) | Time / Kind / Text / Style / In-out / SFX per text event | agree for caption rows (white text, black outline, line height about 5 %, hard in/out); OCR misreads such as "upina", "thed ies" are noise |
| Remake line | burn with overlays.ass or rebuild in an editor | agree |

### video/remake.md

| field | value | my verdict |
|---|---|---|
| Step by step (9 steps) | write content / collect material / AI shots / voice / edit / subtitles / music / SFX / assemble | agree as a generic plan; step 5 transition count is rea-video's, use the verified joins |
| Generation units table | G1 shots #1–#6 0.0–13.5s (13.5s) ; G2 shots #7–#11 13.5–26.9s (13.4s) ; G3 shots #12, #13 26.9–31.8s (5.0s) ; G4 shots #15–#18 33.1–46.1s (13.0s) ; G5 shots #19–#21 46.1–58.4s (12.3s) ; G6 shots #22 58.4–64.8s (6.4s) | partly agree: units follow merged shots; plan around the verified shot list |
| per-unit Inputs table + draft prompt | text prompt + reference video; draft prompt is the review video_prompt per shot | agree these are my prompts (cartoon, no negative sentences); not run (paid) |
| Acting and emotion | per-shot performance lines | agree (mine) |
| Shooting scenes / Real material (shot 14 only) | 1 live-action shot (31.8-33.1 s) | DISAGREE: shot 14 is a cartoon shot; the tools' live-action label was kept by the fusion |

### video/shots/NN.md (every shot file)

Each file has front matter (shot, time, camera, overlays, inferred.made / p / alternatives / decided_by / real_material, flags, transition_in, keyframes, frames, tokens) and body sections: title line, **Visible on screen** (Picture, Acting, Camera / lighting, Text on objects, Text tracks, [sonnet-agent review] evidence lines, split suggestion), **How it was made, as inferred by the tools** (Inference, Material, Basis), **Remake**. Values per shot:

| shot | time s | inferred.made | p | alternatives | decided_by | real_material | flags | transition_in | first text tracks |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 0.00-0.90 | cg_3d | 0.698 | anim_2d 0.2327, ai_video 0.148 | agent | false | none | - | subtitle/bottom: puta / bronze |
| 02 | 0.90-3.10 | cg_3d | 0.688 | anim_2d 0.2372, ai_video 0.1511 | agent | false | none | - | subtitle/bottom: adragon's / a dragon's / and / the emper |
| 03 | 3.10-3.40 | cg_3d | 0.686 | anim_2d 0.2347, ai_video 0.1604 | agent | false | none | - | text/bottom: the emperor,; text/middle: N |
| 04 | 3.40-4.00 | cg_3d | 0.688 | anim_2d 0.2376, ai_video 0.15 | agent | false | none | dissolve 3.33-3.57 s | text/bottom: this ever; text/middle: 00 |
| 05 | 4.00-7.40 | cg_3d | 0.704 | anim_2d 0.2345, ai_video 0.136 | agent | false | none | wipe 3.67-4.23 s | subtitle/bottom: out / run. / The whole court / burst; text/middle: 二 |
| 06 | 7.40-13.50 | cg_3d | 0.7 | anim_2d 0.2361, ai_video 0.1377 | agent | false | none | dissolve 7.23-7.70 s | subtitle/bottom: there / eight / dragons / around |
| 07 | 13.50-17.80 | cg_3d | 0.675 | anim_2d 0.2493, ai_video 0.1436 | agent | false | none | - | subtitle/bottom: the emperor / biggest / army / in the wo; text/bottom: X |
| 08 | 17.80-19.00 | cg_3d | 0.63 | anim_2d 0.2689, ai_video 0.1651 | agent | false | none | dissolve 17.30-18.33 s | subtitle/bottom: later, / a ball |
| 09 | 19.00-22.60 | cg_3d | 0.702 | anim_2d 0.2359, ai_video 0.1363 | agent | false | none | - | subtitle/bottom: but / nothing / happened. / ripple; text/middle: 00 |
| 10 | 22.60-24.00 | cg_3d | 0.724 | anim_2d 0.2262, ai_video 0.1281 | agent | false | none | dissolve 22.60-22.60 s | subtitle/bottom: even / harder. / The Emperor; text/middle: LB |
| 11 | 24.00-26.90 | cg_3d | 0.712 | anim_2d 0.2295, ai_video 0.1372 | agent | false | none | dissolve 23.10-24.97 s | subtitle/bottom: called / the world's / expensive / and; text/middle: X |
| 12 | 26.90-29.70 | cg_3d | 0.744 | anim_2d 0.2247, ai_video 0.1139 | agent | false | none | - | subtitle/bottom: the / outof / the city / jar |
| 13 | 29.70-31.80 | cg_3d | 0.76 | anim_2d 0.2108, ai_video 0.1207 | agent | false | none | - | subtitle/bottom: dragged it / ousstide / the walls / and |
| 14 | 31.80-33.10 | live_action | 0.723 | ai_video 0.1412, cg_3d 0.0456 | agent | true | none | dissolve 31.70-32.03 s | subtitle/bottom: there / Then / one; text/middle: Z |
| 15 | 33.10-37.20 | cg_3d | 0.705 | anim_2d 0.2322, ai_video 0.1402 | agent | false | none | dissolve 32.87-33.23 s | subtitle/bottom: night, / a ball / then / another.; text/middle: Z |
| 16 | 37.20-40.50 | cg_3d | 0.748 | anim_2d 0.224, ai_video 0.1103 | agent | false | none | dissolve 37.17-37.17 s | subtitle/bottom: city / screaming / everyone / et out'.; text/bottom: U |
| 17 | 40.50-43.60 | cg_3d | 0.762 | anim_2d 0.2125, ai_video 0.1197 | agent | false | none | dissolve 40.40-40.57 s | subtitle/bottom: Hey, / the toy / guy. / your frogs |
| 18 | 43.60-46.10 | cg_3d | 0.738 | anim_2d 0.2196, ai_video 0.1327 | agent | false | none | dissolve 43.53-43.73 s | subtitle/bottom: him all / the way / back up / The next m |
| 19 | 46.10-48.70 | cg_3d | 0.686 | anim_2d 0.2407, ai_video 0.1455 | agent | false | none | - | subtitle/bottom: the palace / was a / pile of / rubble; subtitle/middle: 0 / D |
| 20 | 48.70-55.40 | cg_3d | 0.741 | anim_2d 0.221, ai_video 0.1189 | agent | false | none | zoom 47.77-49.47 s | subtitle/bottom: thejar / a heavy / pendulum / a rod; text/middle: 00 |
| 21 | 55.40-58.40 | cg_3d | 0.775 | anim_2d 0.2069, ai_video 0.1123 | agent | false | none | zoom 54.83-55.70 s | subtitle/bottom: snapped / dragons / open / and the |
| 22 | 58.40-64.80 | cg_3d | 0.667 | anim_2d 0.3088, ai_video 0.1527 | agent | false | none | - | subtitle/bottom: ball / a nudge / far / All; subtitle/middle: 1 / 一 |

Verdict on shot files: **made / p / alternatives / decided_by**: agree with the final labels (cartoon 3D/2D) except where the fusion kept the tools' label; **real_material false** agree; **transition_in** types and times: see the timeline verdict (some 'zoom'/'wipe'/'jump_cut' are not joins); **keyframes** agree as a sampler only; **Text tracks** mix captions with OCR of prop text (partly agree); **[sonnet-agent review] lines** and **Remake** prompts are mine (agree); **Basis** lines (noise sigma, temporal noise, 24 fps duplicate test) measure the YouTube-transcoded stream and are not valid evidence of live action here (disagree with the earlier tool conclusion); the 30 fps native / no pulldown line is reliable and consistent with a rendered video.
