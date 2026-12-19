# Verification 25_R-mWVMM-LAs

Sampled shots (random.Random(20261119+13)): 6, 12. Shots numbered 1..13; shot 6 = f546-575 (between join f543 and join f573), shot 12 = f1629-1738. (First pass mistakenly measured f573-590 = shot 7; discarded, redone for shot 6.)

Definitions: strict verify-definitions.md (cap height = ascender h/t/l on white fill; head = cream fill and outer silhouette; blend = weight 0.03-0.97, here visual + projection).

Overall 47/47 = 100.0 %. By part: A 20/20, B 18/18, C 9/9. Disagreements: none.

## Part A

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
| 6 | in-join first blended frame | 543 | 543 | +/-2f | True | strip m543.png frames 540-551: first faint ghost f543, clean f548 |
| 6 | in-join blend length f | 6 | 5 | +/-2f | True | visual ghost f543-f547; weight fit confounded by captain body crossing frame |
| 6 | in-join type | dissolve | dissolve (shape-matched moon ring/lantern) | match | True |  |
| 6 | out-join first blended frame | 573 | 572 | +/-2f | True | faint ring f572, clear f573; weight fit 0.098 at f572 |
| 6 | out-join blend length f | 6 | 6 | +/-2f | True | visual last ghost f577, clean f578 (weight-fit with motion confound gives 8) |
| 6 | out-join type | dissolve | dissolve | match | True |  |
| 6 | duration f (pacing shot list 546-575) | 30 | 29.5 | +/-3f | True | midpoint convention |
| 6 | caption cap height px | None | 53 (ascender h/t/l, white fill luma scan, f560) | +/-4px | None | not recorded for f560 (contaminated row); general rule 53-55 px |
| 6 | caption baseline % H | None | 71.7 (bottom row 1376 / 1920) | +/-0.6 | None | not recorded for f560 |
| 6 | caption word count | None | 2 | exact | None | text "the gate"; not recorded |
| 6 | caption text | None | the gate | None | None | not recorded |
| 6 | largest head width % W (cream fill, f560 guard) | 21.6 | 21.3 | +/-3pts | True | fill-only visible 726-956 px (hat occludes right side); outer silhouette incl hat/outline about 26.9 [uncertain, hat merges with spear] |
| 6 | head outline px | None | unreadable (dark bg ~40-70 vs outline 0-30; midpoint criterion fails) | +/-3px | None | not recorded per head |
| 6 | mean luma f560 | 0.29 | 0.307 | +/-0.03 | True | Rec.601 full-res vs analyst Rec.709 135x240 |
| 6 | camera moves (a fast >2px/f at 540w / b all) | None | a=2 (f549-561 up-tilt ~8 px/f; f563-571 ~3-5 px/f), b=2 | +/-1 | None | not recorded per shot |
| 6 | camera static >45 f | none (pacing.json longest_still_run_f 6, still_runs_over_15f 0) | no | match | True |  |
| 12 | in-join first frame | 1629 | 1629 | +/-2f | True | weight 0.016 (f1628) -> 0.916 (f1629) |
| 12 | in-join blend length f | 0 | 0 | +/-2f | True |  |
| 12 | in-join type | hard | hard | match | True |  |
| 12 | out-join first blended frame | 1736 | 1735 | +/-2f | True | faint rooftop ghost f1735; projection weight >0.03 from f1737 (white-out masks early frames) |
| 12 | out-join blend length f | 7 | 7 | +/-2f | True | ghost f1735-1741 visual, fit-based end f1743 (8) |
| 12 | out-join type | dissolve through white-out | dissolve through white-out (fireball -> rooftop) | match | True |  |
| 12 | duration f (1629-1738) | 110 | 109.5 | +/-3f | True |  |
| 12 | caption cap height px | None | 53 (l; f 55 curved top), f1683 | +/-4px | None | f1650/f1700 contaminated rows, not recorded |
| 12 | caption baseline % H | None | 71.7 (1376/1920) | +/-0.6 | None | not recorded |
| 12 | caption word count | None | 1 | exact | None | f1683 "lifts"; not recorded |
| 12 | caption text | None | lifts | None | None | not recorded |
| 12 | largest head width % W (cream fill, f1650 samurai) | 12-14 | 14.3 | +/-3pts | True | same frame f1650 fill blob 465-619 = 154 px; at f1683 (camera pulling back, bigger) face fill 190 px = 17.6, helmet brim outer 276 px = 25.6 (antlers 33.5) |
| 12 | head outline px | None | unreadable (face edge touches black hair/beard, helmet dark on dark) | +/-3px | None | not recorded per head |
| 12 | mean luma (analyst f1650 0.37 / f1700 0.36) | 0.37 | 0.37 | +/-0.03 | True | my f1650 0.370, f1683 0.371 |
| 12 | camera moves (a fast / b all) | None | a=1 (f1677-1708 tilt/pull-back, peak ~18 px/f at 540w), b=2 (plus slow drift f1641-1670 <=1.9 px/f) | +/-1 | None | not recorded per shot |
| 12 | camera static >45 f | none (pacing.json longest_still_run_f 6) | no (longest background-still run ~23 f, f1713-1735) | match | True |  |

## Part B

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
|  | n shots | 13 | 13 | exact | True |  |
|  | ASL s | 4.544 | 4.5436 | 0.02 | True |  |
|  | median s | 3.333 | 3.3333 | 0.02 | True |  |
|  | min s | 0.467 | 0.4667 | 0.02 | True |  |
|  | max s | 15.167 | 15.1667 | 0.02 | True |  |
|  | P10 s | 0.866 | 0.8667 | 0.02 | True |  |
|  | P90 s | 11.767 | 11.7667 | 0.02 | True |  |
|  | shots per min | 13.21 | 13.205 | 0.02 | True |  |
|  | share <1 s | 0.154 | 0.1538 | 0.02 | True |  |
|  | share <2 s | 0.308 | 0.3077 | 0.02 | True |  |
|  | share >4 s | 0.231 | 0.2308 | 0.02 | True |  |
|  | joins | 12 | 12 | exact | True |  |
|  | joins per 10 s | 2.03 | 2.0316 | 0.02 | True |  |
|  | joins len<=3 (pacing.json fast_or_hard) | 8 | 8 | exact | True |  |
|  | joins len>3 (pacing.json dissolves) | 4 | 4 | exact | True |  |
|  | median len of joins >3 f | 6.5 | 6.5 | 0.02 | True |  |
|  | words per s | 3.66 | 3.6641 | 0.02 | True |  |
|  | s from last word start to end | 0.567 | 0.5667 | 0.02 | True |  |

## Part C

| shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|
|  | mix integrated LUFS | -14.1 | -14.1 | 0.5 | True |  |
|  | mix LRA LU | 2.4 | 2.4 | 0.5 | True |  |
|  | mix true peak dBTP | -2.0 | -2.0 | 0.5 | True |  |
|  | vocals integrated LUFS | -14.31 | -14.3 | 0.5 | True |  |
|  | music integrated LUFS | -29.38 | -29.3 | 0.5 | True |  |
|  | VO minus music dB (integrated) | 15.07 | 15.0 | 1.0 | True |  |
|  | tempo BPM | 92.3 | beat_track 92.29; tempo hop512 92.29; tempo hop256 92.29 (beat_track hop256 92.29) | 2 % (2 of 3) | True |  |
|  | key | A minor | A minor (chroma_stft KS r=0.746; D minor 0.594); chroma_cens ranks D minor 0.541 just above A minor 0.530 | exact | True | primary estimator agrees; cens near-tie with D minor (A minor 2nd), i.e. mildly uncertain |
|  | music short-term range dB | 15.01 | 14.6 | 3 dB | True | EBU S (3 s K-weighted) max-min after 3 s; plain 3 s RMS gives 12.2 (also within 3) |

## Disagreements

None. Caveats: (1) not-recorded items (agree=null, not counted): per-shot caption cap/baseline/words/text for f560 and f1650/f1700 (analyst marked these frames contaminated), per-head outline, per-shot camera-move counts. (2) Blend lengths from projection fit are confounded by scene motion (shot 6 out-join) and white-out (shot 12 out-join); visual frame strips used (/root/work/zoom/verify/m543.png, s6a_2.jpg, s12b_5.jpg). (3) Shot 12 head size changes strongly with the in-shot zoom (14.3 % at f1650, 17.6 % fill at f1683), so the comparison is on the analyst frame f1650. (4) Key: chroma_cens near-tie with D minor.

Commands/scripts: /root/work/zoom/verify/vfit.py, vcap.py, vb25.py, wr25.py; ffmpeg ebur128; librosa.