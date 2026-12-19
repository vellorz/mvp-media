# Verification 24_aD73kaL_PtY

Sampled shots: 1, 9 (of 20). Counted 58, agree 55 (94.8%). By part (agree/counted): A 29/31, B 17/17, C 9/10

## Part A

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
| 1 | start boundary | video start (hard, f1) | video start | n/a | None | not a join; not counted |
| 1 | end boundary first blended frame | 284 | 284 | +/-2 f | True | tiles 9.400-9.500 s plus frame-dir blend fit; tile timestamps run ~2 f early vs frame numbering; strip /root/work/zoom/verify/b1_1.jpg b1_2.jpg |
| 1 | end boundary blend length (f) | 3 | 3 | +/-2 f | True | ghost of sign over tree gone by f287 |
| 1 | end boundary type | dissolve | dissolve | match | True |  |
| 1 | duration (f) | 283 | 284 | +/-3 f | True | mine: f1 to join midpoint 284.5; clean frames 1-283 |
| 1 | caption cap height px (f140 / analyst f5) | 53 | 54 | +/-4 px | True | no capital in "the road"; used ascender (t,h) = 53-54 px; analyst uses I at f5. Same caption system |
| 1 | caption baseline % H | 71.6 | 71.7 | +/-0.6 | True | baseline y=1376 of 1920 |
| 1 | caption words (f140) | 2 | 2 | exact | True | analyst caption_events 136-148 "the road" |
| 1 | caption text (f140) | the road | the road | exact | True |  |
| 1 | largest head width % W | ~11 (estimate f120-150; 19.4 at f5) | 11.8 | +/-3 | True | mine f140: ~127 px of 1080 |
| 1 | head outline px | 7-9 (f5, row y=760) | 3.5 | +/-3 | False | mine f140 left edge: 3 px dark core (+~1-2 soft); also checked f5 row 760: 3 px dark core (56,38,32) beside soft 102/82/107 -> <=6. Different frame at f140 but f5 gives same <=6. Analyst figure looks inflated by antialias/background; I believe ~4 px |
| 1 | mean luma f5 | 0.534 | 0.534 | +/-0.03 | True | Rec601; Rec709 0.544 |
| 1 | mean luma f70 | 0.464 | 0.463 | +/-0.03 | True | Rec601 |
| 1 | mean luma f200 | 0.545 | 0.545 | +/-0.03 | True | Rec601 |
| 1 | camera moves count | 9 | 4 | +/-1 | False | Farneback flow: 4 distinct eased moves (f20-50, f90-120, f150-185, f231-260) separated by 0.3 px/f drifts; analyst counts each slow drift as a beat (9 beats). Definitional but outside tolerance; I count 4 moves plus ~4 slow drifts |
| 1 | camera static >45 f | yes (longest 47) | yes (~46-50 f at <=0.35 px/f, f185-230) | boolean | True |  |
| 9 | start boundary first frame | 861 | 861 | +/-2 f | True | frame-diff spike 50.1 at 861 vs 16-20 neighbours |
| 9 | start blend length (f) | 0 | 0 | +/-2 f | True |  |
| 9 | start type | hard | hard | match | True |  |
| 9 | end boundary first frame | 939 | 939 | +/-2 f | True | diff spike 40.3 at 939 vs <=9.6 neighbours |
| 9 | end blend length (f) | 0 | 0 | +/-2 f | True |  |
| 9 | end type | hard | hard | match | True | tile strip b9_2.jpg shows no mixed frame |
| 9 | duration (f) | 78 | 78 | +/-3 f | True |  |
| 9 | caption cap height px | 53 | 54 | +/-4 px | True | "furious," ascender f=~54 px |
| 9 | caption baseline % H | 71.6 | 71.7 | +/-0.6 | True |  |
| 9 | caption words (f900) | 1 | 1 | exact | True |  |
| 9 | caption text (f900) | furious, | furious, | exact | True |  |
| 9 | largest head width % W (f882) | 35 | 33.3 | +/-3 | True | mine f882 head circle 355-715 = 360 px; at mid-shot f900 29.4% (camera pulling back) |
| 9 | head outline px | 6-7 | 6.5 | +/-3 | True |  |
| 9 | mean luma f900 | 0.4 | 0.413 | +/-0.03 | True | Rec601; Rec709 0.407 |
| 9 | camera moves count | 4 | 3 | +/-1 | True | flow: push/crane f862-885, pull-back/orbit f892-912, burst f915-930 (axe/lightning) |
| 9 | camera static >45 f | no (longest 0) | no | boolean | True |  |

## Part B

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | shots | 20 | 20 | exact | True |  |
|  | ASL s | 2.972 | 2.9717 | +/-0.02 | True |  |
|  | median s | 2.725 | 2.725 | +/-0.02 | True |  |
|  | min s | 0.383 | 0.3833 | +/-0.02 | True |  |
|  | max s | 9.483 | 9.4833 | +/-0.02 | True |  |
|  | P10 s | 0.96 | 0.96 | +/-0.02 | True |  |
|  | P90 s | 4.743 | 4.7433 | +/-0.02 | True |  |
|  | shots/min | 20.19 | 20.19 | +/-0.02 | True |  |
|  | share <1s | 0.15 | 0.15 | +/-0.02 | True |  |
|  | share <2s | 0.3 | 0.3 | +/-0.02 | True |  |
|  | share >4s | 0.2 | 0.2 | +/-0.02 | True |  |
|  | joins/10s | 3.2 | 3.197 | +/-0.02 | True |  |
|  | joins len<=3 | 15 | 15 | exact | True | own script b.py; analyst: joins fast_or_hard=15, dissolves=4 |
|  | joins len>3 | 4 | 4 | exact | True | own script b.py; analyst: joins fast_or_hard=15, dissolves=4 |
|  | median len joins >3 (f) | 6.5 | 6.5 | +/-0.02 | True |  |
|  | words/s | 3.7 | 3.702 | +/-0.02 | True |  |
|  | s last word start->end | 0.733 | 0.733 | +/-0.02 | True |  |

## Part C

| shot | field | recorded | re-measured | tolerance | agree | note |
|---|---|---|---|---|---|---|
|  | mix integrated LUFS | -14.0 | -14.0 | +/-0.5 | True |  |
|  | mix LRA LU | 2.5 | 2.5 | +/-0.5 | True |  |
|  | mix true peak dBTP | -2.1 | -2.1 | +/-0.5 | True |  |
|  | vocals LUFS | -14.38 | -14.3 | +/-0.5 | True |  |
|  | music LUFS | -27.61 | -27.6 | +/-0.5 | True |  |
|  | VO minus music gap dB (integrated) | 13.23 | 13.3 | +/-1.0 | True |  |
|  | tempo beat_track BPM | 117.5 | 172.3 | 2% | False | librosa.beat.beat_track at 22050 Hz hop 512/256: 172.27; 44100 Hz: 178.2; start_bpm 100/90: 95.7/86.1. Not an octave of 117.5 (ratio 1.47). beat_track is unstable on this stem; feature.tempo gives 117.45 so the analyst value is probably right, but the stated method does not reproduce it |
|  | tempo librosa.feature.tempo (hop 256 and 512) | 117.5 | 117.45 | 2% | True | compared with analyst bpm_tempogram_mean 117.5; extra comparison |
|  | key | D minor | D minor | exact | True | my chroma_stft + K-S r=0.884; next A major 0.569 |
|  | music level range dB | 10.87 | 11.31 | +/-3 | True | 3 s window RMS dB, 0.5 s hop, music.wav |

## Disagreements and evidence

1. Shot 1 head outline (analyst 7-9 px vs mine ~3.5 px). Evidence: /root/work/zoom/verify/24_aD73kaL_PtY_140.png and _5.png, luma row profiles (dark core 3 px at left head edge, y=990 / y=760). I believe mine: the 7-9 px likely includes antialiased/soft pixels; shot 9 outline (6.5 px) is a larger head, so the thinner line on the small head is also consistent with scaling.
2. Shot 1 camera move count (analyst 9 vs mine 4). Evidence: Farneback flow profile per 5 frames: fast moves f20-50, f90-120, f150-185, f231-260, slow drifts 0.3 px/f between. The analyst counts slow drifts as beats; either is defensible, but by the "one continuous eased motion" criterion in the brief, 4 clear moves plus drifts; I lean mine for strict counting, theirs if drifts count.
3. Music tempo via beat_track (analyst 117.5 vs mine 172.3). Evidence: beat_track unstable (172.3 at 22 kHz, 178.2 at 44.1 kHz, 95.7/86.1 with start_bpm 100/90); librosa.feature.tempo gives 117.45 at hop 256 and 512. I believe the analyst value (tempo() and tempogram agree), but the beat_track call itself does not reproduce.

Notes: tile timestamps from rea-video run about 2 frames earlier than 1-based frame numbering; joins were located with frame-directory diffs and blend fit. Strips: /root/work/zoom/verify/b1_1.jpg b1_2.jpg, b8_2.jpg, b9_2.jpg. Scripts: b.py c.py w.py in the same folder.