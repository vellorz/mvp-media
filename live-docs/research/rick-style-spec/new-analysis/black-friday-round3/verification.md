# Verification: BF_round3_small (our own short, 1752 f, 540x960 source, px scaled to 1920 H)

Sampled shots (seed 20261119+16): **4, 13**. Joins used: shot 4 = joins 3 and 4 (csv 427/7, 521/9); shot 13 = joins 12 and 13 (csv 1211/9, 1353/8). Joins file = BF_round3_small.true.csv. Source video is 540x960, so all pixel measures are 540-scale values x2 and are +/-2 px.

**Overall 40/41 agree (97.6%)**. A: 14/14; B: 18/18; C: 8/9

Per-shot design fields were not recorded for this video: shown as "not recorded", not counted; the remeasured values are listed for later comparison.

## Part A: shot sample

| shot | field | recorded | remeasured | tolerance | agree | note |
|---|---|---|---|---|---|---|
| 4 | join3.first_blended_frame | 427 | 428 | +/-2 f | True | start: frame 427 weight 0.061 vs clean 426 but visually identical to 426 (same caption "game."), attributed to camera drift; first visible ghost + caption swap at 428; end: weights 433 0.785, 434 0.863, 435 0.893 (ref frame 436 contaminated by fast camera move), so blend end 433-435; length 7 chosen, range 6-8 [uncertain]. Strip /root/work/zoom/verify/m1.jpg |
| 4 | join3.blend_len_f | 7 | 7 | +/-2 f | True |  |
| 4 | join3.type | dissolve (len>3) | dissolve (ghosted blend) | hard vs blended | True |  |
| 4 | join4.first_blended_frame | 521 | 522 | +/-2 f | True | weights (A=520,B=530): 521 0.026, 522 0.129 ... 528 0.891, 529 0.977, 530 0.998 -> blended 522-528 (0.03-0.97). Strip m2.jpg |
| 4 | join4.blend_len_f | 9 | 7 | +/-2 f | True |  |
| 4 | join4.type | dissolve (len>3) | dissolve (ghosted blend) | hard vs blended | True |  |
| 13 | join12.first_blended_frame | 1211 | 1212 | +/-2 f | True | weights (A=1209,B=1222): 1211 0.038, 1212 0.116 ... 1218 0.887, 1219 0.969, 1220 0.995. 1211 is marginal (0.038, visually clean, caption unchanged) so blended 1212-1219 = 8 (9 if 1211 counted). Strip m3.jpg |
| 13 | join12.blend_len_f | 9 | 8 | +/-2 f | True |  |
| 13 | join12.type | dissolve (len>3) | dissolve (ghosted blend) | hard vs blended | True |  |
| 13 | join13.first_blended_frame | 1353 | 1354 | +/-2 f | True | dissolve between two ledger pages with different text layout (doubled text visible 1355-1360, caption swap to "So now," at 1354); linear weight fit unusable because of continuous camera push; visual estimate first blended 1354, last 1360 [uncertain +/-1]. Strip m4.jpg |
| 13 | join13.blend_len_f | 8 | 7 | +/-2 f | True |  |
| 13 | join13.type | dissolve (len>3) | dissolve (ghosted blend) | hard vs blended | True |  |
| 4 | duration_f | 95.0 | 94.0 | +/-3 f | True | recorded from csv midpoints: (427-1+3.5)=429.5 to (521-1+4.5)=524.5; mine from my boundaries 430.5 to 524.5 |
| 13 | duration_f | 141.5 | 141.5 | +/-3 f | True | recorded: 1214.5 to 1356.0; mine: 1215.0 to 1356.5 |
| 4 | caption_cap_height_px@1920 (frame 477) | not recorded | 56 | +/-4 px | None | ascender h/t/d white fill 28 px tall at 540x960 source, x2 to 1920 H; vertical luma scan >225 at 3 columns; source is only 540 px wide so +/-2 px |
| 4 | caption_baseline_%H | not recorded | 71.7 | +/-0.6 | None | bottom of white fill row 687 -> (687+1)/960 |
| 4 | caption_word_count | not recorded | 2 | exact | None |  |
| 4 | caption_text | not recorded | the streets, | - | None |  |
| 4 | largest_head_width_%W | not recorded | 12.9-13.0 outer / 11.7 fill [uncertain, 540 px source blurred] | +/-3 pts | None |  |
| 4 | head_outline_px | not recorded | 6 px @1920 (3 px @540: rows 155,157,159 = 5,3,3, median 3) [uncertain] | +/-3 px | None |  |
| 4 | mean_luma_0-1 | not recorded | 0.568 | +/-0.03 | None | PIL L (Rec.601) mean of mid-shot frame incl. caption |
| 4 | camera_moves | not recorded | (a) 4 fast (>2 px/f) (b) 4 (3-4 depending on whether the 448-489 dive is split at 476) [uncertain] | +/-1 | None | LK features + RANSAC similarity, median displacement of grid points, per frame, 540 w, clean frames only |
| 4 | camera_static_gt45f | not recorded | no: background displacement min 0.7 px/f for 2 frames only | - | None |  |
| 13 | caption_cap_height_px@1920 (frame 1285) | not recorded | 56 | +/-4 px | None | ascender h/t/d white fill 28 px tall at 540x960 source, x2 to 1920 H; vertical luma scan >225 at 3 columns; source is only 540 px wide so +/-2 px |
| 13 | caption_baseline_%H | not recorded | 71.7 | +/-0.6 | None | bottom of white fill row 687 -> (687+1)/960 |
| 13 | caption_word_count | not recorded | 2 | exact | None |  |
| 13 | caption_text | not recorded | red when | - | None |  |
| 13 | largest_head_width_%W | not recorded | no character head (only a red arm and hand/pencil) | +/-3 pts | None |  |
| 13 | head_outline_px | not recorded | not applicable (no head); hand outline ~4 px @540 (info only) | +/-3 px | None |  |
| 13 | mean_luma_0-1 | not recorded | 0.435 | +/-0.03 | None | PIL L (Rec.601) mean of mid-shot frame incl. caption |
| 13 | camera_moves | not recorded | (a) 3 fast (peaks 2.7, 7.6, 5.0 px/f at 540 w) (b) 3 | +/-1 | None | LK features + RANSAC similarity, median displacement of grid points, per frame, 540 w, clean frames only |
| 13 | camera_static_gt45f | not recorded | no: no run below 0.3 px/f longer than 1 frame | - | None |  |

## Part B: pacing

| shot | field | recorded | remeasured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | n_shots | 16 | 16 | exact | True |  |
|  | asl_s | 3.65 | 3.65 | +/-0.02 | True |  |
|  | median_s | 3.642 | 3.6417 | +/-0.02 | True |  |
|  | min_s | 1.45 | 1.45 | +/-0.02 | True |  |
|  | max_s | 6.367 | 6.3667 | +/-0.02 | True |  |
|  | p10_s | 2.225 | 2.225 | +/-0.02 | True |  |
|  | p90_s | 5.142 | 5.1417 | +/-0.02 | True |  |
|  | shots_per_min | 16.44 | 16.4384 | +/-0.02 | True |  |
|  | share_lt1 | 0.0 | 0.0 | +/-0.02 | True |  |
|  | share_lt2 | 0.062 | 0.0625 | +/-0.02 | True |  |
|  | share_gt4 | 0.5 | 0.5 | +/-0.02 | True |  |
|  | joins_per_10s | 2.57 | 2.5685 | +/-0.02 | True |  |
|  | joins_len<=3 | 1 | 1 | exact | True | pacing.json fast_or_hard |
|  | joins_len>3 | 14 | 14 | exact | True | pacing.json dissolves |
|  | median_len_of_joins_len>3_f | 8.0 | 8.0 | +/-0.02 | True |  |
|  | words | 198 | 198 | exact | True |  |
|  | words_per_s | 3.42 | 3.4179 | +/-0.02 | True |  |
|  | s_from_last_word_start_to_end | 0.92 | 0.92 | +/-0.02 | True |  |

## Part C: music/audio

| shot | field | recorded | remeasured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | mix_I_LUFS | -14.3 | -14.3 | +/-0.5 | True | ffmpeg ebur128 original.wav |
|  | mix_LRA_LU | 2.3 | 2.3 | +/-0.5 | True |  |
|  | mix_true_peak_dBTP | -3.4 | -3.4 | +/-0.5 | True | ebur128 peak=true |
|  | vo_stem_I_LUFS | -14.38 | -14.3 | +/-0.5 | True |  |
|  | music_stem_I_LUFS | -32.97 | -32.9 | +/-0.5 | True |  |
|  | music_to_vo_gap_dB (VO minus music, integrated) | 18.59 | 18.6 | +/-1.0 | True | -14.3 - (-32.9) = 18.6 (displayed with 0.1 LU rounding) |
|  | tempo_bpm | 117.5 | beat_track 123.05; feature.tempo hop512 117.45; hop256 120.19 | >=2 of 3 within 2% of 117.5 (115.15-119.85) | False | only hop512 within 2% (hop256 is +2.3%, beat_track +4.7%) so strict rule = disagree. But the beat times returned by beat_track have median inter-beat 117.45 BPM (the 123.05 is the frame-quantised summary value; start_bpm 100/120/140 all give the same), and the analyst beats_s are spaced ~0.511 s = 117.4 BPM. I believe 117.5 is right [uncertain +/-3 BPM]; no octave issue. |
|  | key | F major | chroma_stft+KS: F major 0.688 (2nd D minor 0.675, 3rd C major 0.639) | exact | True | chroma_cens gives C major 0.681 vs F major 0.549, so key is estimator-dependent; F major/D minor/C major are all diatonic-neighbour answers [uncertain]. Counted agree on the chroma_stft result. |
|  | music_level_range_dB (3 s windows) | 5.65 | 5.5 | +/-3.0 | True | ffmpeg ebur128 short-term S (3 s) max -29.8, min -35.3 (first 5 samples skipped); RMS 3 s windows hop 1 s gives 4.3 dB |

## Disagreements

1. **tempo_bpm** (Part C). Recorded 117.5; remeasured librosa beat_track 123.05, feature.tempo hop 512 117.45, hop 256 120.19. Only one of three is within 2%, so by the strict rule this is a disagreement. Evidence: `librosa.beat.beat_track` beat times have median inter-beat interval 117.45 BPM for start_bpm 100, 120 and 140 (the 123.05 figure is the reported frame-grid value); analyst beats_s spacing about 0.511 s = 117.4 BPM. I believe the analyst (117.5, about +/-3 BPM); the disagreement comes from estimator spread, not an octave error.

## Notes on uncertainty

- Shot 4 left boundary (join 3): first ghost at 428 (frame 427 weight 0.061 attributed to camera drift); end 433-435; length 6-8 [uncertain]. Within tolerance of the csv (427/7) either way.
- Join 13 is a dissolve between two ledger pages under a continuous camera push; weight fit not usable, visual estimate 1354..1360 [uncertain +/-1].
- Key: chroma_stft says F major (agrees), chroma_cens says C major; estimator-dependent.
- Camera-move counts for shot 4 come from a similarity-model fit on a very fast dive (up to 57 px/f at 540 w) and may be inflated by tracking error [uncertain].

Scratch/evidence: /root/work/zoom/verify/ (m1.jpg..m4.jpg boundary strips, BF_477.png and BF_1285.png mid frames upscaled from 540x960, bw2.py weight fit, shot4_d.npy / shot13_d.npy camera displacement, partB.json).