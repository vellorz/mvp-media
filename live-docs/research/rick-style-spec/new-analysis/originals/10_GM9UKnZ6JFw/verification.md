# Verification 10_GM9UKnZ6JFw

Sampled shots (python seed rule): 12, 18. Scratch/evidence: /root/work/zoom/verify/v10/ (m1.jpg frames 1177-1188, m2.jpg 1201-1212, m3.jpg 1536-1547, m4.jpg 1575-1588, f1194.png, f1561.png, f1547.png).

Overall 41/43 = 95.3 %. By part: A 16/16, B 16/18, C 9/9

Definitions: strict verify-definitions.md (cap height from white-fill luma >240 on ascender; head outer = silhouette incl. outline; camera fast >2 px/f at 540 w via LK + RANSAC partial affine).

| part | shot | field | recorded | remeasured | tolerance | agree | note |
|---|---|---|---|---|---|---|---|
| A | 12 | boundary_in first blended frame | 1181 | 1181 | +/-2 f | True | Montage 1177-1188 (v10/m1.jpg): camera passes through window glass, faint glass ghost at 1181-1182, porch post arrives 1183. Weight fit unusable (fast camera move); visual call. |
| A | 12 | boundary_in blend length (f) | 2 | 2 | +/-2 f | True | 1181-1182 [uncertain +/-1]. |
| A | 12 | boundary_in type | push-through + 2f micro-dissolve (fast/hard, len<=3) | push-through + 2f micro-dissolve (<=3 f) | hard vs blended; both <=3 f counts as agree | True |  |
| A | 12 | boundary_out first blended frame | 1205 | 1205 | +/-2 f | True | Montage 1201-1212 (v10/m2.jpg): ghost of certificate first visible 1205. |
| A | 12 | boundary_out blend length (f) | 6 | 5-6 (1205-1209, clean by 1210) [uncertain] | +/-2 f | True | Weights between 0.03 and 0.97 by projection fit are contaminated by zooming clipboard (0.074 at 1205 ... 0.61 at 1210); visual call. |
| A | 12 | boundary_out type | dissolve | dissolve | type match | True |  |
| A | 12 | duration (f, midpoint to midpoint) | 26 | 26 | +/-3 f | True | mid(join11)=1181, mid(join12)=1204+3=1207 -> 26 f (0.867 s). |
| A | 12 | caption cap height px | None | 53 (ascender h, white fill >240, frame 1194 full-res; letters h/l/f rows 1323-1375) | +/-4 px | None | not recorded (analysis.md only gives caption line height about 5 % of frame) |
| A | 12 | caption baseline y % H | None | 71.6 (bottom row 1375, +1 -> 1376/1920 = 71.7) | +/-0.6 | None | not recorded |
| A | 12 | caption word count / text | None | 3 / "half the town," | exact | None | not recorded |
| A | 12 | largest head width % W | None | outer 14.5 (x 896-1052, red-suited man, row 950); fill-only 13.3 (900-1043) | +/-3 pts | None | not recorded; right edge sits against a dark pole so outer right is [uncertain +/-1 pt] |
| A | 12 | head outline width px | None | left edge rows 940/950/960: 7, 4, 6 -> median 6 (threshold = fill 248/outline ~10 midpoint ~129) | +/-3 px | None | not recorded |
| A | 12 | mean luma 0-1 | None | 0.557 (Rec.601 of 1080x1920 frame 1194; Rec.709 0.574) | +/-0.03 | None | not recorded |
| A | 12 | camera moves fast (>2 px/f @540w) | 1 | (a) fast=1; (b) all=1: one decelerating eased push 5.5 px/f peak (1188) down to 0.3 px/f at 1204 (LK + RANSAC partial affine) | +/-1 | True | recorded = pacing.json events.camera_event_frames inside the shot: [1189] only |
| A | 12 | camera static >45 f | None | no (shot is 26 f long) | bool | None | not recorded |
| A | 18 | boundary_in first blended frame | 1538 | 1538 | +/-2 f | True | Blend-weight fit 1537->1547: 1538 w=0.074 ... 1545 0.934, 1546 0.984. |
| A | 18 | boundary_in blend length (f) | 8 | 8 | +/-2 f | True | frames with 0.03<w<0.97: 1538-1545 |
| A | 18 | boundary_in type | dissolve | dissolve | type match | True |  |
| A | 18 | boundary_out first blended frame | 1578 | 1578 | +/-2 f | True | Fit 1577->1587: 1578 w=0.077 ... 1585 0.927, 1586 0.972 (borderline). |
| A | 18 | boundary_out blend length (f) | 8 | 8 (1578-1585; 1586 = 0.972 borderline) | +/-2 f | True |  |
| A | 18 | boundary_out type | dissolve | dissolve | type match | True |  |
| A | 18 | duration (f, midpoint to midpoint) | 40 | 40 | +/-3 f | True | 1541 -> 1581. |
| A | 18 | caption cap height px | None | 53 (t of "minutes", frame 1547 rows 1324-1376; mid frame 1561 word "sunrise" has no ascender, i-dot 54) | +/-4 px | None | not recorded |
| A | 18 | caption baseline y % H | None | 71.7 (1376/1920) | +/-0.6 | None | not recorded |
| A | 18 | caption word count / text | None | 1 / "sunrise" (frame 1561) | exact | None | not recorded |
| A | 18 | largest head width % W | None | fill-only 15.7 (x 405-575, row 950, wife); outer ~16.3 [uncertain: outline merges into dark background] | +/-3 pts | None | not recorded |
| A | 18 | head outline width px | not recorded | unreadable (dark stove/chair background behind outline on both sides; DOF blur) | +/-3 px | None | not counted |
| A | 18 | mean luma 0-1 | None | 0.264 (Rec.601, frame 1561; Rec.709 0.247) | +/-0.03 | None | not recorded |
| A | 18 | camera moves fast (>2 px/f @540w) | 0 | (a) fast=0; (b) all=1: slow continuous push-in 0.1-0.4 px/f, scale 1.002/f | +/-1 | True | recorded = no camera event frames inside 1542-1581 in pacing.json |
| A | 18 | camera static >45 f | None | no (shot is only 40 f; background <0.3 px/f for ~30 f of it) | bool | None | not recorded |
| B | None | shots | 19 | 19 | exact | True |  |
| B | None | ASL s | 3.132 | 3.1316 | 0.02 | True |  |
| B | None | median s | 2.367 | 2.3667 | 0.02 | True |  |
| B | None | min s | 0.867 | 0.8667 | 0.02 | True |  |
| B | None | max s | 8.15 | 8.15 | 0.02 | True |  |
| B | None | P10 s | 1.093 | 1.0933 | 0.02 | True |  |
| B | None | P90 s | 6.774 | 6.7733 | 0.02 | True |  |
| B | None | shots per min | 19.16 | 19.16 | 0.02 | True |  |
| B | None | share <1 s | 0.053 | 0.0526 | 0.02 | True |  |
| B | None | share <2 s | 0.421 | 0.4211 | 0.02 | True |  |
| B | None | share >4 s | 0.211 | 0.2105 | 0.02 | True |  |
| B | None | joins per 10 s | 3.03 | 3.025 | 0.02 | True |  |
| B | None | joins len<=3 | 1 | 1 | exact | True |  |
| B | None | joins len>3 | 17 | 17 | exact | True |  |
| B | None | median len of joins >3 (f) | 11.0 | 11.0 | 0.02 | True |  |
| B | None | narration words | 220 | 206 | exact | False | words.tsv has 206 rows (no header, 2 columns). Analyst count 220 not reproducible from this file; I trust my count from the given file (analyst may have used a different tokenisation or file version) [uncertain cause]. |
| B | None | words per second | 3.71 | 3.47 | 0.02 | False | 206/(58.92+0.45-0.0)=3.470; 220 gives 3.71, so the gap follows from the word count. |
| B | None | seconds from last word start to video end | 0.58 | 0.58 | 0.02 | True | last word start 58.92 (hers.), end 59.5 |
| C | None | mix integrated LUFS | -14.0 | -14.0 | 0.5 | True |  |
| C | None | mix LRA LU | 2.3 | 2.3 | 0.5 | True |  |
| C | None | mix true peak dBTP | -1.9 | -1.9 | 0.5 | True | ffmpeg ebur128=peak=true summary |
| C | None | vocals integrated LUFS | -14.25 | -14.2 | 0.5 | True |  |
| C | None | music integrated LUFS | -28.58 | -28.5 | 0.5 | True |  |
| C | None | VO minus music dB (by integrated) | 14.33 | 14.3 | 1.0 | True | -14.2 - (-28.5) |
| C | None | tempo BPM | 99.4 | beat_track 99.38; feature.tempo hop512 99.38; hop256 99.38 | 2 % (>=2 of 3 estimators) | True | all three equal; not octave |
| C | None | key | D minor | D minor (r=0.860; D major 0.578; A major 0.480; chroma_cens + K-S) | exact | True |  |
| C | None | music short-term range dB | 16.67 | 14.3 (ffmpeg ebur128 3 s short-term, K-weighted, windows ending t>=3 s); plain RMS 3 s windows hop 0.5 s gives 10.9 | 3 dB (window method differs) | True | difference 2.4 dB with the K-weighted method; RMS method would be 5.8 dB away, so this agree depends on the method (analyst curve is K-weighted LUFS 3 s, centred 1.5-57.5 s) |

## Disagreements

- B narration words: recorded 220 vs 206 from the words file (wc: 206 two-column rows; python csv count). I believe 206 because it is counted directly from the designated file; the analyst figure cannot be reproduced [uncertain why].
- B words per second: recorded 3.71 vs 3.47; follows from the word count (206/(58.92+0.45-0)).

## Notes

- Shot 12 join 11 and join 12 lengths are visual calls because the fast camera move/zoom contaminates the blend-weight projection; both within tolerance of the record.
- Shot 12 outline: right edge abuts a dark pole so only left-edge scans used. Shot 18 outline unreadable and head outer width uncertain.
- Per-shot design fields (caption cap/baseline/words, head, outline, luma, static flag) are not recorded for these shots: agree=null, not counted.
- Music range agree depends on window method (K-weighted 14.3 vs recorded 16.67; RMS 10.9).