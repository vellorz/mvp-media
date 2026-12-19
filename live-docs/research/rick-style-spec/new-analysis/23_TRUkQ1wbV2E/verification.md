# Verification 23_TRUkQ1wbV2E

Sampled shots (random.Random(20261119+23)): 8, 17, 18. Shot 20 (2-frame insert f1641-1642) was not sampled.

Overall: counted 64, agree 59 (92.2 %). By part: A [33, 38], B [17, 17], C [9, 9].

Definitions: strict set in verify-definitions.md. Evidence/scratch: /root/work/zoom/verify/ (v23_781.png, v23_1462.png, v23_1546.png full-res mid frames; t1556_*.jpg and v18b.jpg boundary strips; c781.png, c1462.png, cc1470.png crops; cam23.py, b.py, c.py, cap23.py scripts).

| part | shot | field | recorded | remeasured | tol | agree | note |
|---|---|---|---|---|---|---|---|
| A | 8 | start boundary first frame | 737 | 737 | +/-2 f | yes | hard cut: frame-diff spike (mean abs diff 57.8/49.3/62.2... = 1-frame jump) |
| A | 8 | start blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 8 | start type | hard | hard | type match | yes |  |
| A | 8 | end boundary first frame (next shot) | 825 | 825 | +/-2 f | yes | hard cut: 1-frame diff spike |
| A | 8 | end blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 8 | end type | hard | hard | type match (blend<=3 f vs hard agree) | yes |  |
| A | 8 | duration f | 88 | 88 | +/-3 f | yes |  |
| A | 8 | caption cap/ascender height px @1920 | 40 | 53 | +/-4 px | NO | Analyst f770 value is an x-height-only word (their own text: lowercase-only words 39-40 px, cap/ascender words 52-53); mine is the capital H of 'He' at f781 (strict def). Letter-choice artefact; per strict definition my 53 is the cap height and their global cap statement (52-53) agrees. |
| A | 8 | caption baseline % H | 71.7 | 71.67 | +/-0.6 % | yes | baseline = bottom row of white fill of non-descender letters (1376/1920) |
| A | 8 | caption words | None | 1 | exact | n/c | not recorded per shot (analyst gives only global 1.27 words/caption) |
| A | 8 | caption text | None | He | - | n/c | not recorded per shot |
| A | 8 | largest head width % W | 21 | 34.5 outer (right edge clipped by frame edge, so lower bound); fill-only 31.7 | +/-3 pts | NO | Analyst: 'visual estimate; auto head-blob picked the candle'. Head (bowler hat expert) at f781 spans x 707 to >=1078 outer / 730-1072 fill: clearly ~32-35 % W. Mine is right. |
| A | 8 | head outline width px | None | unreadable (right edge merges with dark background, left edge covered by hand/arm) | +/-3 px | n/c | not recorded per shot (analyst outline px are for the caption) |
| A | 8 | mean luma 0-1 (PIL L, BT.601) | 0.429 | 0.431 | +/-0.03 | yes | analyst = mean RGB/255 at f770; mine = full-res L at mid frame |
| A | 8 | camera moves (analyst camera events vs my (b) all moves) | 3 | 3 | +/-1 | yes | analyst = camera_event_frames in 737-824 (740,780,813); mine (b) all moves: tiny jolt 738-744, fast pan 770-788, fast move 802-824 (a=2 fast) |
| A | 8 | camera static >45 f (bg <0.3 px/f at 540 w) | no (pacing.json: longest still run 2 f globally) | no (max static run 25 f) | match | yes | my per-frame LK + RANSAC partial-affine background shift, script /root/work/zoom/verify/cam23.py |
| A | 17 | start boundary first frame | 1388 | 1388 | +/-2 f | yes | hard cut: frame-diff spike (mean abs diff 57.8/49.3/62.2... = 1-frame jump) |
| A | 17 | start blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 17 | start type | hard | hard | type match | yes |  |
| A | 17 | end boundary first frame (next shot) | 1537 | 1537 | +/-2 f | yes | hard cut: 1-frame diff spike |
| A | 17 | end blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 17 | end type | hard | hard | type match (blend<=3 f vs hard agree) | yes |  |
| A | 17 | duration f | 149 | 149 | +/-3 f | yes |  |
| A | 17 | caption cap/ascender height px @1920 | 48 | 55 | +/-4 px | NO | Analyst f1470 caption is 'suit.' and 48 px is the short ascender 't'; mine is the 'h' (ascender) of 'of his' at f1462 (55). Both plausible for their letters; strict-def 'h' is taller than 't'. Letter-choice artefact; their f1420 value 53 would agree. |
| A | 17 | caption baseline % H | 71.7 | 71.67 | +/-0.6 % | yes | baseline = bottom row of white fill of non-descender letters (1376/1920) |
| A | 17 | caption words | None | 2 | exact | n/c | not recorded per shot (analyst gives only global 1.27 words/caption) |
| A | 17 | caption text | None | of his | - | n/c | not recorded per shot |
| A | 17 | largest head width % W | 19.4 | 54.1 outer (292-876 at y=925), fill-only 49.5 | +/-3 pts | NO | Analyst table f1470 = 19.4 % 'blob (head+hat tilted)' but the same note says 'the push-in continues to head ~54 % W'. The camera finishes the push-in by f1451, so at f1470 the head is ~54 %: the 19.4 table value is a wrong blob; the ~54 prose agrees with mine. Counted as disagree because the recorded table value conflicts. |
| A | 17 | head outline width px | None | 11 px (3 scans, right edge, y=925/975/1000: 10,11,11; left side thicker, not used) | +/-3 px | n/c | not recorded per shot (analyst outline px are for the caption) |
| A | 17 | mean luma 0-1 (PIL L, BT.601) | 0.37 | 0.384 | +/-0.03 | yes | analyst = mean RGB/255 at f1470; mine = full-res L at mid frame |
| A | 17 | camera moves (analyst camera events vs my (b) all moves) | 11 | 4 | +/-1 | NO | analyst events (onsets + speed bursts, 11 in 1388-1536) vs my eased moves: fast push 1419-1450 and fast 1483-1493, slow drifts 1456-1478 and 1498-1511 [uncertain: character fills frame, RANSAC may lock on character]; different definition (events vs moves) |
| A | 17 | camera static >45 f (bg <0.3 px/f at 540 w) | no (pacing.json: longest still run 2 f globally) | no (max static run 27 f) | match | yes | my per-frame LK + RANSAC partial-affine background shift, script /root/work/zoom/verify/cam23.py |
| A | 18 | start boundary first frame | 1537 | 1537 | +/-2 f | yes | hard cut: frame-diff spike (mean abs diff 57.8/49.3/62.2... = 1-frame jump) |
| A | 18 | start blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 18 | start type | hard | hard | type match | yes |  |
| A | 18 | end boundary first frame (next shot) | 1556 | 1556 | +/-2 f | yes | 1556: new scene appears at f1556 behind the yellow pole sweep (strip /root/work/zoom/verify/v18b.jpg, t1556_*.jpg); no intermediate blend frames |
| A | 18 | end blend length f | 0 | 0 | +/-2 f | yes |  |
| A | 18 | end type | wipe hidden behind foreground pole (0 f) | hidden wipe behind pole, 0 blend frames | type match (blend<=3 f vs hard agree) | yes |  |
| A | 18 | duration f | 19 | 19 | +/-3 f | yes |  |
| A | 18 | caption cap/ascender height px @1920 | 53 | 53 | +/-4 px | yes |  |
| A | 18 | caption baseline % H | 71.7 | 71.67 | +/-0.6 % | yes | baseline = bottom row of white fill of non-descender letters (1376/1920) |
| A | 18 | caption words | None | 2 | exact | n/c | not recorded per shot (analyst gives only global 1.27 words/caption) |
| A | 18 | caption text | None | he just | - | n/c | not recorded per shot |
| A | 18 | largest head width % W | None | no character (macro dynamite/pole; only dark hand-ball at left edge) | +/-3 pts | n/c | not recorded |
| A | 18 | head outline width px | None | no character | +/-3 px | n/c | not recorded per shot (analyst outline px are for the caption) |
| A | 18 | mean luma 0-1 (PIL L, BT.601) | 0.198 | 0.224 | +/-0.03 | yes | analyst = mean RGB/255 at f1545; mine = full-res L at mid frame |
| A | 18 | camera moves (analyst camera events vs my (b) all moves) | 2 | 1 | +/-1 | yes | analyst events 1543,1551; mine: one continuous eased whip 1538-1554 (peak 10.3 px/f at 540 w), fast=1 |
| A | 18 | camera static >45 f (bg <0.3 px/f at 540 w) | no (pacing.json: longest still run 2 f globally) | no (max static run 0 f) | match | yes | my per-frame LK + RANSAC partial-affine background shift, script /root/work/zoom/verify/cam23.py |
| B | - | shots n | 23 | 23 | exact | yes | own script /root/work/zoom/verify/b.py |
| B | - | ASL s | 2.655 | 2.655 | 0.02 | yes |  |
| B | - | median s | 2.133 | 2.133 | 0.02 | yes |  |
| B | - | min s | 0.067 | 0.0667 | 0.02 | yes |  |
| B | - | max s | 7.5 | 7.5 | 0.02 | yes |  |
| B | - | P10 s | 0.9 | 0.9 | 0.02 | yes |  |
| B | - | P90 s | 5.393 | 5.3933 | 0.02 | yes |  |
| B | - | shots per min | 22.6 | 22.598 | 0.02 | yes |  |
| B | - | share <1 s | 0.217 | 0.2174 | 0.02 | yes |  |
| B | - | share <2 s | 0.435 | 0.4348 | 0.02 | yes |  |
| B | - | share >4 s | 0.217 | 0.2174 | 0.02 | yes |  |
| B | - | joins per 10 s | 3.6 | 3.603 | 0.02 | yes |  |
| B | - | joins len_f<=3 (pacing.json fast_or_hard) | 19 | 19 | exact | yes |  |
| B | - | joins len_f>3 (pacing.json dissolves) | 3 | 3 | exact | yes |  |
| B | - | median len of joins >3 f | 6.0 | 6.0 | 0.02 | yes |  |
| B | - | words per s | 3.81 | 3.81 | 0.02 | yes |  |
| B | - | s from last word start to end | 0.367 | 0.367 | 0.02 | yes |  |
| C | - | original integrated LUFS | -14.1 | -14.1 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | original LRA LU | 2.7 | 2.7 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | original true peak dBTP | -1.7 | -1.7 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | vocals integrated LUFS | -14.37 | -14.3 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | music integrated LUFS | -27.45 | -27.4 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | VO minus music gap dB (by_integrated) | 13.08 | 13.1 | +/-0.5 (gap +/-1.0) | yes | ffmpeg ebur128=peak=true |
| C | - | tempo BPM | 99.4 | beat_track 99.38; feature.tempo hop512 99.38; hop256 99.38 | within 2 % (2 of 3) | yes | librosa, 22050 Hz |
| C | - | key | A minor | A minor (r=0.681; next D minor 0.647, A major 0.629) | exact | yes | chroma_stft mean + Krumhansl-Schmuckler |
| C | - | music short-term range dB | 12.54 | 12.26 (3 s RMS window, 0.5 s hop; ebur128 S 11.5) | +/-3 | yes |  |

## Disagreements and which side I believe

- Shot 8 caption cap/ascender height px @1920: recorded 40 vs remeasured 53. Analyst f770 value is an x-height-only word (their own text: lowercase-only words 39-40 px, cap/ascender words 52-53); mine is the capital H of 'He' at f781 (strict def). Letter-choice artefact; per strict definition my 53 is the cap height and their global cap statement (52-53) agrees.
- Shot 8 largest head width % W: recorded 21 vs remeasured 34.5 outer (right edge clipped by frame edge, so lower bound); fill-only 31.7. Analyst: 'visual estimate; auto head-blob picked the candle'. Head (bowler hat expert) at f781 spans x 707 to >=1078 outer / 730-1072 fill: clearly ~32-35 % W. Mine is right.
- Shot 17 caption cap/ascender height px @1920: recorded 48 vs remeasured 55. Analyst f1470 caption is 'suit.' and 48 px is the short ascender 't'; mine is the 'h' (ascender) of 'of his' at f1462 (55). Both plausible for their letters; strict-def 'h' is taller than 't'. Letter-choice artefact; their f1420 value 53 would agree.
- Shot 17 largest head width % W: recorded 19.4 vs remeasured 54.1 outer (292-876 at y=925), fill-only 49.5. Analyst table f1470 = 19.4 % 'blob (head+hat tilted)' but the same note says 'the push-in continues to head ~54 % W'. The camera finishes the push-in by f1451, so at f1470 the head is ~54 %: the 19.4 table value is a wrong blob; the ~54 prose agrees with mine. Counted as disagree because the recorded table value conflicts.
- Shot 17 camera moves (analyst camera events vs my (b) all moves): recorded 11 vs remeasured 4. analyst events (onsets + speed bursts, 11 in 1388-1536) vs my eased moves: fast push 1419-1450 and fast 1483-1493, slow drifts 1456-1478 and 1498-1511 [uncertain: character fills frame, RANSAC may lock on character]; different definition (events vs moves)

Notes: boundaries are frame-diff spikes of 1 frame at 737, 825, 1388, 1537 (mean abs diff 58/49/62/49 vs 1-8 neighbours); 1556 has no spike (sustained 20-30 motion) and was located by viewing frames 1553-1558 (v18b.jpg): lantern scene to f1555, new scene with the rich man from f1556, hidden by the yellow pole sweep. Camera numbers: (a) fast >2 px/f: shot 8 = 2, shot 17 = 2, shot 18 = 1; (b) all: 3, 4, 1. The analyst's camera figure is an events count (move onsets + speed bursts) from pacing.json events.camera_event_frames, a different quantity than eased moves.
