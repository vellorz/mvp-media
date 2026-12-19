# Verification of 14_VS1Z_Q-Klt8 (independent re-measurement)

Sampled shots (python Random(20261119+21) sample): **1, 3, 18**. All values below come from commands/frames run in this session (strips and scripts in /root/work/zoom/verify/). Where the analyst recorded nothing I wrote "not recorded" and did not count it.

## Summary

counted 46, agree 46, 100.0 %

| part | agree | counted |
|---|---|---|
| A | 18 | 18 |
| B | 19 | 19 |
| C | 9 | 9 |

**Disagreements: none.** Notes on soft points: shot 18 start dissolve (f1454-1463) is a slow S-curve with a haze lift; my endpoints are +/-2 f [uncertain]. Camera-move counts and head/outline values are my own measurements only (not recorded by analyst).

Definitions used: cap height = ascender letter (b, d) white-fill vertical scan at 1080x1920 (luma >235 on all channels); outline = pixels with luma <90 on a near-vertical left edge; moves = LK optical-flow median feature displacement at 540 w, fast = >2 px/f; static = <0.3 px/f for >45 f; blend length from strips (+ weight fit where clean).

## Part A: sampled shots

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
| 1 | end boundary first frame | 93 | 93 | start +/-2 f | yes | diff spike 47.8 at f93 vs ~1-2 around it; strip s1 (2.9-3.3 s) |
| 1 | end boundary blend length | 0 | 0 | len +/-2 f | yes |  |
| 1 | end boundary type | hard cut | hard cut | type match | yes |  |
| 1 | duration (frames) | 92 (3.067 s; analysis.md shot list) | 92 | +/-3 f | yes | boundary = 93-1+0 = 92 |
| 3 | start boundary first frame | 161 | 161 | start +/-2 f | yes | strip s2 (5.0-5.57 s): f160 (5.267 s) zoomed scholar mid-whip, f161 (5.301 s) blurred throne hall; no frame holds both images |
| 3 | start boundary blend length | 0 | 0 | len +/-2 f | yes | whip motion f158-172 (flow 20-56 px/f), but the picture swap is one frame |
| 3 | start boundary type | hard cut (hidden in whip) | hard cut | type match | yes |  |
| 3 | end boundary first frame | 223 | 223 | start +/-2 f | yes | strip s3 (7.3-7.7 s): f222 clean, f223 faint ghost, f228 faint ghost, f229 clean |
| 3 | end boundary blend length | 6 | 6 (f223-f228) | len +/-2 f | yes |  |
| 3 | end boundary type | dissolve | dissolve | type match | yes |  |
| 3 | duration (frames) | 65 (161-225; 2.167 s) | 65 | +/-3 f | yes | 0-based boundaries 160 and 225 |
| 18 | start boundary first frame | 1454 | 1454 (+/-2; soft S-curve, haze lift begins ~1452-1454, interior bars first visible f1456) | start +/-2 f | yes | strips s18a_1..3 (48.2-48.74 s); [uncertain] endpoints of this slow fade; weight fit with moving endpoints unreliable |
| 18 | start boundary blend length | 10 | 10-11 (to ~f1463-1464) | len +/-2 f | yes | interior looks clean by f1463-1464 (48.668-48.70 s) |
| 18 | start boundary type | dissolve | dissolve | type match | yes |  |
| 18 | end boundary first frame | 1666 | 1666 | start +/-2 f | yes | strip s18c (55.4-55.73 s): f1665 (55.467) clean lamp, f1666 (55.500) dragon ghost |
| 18 | end boundary blend length | 6 | 6 (f1666-f1671) | len +/-2 f | yes | f1672 (55.667 s) clean |
| 18 | end boundary type | dissolve | dissolve | type match | yes |  |
| 18 | duration (frames) | 210 (1459-1668; 7.0 s) | 210 (1458 -> 1668 by 0-based midpoints) | +/-3 f | yes |  |
| 1 | caption text (frame 46) | not recorded | a dragon's | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | caption word count | not recorded | 2 | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | caption cap/ascender height px @1920H | not recorded | 54 (ascender letter 'd', white-fill rows 1323-1376, vertical scan on 1080x1920 frame) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | caption baseline y % H | not recorded | 71.7 (bottom row of x-height letters 1376 -> (1376+1)/1920) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | mean luma 0-1 | not recorded | 0.520 (Rec.709; Rec.601 0.523) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | caption text (frame 193) | not recorded | burst | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | caption word count | not recorded | 1 | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | caption cap/ascender height px @1920H | not recorded | 54 (ascender letter 'b', white-fill rows 1323-1376, vertical scan on 1080x1920 frame) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | caption baseline y % H | not recorded | 71.7 (bottom row of x-height letters 1376 -> (1376+1)/1920) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | mean luma 0-1 | not recorded | 0.330 (Rec.709; Rec.601 0.341) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | caption text (frame 1560) | not recorded | dragon, | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | caption word count | not recorded | 1 | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | caption cap/ascender height px @1920H | not recorded | 54 (ascender letter 'd', white-fill rows 1323-1376, vertical scan on 1080x1920 frame) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | caption baseline y % H | not recorded | 71.7 (bottom row of x-height letters 1376 -> (1376+1)/1920) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | mean luma 0-1 | not recorded | 0.412 (Rec.709; Rec.601 0.418) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | largest head width % W | not recorded | no character (gold dragon sculpture only) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | largest head width % W | not recorded | no character (jar interior only) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | largest head width % W | not recorded | outer silhouette incl. outline ~29.4 % (x 392-709, 318 px); fill-only ~27.0 % (x 399-690) [uncertain: right edge has a thick dark crescent] | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | head outline width px | not recorded | n/a (no character) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | head outline width px | not recorded | n/a (no character) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | head outline width px | not recorded | 3 scans on left edge, rows y=880/910/920, threshold luma<90: 7, 7, 7; median 7 px (outline luma ~11-60, fill ~247) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | camera moves (a) fast >2 px/f and (b) all | not recorded | (a) 2 (f20-31 peak ~22 px/f; f58-80 whip, peak flow >100 px/f [uncertain: tracker saturates]); (b) ~4-5 with slow drifts f2-19, f32-52, f81-92 [uncertain] | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | camera moves (a) fast >2 px/f and (b) all | not recorded | (a) 2 (whip exit f162-172 peak 56 px/f; move f184-207 peak 10.8 px/f); (b) 3 incl. small drift f175-178 (0.4 px/f) [uncertain] | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | camera moves (a) fast >2 px/f and (b) all | not recorded | (a) 6 (peaks ~8, 17, 5.6, 14, 5.8, 43 px/f: f1465-83, 1490-1537, 1538-69, 1571-1603, 1605-41, 1643-65); (b) 6 [uncertain: median feature flow through a rotating interior view] | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 1 | camera static >45 f (background <0.3 px/f) | not recorded | no: longest <0.3 px/f run f32-41 (10 f) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 3 | camera static >45 f (background <0.3 px/f) | not recorded | no: longest <0.3 px/f run ~15 f (f208-222) | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |
| 18 | camera static >45 f (background <0.3 px/f) | not recorded | no: longest <0.3 px/f run ~3 f | per verify.md/definitions | n/a | not recorded in analyst files (analysis.md, pacing.json, joins.verified.csv); own value shown |

## Part B: pacing

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | number of shots | 21 | 21.0 | exact | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | ASL s | 3.087 | 3.0873 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | median s | 2.8 | 2.8 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | min s | 1.317 | 1.3167 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | max s | 7.0 | 7.0 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | P10 s | 2.067 | 2.0667 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | P90 s | 4.317 | 4.3167 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | shots per min | 19.43 | 19.4344 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | share <1 s | 0.0 | 0.0 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | share <2 s | 0.095 | 0.0952 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | share >4 s | 0.19 | 0.1905 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | joins per 10 s | 3.08 | 3.0848 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | joins len_f<=3 (fast_or_hard) | 2 | 2.0 | exact | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | joins len_f>3 (dissolves) | 18 | 18.0 | exact | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | median len of joins >3 f | 6.0 | 6.0 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | number of joins | 20 | 20 | exact | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | narration words | 237 | 237 | exact | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | words per second | 3.65 | 3.6456 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |
|  | seconds last word start to end | 0.273 | 0.2733 | 0.02 | yes | own script /root/work/zoom/verify/pb.py from joins.verified.csv, frame count 1945, words file (237 non-empty lines) |

## Part C: audio

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | mix integrated LUFS (original.wav) | -14.1 | -14.051 (ffmpeg ebur128, metadata) ; pyloudnorm -14.095 | 0.5 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | mix LRA LU | 2.1 | 2.1 (ffmpeg ebur128) | 0.5 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | mix true peak dBTP | -2.2 | -2.2 (ffmpeg ebur128 peak=true) | 0.5 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | vocals stem LUFS | -14.29 | -14.245 (ffmpeg); -14.289 (pyloudnorm) | 0.5 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | music stem LUFS | -28.58 | -28.536 (ffmpeg); -28.579 (pyloudnorm) | 0.5 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | VO minus music gap dB (integrated) | 14.29 | 14.291 (ffmpeg); 14.290 (pyloudnorm) | 1.0 | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | tempo BPM | 95.7 | beat_track hop512 95.703; feature.tempo hop512 95.703; beat_track hop256 97.509; feature.tempo hop256 97.509 (3/3 within 2 %) | 2 % ; >=2 of 3 estimators | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | key | D minor | D minor (chroma_stft + K-S, r=0.754; next D major 0.610); D minor (chroma_cens, r=0.890) | exact | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |
|  | music level range dB | 15.52 | 15.39 (pyloudnorm K-weighted, 3 s windows, hop 1 s); 16.86 (plain RMS 3 s) | 3 dB | yes | own commands; /root/work/zoom/verify/pc.py, pc2.py |

## Extra check: equal music-stem loudness in 14_VS1Z_Q-Klt8 and 10_GM9UKnZ6JFw

| measure | 14_VS1Z_Q-Klt8 | 10_GM9UKnZ6JFw |
|---|---|---|
| pyloudnorm integrated LUFS | -28.579 | -28.580 |
| ffmpeg ebur128 integrated LUFS | -28.536 | -28.532 |
| md5 | b81aa47d15110a3c3f90f075aeb37c17 | 1a20bb663dfc3e8d2a7f635b2e3abe26 |
| duration s / bytes | 64.900 / 11448398 | 59.559 / 10506318 |
| sample peak dBFS | -3.070 | -6.154 |
| RMS dBFS | -30.259 | -33.077 |
| LRA (ffmpeg) | 10.5 | 11.0 |

Waveform correlation over the common 59.559 s: sample-wise -0.0016; 100 ms RMS-envelope -0.120. The files are different audio.

Other stems (pyloudnorm): original -14.095 vs -14.072; vocals -14.289 vs -14.254 (not equal, so the separator does not normalise to a target).

Both music.wav equal original.wav minus vocals.wav exactly (least-squares gain 1.000, correlation 1.000), i.e. the stem is a plain residual, with no gain step.

**Verdict:** the equality is real, not a separator artefact: it holds to 0.001 LU (pyloudnorm) and 0.004 LU (ffmpeg), the files, peaks and LRA differ, and the residual construction applies no normalisation. Likely cause [uncertain]: both mixes are at about -14.1 LUFS with a near-identical VO-to-bed ratio (same producer template); the 0.001 closeness is then partly luck.
