# LOOKCHECK lyon stage stills

STYLE: 18 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 9 Costume texture (FAIL); 10 Character shading + flat heads (FAIL); 13 Outdoor directional cast shadow (FAIL); 14 Indoor window/lamp light + shadow (PENDING); 18 Comic floods / hue swaps / rubber limbs (FAIL); 22 Prop state log + easter eggs (FAIL); 23 Encode and colour fidelity (NA-STAGE); 28 Limb freedom (noodle limbs) (FAIL)
SHOT LIST (432 A): 14 of 14 PASS. PACING (435 F + kinetic): 11 of 12 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 day luma 0.518 p2 0.122 (band 0.4-0.65, p2>=0.06) [M2] |
| 2 | Chromatic black floor | 397e | M | **PASS** | S11 | #24 t55.0s, #08 t65.0s | PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414) |
| 3 | Saturation | 397d | M | **PASS** | S08 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.367 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.34, S02 0.28, S03 0.19, S04 0.25, S05 0.40, S05b 0.46, S06 0.27, S06b 0.29, S07 0.24, S08 0.12, S09 0.29, S10 0.28, S11 0.37, S12 0.28, S13 0.41, S14 0.29, S15 0.37, S16 0.53, S17 0.49, S18 0.44, S19 0.55, S20 0.56, S21 0.52, S22 0.54, S23 0.42 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S01 | #10 t5.0s, #22 t53.0s | PASS: S01 sky zenith-horizon hue shift 3 deg, luma step 0.11 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF] |
| 5 | Vignette class | 398/415 | M | **PASS** | S01 | #03 t45.0s, #14 t53.0s | PASS: S01 daylight corner/centre 0.827 (0.7-0.9) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S11 | #19 t29.0s, #08 t43.0s | NA-STAGE: relight storm rolls in luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S01 | #08 t57.0s, #03 t43.0s | FAIL: S01 mc contour lit 27.0 px / shadow 47.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **PASS** | S08 | #02 t51.0s, #16 t25.0s | PASS: lap_var_1080 median 1252 (>= 600 for pbr) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **FAIL** | S15 | #22 t31.0s, #24 t57.0s | FAIL: verifier: Day heroes read clearly: corduroy ribs on the archbishop (S04/S05), carter and trumpeter (S09/S14/S22), red-gold plaid on the MC (S07/S10), diamond quilt on the kid (S17). In the storm the S15 MC plaid sinks to a near-black maroon vest with scattered cyan pixel dashes and no readable plaid grid (the S19 c0 plaid is the same), while Rick's night frames (25_01050) keep the costume pattern legible. (frame 930) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S11 | #22 t31.0s, #24 t57.0s | FAIL: S11 mc torso falloff 4.9 % (cel crescent >= 10 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PASS** | S04 | #21 t35.0s, #23 t21.0s | PASS: verifier: A 1-2 px warm yellow-orange rim runs on the right (key) side of the archbishop's torso and legs and on the carter, matching the warm daylight key; storm frames (S14) carry a cool blue-white rim on the lit side. (frame 215) |
| 12 | Pale sticker rim | 433 | V+S | **PASS** | S22 | #05 t39.0s, #19 t29.0s | PASS: verifier: All three characters have an even 2-3 px cream sticker rim against the dark street, with no halo in hair gaps. It still reads as a clean outline at 120 px wide, as do S14, S15, S17, S19 and S21. (frame 1680) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **FAIL** | S22 | #22 t31.0s, #24 t57.0s | PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PENDING** | S05 | #21 t35.0s, #23 t21.0s | PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **PASS** | S12 | #19 t29.0s, #08 t43.0s | PASS: S01 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **PASS** | S06b | #21 t35.0s, #01 t49.0s | PASS: 1 foreground-bokeh shots = 4 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PASS** | S14 | #22 t31.0s, #25 t45.0s | PASS: 4 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **FAIL** | S15 | #05 t39.0s, #19 t29.0s | FAIL: verifier: The S04 archbishop arm is a long curving noodle that does read rubbery, but the S15 townswoman's gag arms are two dead-straight stick segments (one ends at the MC's hip, the other runs off-frame) with no flop or curve. (frame 930) |
| 19 | Skin and warm colour protection | 355/369 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 mc G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PASS** | S05b | #09 t61.0s, #19 t23.0s | PASS: verifier: December 8 1852 is a 3D wall calendar with about 40 px caps on DECEMBER and 1852 and a roughly 240 px 8. 1852 also appears on the S02 fete sign at about 55 px cap height. Both are world props, centred and readable. (frame 328) |
| 21 | Head size + taller build | 406/412 | M | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: S02 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **FAIL** | S17 | #22 t31.0s, #17 t29.0s | FAIL: verifier: The calendar shows DEC (SEPT is on the S02 sign) and the S15 programme is visibly torn in two. The S17 window candle, though, is a small red pillar silhouetted against a glowing window with no flame or glow of its own, so it does not read as lit. (frame 1110) |
| 23 | Encode and colour fidelity | 434c | M | **NA-STAGE** | S05 | #08 t57.0s, #03 t43.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 caption WCAG at 360 px 4.03 (>= 3.0), raw plate L 0.14 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PASS** | S06 | #08 t57.0s, #03 t43.0s | PASS: thumbnail lap_120 / lap_1080 median 2.34 (>= 1.5; Rick median 2.16) [M1]; lowest S06 0.39 |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #11 t19.0s, #09 t27.0s | PASS: S01 palette #78abde #608bb9 #7d6f7f #4b4157 #e9e5e2 vs Rick #11 t19.0 #392c88 #1057a0 #7f92b0 #f6c7de #8844cc: hue distance 1 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 grain sigma 0.16 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) PASS
- PASS: S01 day luma 0.518 p2 0.122 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S02 day luma 0.550 p2 0.081 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S03 day luma 0.586 p2 0.221 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S04 day luma 0.481 p2 0.073 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05 day luma 0.479 p2 0.129 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05b day luma 0.481 p2 0.126 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S06 day luma 0.450 p2 0.067 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S06b day luma 0.566 p2 0.062 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S07 day luma 0.483 p2 0.072 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S08 day luma 0.540 p2 0.126 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.505 p2 0.121 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 day luma 0.476 p2 0.067 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 storm luma 0.256 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S11 speaking face p98 1.000 (>= 0.85, 397b) [M2]
- PASS: S12 storm luma 0.233 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S12 speaking face p98 0.965 (>= 0.85, 397b) [M2]
- PASS: S13 storm luma 0.287 p2 0.053 (band 0.12-0.3) [M2]
- PASS: S13 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S14 storm luma 0.227 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S14 speaking face p98 0.957 (>= 0.85, 397b) [M2]
- PASS: S15 storm luma 0.253 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S15 speaking face p98 0.957 (>= 0.85, 397b) [M2]
- PASS: S16 dark luma 0.137 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S16 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S17 dark luma 0.177 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S17 speaking face p98 0.965 (>= 0.85, 397b) [M2]
- PASS: S18 dark luma 0.187 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S18 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S19 dark luma 0.201 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S19 speaking face p98 0.958 (>= 0.85, 397b) [M2]
- PASS: S20 dark luma 0.171 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S20 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S21 dark luma 0.174 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S21 speaking face p98 0.961 (>= 0.85, 397b) [M2]
- PASS: S22 dark luma 0.169 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S22 speaking face p98 0.939 (>= 0.85, 397b) [M2]
- PASS: S23 dark luma 0.225 p2 0.034 (band 0.12-0.3) [M2]
- PASS: S23 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: whole-video luma 0.304 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.965 (<= 0.985, 414)
### Row 2 Chromatic black floor (397e) PASS
- PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S02 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S03 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S04 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S06 pure-black share 0.01 % (< 0.1 %, 317/414)
- PASS: S06b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S07 pure-black share 0.01 % (< 0.1 %, 317/414)
- PASS: S08 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S09 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S10 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S11 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S12 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S13 darkest 0.5 % rgb [13, 7, 15] chroma 8 hue 285 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S14 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S15 darkest 0.5 % rgb [20, 1, 13] chroma 19 hue 322 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S16 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S17 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.02 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S18 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S19 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S20 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S21 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S22 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S23 darkest 0.5 % rgb [12, 7, 15] chroma 8 hue 277 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.367 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.34, S02 0.28, S03 0.19, S04 0.25, S05 0.40, S05b 0.46, S06 0.27, S06b 0.29, S07 0.24, S08 0.12, S09 0.29, S10 0.28, S11 0.37, S12 0.28, S13 0.41, S14 0.29, S15 0.37, S16 0.53, S17 0.49, S18 0.44, S19 0.55, S20 0.56, S21 0.52, S22 0.54, S23 0.42
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- PASS: S01 sky zenith-horizon hue shift 3 deg, luma step 0.11 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S02 sky zenith-horizon hue shift 0 deg, luma step 0.34 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S03 exterior with no sky in frame (declared)
- note: S04 exterior with no sky in frame (declared)
- note: S06 exterior with no sky in frame (declared)
- note: S06b exterior with no sky in frame (declared)
- note: S07 exterior with no sky in frame (declared)
- note: S08 exterior with no sky in frame (declared)
- PASS: S09 sky zenith-horizon hue shift 0 deg, luma step 0.31 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S10 exterior with no sky in frame (declared)
- note: S11 exterior with no sky in frame (declared)
- note: S12 exterior with no sky in frame (declared)
- PASS: S13 sky zenith-horizon hue shift 4 deg, luma step 0.29 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S14 exterior with no sky in frame (declared)
- PASS: S15 sky zenith-horizon hue shift 6 deg, luma step 0.32 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S16 exterior with no sky in frame (declared)
- note: S17 exterior with no sky in frame (declared)
- PASS: S18 sky zenith-horizon hue shift 63 deg, luma step 0.11 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S19 exterior with no sky in frame (declared)
- note: S20 exterior with no sky in frame (declared)
- note: S21 exterior with no sky in frame (declared)
- note: S22 exterior with no sky in frame (declared)
- note: S23 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) PASS
- PASS: S01 daylight corner/centre 0.827 (0.7-0.9) [M2]
- PASS: S02 daylight corner/centre 0.845 (0.7-0.9) [M2]
- PASS: S03 daylight corner/centre 0.807 (0.7-0.9) [M2]
- PASS: S04 daylight corner/centre 0.854 (0.7-0.9) [M2]
- PASS: S05 iris corner/centre 0.341 (0.05-0.4) [M2]
- PASS: S05b iris corner/centre 0.344 (0.05-0.4) [M2]
- PASS: S06 daylight corner/centre 0.853 (0.7-0.9) [M2]
- PASS: S06b daylight corner/centre 0.798 (0.7-0.9) [M2]
- PASS: S07 daylight corner/centre 0.792 (0.7-0.9) [M2]
- PASS: S08 daylight corner/centre 0.808 (0.7-0.9) [M2]
- PASS: S09 daylight corner/centre 0.824 (0.7-0.9) [M2]
- PASS: S10 daylight corner/centre 0.891 (0.7-0.9) [M2]
- PASS: S11 daylight corner/centre 0.724 (0.7-0.9) [M2]
- PASS: S12 pool corner/centre 0.247 (0.05-0.4) [M2]
- PASS: S13 pool corner/centre 0.270 (0.05-0.4) [M2]
- PASS: S14 pool corner/centre 0.286 (0.05-0.4) [M2]
- PASS: S15 pool corner/centre 0.253 (0.05-0.4) [M2]
- PASS: S16 pool corner/centre 0.276 (0.05-0.4) [M2]
- PASS: S17 pool corner/centre 0.221 (0.05-0.4) [M2]
- PASS: S18 pool corner/centre 0.246 (0.05-0.4) [M2]
- PASS: S19 pool corner/centre 0.268 (0.05-0.4) [M2]
- PASS: S20 pool corner/centre 0.300 (0.05-0.4) [M2]
- PASS: S21 pool corner/centre 0.254 (0.05-0.4) [M2]
- PASS: S22 pool corner/centre 0.294 (0.05-0.4) [M2]
- PASS: S23 pool corner/centre 0.283 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight storm rolls in 650-680 = 30 f (15-33 f)
- NA-STAGE: relight storm rolls in luma curve (-40..+60 %) needs the video
- PASS: relight clouds part, stars 990-1020 = 30 f (15-33 f)
- NA-STAGE: relight clouds part, stars luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 4.21 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S01 mc contour lit 27.0 px / shadow 47.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S01 arch contour lit 28.5 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 thin set+cast ink coverage 5.89 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S02 arch contour lit 4.0 px / shadow 13.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 tw contour lit 5.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 2.77 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S04 thin set+cast ink coverage 8.02 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S04 arch contour lit 16.0 px / shadow 3.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S04 carter contour lit 0.0 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 0.94 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S05 arch contour lit 9.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05b thin set+cast ink coverage 1.25 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S06 thin set+cast ink coverage 10.59 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S06 doubt contour lit 27.0 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 tw contour lit 6.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06b thin set+cast ink coverage 5.62 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S06b doubt contour lit 31.5 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 9.97 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S07 mc contour lit 6.0 px / shadow 12.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S08 thin set+cast ink coverage 0.12 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S09 thin set+cast ink coverage 5.53 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S09 tm contour lit 4.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 thin set+cast ink coverage 10.44 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S10 b3 contour lit 0.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 kid contour lit 5.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S10 b1 contour lit 9.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 8.31 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S11 mc contour lit 39.5 px / shadow 13.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S12 thin set+cast ink coverage 8.10 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S12 r1 contour lit 11.0 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S13 thin set+cast ink coverage 0.66 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S14 thin set+cast ink coverage 4.94 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S14 tp contour lit 7.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S15 thin set+cast ink coverage 4.28 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S15 mc contour lit 8.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S15 tw contour lit 21.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S15 kid contour lit 16.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 thin set+cast ink coverage 1.11 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S17 thin set+cast ink coverage 4.03 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S17 kid contour lit 13.0 px / shadow 13.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S17 tw contour lit 8.0 px / shadow 57.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S18 thin set+cast ink coverage 3.49 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S19 thin set+cast ink coverage 4.79 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S19 c0 contour lit 7.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S19 c2 contour lit 9.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S19 c3 contour lit 13.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S19 c4 contour lit 11.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S20 thin set+cast ink coverage 2.68 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S21 thin set+cast ink coverage 2.21 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S21 tw contour lit 8.0 px / shadow 53.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S22 thin set+cast ink coverage 2.78 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S22 tm contour lit 49.5 px / shadow 60.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S22 kid contour lit 100.0 px / shadow 9.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S22 tw contour lit 9.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S23 thin set+cast ink coverage 1.74 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
### Row 8 Surface texture / detail gate (399/413/434a) PASS
- PASS: lap_var_1080 median 1252 (>= 600 for pbr) [M1, lap1080.py exact]
- PASS: Sobel>60 share 15.1 % (PBR >= 15 %) [M1, CAL]
- per scene lap: S08 152, S13 392, S18 442, S05b 458, S23 604, S09 634, S20 671, S02 768, S01 789, S06b 815, S21 932, S05 1046, S17 1252, S16 1277, S03 1282, S22 1288, S15 1487, S04 1583, S19 1634, S12 2245, S11 2640, S10 2903, S14 2978, S07 4261, S06 9695
### Row 9 Costume texture (411c) FAIL
- FAIL: verifier: Day heroes read clearly: corduroy ribs on the archbishop (S04/S05), carter and trumpeter (S09/S14/S22), red-gold plaid on the MC (S07/S10), diamond quilt on the kid (S17). In the storm the S15 MC plaid sinks to a near-black maroon vest with scattered cyan pixel dashes and no readable plaid grid (the S19 c0 plaid is the same), while Rick's night frames (25_01050) keep the costume pattern legible. (frame 930)
### Row 10 Character shading + flat heads (411a) FAIL
- PASS: S01 mc torso falloff 10.3 % (cel crescent >= 10 %) [M1]
- PASS: S01 arch torso falloff 39.7 % (cel crescent >= 10 %) [M1]
- PASS: S01 mc head flat: luma std 0.009 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S01 arch head flat: luma std 0.006 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S02 arch torso falloff 60.4 % (cel crescent >= 10 %) [M1]
- PASS: S02 tw torso falloff 45.7 % (cel crescent >= 10 %) [M1]
- PASS: S02 arch head flat: luma std 0.011 (<= 0.05), rgb [208, 175, 145] cream order True [INF]
- PASS: S02 tw head flat: luma std 0.015 (<= 0.05), rgb [193, 162, 135] cream order True [INF]
- PASS: S04 arch torso falloff 47.0 % (cel crescent >= 10 %) [M1]
- PASS: S04 carter torso falloff 27.9 % (cel crescent >= 10 %) [M1]
- PASS: S04 arch head flat: luma std 0.004 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S04 carter head flat: luma std 0.004 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S05 arch torso falloff 34.9 % (cel crescent >= 10 %) [M1]
- PASS: S05 arch head flat: luma std 0.003 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S06 doubt torso falloff 49.5 % (cel crescent >= 10 %) [M1]
- PASS: S06 tw torso falloff 31.7 % (cel crescent >= 10 %) [M1]
- PASS: S06 doubt head flat: luma std 0.010 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S06 tw head flat: luma std 0.020 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S06b doubt torso falloff 22.5 % (cel crescent >= 10 %) [M1]
- PASS: S06b doubt head flat: luma std 0.008 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S07 mc torso falloff 16.7 % (cel crescent >= 10 %) [M1]
- PASS: S07 mc head flat: luma std 0.003 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S09 tm torso falloff 44.3 % (cel crescent >= 10 %) [M1]
- PASS: S09 tm head flat: luma std 0.016 (<= 0.05), rgb [225, 188, 157] cream order True [INF]
- PASS: S10 b3 torso falloff 81.4 % (cel crescent >= 10 %) [M1]
- PASS: S10 kid torso falloff 15.8 % (cel crescent >= 10 %) [M1]
- PASS: S10 b1 torso falloff 38.5 % (cel crescent >= 10 %) [M1]
- PASS: S10 b3 head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S10 kid head flat: luma std 0.004 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S10 b1 head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- FAIL: S11 mc torso falloff 4.9 % (cel crescent >= 10 %) [M1]
- PASS: S11 mc head flat: luma std 0.011 (<= 0.05), rgb [255, 255, 255] cream order True [INF]
- FAIL: S12 r1 torso falloff 0.0 % (cel crescent >= 10 %) [M1]
- PASS: S12 r1 head flat: luma std 0.004 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S14 tp torso falloff 45.9 % (cel crescent >= 10 %) [M1]
- PASS: S14 tp head flat: luma std 0.003 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S15 mc torso falloff 39.4 % (cel crescent >= 10 %) [M1]
- PASS: S15 tw torso falloff 16.6 % (cel crescent >= 10 %) [M1]
- PASS: S15 kid torso falloff 30.4 % (cel crescent >= 10 %) [M1]
- PASS: S15 mc head flat: luma std 0.011 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S15 tw head flat: luma std 0.031 (<= 0.05), rgb [129, 108, 90] cream order True [INF]
- PASS: S15 kid head flat: luma std 0.030 (<= 0.05), rgb [136, 114, 95] cream order True [INF]
- PASS: S17 kid torso falloff 12.3 % (cel crescent >= 10 %) [M1]
- PASS: S17 tw torso falloff 41.0 % (cel crescent >= 10 %) [M1]
- PASS: S17 kid head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S17 tw head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S19 c0 torso falloff 41.8 % (cel crescent >= 10 %) [M1]
- PASS: S19 c2 torso falloff 22.6 % (cel crescent >= 10 %) [M1]
- PASS: S19 c3 torso falloff 15.3 % (cel crescent >= 10 %) [M1]
- PASS: S19 c4 torso falloff 43.0 % (cel crescent >= 10 %) [M1]
- PASS: S19 c0 head flat: luma std 0.003 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S19 c2 head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S19 c3 head flat: luma std 0.028 (<= 0.05), rgb [238, 199, 166] cream order True [INF]
- PASS: S19 c4 head flat: luma std 0.027 (<= 0.05), rgb [242, 203, 169] cream order True [INF]
- PASS: S21 tw torso falloff 55.0 % (cel crescent >= 10 %) [M1]
- PASS: S21 tw head flat: luma std 0.003 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S22 tm torso falloff 59.4 % (cel crescent >= 10 %) [M1]
- PASS: S22 kid torso falloff 28.1 % (cel crescent >= 10 %) [M1]
- PASS: S22 tw torso falloff 32.2 % (cel crescent >= 10 %) [M1]
- PASS: S22 tm head flat: luma std 0.024 (<= 0.05), rgb [30, 9, 38] cream order False [INF]
- PASS: S22 kid head flat: luma std 0.023 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
- PASS: S22 tw head flat: luma std 0.002 (<= 0.05), rgb [245, 205, 171] cream order True [INF]
### Row 11 Directional rim light (411b) PASS
- PASS: verifier: A 1-2 px warm yellow-orange rim runs on the right (key) side of the archbishop's torso and legs and on the carter, matching the warm daylight key; storm frames (S14) carry a cool blue-white rim on the lit side. (frame 215)
### Row 12 Pale sticker rim (433) PASS
- PASS: verifier: All three characters have an even 2-3 px cream sticker rim against the dark street, with no halo in hair gaps. It still reads as a clean outline at 120 px wide, as do S14, S15, S17, S19 and S21. (frame 1680)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) FAIL
- PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- FAIL: verifier: Day exteriors S06, S07, S09 and S10 have crisp directional silhouette shadows, but in S22 only the left character has a faint shadow arc and the middle and right characters cast none, although they stand in a lit pool. S19 is similar, the S04 shadows are pale and washed out, and the S01 feet and shadows are out of frame. (frame 1680)
### Row 14 Indoor window/lamp light + shadow (429) PENDING
- PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PASS: verifier: A visible window behind the archbishop throws a mullioned window-light patch on the floor, and his single shadow falls toward camera, consistent with that source. (frame 285)
### Row 15 Specular + bloom, reflective hero (404/420) PASS
- PASS: S01 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S05b p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S06b p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.960 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S14 p98 peak 0.930 (real highlight spike 0.93-1.0) [M1]
- PASS: S15 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: S16 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.964 (real highlight spike 0.93-1.0) [M1]
- PASS: S18 p98 peak 0.958 (real highlight spike 0.93-1.0) [M1]
- PASS: S19 p98 peak 0.950 (real highlight spike 0.93-1.0) [M1]
- PASS: S20 p98 peak 0.953 (real highlight spike 0.93-1.0) [M1]
- PASS: S21 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S22 p98 peak 0.939 (real highlight spike 0.93-1.0) [M1]
- PASS: S23 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'wet cobbles (puddles)' roughness 0.06 (0.04-0.12, read from the blend)
- PASS: hero material roughness 0.15-0.15 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) PASS
- PASS: 1 foreground-bokeh shots = 4 % (>= 1 on a close-up/OTS, <= 25 %)
- PASS: S06b occluder blur sigma ~7.0 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PASS
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'flood splash' 12 f (1-23 f), border 3 px (2-4)
- PASS: FX 'rain streaks burst' 20 f (1-23 f), border 3 px (2-4)
- PASS: FX 'trumpet water gush' 14 f (1-23 f), border 3 px (2-4)
- PASS: FX 'window glow sparkle' 21 f (1-23 f), border 3 px (2-4)
- PASS: verifier: All four FX windows have a still: the S03 splash (150), S12 rain streaks (745), S14 water gush (815) and S18 sparkle (1215) are flat cards with roughly 3 px dark plum borders and no volumetric smoke. Minor point: the lower part of the large S18 sparkle is hidden behind the white slab. (frame 815)
### Row 18 Comic floods / hue swaps / rubber limbs (430) FAIL
- PASS: 2 gag cards (max 2)
- PASS: gag 'archbishop rubber arms at the crate' 68 f (60-120 f = 2-4 s)
- PASS: gag 'townswoman rubber arms at the cancellation' 70 f (60-120 f = 2-4 s)
- FAIL: verifier: The S04 archbishop arm is a long curving noodle that does read rubbery, but the S15 townswoman's gag arms are two dead-straight stick segments (one ends at the MC's hip, the other runs off-frame) with no flop or curve. (frame 930)
### Row 19 Skin and warm colour protection (355/369) PASS
- PASS: S01 mc G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S01 arch G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S02 arch G/R 0.838 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S02 tw G/R 0.839 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S04 arch G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S04 carter G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S05 arch G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06 doubt G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06 tw G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06b doubt G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S07 mc G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S09 tm G/R 0.839 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 b3 G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 kid G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 b1 G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S11 mc G/R 0.837 B/R 0.699 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S14 tp G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 mc G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 tw G/R 0.838 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 kid G/R 0.839 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S17 kid G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S17 tw G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c0 G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c2 G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c3 G/R 0.837 B/R 0.697 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c4 G/R 0.838 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S21 tw G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 tm G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 kid G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 tw G/R 0.837 B/R 0.698 (within 0.04 of [0.839, 0.698]) [M2]
### Row 20 Diegetic data and world text (403/424) PASS
- PASS: verifier: December 8 1852 is a 3D wall calendar with about 40 px caps on DECEMBER and 1852 and a roughly 240 px 8. 1852 also appears on the S02 fete sign at about 55 px cap height. Both are world props, centred and readable. (frame 328)
### Row 21 Head size + taller build (406/412) PASS
- PASS: S02 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S02 medium head 15 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S04 medium head 26 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S04 medium head 24 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 28 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S07 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S09 medium head 29 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 28 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 16 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S12 medium head 29 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S14 medium head 24 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S15 medium head 28 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S15 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S15 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S17 medium head 29 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S17 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S19 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S19 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S19 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S19 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S21 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S22 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S22 medium head 21 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S22 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: upright build 3.7 H (3.7-4.05 H)
### Row 22 Prop state log + easter eggs (405/423) FAIL
- FAIL: verifier: The calendar shows DEC (SEPT is on the S02 sign) and the S15 programme is visibly torn in two. The S17 window candle, though, is a small red pillar silhouetted against a glowing window with no flame or glow of its own, so it does not read as lit. (frame 1110)
### Row 23 Encode and colour fidelity (434c) NA-STAGE
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.6 %, worst scene 1.1 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 4.03 (>= 3.0), raw plate L 0.14
- PASS: S01 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 5.31 (>= 3.0), raw plate L 0.21
- PASS: S02 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 3.60 (>= 3.0), raw plate L 0.33
- PASS: S03 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 3.53 (>= 3.0), raw plate L 0.31
- PASS: S04 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 3.42 (>= 3.0), raw plate L 0.30
- PASS: S05 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S05b caption WCAG at 360 px 4.65 (>= 3.0), raw plate L 0.30
- PASS: S05b stroke 5.0 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 3.38 (>= 3.0), raw plate L 0.34
- PASS: S06 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S06b caption WCAG at 360 px 4.67 (>= 3.0), raw plate L 0.30
- PASS: S06b stroke 5.0 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.27 (>= 3.0), raw plate L 0.34
- PASS: S07 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 4.76 (>= 3.0), raw plate L 0.18
- PASS: S08 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 5.46 (>= 3.0), raw plate L 0.21
- PASS: S09 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 4.18 (>= 3.0), raw plate L 0.27
- PASS: S10 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 5.19 (>= 3.0), raw plate L 0.30
- PASS: S11 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 4.17 (>= 3.0), raw plate L 0.22
- PASS: S12 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 4.77 (>= 3.0), raw plate L 0.29
- PASS: S13 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 4.50 (>= 3.0), raw plate L 0.30
- PASS: S14 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 4.74 (>= 3.0), raw plate L 0.27
- PASS: S15 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 4.93 (>= 3.0), raw plate L 0.00
- PASS: S16 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S17 caption WCAG at 360 px 5.11 (>= 3.0), raw plate L 0.22
- PASS: S17 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S18 caption WCAG at 360 px 4.49 (>= 3.0), raw plate L 0.00
- PASS: S18 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S19 caption WCAG at 360 px 4.73 (>= 3.0), raw plate L 0.18
- PASS: S19 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S20 caption WCAG at 360 px 4.81 (>= 3.0), raw plate L 0.31
- PASS: S20 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S21 caption WCAG at 360 px 5.19 (>= 3.0), raw plate L 0.18
- PASS: S21 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S22 caption WCAG at 360 px 4.03 (>= 3.0), raw plate L 0.18
- PASS: S22 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S23 caption WCAG at 360 px 4.85 (>= 3.0), raw plate L 0.14
- PASS: S23 stroke 5.0 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PASS
- PASS: thumbnail lap_120 / lap_1080 median 2.34 (>= 1.5; Rick median 2.16) [M1]; lowest S06 0.39
- PASS: tritan shift 3.0 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 2.7 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 2.5 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S17 focal face out of top 14 % / right 16 % (ok)
- PASS: S19 focal face out of top 14 % / right 16 % (ok)
- PASS: S21 focal face out of top 14 % / right 16 % (ok)
- PASS: S22 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS: 36 micro-pauses 150-400 ms (Rick 10-40), threshold -36.9 dBFS = VO median - 10 dB, 233 sub-threshold runs total
### Row 26 Palette and hue family (397/413) PASS
- PASS: S01 palette #78abde #608bb9 #7d6f7f #4b4157 #e9e5e2 vs Rick #11 t19.0 #392c88 #1057a0 #7f92b0 #f6c7de #8844cc: hue distance 1 deg (<= 20) [INF]
- PASS: S02 palette #9f96a3 #6793ce #67637d #d8d5dc #352b46 vs Rick #11 t19.0 #392c88 #1057a0 #7f92b0 #f6c7de #8844cc: hue distance 4 deg (<= 20) [INF]
- PASS: S03 palette #7c7267 #d3c2af #aa9d8c #e9e9e6 #505240 vs Rick #14 t47.0 #eab27a #837044 #b08b61 #fbddb1 #52483d: hue distance 0 deg (<= 20) [INF]
- PASS: S04 palette #65554d #36352b #907c75 #b3a5a0 #e5dcd6 vs Rick #15 t21.0 #cf6736 #d7ba99 #51a3e5 #88846f #543c35: hue distance 2 deg (<= 20) [INF]
- PASS: S05 palette #875b47 #57372e #bb896a #f1efec #d8bdab vs Rick #16 t1.0 #935530 #503831 #e2e1e1 #67a3e6 #de7a55: hue distance 1 deg (<= 20) [INF]
- PASS: S05b palette #552e29 #946a4f #d49e73 #f1f1f1 #4687df vs Rick #03 t37.0 #c33f1b #f08c3e #9d877f #4e2f2b #dfd4d4: hue distance 1 deg (<= 20) [INF]
- PASS: S06 palette #52424d #7d6d72 #2e1f2b #a7a2a5 #e3dcd5 vs Rick #02 t51.0 #da3594 #ea63ba #5f2448 #7e6a9c #e8b8dc: hue distance 2 deg (<= 20) [INF]
- PASS: S06b palette #efe9e0 #5c4960 #281a2c #83799c #dcb68b vs Rick #14 t63.0 #e69f88 #b36455 #4a2556 #fcd1ae #665681: hue distance 4 deg (<= 20) [INF]
- PASS: S07 palette #32252d #b0a5a6 #e2d7cf #624d58 #8a797e vs Rick #02 t49.0 #d73983 #ec58b2 #ccaadd #6d69a2 #5c242a: hue distance 1 deg (<= 20) [INF]
- PASS: S08 palette #897b7e #a49797 #ddd8d7 #5f4752 #331c27 vs Rick #02 t11.0 #e33797 #f5e8eb #dfabc3 #411f23 #938895: hue distance 0 deg (<= 20) [INF]
- PASS: S09 palette #6e6d87 #638dbf #433c55 #aba7b4 #e3e2e7 vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 5 deg (<= 20) [INF]
- PASS: S10 palette #3c222e #b1a7a9 #8b7881 #e4d9d3 #584e66 vs Rick #02 t55.0 #485070 #a694b4 #7c708f #eeabce #20132a: hue distance 2 deg (<= 20) [INF]
- PASS: S11 palette #1c1219 #4e4246 #415e9c #7e7479 #c2bfc2 vs Rick #25 t43.0 #2e2123 #4d4149 #252c42 #7c6e76 #e0d1c5: hue distance 6 deg (<= 20) [INF]
- PASS: S12 palette #191118 #352e37 #5a5258 #8b8489 #d3ccca vs Rick #14 t21.0 #34202d #57435d #6e382e #a34f40 #c99171: hue distance 7 deg (<= 20) [INF]
- PASS: S13 palette #1a2b4f #4d4f62 #717484 #281f20 #dbdcdf vs Rick #01 t11.0 #203254 #0c0c18 #4f3739 #706675 #a4a2b6: hue distance 3 deg (<= 20) [INF]
- PASS: S14 palette #1a1219 #3f363a #6b5f5e #958c8c #d8cfc9 vs Rick #25 t33.0 #2d252c #373d53 #86553b #f4e5d9 #8e8688: hue distance 0 deg (<= 20) [INF]
- PASS: S15 palette #181625 #2a2d40 #54505b #817e87 #dcd6d2 vs Rick #21 t43.0 #131d5b #44485d #18171f #828076 #d0cfd4: hue distance 0 deg (<= 20) [INF]
- PASS: S16 palette #120b14 #175ce6 #4a3e51 #99939e #ecebec vs Rick #21 t25.0 #180e2e #736247 #4b74b8 #bfa4c7 #e9020e: hue distance 3 deg (<= 20) [INF]
- PASS: S17 palette #190c12 #3b221c #654d43 #9d857c #e7d7ca vs Rick #09 t13.0 #230f17 #e4a242 #be4a19 #5b2f28 #f4c87f: hue distance 2 deg (<= 20) [INF]
- PASS: S18 palette #120e19 #302c3c #5f5869 #ebe9eb #a4a3a9 vs Rick #22 t33.0 #474869 #1b1728 #352e42 #8c7273 #eddece: hue distance 1 deg (<= 20) [INF]
- PASS: S19 palette #1f1012 #402519 #694027 #907c72 #e6d2c0 vs Rick #07 t43.0 #2d1325 #7c3326 #f1cebf #4d2d4d #a0777d: hue distance 1 deg (<= 20) [INF]
- PASS: S20 palette #1b0d18 #432118 #614367 #a385a0 #e9e0e7 vs Rick #14 t21.0 #34202d #57435d #6e382e #a34f40 #c99171: hue distance 5 deg (<= 20) [INF]
- PASS: S21 palette #1b0d11 #402317 #64493a #9b867a #e7dbd2 vs Rick #14 t25.0 #362126 #753e25 #be673a #807974 #f1eede: hue distance 1 deg (<= 20) [INF]
- PASS: S22 palette #1a0e11 #3b2015 #5f3d27 #91796c #e8d7ca vs Rick #09 t15.0 #0e0b13 #3a2329 #773d22 #b86a32 #f6ddc7: hue distance 1 deg (<= 20) [INF]
- PASS: S23 palette #1e0f17 #432d2b #846753 #b6a498 #f0ece7 vs Rick #07 t39.0 #301524 #682922 #9d4431 #efcebd #4d3f6d: hue distance 1 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) PASS
- PASS: S01 grain sigma 0.16 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S02 grain sigma 0.20 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S03 grain sigma 0.66 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S04 grain sigma 0.42 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S05 grain sigma 0.60 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S05b grain sigma 0.35 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S06 grain sigma 0.68 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S06b grain sigma 0.64 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S07 grain sigma 0.63 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S08 grain sigma 0.38 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S09 grain sigma 0.24 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S10 grain sigma 0.61 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S11 grain sigma 0.88 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S12 grain sigma 0.89 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S13 grain sigma 0.86 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S14 grain sigma 0.86 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S15 grain sigma 0.86 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S16 grain sigma 0.81 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S17 grain sigma 0.96 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S18 grain sigma 0.84 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S19 grain sigma 0.90 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S20 grain sigma 0.92 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S21 grain sigma 0.97 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S22 grain sigma 0.90 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- PASS: S23 grain sigma 0.96 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) FAIL
- PASS: shot list limbs.noodle: curved tube arms and legs, no fixed elbow or knee (rig 411/412, limbs +20 % rule 438) (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: mitten hands, no fingers (rig) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: [[690, 693], [912, 915], [1240, 1243]] (ghost smear 1-4 f on fast limbs (frames listed)) [S]
- FAIL: S02 arch leg tube 18.0 px on a 228 px head = 15.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S04 arch leg tube 16.0 px on a 222 px head = 14.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S05 arch leg tube 15.0 px on a 229 px head = 13.1 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S06 doubt leg tube 15.0 px on a 233 px head = 12.9 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S07 mc leg tube 14.0 px on a 194 px head = 14.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S09 tm leg tube 15.0 px on a 241 px head = 12.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S10 b3 leg tube 17.0 px on a 233 px head = 14.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S12 r1 leg tube 15.0 px on a 241 px head = 12.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S14 tp leg tube 14.0 px on a 205 px head = 13.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S15 mc leg tube 16.0 px on a 235 px head = 13.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S17 kid leg tube 16.0 px on a 241 px head = 13.3 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S19 c0 leg tube 16.0 px on a 190 px head = 16.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S21 tw leg tube 14.0 px on a 189 px head = 14.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S22 tm leg tube 13.0 px on a 181 px head = 14.3 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: verifier: The limbs are curved tubes with ball mittens and no fingers, but the archbishop's legs measure 16-19 px against a roughly 220 px head (7.3-8.6 %), above the 12-15 px band and Rick's 6-7.5 %. Some arms are also straight rigid sticks with no curve: the S15 townswoman and the S05 raised arm. (frame 215)

## A. Shot list (432 A)
- PASS: genre envelope named: mixed
- PASS: every scene has a beat type
- PASS: every scene has a vignette class
- PASS: one set-ink tier named: pbr
- PASS: look 410: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 411: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 412: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 429: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 430: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 433: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: 1-2 easter eggs per act ([1, 1, 1, 1])
- PASS: PROP_STATE and ORIGIN_PROPS columns present
- PASS: opener transient within 1 f of the first action (435 target 1 f; 425 max 3)
- PASS: portal/occluder archetype not used in an earlier video: puddle portal: the camera dives into a puddle and comes up under the clearing night sky (S16)

## F. Pacing (435) and kinetic (385 / 434b)
- PASS: hook {'type': 'flip', 'speed': 48, 't': 0.8} (flip >= 40 px/f, or shock inside 1.5 s)
- PASS: whip at 118 10 f (10-12)
- PASS: dissolve at 260 6 f (5-8)
- PASS: whip at 632 10 f (10-12)
- PASS: portal at 1001 8 f, peak 300 px/f (6-10 f, 250-360)
- PASS: dissolve at 1366 6 f (5-8)
- PASS: whip at 1554 11 f (10-12)
- PASS: dissolve at 1746 6 f (5-8)
- PASS: portals + dives + relights 5 in 63.0 s = 4.8 per 60 s (>= 3)
- PASS: MODERN ESCALATION: 8 planned 1 f cuts after 25 s (8)
- PASS: mean scene length 2.52 s; state change target every 1.6 s (listed: 0.7/s)
- NA-STAGE: kineticcheck runs on the video at gate2

## 426 print lines
- PASS: lap_var_1080 median 1252 (>= 600 for pbr) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 2.34 (>= 1.5; Rick median 2.16) [M1]; lowest S06 0.39
- PASS: tritan shift 3.0 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 2.7 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 2.5 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S17 focal face out of top 14 % / right 16 % (ok)
- PASS: S19 focal face out of top 14 % / right 16 % (ok)
- PASS: S21 focal face out of top 14 % / right 16 % (ok)
- PASS: S22 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS: 36 micro-pauses 150-400 ms (Rick 10-40), threshold -36.9 dBFS = VO median - 10 dB, 233 sub-threshold runs total
- PASS: S01 caption WCAG at 360 px 4.03 (>= 3.0), raw plate L 0.14
- PASS: S01 stroke 5.0 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.6 %, worst scene 1.1 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | day | 0.518 | 0.122 | 0.965 | 0.342 | 0.827 |
| S02 | day | 0.550 | 0.081 | 0.954 | 0.277 | 0.845 |
| S03 | day | 0.586 | 0.221 | 0.954 | 0.193 | 0.807 |
| S04 | day | 0.481 | 0.073 | 0.965 | 0.249 | 0.854 |
| S05 | day | 0.479 | 0.129 | 0.965 | 0.400 | 0.341 |
| S05b | day | 0.481 | 0.126 | 0.965 | 0.455 | 0.344 |
| S06 | day | 0.450 | 0.067 | 0.965 | 0.272 | 0.853 |
| S06b | day | 0.566 | 0.062 | 0.965 | 0.292 | 0.798 |
| S07 | day | 0.483 | 0.072 | 0.965 | 0.238 | 0.792 |
| S08 | day | 0.540 | 0.126 | 0.954 | 0.120 | 0.808 |
| S09 | day | 0.505 | 0.121 | 0.957 | 0.294 | 0.824 |
| S10 | day | 0.476 | 0.067 | 0.965 | 0.278 | 0.891 |
| S11 | storm | 0.256 | 0.034 | 0.960 | 0.371 | 0.724 |
| S12 | storm | 0.233 | 0.034 | 0.961 | 0.283 | 0.247 |
| S13 | storm | 0.287 | 0.053 | 0.957 | 0.411 | 0.270 |
| S14 | storm | 0.227 | 0.034 | 0.930 | 0.289 | 0.286 |
| S15 | storm | 0.253 | 0.034 | 0.954 | 0.368 | 0.253 |
| S16 | dark | 0.137 | 0.034 | 0.965 | 0.527 | 0.276 |
| S17 | dark | 0.177 | 0.034 | 0.964 | 0.490 | 0.221 |
| S18 | dark | 0.187 | 0.034 | 0.958 | 0.436 | 0.246 |
| S19 | dark | 0.201 | 0.034 | 0.950 | 0.549 | 0.268 |
| S20 | dark | 0.171 | 0.034 | 0.953 | 0.559 | 0.300 |
| S21 | dark | 0.174 | 0.034 | 0.961 | 0.521 | 0.254 |
| S22 | dark | 0.169 | 0.034 | 0.939 | 0.538 | 0.294 |
| S23 | dark | 0.225 | 0.034 | 0.954 | 0.421 | 0.283 |
