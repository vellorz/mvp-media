# LOOKCHECK ldn_r2_test stage gate2

STYLE: 3 of 27 rows PASS, FAIL list: 1 Tone envelope by genre / beat (FAIL); 2 Chromatic black floor (FAIL); 4 Sky and ambient colour gradient (FAIL); 5 Vignette class (FAIL); 6 In-shot relights (FAIL); 7 Set-ink tier + character ink (FAIL); 8 Surface texture / detail gate (FAIL); 9 Costume texture (PENDING); 10 Character shading + flat heads (FAIL); 11 Directional rim light (PENDING); 12 Pale sticker rim (FAIL); 13 Outdoor directional cast shadow (FAIL); 15 Specular + bloom, reflective hero (FAIL); 16 Foreground bokeh + macro DOF (FAIL); 17 2D FX overlay cards (FAIL); 18 Comic floods / hue swaps / rubber limbs (PENDING); 19 Skin and warm colour protection (FAIL); 20 Diegetic data and world text (PENDING); 21 Head size + taller build (PENDING); 22 Prop state log + easter eggs (PENDING); 23 Encode and colour fidelity (FAIL); 25 Print lines: thumb, colour-blind, safe zones (PENDING); 26 Palette and hue family (FAIL); 27 Grain and surface noise (FAIL)
SHOT LIST (432 A): 10 of 14 PASS. PACING (435 F + kinetic): 1 of 5 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **FAIL** | S06 | #05 t39.0s, #19 t29.0s | FAIL: S01 dark luma 0.383 p2 0.079 (band 0.12-0.3) [M2] |
| 2 | Chromatic black floor | 397e | M | **FAIL** | S05 | #24 t55.0s, #08 t65.0s | FAIL: S02 darkest 0.5 % rgb [23, 6, 5] chroma 18 hue 3 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF] |
| 3 | Saturation | 397d | M | **PASS** | S14 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.425 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.52, S02 0.48, S03 0.53, S04 0.45, S05 0.35, S06 0.41, S07 0.41, S08 0.43, S09 0.32, S10 0.46, S11 0.42, S12 0.50, S13 0.24, S14 0.77, S15 0.19, S16 0.37, S17 0.28, S18 0.51 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **FAIL** | S15 | #10 t5.0s, #22 t53.0s | FAIL: S01 sky zenith-horizon hue shift 3 deg, luma step 0.05 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF] |
| 5 | Vignette class | 398/415 | M | **FAIL** | S17 | #03 t45.0s, #14 t53.0s | FAIL: S01 pool corner/centre 1.019 (0.05-0.4) [M2] |
| 6 | In-shot relights | 400 | M | **FAIL** | S06 | #19 t29.0s, #08 t43.0s | FAIL: 1 relights in the shot list (435 target 2; range 1-2) |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S18 | #08 t57.0s, #03 t43.0s | FAIL: S01 set ink 0.9 px, coverage 0.51 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **FAIL** | S02 | #02 t51.0s, #16 t25.0s | FAIL: lap_var_1080 median 83 (>= 600 for hybrid) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S18 | #21 t35.0s, #23 t21.0s | FAIL: S01 hero torso falloff 83.9 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 12 | Pale sticker rim | 433 | V+S | **FAIL** | S01 | #05 t39.0s, #19 t29.0s | PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **FAIL** | S01 | #22 t31.0s, #24 t57.0s | PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PASS** | S01 | #24 t57.0s, #21 t43.0s | PASS: no indoor scene that needs it (declared by the shot list) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **FAIL** | S18 | #08 t57.0s, #21 t35.0s | FAIL: S01 p98 peak 0.923 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **FAIL** | S01 | #01 t25.0s, #21 t43.0s | FAIL: 0 foreground-bokeh shots = 0 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **FAIL** | S01 | #22 t31.0s, #25 t45.0s | FAIL: 0 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **PENDING** | S16 | #08 t57.0s, #03 t43.0s | PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 19 | Skin and warm colour protection | 355/369 | M | **FAIL** | S18 | #08 t57.0s, #03 t43.0s | FAIL: S01 hero G/R 0.585 B/R 0.505 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PENDING** | S01 | #19 t29.0s, #09 t35.0s | PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 21 | Head size + taller build | 406/412 | M | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: upright build in H (BODY336 / rigcheck) missing in --probes |
| 22 | Prop state log + easter eggs | 405/423 | V | **PENDING** | S01 | #22 t31.0s, #17 t29.0s | PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 23 | Encode and colour fidelity | 434c | M | **FAIL** | S04 | #05 t39.0s, #19 t29.0s | FAIL: max GOP 250 f (<= 15) [M1] |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 caption WCAG at 360 px 4.23 (>= 3.0), raw plate L 0.15 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PENDING** | S18 | #08 t57.0s, #03 t43.0s | PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None |
| 26 | Palette and hue family | 397/413 | M+S | **FAIL** | S18 | #08 t57.0s, #05 t23.0s | FAIL: S01 palette #b9caf1 #36181b #01572f #211a60 #3f60ba vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 20 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **FAIL** | S08 | #08 t57.0s, #03 t43.0s | FAIL: S08 grain sigma 0.68 % (inked: none (<= 0.6 %)) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) FAIL
- FAIL: S01 dark luma 0.383 p2 0.079 (band 0.12-0.3) [M2]
- PASS: S01 speaking face p98 0.963 (>= 0.85, 397b) [M2]
- FAIL: S02 dark luma 0.352 p2 0.043 (band 0.12-0.3) [M2]
- PASS: S02 speaking face p98 0.968 (>= 0.85, 397b) [M2]
- FAIL: S03 dark luma 0.406 p2 0.109 (band 0.12-0.3) [M2]
- PASS: S03 speaking face p98 0.970 (>= 0.85, 397b) [M2]
- FAIL: S04 dark luma 0.461 p2 0.080 (band 0.12-0.3) [M2]
- PASS: S04 speaking face p98 0.962 (>= 0.85, 397b) [M2]
- FAIL: S05 dark luma 0.345 p2 0.044 (band 0.12-0.3) [M2]
- PASS: S05 speaking face p98 0.954 (>= 0.85, 397b) [M2]
- FAIL: S06 dark luma 0.544 p2 0.111 (band 0.12-0.3) [M2]
- FAIL: S06 speaking face p98 0.652 (>= 0.85, 397b) [M2]
- FAIL: S07 dark luma 0.336 p2 0.110 (band 0.12-0.3) [M2]
- PASS: S07 speaking face p98 0.910 (>= 0.85, 397b) [M2]
- PASS: S08 day luma 0.554 p2 0.110 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.534 p2 0.096 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 day luma 0.549 p2 0.101 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 day luma 0.502 p2 0.094 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 day luma 0.544 p2 0.156 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 day luma 0.563 p2 0.067 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S14 day luma 0.268 p2 0.052 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S15 day luma 0.668 p2 0.438 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16 day luma 0.460 p2 0.077 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S17 day luma 0.465 p2 0.111 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S18 day luma 0.410 p2 0.110 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: whole-video luma 0.470 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.965 (<= 0.985, 414)
- PASS: darkest 1-second stretch 0.202 (printed, 415/C)
### Row 2 Chromatic black floor (397e) FAIL
- PASS: S01 darkest 0.5 % rgb [39, 11, 25] chroma 28 hue 330 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- FAIL: S02 darkest 0.5 % rgb [23, 6, 5] chroma 18 hue 3 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- FAIL: S03 darkest 0.5 % rgb [10, 12, 12] chroma 2 hue 180 pure-black 0.02 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S04 darkest 0.5 % rgb [38, 9, 24] chroma 29 hue 329 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- FAIL: S05 darkest 0.5 % rgb [49, 0, 0] chroma 49 hue 0 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S06 darkest 0.5 % rgb [34, 13, 45] chroma 32 hue 280 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S07 darkest 0.5 % rgb [32, 10, 30] chroma 22 hue 305 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S08 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S09 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S10 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S11 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S12 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S13 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S14 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S15 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S16 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S17 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S18 pure-black share 0.00 % (< 0.1 %, 317/414)
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.425 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.52, S02 0.48, S03 0.53, S04 0.45, S05 0.35, S06 0.41, S07 0.41, S08 0.43, S09 0.32, S10 0.46, S11 0.42, S12 0.50, S13 0.24, S14 0.77, S15 0.19, S16 0.37, S17 0.28, S18 0.51
### Row 4 Sky and ambient colour gradient (397/400/414) FAIL
- FAIL: S01 sky zenith-horizon hue shift 3 deg, luma step 0.05 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S02 sky zenith-horizon hue shift 0 deg, luma step 0.04 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S03 sky zenith-horizon hue shift 52 deg, luma step 0.61 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S04 sky zenith-horizon hue shift 1 deg, luma step 0.04 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S05 sky zenith-horizon hue shift 14 deg, luma step 0.15 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S06 sky zenith-horizon hue shift 6 deg, luma step 0.18 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S07 sky zenith-horizon hue shift 0 deg, luma step 0.01 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S08 sky zenith-horizon hue shift 82 deg, luma step 0.00 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S09 sky zenith-horizon hue shift 4 deg, luma step 0.07 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S10 sky zenith-horizon hue shift 60 deg, luma step 0.50 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S11 sky zenith-horizon hue shift 65 deg, luma step 0.64 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S12 sky zenith-horizon hue shift 3 deg, luma step 0.17 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S13 sky zenith-horizon hue shift 0 deg, luma step 0.04 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S14 sky zenith-horizon hue shift 3 deg, luma step 0.02 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S15 sky zenith-horizon hue shift 0 deg, luma step 0.01 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S16 sky zenith-horizon hue shift 68 deg, luma step 0.23 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S17 sky zenith-horizon hue shift 0 deg, luma step 0.76 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S18 sky zenith-horizon hue shift 3 deg, luma step 0.27 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
### Row 5 Vignette class (398/415) FAIL
- FAIL: S01 pool corner/centre 1.019 (0.05-0.4) [M2]
- FAIL: S02 pool corner/centre 1.056 (0.05-0.4) [M2]
- FAIL: S03 pool corner/centre 0.629 (0.05-0.4) [M2]
- FAIL: S04 pool corner/centre 0.968 (0.05-0.4) [M2]
- PASS: S05 pool corner/centre 0.325 (0.05-0.4) [M2]
- FAIL: S06 pool corner/centre 1.214 (0.05-0.4) [M2]
- FAIL: S07 pool corner/centre 1.011 (0.05-0.4) [M2]
- FAIL: S08 daylight corner/centre 1.492 (0.7-0.9) [M2]
- FAIL: S09 daylight corner/centre 1.397 (0.7-0.9) [M2]
- FAIL: S10 daylight corner/centre 1.519 (0.7-0.9) [M2]
- FAIL: S11 daylight corner/centre 2.068 (0.7-0.9) [M2]
- PASS: S12 daylight corner/centre 0.869 (0.7-0.9) [M2]
- FAIL: S13 daylight corner/centre 0.999 (0.7-0.9) [M2]
- FAIL: S14 daylight corner/centre 1.152 (0.7-0.9) [M2]
- FAIL: S15 daylight corner/centre 0.975 (0.7-0.9) [M2]
- FAIL: S16 daylight corner/centre 1.297 (0.7-0.9) [M2]
- FAIL: S17 daylight corner/centre 0.289 (0.7-0.9) [M2]
- PASS: S18 daylight corner/centre 0.855 (0.7-0.9) [M2]
### Row 6 In-shot relights (400) FAIL
- FAIL: 1 relights in the shot list (435 target 2; range 1-2)
- PASS: relight lamp 520-540 = 20 f (15-33 f)
- FAIL: relight lamp ambient change -0 % (-40..+60 %, visible >= 10 %) [M1]
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- FAIL: S01 set ink 0.9 px, coverage 0.51 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S01 hero contour lit 2.8 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S02 set ink 10.5 px, coverage 0.71 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S02 hero contour lit 2.8 px / shadow 10.5 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S03 set ink 8.6 px, coverage 1.21 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S03 hero contour lit 6.4 px / shadow 6.6 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S04 set ink 1.7 px, coverage 1.51 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S04 hero contour lit 2.8 px / shadow 4.5 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S05 set ink 0.9 px, coverage 1.26 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S05 hero contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- PASS: S06 set ink 2.8 px, coverage 2.98 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S06 hero contour lit 2.8 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S07 set ink 2.8 px, coverage 6.39 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S07 hero contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S08 set ink 0.9 px, coverage 6.71 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S08 hero contour lit 2.8 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- PASS: S09 set ink 2.8 px, coverage 0.55 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S09 hero contour lit 4.7 px / shadow 6.6 px (4-8 / 8-20 px @1080, 434f) [M1]
- PASS: S10 set ink 2.8 px, coverage 2.38 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S10 hero contour lit 4.5 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S11 set ink 4.7 px, coverage 2.53 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S11 hero contour lit 6.6 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S12 set ink 0.9 px, coverage 0.89 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S12 hero contour lit 0.9 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S13 set ink 0.9 px, coverage 1.69 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S13 hero contour lit 0.9 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S14 set ink 1.7 px, coverage 1.96 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S14 hero contour lit 3.6 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- PASS: S15 set ink 0.9 px, coverage 0.10 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S15 hero contour lit 4.7 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S16 set ink 0.9 px, coverage 0.61 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S16 hero contour lit 0.9 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S17 set ink 25.7 px, coverage 1.27 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S17 hero contour lit 10.5 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S18 set ink 0.9 px, coverage 4.42 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S18 hero contour lit 0.9 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
### Row 8 Surface texture / detail gate (399/413/434a) FAIL
- FAIL: lap_var_1080 median 83 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: Sobel>60 share 7.2 %, at 120 px 20.1 % (printed; 434a names floors for PBR and storybook only)
- per scene lap: S02 51, S12 52, S17 53, S14 54, S01 55, S04 67, S15 73, S03 75, S07 81, S09 83, S05 91, S10 107, S11 110, S13 111, S06 129, S16 131, S18 145, S08 242
### Row 9 Costume texture (411c) PENDING
- PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 10 Character shading + flat heads (411a) FAIL
- FAIL: S01 hero torso falloff 83.9 % (cylinder 10-15 %) [M1]
- FAIL: S01 hero head flat: luma std 0.042 (<= 0.05), rgb [190, 209, 252] cream order False [INF]
- FAIL: S02 hero torso falloff 36.0 % (cylinder 10-15 %) [M1]
- FAIL: S02 hero head flat: luma std 0.017 (<= 0.05), rgb [155, 168, 212] cream order False [INF]
- FAIL: S03 hero torso falloff 0.6 % (cylinder 10-15 %) [M1]
- FAIL: S03 hero head flat: luma std 0.381 (<= 0.05), rgb [12, 74, 56] cream order False [INF]
- FAIL: S04 hero torso falloff 38.2 % (cylinder 10-15 %) [M1]
- FAIL: S04 hero head flat: luma std 0.059 (<= 0.05), rgb [193, 209, 253] cream order False [INF]
- FAIL: S05 hero torso falloff 1.9 % (cylinder 10-15 %) [M1]
- FAIL: S05 hero head flat: luma std 0.182 (<= 0.05), rgb [203, 102, 79] cream order True [INF]
- FAIL: S06 hero torso falloff 40.5 % (cylinder 10-15 %) [M1]
- FAIL: S06 hero head flat: luma std 0.017 (<= 0.05), rgb [130, 150, 204] cream order False [INF]
- FAIL: S07 hero torso falloff 6.0 % (cylinder 10-15 %) [M1]
- FAIL: S07 hero head flat: luma std 0.019 (<= 0.05), rgb [70, 82, 113] cream order False [INF]
- FAIL: S08 hero torso falloff 39.7 % (cylinder 10-15 %) [M1]
- FAIL: S08 hero head flat: luma std 0.234 (<= 0.05), rgb [174, 167, 209] cream order False [INF]
- FAIL: S09 hero torso falloff 85.4 % (cylinder 10-15 %) [M1]
- FAIL: S09 hero head flat: luma std 0.007 (<= 0.05), rgb [192, 192, 235] cream order False [INF]
- FAIL: S10 hero torso falloff 82.4 % (cylinder 10-15 %) [M1]
- FAIL: S10 hero head flat: luma std 0.086 (<= 0.05), rgb [0, 109, 55] cream order False [INF]
- PASS: S11 hero torso falloff 11.3 % (cylinder 10-15 %) [M1]
- FAIL: S11 hero head flat: luma std 0.033 (<= 0.05), rgb [9, 53, 41] cream order False [INF]
- FAIL: S12 hero torso falloff 4.5 % (cylinder 10-15 %) [M1]
- FAIL: S12 hero head flat: luma std 0.030 (<= 0.05), rgb [216, 229, 233] cream order False [INF]
- FAIL: S13 hero torso falloff 67.0 % (cylinder 10-15 %) [M1]
- FAIL: S13 hero head flat: luma std 0.128 (<= 0.05), rgb [153, 175, 197] cream order False [INF]
- FAIL: S14 hero torso falloff 64.9 % (cylinder 10-15 %) [M1]
- PASS: S14 hero head flat: luma std 0.016 (<= 0.05), rgb [122, 32, 10] cream order True [INF]
- FAIL: S15 hero torso falloff 3.0 % (cylinder 10-15 %) [M1]
- FAIL: S15 hero head flat: luma std 0.072 (<= 0.05), rgb [223, 176, 118] cream order True [INF]
- FAIL: S16 hero torso falloff 6.1 % (cylinder 10-15 %) [M1]
- FAIL: S16 hero head flat: luma std 0.026 (<= 0.05), rgb [58, 150, 102] cream order False [INF]
- FAIL: S17 hero torso falloff 86.5 % (cylinder 10-15 %) [M1]
- FAIL: S17 hero head flat: luma std 0.066 (<= 0.05), rgb [236, 228, 224] cream order True [INF]
- FAIL: S18 hero torso falloff 41.0 % (cylinder 10-15 %) [M1]
- FAIL: S18 hero head flat: luma std 0.201 (<= 0.05), rgb [173, 117, 58] cream order True [INF]
### Row 11 Directional rim light (411b) PENDING
- PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 12 Pale sticker rim (433) FAIL
- PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number)
- FAIL: S01 busy/dark scene without pale_rim: true (433)
- FAIL: S02 busy/dark scene without pale_rim: true (433)
- FAIL: S03 busy/dark scene without pale_rim: true (433)
- FAIL: S04 busy/dark scene without pale_rim: true (433)
- FAIL: S05 busy/dark scene without pale_rim: true (433)
- FAIL: S06 busy/dark scene without pale_rim: true (433)
- FAIL: S07 busy/dark scene without pale_rim: true (433)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) FAIL
- PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- FAIL: S01 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S02 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S03 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S04 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S05 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S06 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S07 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S08 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S09 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S10 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S11 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S12 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S13 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S14 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S15 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S16 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S17 shadow system None: must be 'directional' (one per character, no blob)
- FAIL: S18 shadow system None: must be 'directional' (one per character, no blob)
- PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 14 Indoor window/lamp light + shadow (429) PASS
- PASS: no indoor scene that needs it (declared by the shot list)
### Row 15 Specular + bloom, reflective hero (404/420) FAIL
- FAIL: S01 p98 peak 0.923 (real highlight spike 0.93-1.0) [M1]
- FAIL: S02 p98 peak 0.917 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- FAIL: S04 p98 peak 0.915 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.938 (real highlight spike 0.93-1.0) [M1]
- FAIL: S06 p98 peak 0.906 (real highlight spike 0.93-1.0) [M1]
- FAIL: S07 p98 peak 0.873 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.958 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.931 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.940 (real highlight spike 0.93-1.0) [M1]
- FAIL: S11 p98 peak 0.883 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.953 (real highlight spike 0.93-1.0) [M1]
- FAIL: S14 p98 peak 0.727 (real highlight spike 0.93-1.0) [M1]
- FAIL: S15 p98 peak 0.890 (real highlight spike 0.93-1.0) [M1]
- FAIL: S16 p98 peak 0.887 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.967 (real highlight spike 0.93-1.0) [M1]
- FAIL: S18 p98 peak 0.914 (real highlight spike 0.93-1.0) [M1]
- FAIL: PBR or dark/storm build names no reflective hero surface (420)
- FAIL: roughness_range of hero materials not given (dump it from the blend)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) FAIL
- FAIL: 0 foreground-bokeh shots = 0 % (>= 1 on a close-up/OTS, <= 25 %)
- FAIL: 0 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) FAIL
- FAIL: 0 named 2D FX cards (435 target 4; range 1-4)
- PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 18 Comic floods / hue swaps / rubber limbs (430) PENDING
- PASS: 1 gag cards (max 2)
- PASS: gag 'noodle' 62 f (60-120 f = 2-4 s)
- PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 19 Skin and warm colour protection (355/369) FAIL
- FAIL: S01 hero G/R 0.585 B/R 0.505 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S02 hero G/R 0.772 B/R 0.752 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S03 hero G/R 0.956 B/R 0.892 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S04 hero G/R 0.792 B/R 0.790 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S05 hero G/R 0.590 B/R 0.419 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S07 hero G/R 0.914 B/R 0.741 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S08 hero G/R 0.493 B/R 0.359 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S09 hero G/R 0.779 B/R 0.667 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S10 hero G/R 0.649 B/R 0.667 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S11 hero G/R 0.615 B/R 0.356 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S14 hero G/R 0.655 B/R 0.352 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S15 hero G/R 0.715 B/R 0.293 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S16 hero G/R 0.873 B/R 0.874 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S17 hero G/R 0.921 B/R 0.909 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S18 hero G/R 0.679 B/R 0.339 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PENDING
- PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 21 Head size + taller build (406/412) PENDING
- PASS: S01 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S02 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S03 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S04 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S07 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S08 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S09 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S11 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S12 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S13 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S14 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S15 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S17 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S18 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PENDING: upright build in H (BODY336 / rigcheck) missing in --probes
### Row 22 Prop state log + easter eggs (405/423) PENDING
- PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 23 Encode and colour fidelity (434c) FAIL
- FAIL: max GOP 250 f (<= 15) [M1]
- FAIL: bright red emissive HSV S p95 1.00 (<= 0.88; 0 = no red emissive) [M1]
- FAIL: B or R > 250 share: median 1.5 %, worst scene 13.3 % (<= 8 %) [M1]
- PASS: red chroma bleed Cr p90 3.06 (<= 6.0) [CAL hp_edge_p90 x0.81, rank corr 0.13 vs Antigravity]
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 4.23 (>= 3.0), raw plate L 0.15
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PENDING
- PASS: thumbnail lap_120 / lap_1080 median 21.21 (>= 1.5; Rick median 2.16) [M1]; lowest S18 12.12
- PASS: tritan shift 0.1 % (<= 8.0 %) [CAL dE 43.0]
- PASS: protan shift 0.2 % (<= 6.5 %) [CAL dE 43.0]
- PASS: deutan shift 0.2 % (<= 6.5 %) [CAL dE 43.0]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S03 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S17 focal face out of top 14 % / right 16 % (ok)
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
### Row 26 Palette and hue family (397/413) FAIL
- FAIL: S01 palette #b9caf1 #36181b #01572f #211a60 #3f60ba vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 20 deg (<= 20) [INF]
- FAIL: S02 palette #95a3cb #271b35 #1a0b0a #011d0f #e1e4e4 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 30 deg (<= 20) [INF]
- PASS: S03 palette #0d332d #f9f0df #c4d0e5 #887779 #9b0c15 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 14 deg (<= 20) [INF]
- PASS: S04 palette #bacaf1 #431d16 #20252e #5e341f #3d58b0 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 15 deg (<= 20) [INF]
- PASS: S05 palette #67574b #382934 #4c0f05 #f8e0bf #c99366 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 19 deg (<= 20) [INF]
- PASS: S06 palette #788bc5 #8ea4dc #bfcde8 #183336 #3e55a5 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 16 deg (<= 20) [INF]
- PASS: S07 palette #4b5676 #3b4667 #d4c0a1 #2a213f #a4b6d9 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 15 deg (<= 20) [INF]
- FAIL: S08 palette #9eb1d3 #bb5941 #5ea1d5 #2e304e #e9e6de vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 30 deg (<= 20) [INF]
- FAIL: S09 palette #7c6e98 #a3b0d4 #d3cce9 #012111 #271f33 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 40 deg (<= 20) [INF]
- FAIL: S10 palette #a2b9d6 #035d36 #cbdaea #222520 #6a7389 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 44 deg (<= 20) [INF]
- FAIL: S11 palette #8197b3 #bbc8df #02311a #2f1d2d #475779 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 46 deg (<= 20) [INF]
- FAIL: S12 palette #07618b #99b4cc #cfdbe4 #383841 #447a9c vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 37 deg (<= 20) [INF]
- FAIL: S13 palette #94a6bb #1b2423 #bcc8d9 #5e5e5c #e7edf4 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 48 deg (<= 20) [INF]
- FAIL: S14 palette #661b09 #bf946d #261916 #896c45 #b85d25 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 41 deg (<= 20) [INF]
- FAIL: S15 palette #aeadae #eba438 #cdd8e6 #78736e #edcc77 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 64 deg (<= 20) [INF]
- FAIL: S16 palette #cbc4c2 #83838f #063c1f #2f8052 #595155 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 94 deg (<= 20) [INF]
- PASS: S17 palette #291a2f #e9e0dd #9394b8 #c8b8cd #6d606e vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 6 deg (<= 20) [INF]
- FAIL: S18 palette #774a25 #a1652d #39421a #728451 #cdc7ba vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 67 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) FAIL
- PASS: S01 grain sigma 0.00 % (inked: none (<= 0.6 %)) [INF]
- PASS: S02 grain sigma 0.00 % (inked: none (<= 0.6 %)) [INF]
- PASS: S03 grain sigma 0.06 % (inked: none (<= 0.6 %)) [INF]
- PASS: S04 grain sigma 0.00 % (inked: none (<= 0.6 %)) [INF]
- PASS: S05 grain sigma 0.20 % (inked: none (<= 0.6 %)) [INF]
- PASS: S06 grain sigma 0.31 % (inked: none (<= 0.6 %)) [INF]
- PASS: S07 grain sigma 0.34 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S08 grain sigma 0.68 % (inked: none (<= 0.6 %)) [INF]
- PASS: S09 grain sigma 0.03 % (inked: none (<= 0.6 %)) [INF]
- PASS: S10 grain sigma 0.24 % (inked: none (<= 0.6 %)) [INF]
- PASS: S11 grain sigma 0.15 % (inked: none (<= 0.6 %)) [INF]
- PASS: S12 grain sigma 0.07 % (inked: none (<= 0.6 %)) [INF]
- PASS: S13 grain sigma 0.01 % (inked: none (<= 0.6 %)) [INF]
- PASS: S14 grain sigma 0.23 % (inked: none (<= 0.6 %)) [INF]
- PASS: S15 grain sigma 0.24 % (inked: none (<= 0.6 %)) [INF]
- PASS: S16 grain sigma 0.26 % (inked: none (<= 0.6 %)) [INF]
- PASS: S17 grain sigma 0.00 % (inked: none (<= 0.6 %)) [INF]
- PASS: S18 grain sigma 0.58 % (inked: none (<= 0.6 %)) [INF]

## A. Shot list (432 A)
- PASS: genre envelope named: mixed
- PASS: every scene has a beat type
- PASS: every scene has a vignette class
- PASS: one set-ink tier named: hybrid
- PASS: look 410: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 411: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 412: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 429: not needed: no window-lit shot (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 430: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 433: not needed: no busy room (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- FAIL: 1-2 easter eggs per act ([])
- FAIL: PROP_STATE and ORIGIN_PROPS columns present
- FAIL: opener transient within None f of the first action (435 target 1 f; 425 max 3)
- FAIL: portal/occluder archetype not used in an earlier video: None

## F. Pacing (435) and kinetic (385 / 434b)
- FAIL: hook {} (flip >= 40 px/f, or shock inside 1.5 s)
- FAIL: portals + dives + relights 1 in 62.2 s = 1.0 per 60 s (>= 3)
- FAIL: edit mode not named (None)
- PASS: mean scene length 3.46 s; state change target every 1.6 s (listed: ?/s)
- PENDING: kineticcheck.py --json result not given (--kinetic-json)

## 426 print lines
- FAIL: lap_var_1080 median 83 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 21.21 (>= 1.5; Rick median 2.16) [M1]; lowest S18 12.12
- PASS: tritan shift 0.1 % (<= 8.0 %) [CAL dE 43.0]
- PASS: protan shift 0.2 % (<= 6.5 %) [CAL dE 43.0]
- PASS: deutan shift 0.2 % (<= 6.5 %) [CAL dE 43.0]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S03 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S17 focal face out of top 14 % / right 16 % (ok)
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
- PASS: S01 caption WCAG at 360 px 4.23 (>= 3.0), raw plate L 0.15
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- FAIL: max GOP 250 f (<= 15) [M1]
- FAIL: bright red emissive HSV S p95 1.00 (<= 0.88; 0 = no red emissive) [M1]
- FAIL: B or R > 250 share: median 1.5 %, worst scene 13.3 % (<= 8 %) [M1]
- PASS: red chroma bleed Cr p90 3.06 (<= 6.0) [CAL hp_edge_p90 x0.81, rank corr 0.13 vs Antigravity]

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | dark | 0.383 | 0.079 | 0.916 | 0.516 | 1.019 |
| S02 | dark | 0.352 | 0.043 | 0.909 | 0.479 | 1.056 |
| S03 | dark | 0.406 | 0.109 | 0.965 | 0.527 | 0.629 |
| S04 | dark | 0.461 | 0.080 | 0.907 | 0.451 | 0.968 |
| S05 | dark | 0.345 | 0.044 | 0.934 | 0.354 | 0.325 |
| S06 | dark | 0.544 | 0.111 | 0.839 | 0.414 | 1.214 |
| S07 | dark | 0.336 | 0.110 | 0.843 | 0.413 | 1.011 |
| S08 | day | 0.554 | 0.110 | 0.955 | 0.434 | 1.492 |
| S09 | day | 0.534 | 0.096 | 0.880 | 0.325 | 1.397 |
| S10 | day | 0.549 | 0.101 | 0.924 | 0.463 | 1.519 |
| S11 | day | 0.502 | 0.094 | 0.881 | 0.415 | 2.068 |
| S12 | day | 0.544 | 0.156 | 0.921 | 0.495 | 0.869 |
| S13 | day | 0.563 | 0.067 | 0.945 | 0.240 | 0.999 |
| S14 | day | 0.268 | 0.052 | 0.665 | 0.775 | 1.152 |
| S15 | day | 0.668 | 0.438 | 0.875 | 0.194 | 0.975 |
| S16 | day | 0.460 | 0.077 | 0.861 | 0.372 | 1.297 |
| S17 | day | 0.465 | 0.111 | 0.916 | 0.282 | 0.289 |
| S18 | day | 0.410 | 0.110 | 0.862 | 0.509 | 0.855 |
