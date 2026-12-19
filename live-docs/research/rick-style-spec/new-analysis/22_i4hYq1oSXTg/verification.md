# Verification: 22_i4hYq1oSXTg

Sampled shots (random.Random(20261119+19), 10%, min 2): **12, 18** (of 19). Shot 12 = f1355-1407 (analyst S4, "packed shoulder to shoulder, close"); shot 18 = f1912-1964 (analyst shot D, rockets on the army). Mid-shot full-res frames: 1382 and 1939 (my ffmpeg -ss 64.5667 landed on f1939; correlation-verified).

**Overall: 55/57 agree = 96.5 %.** Part A 28/30, Part B 17/17, Part C 10/10. (agree = n/a rows are not counted.)

## Part A: shot sample

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
| 12 | in_boundary_first_blended_frame | 1353 | 1352 | +/-2 f | YES | tiles j11_1..3.jpg: faint at 1352, clear at 1353, ghost gone ~1357 |
| 12 | in_blend_len_f | 7 | 6 | +/-2 f | YES | blend-weight fit (j11 fit): .09@1352 .17 .27 .41 .55 .69 .78@1358 then camera-drift plateau |
| 12 | in_type | dissolve | dissolve | match | YES |  |
| 12 | out_boundary_first_blended_frame | 1405 | 1405 | +/-2 f | YES | tiles j12_1..2.jpg |
| 12 | out_blend_len_f | 6 | 6 | +/-2 f | YES | 1405..1410 |
| 12 | out_type | dissolve | dissolve | match | YES |  |
| 12 | duration_f | 51.5 | 53 | +/-3 f | YES | mine: mids 1354.0 -> 1407.0 = 53 f; with analyst blends 51.5 |
| 12 | caption_cap_height_px | 54 | 53 | +/-4 px | YES | recorded value is the video-wide caption system value (ascender/cap 54 px, later logs 53); mine: ascender top 1323 to baseline 1375 on "shoulder," (no capital in word), white fill only, frame 1382 full-res |
| 12 | caption_baseline_pct_H | 71.7 | 71.6 | +/-0.6 %H | YES | baseline row 1375 of 1920 (video-wide recorded) |
| 12 | caption_word_count | 1 | 1 | exact | YES |  |
| 12 | caption_text | shoulder, | shoulder, | exact | YES | caption on 1380-1393 in shots_master |
| 12 | head_width_pct_W | 3.5 | 10.0 | +/-3 pts | **NO** | largest head = front-row soldier, helmet+head ~104-111 px wide at x~255-366 (y~1000-1150) in full-res frame 1382 (see head12.png); analyst value 3.5 matches the distant crowd, not the largest head |
| 12 | head_outline_px | None | 3.3 | +/-3 px | n/a | not recorded (analyst outline_px null); mine ~3.3 px black stroke on the face edge |
| 12 | mean_luma | 0.399 | 0.4 | +/-0.03 | YES | recorded at f1380 (0.399); mine f1382 full-res png Rec.709 on RGB = 0.400 |
| 12 | camera_moves | 1 | 1 | +/-1 | YES | LK optical flow + RANSAC: steady lateral truck ~ -12 px/f (@1080) through the whole shot, no ease or stop |
| 12 | camera_static_gt45f | False | False | match | YES | longest static run 0 f recorded; mine none |
| 18 | in_boundary_first_blended_frame | 1908 | 1908 | +/-2 f | YES | tiles j17_1..3.jpg |
| 18 | in_blend_len_f | 8 | 10 | +/-2 f | YES | soft-shouldered dissolve; fit w .17@1908 -> .89@1917 (borderline: diff exactly 2) |
| 18 | in_type | dissolve | dissolve | match | YES |  |
| 18 | out_boundary_first_blended_frame | 1961 | 1960 | +/-2 f | YES | tiles j18_1..4, j18b_1.jpg; haze visible from 65.301 s (f1960), wall/character ghost from f1962 |
| 18 | out_blend_len_f | 7 | 10 | +/-2 f | **NO** | ghost of the old fireball/parapet and the incoming wall+character are still visible to about f1969-1970; foreground-region weight fit .16@1963 .38@1965 .63@1967 .80@1969 .88@1971. Analyst ends the blend at 1967 (clean 1968). Mine 10 f (1960-1969); difference 3 f |
| 18 | out_type | dissolve | dissolve | match | YES |  |
| 18 | duration_f | 52.5 | 52 | +/-3 f | YES | mine mids 1912.0 -> 1964.0; analyst dur_s 1.75 |
| 18 | caption_cap_height_px | 53 | 53 | +/-4 px | YES | capital N of "Not a" (f1955 full-res) and ascender of "tight." (f1939) both 53 px (1323-1375), white fill |
| 18 | caption_baseline_pct_H | 71.7 | 71.6 | +/-0.6 %H | YES | baseline row 1375 |
| 18 | caption_word_count | 1 | 1 | exact | YES | mid-shot frame 1939 |
| 18 | caption_text | tight. | tight. | exact | YES | shots_master caption 1939-1950 |
| 18 | head_width_pct_W | no character | no character | match | YES | no character anywhere in the clean part of the shot (explosion, army specks only) |
| 18 | head_outline_px | None | None | n/a | n/a | not recorded / not applicable |
| 18 | mean_luma | 0.463 | 0.473 | +/-0.03 | YES | compared at the analyst frame f1930 (0.463); mine same frame 0.473 full-res png. Mid-shot f1939 = 0.525 (analyst gives f1950 0.562, mine 0.560) |
| 18 | camera_moves | 3 | 2 | +/-1 | YES | flow: decaying move to f1930, then tilt/zoom ramp 1931-1944, bump 1946-1951; explosion growth contaminates the estimate after ~1940 (2-3) |
| 18 | camera_static_gt45f | False | False | match | YES | longest static run 2 f recorded; mine none |

## Part B: pacing (own script, joins.verified.csv only)

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | n_shots | 19 | 19 | exact | YES |  |
|  | ASL_s | 3.518 | 3.5175 | +/-0.02 | YES |  |
|  | median_s | 1.95 | 1.95 | +/-0.02 | YES |  |
|  | min_s | 1.2 | 1.2 | +/-0.02 | YES |  |
|  | max_s | 14.717 | 14.7167 | +/-0.02 | YES |  |
|  | P10_s | 1.344 | 1.3433 | +/-0.02 | YES |  |
|  | P90_s | 7.786 | 7.7867 | +/-0.02 | YES |  |
|  | shots_per_min | 17.06 | 17.0574 | +/-0.02 | YES |  |
|  | share_lt1 | 0.0 | 0.0 | +/-0.02 | YES |  |
|  | share_lt2 | 0.526 | 0.5263 | +/-0.02 | YES |  |
|  | share_gt4 | 0.263 | 0.2632 | +/-0.02 | YES |  |
|  | joins_per_10s | 2.69 | 2.6933 | +/-0.02 | YES |  |
|  | joins_len_le3 | 0 | 0 | exact | YES |  |
|  | joins_len_gt3 | 18 | 18 | exact | YES |  |
|  | median_len_joins_gt3_f | 7.0 | 7.0 | +/-0.02 | YES |  |
|  | words_per_s | 3.59 | 3.5859 | +/-0.02 | YES |  |
|  | s_last_word_start_to_end | 0.633 | 0.6333 | +/-0.02 | YES |  |

## Part C: music/loudness (own commands)

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | mix_I_LUFS | -14.1 | -14.1 | +/-0.5 | YES |  |
|  | mix_LRA_LU | 2.9 | 2.9 | +/-0.5 | YES |  |
|  | mix_true_peak_dBTP | -2.0 | -2.0 | +/-0.5 | YES |  |
|  | vocals_I_LUFS | -14.43 | -14.4 | +/-0.5 | YES |  |
|  | music_I_LUFS | -27.55 | -27.5 | +/-0.5 | YES |  |
|  | music_to_vo_gap_dB_by_integrated | 13.12 | 13.1 | +/-1.0 | YES | -14.4 - (-27.5) |
|  | tempo_bpm_beat_track | 112.3 | 112.35 | 2 % | YES | librosa.beat.beat_track on music.wav, sr 22050 |
|  | tempo_bpm_feature_tempo_hop256 | 112.3 | 112.35 | 2 % | YES | librosa.feature.tempo hop 256 (hop 512 also 112.35); compared with recorded bpm_tempogram_mean 112.3 |
|  | key | D minor | D minor | exact | YES | chroma_stft + Krumhansl-Schmuckler: D minor r=.741, A minor .668, F major .617 |
|  | music_level_range_dB | 13.56 | 12.49 | +/-3 dB | YES | RMS dBFS over 3 s windows, 0.5 s hop, music.wav (recorded used a different window method) |

## Disagreements and evidence

1. **Shot 12 head_width_pct_W: recorded 3.5, mine ~10.0 (diff 6.5 pts).** Evidence: full-res frame /root/work/zoom/verify/22_i4hYq1oSXTg_1382.png and 3x crop /root/work/zoom/verify/head12.png; the front-row soldier head (helmet to chin) spans x~255-366 = 104-111 px = 9.6-10.3 % of 1080. Row-1000 luma scan shows helmet outline at x=254-255 and x=364-366. The question asks for the LARGEST character head; 3.5 % is the size of the distant crowd heads (analyst log says "Soldiers ~3-4 % W heads; faces too small to track [uncertain]"). I believe my value is right, since the largest heads are clearly visible in the frame.
2. **Shot 18 out-blend length: recorded 7 f (1961-1967), mine 10 f (1960-1969) (diff 3 f).** Evidence: tile strips /root/work/zoom/verify/j18_1.jpg ... j18_4.jpg, j18b_1.jpg (frames 1945-1971, 1/30 s steps) show the old fireball/parapet ghost and the incoming wall+character ghost still present at f1967-1969 (character ghost at 65.368-65.600 s); foreground-region projection weights (bottom-left 270x160 px) go .16@1963, .38@1965, .63@1967, .80@1969, .88@1971, so w is only 0.63 at the analyst end frame 1967. Caveat: camera motion inflates the fit residual (30-40) and the fireball is position-matched across the cut, so the exact end is uncertain (+/-1 f); even so 1967 looks too early. I lean to my value, but the analyst may have counted only the core of the soft-shoulder curve. Start frame agrees (1960 vs 1961).

## Notes on near-misses (counted as agree)

- Shot 18 in-blend length: 8 vs 10, exactly at the tolerance edge; same soft-shoulder-tail effect (fit .17@1908 ... .89@1917).
- Shot 12 cap height: no capital letter in "shoulder,", so I used the ascender (53 px, same as the capital N measured in "Not a" at f1955); recorded 54 is a video-wide caption value.
- Analyst frame-log shot table gives shot 18 "45 f" (clean frames only); the comparable mid-to-mid duration is in shots_master dur_s 1.75 (52.5 f), which is what I compared.
- Part C: recorded key "D minor" has confidence tag [uncertain] in audio.json; my chroma_stft run also gives D minor first (0.741) with A minor second (0.668), so the key call is stable on this stem.

## Method files

Scratch (not part of the analyst record): /root/work/zoom/verify/ (b.py pacing, c.py music, fit.py blend fits, mv.py camera flow, cap.py caption measures, j11/j12/j17/j18 tile strips).