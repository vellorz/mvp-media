# LOOKCHECK london_style1 stage stills

STYLE: 2 of 27 rows PASS, FAIL list: 1 Tone envelope by genre / beat (FAIL); 2 Chromatic black floor (FAIL); 4 Sky and ambient colour gradient (FAIL); 5 Vignette class (FAIL); 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 8 Surface texture / detail gate (FAIL); 9 Costume texture (PENDING); 10 Character shading + flat heads (FAIL); 11 Directional rim light (PENDING); 12 Pale sticker rim (FAIL); 13 Outdoor directional cast shadow (PENDING); 14 Indoor window/lamp light + shadow (PENDING); 15 Specular + bloom, reflective hero (FAIL); 16 Foreground bokeh + macro DOF (FAIL); 17 2D FX overlay cards (PENDING); 18 Comic floods / hue swaps / rubber limbs (FAIL); 19 Skin and warm colour protection (FAIL); 20 Diegetic data and world text (PENDING); 21 Head size + taller build (FAIL); 22 Prop state log + easter eggs (PENDING); 23 Encode and colour fidelity (FAIL); 25 Print lines: thumb, colour-blind, safe zones (PENDING); 26 Palette and hue family (FAIL); 27 Grain and surface noise (FAIL)
SHOT LIST (432 A): 14 of 14 PASS. PACING (435 F + kinetic): 6 of 8 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **FAIL** | S03 | #05 t39.0s, #19 t29.0s | FAIL: S03 dark luma 0.309 p2 0.091 (band 0.12-0.3) [M2] |
| 2 | Chromatic black floor | 397e | M | **FAIL** | S04 | #24 t55.0s, #08 t65.0s | FAIL: S04 darkest 0.5 % rgb [10, 6, 10] chroma 4 hue 300 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF] |
| 3 | Saturation | 397d | M | **PASS** | S15 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.460 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.66, S02 0.64, S03 0.52, S04 0.60, S05 0.44, S06 0.48, S07 0.40, S08 0.35, S09 0.31, S10 0.47, S11 0.38, S12 0.50, S13 0.42, S14 0.55, S15 0.17, S16 0.42, S17 0.50, S18 0.48 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **FAIL** | S13 | #10 t5.0s, #22 t53.0s | note: S03 exterior with no sky in frame (declared) |
| 5 | Vignette class | 398/415 | M | **FAIL** | S12 | #11 t25.0s, #09 t11.0s | FAIL: S12 open corner/centre 0.942 (0.95-1.05) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S05 | #19 t29.0s, #08 t43.0s | NA-STAGE: relight Savoy door opens, warm flood on the wet street luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S01 | #05 t39.0s, #19 t29.0s | FAIL: S01 set ink 0.9 px, coverage 1.11 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **FAIL** | S17 | #02 t51.0s, #16 t25.0s | FAIL: lap_var_1080 median 412 (>= 600 for hybrid) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S01 | #22 t31.0s, #24 t57.0s | FAIL: S01 cmdo torso falloff 47.3 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 12 | Pale sticker rim | 433 | V+S | **FAIL** | S03 | #05 t39.0s, #19 t29.0s | PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **PENDING** | S01 | #22 t31.0s, #24 t57.0s | PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PENDING** | S14 | #21 t35.0s, #23 t21.0s | PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **FAIL** | S01 | #19 t29.0s, #08 t43.0s | FAIL: S01 p98 peak 0.788 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **FAIL** | S18 | #21 t35.0s, #01 t49.0s | FAIL: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PENDING** | S10 | #04 t47.0s, #15 t33.0s | PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **FAIL** | S16 | #08 t57.0s, #03 t43.0s | FAIL: gag 'noodle arm stretch (430 rubber limb)' overlaps speaking/lip-sync scenes ['S16'] |
| 19 | Skin and warm colour protection | 355/369 | M | **FAIL** | S04 | #05 t39.0s, #19 t29.0s | FAIL: S04 dockA G/R 0.862 B/R 0.748 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PENDING** | S01 | #19 t29.0s, #09 t35.0s | PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 21 | Head size + taller build | 406/412 | M | **FAIL** | S05 | #22 t31.0s, #24 t57.0s | FAIL: S05 medium head 14 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PENDING** | S01 | #22 t31.0s, #17 t29.0s | PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 23 | Encode and colour fidelity | 434c | M | **FAIL** | S03 | #05 t39.0s, #19 t29.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.17 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PENDING** | S15 | #08 t57.0s, #03 t43.0s | PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None |
| 26 | Palette and hue family | 397/413 | M+S | **FAIL** | S07 | #05 t39.0s, #12 t57.0s | FAIL: S07 palette #313952 #627097 #1a1b2c #485577 #d1c8ae vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 22 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **FAIL** | S01 | #05 t39.0s, #19 t29.0s | FAIL: S01 grain sigma 0.78 % (inked: none (<= 0.6 %)) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) FAIL
- PASS: S01 dark luma 0.246 p2 0.045 (band 0.12-0.3) [M2]
- PASS: S01 speaking face p98 0.977 (>= 0.85, 397b) [M2]
- PASS: S02 dark luma 0.264 p2 0.059 (band 0.12-0.3) [M2]
- PASS: S02 speaking face p98 0.976 (>= 0.85, 397b) [M2]
- FAIL: S03 dark luma 0.309 p2 0.091 (band 0.12-0.3) [M2]
- FAIL: S03 dark beat: no speaking head_boxes given to check face p98 >= 0.85
- PASS: S04 dark luma 0.278 p2 0.050 (band 0.12-0.3) [M2]
- PASS: S04 speaking face p98 0.956 (>= 0.85, 397b) [M2]
- PASS: S05 dark luma 0.272 p2 0.045 (band 0.12-0.3) [M2]
- PASS: S05 speaking face p98 0.952 (>= 0.85, 397b) [M2]
- FAIL: S06 dark luma 0.323 p2 0.064 (band 0.12-0.3) [M2]
- PASS: S06 speaking face p98 0.984 (>= 0.85, 397b) [M2]
- FAIL: S07 dark luma 0.311 p2 0.046 (band 0.12-0.3) [M2]
- PASS: S07 speaking face p98 0.928 (>= 0.85, 397b) [M2]
- PASS: S08 day luma 0.440 p2 0.086 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.506 p2 0.099 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 day luma 0.433 p2 0.065 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 day luma 0.449 p2 0.065 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 day luma 0.519 p2 0.120 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 day luma 0.547 p2 0.097 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S14 lit luma 0.337 p2 0.038 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S15 day luma 0.555 p2 0.109 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16 day luma 0.498 p2 0.116 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S17 lit luma 0.280 p2 0.050 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S18 lit luma 0.296 p2 0.060 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: whole-video luma 0.383 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.977 (<= 0.985, 414)
### Row 2 Chromatic black floor (397e) FAIL
- PASS: S01 darkest 0.5 % rgb [1, 8, 22] chroma 21 hue 219 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S02 darkest 0.5 % rgb [12, 9, 15] chroma 6 hue 270 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S03 darkest 0.5 % rgb [24, 18, 31] chroma 13 hue 267 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- FAIL: S04 darkest 0.5 % rgb [10, 6, 10] chroma 4 hue 300 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- FAIL: S05 darkest 0.5 % rgb [41, 0, 0] chroma 41 hue 0 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S06 darkest 0.5 % rgb [0, 12, 34] chroma 34 hue 219 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S07 darkest 0.5 % rgb [8, 5, 11] chroma 6 hue 270 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S08 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S09 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S10 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S11 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S12 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S13 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S14 pure-black share 0.01 % (< 0.1 %, 317/414)
- PASS: S15 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S16 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S17 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S18 pure-black share 0.00 % (< 0.1 %, 317/414)
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.460 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.66, S02 0.64, S03 0.52, S04 0.60, S05 0.44, S06 0.48, S07 0.40, S08 0.35, S09 0.31, S10 0.47, S11 0.38, S12 0.50, S13 0.42, S14 0.55, S15 0.17, S16 0.42, S17 0.50, S18 0.48
### Row 4 Sky and ambient colour gradient (397/400/414) FAIL
- PASS: S01 sky zenith-horizon hue shift 1 deg, luma step 0.18 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S02 sky zenith-horizon hue shift 0 deg, luma step 0.18 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S03 exterior with no sky in frame (declared)
- PASS: S04 sky zenith-horizon hue shift 0 deg, luma step 0.18 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S05 exterior with no sky in frame (declared)
- note: S06 exterior with no sky in frame (declared)
- note: S07 exterior with no sky in frame (declared)
- note: S08 exterior with no sky in frame (declared)
- PASS: S09 sky zenith-horizon hue shift 18 deg, luma step 0.15 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S10 sky zenith-horizon hue shift 49 deg, luma step 0.03 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S11 sky zenith-horizon hue shift 21 deg, luma step 0.06 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S12 sky zenith-horizon hue shift 1 deg, luma step 0.12 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- FAIL: S13 sky zenith-horizon hue shift 0 deg, luma step 0.06 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S15 exterior with no sky in frame (declared)
- note: S16 exterior with no sky in frame (declared)
- PASS: S17 sky zenith-horizon hue shift 11 deg, luma step 0.25 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S18 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) FAIL
- PASS: S01 pool corner/centre 0.200 (0.05-0.4) [M2]
- PASS: S02 pool corner/centre 0.212 (0.05-0.4) [M2]
- PASS: S03 pool corner/centre 0.225 (0.05-0.4) [M2]
- PASS: S04 pool corner/centre 0.210 (0.05-0.4) [M2]
- PASS: S05 pool corner/centre 0.209 (0.05-0.4) [M2]
- PASS: S06 pool corner/centre 0.201 (0.05-0.4) [M2]
- PASS: S07 pool corner/centre 0.202 (0.05-0.4) [M2]
- PASS: S08 daylight corner/centre 0.779 (0.7-0.9) [M2]
- PASS: S09 daylight corner/centre 0.762 (0.7-0.9) [M2]
- PASS: S10 daylight corner/centre 0.785 (0.7-0.9) [M2]
- PASS: S11 daylight corner/centre 0.790 (0.7-0.9) [M2]
- FAIL: S12 open corner/centre 0.942 (0.95-1.05) [M2]
- PASS: S13 daylight corner/centre 0.850 (0.7-0.9) [M2]
- PASS: S14 pool corner/centre 0.188 (0.05-0.4) [M2]
- PASS: S15 daylight corner/centre 0.798 (0.7-0.9) [M2]
- PASS: S16 daylight corner/centre 0.806 (0.7-0.9) [M2]
- PASS: S17 pool corner/centre 0.183 (0.05-0.4) [M2]
- PASS: S18 pool corner/centre 0.188 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight Savoy door opens, warm flood on the wet street 440-462 = 22 f (15-33 f)
- NA-STAGE: relight Savoy door opens, warm flood on the wet street luma curve (-40..+60 %) needs the video
- PASS: relight Trafalgar tree lights on at 6 PM (ambient dims, bulbs hot) 1716-1734 = 18 f (15-33 f)
- NA-STAGE: relight Trafalgar tree lights on at 6 PM (ambient dims, bulbs hot) luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- FAIL: S01 set ink 0.9 px, coverage 1.11 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S01 cmdo contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S02 set ink 0.9 px, coverage 1.65 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S02 cmdo contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S03 set ink 6.6 px, coverage 2.00 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S04 set ink 0.9 px, coverage 1.34 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S04 dockA contour lit 0.9 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S04 dockB contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S04 cmdo contour lit 1.7 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S05 set ink 0.9 px, coverage 3.35 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S05 offA contour lit 2.8 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S05 offB contour lit 4.7 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S06 set ink 0.9 px, coverage 1.74 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S06 offA contour lit 0.9 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S06 offB contour lit 0.9 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S07 set ink 0.9 px, coverage 2.06 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S07 offB contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S08 set ink 0.9 px, coverage 8.86 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S08 kidA contour lit 8.6 px / shadow 8.6 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S08 visW contour lit 2.8 px / shadow 3.6 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S08 visM contour lit 0.9 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S08 kidB contour lit 4.7 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S09 set ink 0.9 px, coverage 3.31 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S10 set ink 0.9 px, coverage 4.14 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S10 mayor contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S10 lordm contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S11 set ink 0.9 px, coverage 1.55 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S11 kidA contour lit 2.8 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S11 kidB contour lit 2.8 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S12 set ink 0.9 px, coverage 5.89 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S13 set ink 0.9 px, coverage 2.89 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S14 set ink 6.6 px, coverage 9.26 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S15 set ink 0.9 px, coverage 3.31 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S16 set ink 0.9 px, coverage 0.48 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S16 visW contour lit 0.9 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S16 visM contour lit 0.9 px / shadow 1.7 px (4-8 / 8-20 px @1080, 434f) [M1]
- FAIL: S17 set ink 0.9 px, coverage 0.71 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S18 set ink 0.9 px, coverage 4.93 % (hybrid 2-4 px on props, walls 0 px (coverage < 5 %)) [M1 bands, CAL measurer]
- FAIL: S18 vendor contour lit 0.9 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f) [M1]
### Row 8 Surface texture / detail gate (399/413/434a) FAIL
- FAIL: lap_var_1080 median 412 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: Sobel>60 share 12.0 %, at 120 px 22.7 % (printed; 434a names floors for PBR and storybook only)
- per scene lap: S17 183, S14 283, S12 286, S03 359, S16 362, S01 377, S02 380, S18 392, S13 405, S05 419, S07 506, S10 511, S06 538, S11 552, S04 575, S09 651, S08 661, S15 763
### Row 9 Costume texture (411c) PENDING
- PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 10 Character shading + flat heads (411a) FAIL
- FAIL: S01 cmdo torso falloff 47.3 % (cylinder 10-15 %) [M1]
- FAIL: S01 cmdo head flat: luma std 0.222 (<= 0.05), rgb [252, 241, 218] cream order True [INF]
- FAIL: S02 cmdo torso falloff 76.8 % (cylinder 10-15 %) [M1]
- FAIL: S02 cmdo head flat: luma std 0.228 (<= 0.05), rgb [251, 240, 218] cream order True [INF]
- FAIL: S04 dockA torso falloff 55.4 % (cylinder 10-15 %) [M1]
- FAIL: S04 dockB torso falloff 81.7 % (cylinder 10-15 %) [M1]
- FAIL: S04 cmdo torso falloff 53.7 % (cylinder 10-15 %) [M1]
- FAIL: S04 dockA head flat: luma std 0.102 (<= 0.05), rgb [248, 211, 185] cream order True [INF]
- FAIL: S04 dockB head flat: luma std 0.099 (<= 0.05), rgb [181, 162, 145] cream order True [INF]
- FAIL: S04 cmdo head flat: luma std 0.193 (<= 0.05), rgb [244, 238, 231] cream order True [INF]
- FAIL: S05 offA torso falloff 82.2 % (cylinder 10-15 %) [M1]
- FAIL: S05 offB torso falloff 54.9 % (cylinder 10-15 %) [M1]
- PASS: S05 offA head flat: luma std 0.040 (<= 0.05), rgb [122, 98, 77] cream order True [INF]
- PASS: S05 offB head flat: luma std 0.030 (<= 0.05), rgb [128, 101, 79] cream order True [INF]
- FAIL: S06 offA torso falloff 37.8 % (cylinder 10-15 %) [M1]
- FAIL: S06 offB torso falloff 73.3 % (cylinder 10-15 %) [M1]
- FAIL: S06 offA head flat: luma std 0.295 (<= 0.05), rgb [254, 232, 206] cream order True [INF]
- FAIL: S06 offB head flat: luma std 0.248 (<= 0.05), rgb [201, 185, 163] cream order True [INF]
- FAIL: S07 offB torso falloff 62.0 % (cylinder 10-15 %) [M1]
- FAIL: S07 offB head flat: luma std 0.304 (<= 0.05), rgb [200, 183, 161] cream order True [INF]
- FAIL: S08 kidA torso falloff 29.7 % (cylinder 10-15 %) [M1]
- FAIL: S08 visW torso falloff 75.9 % (cylinder 10-15 %) [M1]
- FAIL: S08 visM torso falloff 24.6 % (cylinder 10-15 %) [M1]
- FAIL: S08 kidB torso falloff 53.5 % (cylinder 10-15 %) [M1]
- FAIL: S08 kidA head flat: luma std 0.146 (<= 0.05), rgb [163, 149, 136] cream order True [INF]
- FAIL: S08 visW head flat: luma std 0.115 (<= 0.05), rgb [242, 237, 230] cream order True [INF]
- FAIL: S08 visM head flat: luma std 0.106 (<= 0.05), rgb [211, 198, 186] cream order True [INF]
- FAIL: S08 kidB head flat: luma std 0.110 (<= 0.05), rgb [235, 218, 204] cream order True [INF]
- FAIL: S10 mayor torso falloff 27.4 % (cylinder 10-15 %) [M1]
- FAIL: S10 lordm torso falloff 42.8 % (cylinder 10-15 %) [M1]
- FAIL: S10 mayor head flat: luma std 0.109 (<= 0.05), rgb [193, 177, 160] cream order True [INF]
- FAIL: S10 lordm head flat: luma std 0.052 (<= 0.05), rgb [196, 176, 159] cream order True [INF]
- FAIL: S11 kidA torso falloff 20.7 % (cylinder 10-15 %) [M1]
- FAIL: S11 kidB torso falloff 31.6 % (cylinder 10-15 %) [M1]
- FAIL: S11 kidA head flat: luma std 0.161 (<= 0.05), rgb [198, 181, 166] cream order True [INF]
- FAIL: S11 kidB head flat: luma std 0.085 (<= 0.05), rgb [217, 202, 191] cream order True [INF]
- FAIL: S16 visW torso falloff 24.0 % (cylinder 10-15 %) [M1]
- FAIL: S16 visM torso falloff 20.7 % (cylinder 10-15 %) [M1]
- FAIL: S16 visW head flat: luma std 0.183 (<= 0.05), rgb [255, 248, 237] cream order True [INF]
- FAIL: S16 visM head flat: luma std 0.202 (<= 0.05), rgb [254, 245, 239] cream order True [INF]
- FAIL: S18 vendor torso falloff 56.2 % (cylinder 10-15 %) [M1]
- PASS: S18 vendor head flat: luma std 0.044 (<= 0.05), rgb [130, 113, 96] cream order True [INF]
### Row 11 Directional rim light (411b) PENDING
- PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 12 Pale sticker rim (433) FAIL
- PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number)
- FAIL: S03 busy/dark scene without pale_rim: true (433)
- FAIL: S14 busy/dark scene without pale_rim: true (433)
- FAIL: S17 busy/dark scene without pale_rim: true (433)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) PENDING
- PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 14 Indoor window/lamp light + shadow (429) PENDING
- PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PENDING: verifier answer missing for row 14 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 15 Specular + bloom, reflective hero (404/420) FAIL
- FAIL: S01 p98 peak 0.788 (real highlight spike 0.93-1.0) [M1]
- FAIL: S02 p98 peak 0.840 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.971 (real highlight spike 0.93-1.0) [M1]
- FAIL: S04 p98 peak 0.858 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- FAIL: S06 p98 peak 0.886 (real highlight spike 0.93-1.0) [M1]
- FAIL: S07 p98 peak 0.867 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.933 (real highlight spike 0.93-1.0) [M1]
- FAIL: S09 p98 peak 0.883 (real highlight spike 0.93-1.0) [M1]
- FAIL: S10 p98 peak 0.890 (real highlight spike 0.93-1.0) [M1]
- FAIL: S11 p98 peak 0.907 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.977 (real highlight spike 0.93-1.0) [M1]
- FAIL: S13 p98 peak 0.929 (real highlight spike 0.93-1.0) [M1]
- FAIL: S14 p98 peak 0.743 (real highlight spike 0.93-1.0) [M1]
- FAIL: S15 p98 peak 0.912 (real highlight spike 0.93-1.0) [M1]
- FAIL: S16 p98 peak 0.870 (real highlight spike 0.93-1.0) [M1]
- FAIL: S17 p98 peak 0.574 (real highlight spike 0.93-1.0) [M1]
- FAIL: S18 p98 peak 0.907 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'rain-wet paving and deck puddles' roughness 0.06 (0.04-0.12, read from the blend)
- FAIL: hero material roughness 0.06-0.22 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) FAIL
- FAIL: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %)
- FAIL: S18 occluder blur sigma ~1.0 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PENDING
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'sawdust spray' 18 f (1-23 f), border 3 px (2-4)
- PASS: FX 'tree lights spark burst' 12 f (1-23 f), border 3 px (2-4)
- PASS: FX 'snow burst when the tree lands' 13 f (1-23 f), border 3 px (2-4)
- PASS: FX 'mug steam puffs' 18 f (1-23 f), border 3 px (2-4)
- PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 18 Comic floods / hue swaps / rubber limbs (430) FAIL
- PASS: 1 gag cards (max 2)
- PASS: gag 'noodle arm stretch (430 rubber limb)' 62 f (60-120 f = 2-4 s)
- FAIL: gag 'noodle arm stretch (430 rubber limb)' overlaps speaking/lip-sync scenes ['S16']
- PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 19 Skin and warm colour protection (355/369) FAIL
- PASS: S01 cmdo G/R 0.957 B/R 0.865 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S02 cmdo G/R 0.956 B/R 0.869 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S04 dockA G/R 0.862 B/R 0.748 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S04 dockB G/R 0.899 B/R 0.804 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S04 cmdo G/R 0.614 B/R 0.552 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S05 offA G/R 0.805 B/R 0.627 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S05 offB G/R 0.876 B/R 0.735 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S06 offA G/R 0.921 B/R 0.817 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S06 offB G/R 0.914 B/R 0.804 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S07 offB G/R 0.887 B/R 0.780 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 kidA G/R 0.918 B/R 0.844 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S08 visW G/R 0.489 B/R 0.344 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S08 visM G/R 0.902 B/R 0.808 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 kidB G/R 0.924 B/R 0.855 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 mayor G/R 0.926 B/R 0.853 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S10 lordm G/R 0.899 B/R 0.807 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S11 kidA G/R 0.920 B/R 0.845 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S11 kidB G/R 0.931 B/R 0.880 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S18 vendor G/R 0.699 B/R 0.431 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PENDING
- PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 21 Head size + taller build (406/412) FAIL
- PASS: S01 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S02 medium head 24 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 15 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- FAIL: S05 medium head 14 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S07 close head 39 % W (35-75 % W) [M2]
- PASS: S11 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S11 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 16 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- FAIL: S18 medium head 13 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PENDING: upright build in H (BODY336 / rigcheck) missing in --probes
### Row 22 Prop state log + easter eggs (405/423) PENDING
- PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 23 Encode and colour fidelity (434c) FAIL
- NA-STAGE: GOP needs the encode (checked at gate2)
- FAIL: bright red emissive HSV S p95 1.00 (<= 0.88; 0 = no red emissive) [M1]
- FAIL: B or R > 250 share: median 1.6 %, worst scene 8.1 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.17
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 4.19 (>= 3.0), raw plate L 0.19
- PASS: S02 stroke 5 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 4.19 (>= 3.0), raw plate L 0.32
- PASS: S03 stroke 5 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 4.86 (>= 3.0), raw plate L 0.21
- PASS: S04 stroke 5 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 4.65 (>= 3.0), raw plate L 0.15
- PASS: S05 stroke 5 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 4.60 (>= 3.0), raw plate L 0.23
- PASS: S06 stroke 5 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.69 (>= 3.0), raw plate L 0.20
- PASS: S07 stroke 5 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 4.84 (>= 3.0), raw plate L 0.27
- PASS: S08 stroke 5 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.02 (>= 3.0), raw plate L 0.33
- PASS: S09 stroke 5 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 4.86 (>= 3.0), raw plate L 0.27
- PASS: S10 stroke 5 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 4.64 (>= 3.0), raw plate L 0.28
- PASS: S11 stroke 5 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 4.58 (>= 3.0), raw plate L 0.17
- PASS: S12 stroke 5 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 4.68 (>= 3.0), raw plate L 0.16
- PASS: S13 stroke 5 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 4.70 (>= 3.0), raw plate L 0.25
- PASS: S14 stroke 5 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 4.49 (>= 3.0), raw plate L 0.17
- PASS: S15 stroke 5 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 4.83 (>= 3.0), raw plate L 0.27
- PASS: S16 stroke 5 px (4-6 px mitred, 186)
- PASS: S17 caption WCAG at 360 px 4.29 (>= 3.0), raw plate L 0.17
- PASS: S17 stroke 5 px (4-6 px mitred, 186)
- PASS: S18 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.19
- PASS: S18 stroke 5 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PENDING
- PASS: thumbnail lap_120 / lap_1080 median 3.32 (>= 1.5; Rick median 2.16) [M1]; lowest S15 1.92
- PASS: tritan shift 5.4 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 3.7 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.3 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
### Row 26 Palette and hue family (397/413) FAIL
- PASS: S01 palette #201e23 #695331 #142d6c #3d5db0 #d1d1d6 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 14 deg (<= 20) [INF]
- PASS: S02 palette #171f36 #27499a #583d29 #578f62 #cdced7 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 13 deg (<= 20) [INF]
- PASS: S03 palette #172726 #f5edd4 #1b4db4 #817174 #ab0d19 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 12 deg (<= 20) [INF]
- PASS: S04 palette #2a2126 #123174 #766356 #2f5cc5 #adbbc3 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 15 deg (<= 20) [INF]
- PASS: S05 palette #362a2b #624c3b #3a0804 #f5ddbc #b18656 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 6 deg (<= 20) [INF]
- PASS: S06 palette #6c7eaa #4b5a82 #2c3d5d #132335 #e2ddd4 vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 15 deg (<= 20) [INF]
- FAIL: S07 palette #313952 #627097 #1a1b2c #485577 #d1c8ae vs Rick #05 t39.0 #341015 #19292e #76604b #e4e0e9 #7490a6: hue distance 22 deg (<= 20) [INF]
- FAIL: S08 palette #8295a8 #55677b #2b2334 #8e4936 #cacfd5 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 22 deg (<= 20) [INF]
- FAIL: S09 palette #8f8da9 #63617d #c6c1ce #0e3c20 #b89132 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 35 deg (<= 20) [INF]
- FAIL: S10 palette #5a6a7d #8997a7 #0a6239 #14271e #bdcadb vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 48 deg (<= 20) [INF]
- FAIL: S11 palette #113025 #748294 #4d5a6c #9aa9bf #cad6e6 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 45 deg (<= 20) [INF]
- FAIL: S12 palette #94b2d6 #145374 #27688d #c9ddf0 #312735 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 36 deg (<= 20) [INF]
- FAIL: S13 palette #6992cc #84b2f2 #213b2e #918d81 #d1dae2 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 47 deg (<= 20) [INF]
- FAIL: S14 palette #5a3823 #271713 #7d6041 #b2784c #cca87f vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 46 deg (<= 20) [INF]
- FAIL: S15 palette #9b9c9d #818181 #c38d40 #373237 #dcc79c vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 62 deg (<= 20) [INF]
- FAIL: S16 palette #958e90 #025f2a #c4bebd #605375 #27a469 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 64 deg (<= 20) [INF]
- PASS: S17 palette #21232e #4e427a #7e6ecf #0c664e #6e7231 vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 11 deg (<= 20) [INF]
- FAIL: S18 palette #33281d #545544 #825127 #aa9475 #ece7de vs Rick #08 t57.0 #d9cac0 #11112e #bcb0be #9b8ba8 #915a70: hue distance 64 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) FAIL
- FAIL: S01 grain sigma 0.78 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S02 grain sigma 0.78 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S03 grain sigma 0.91 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S04 grain sigma 0.83 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S05 grain sigma 0.73 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S06 grain sigma 0.89 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S07 grain sigma 0.91 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S08 grain sigma 0.95 % (inked: none (<= 0.6 %)) [INF]
- PASS: S09 grain sigma 0.40 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S10 grain sigma 0.70 % (inked: none (<= 0.6 %)) [INF]
- PASS: S11 grain sigma 0.51 % (inked: none (<= 0.6 %)) [INF]
- PASS: S12 grain sigma 0.29 % (inked: none (<= 0.6 %)) [INF]
- PASS: S13 grain sigma 0.37 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S14 grain sigma 1.02 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S15 grain sigma 1.05 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S16 grain sigma 0.72 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S17 grain sigma 0.78 % (inked: none (<= 0.6 %)) [INF]
- FAIL: S18 grain sigma 0.81 % (inked: none (<= 0.6 %)) [INF]

## A. Shot list (432 A)
- PASS: genre envelope named: mixed
- PASS: every scene has a beat type
- PASS: every scene has a vignette class
- PASS: one set-ink tier named: hybrid
- PASS: look 410: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 411: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 412: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 429: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 430: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 433: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: 1-2 easter eggs per act ([2, 1, 1])
- PASS: PROP_STATE and ORIGIN_PROPS columns present
- PASS: opener transient within 1 f of the first action (435 target 1 f; 425 max 3)
- PASS: portal/occluder archetype not used in an earlier video: number portal: camera flies through the 0 of a 4 m tall year numeral

## F. Pacing (435) and kinetic (385 / 434b)
- PASS: hook {'type': 'shock', 'speed': 0, 't': 0.6} (flip >= 40 px/f, or shock inside 1.5 s)
- PASS: portal at 800 8 f, peak 300 px/f (6-10 f, 250-360)
- PASS: whip at 1150 11 f (10-12)
- PASS: portals + dives + relights 4 in 62.2 s = 3.9 per 60 s (>= 3)
- PASS: MODERN ESCALATION: 8 planned 1 f cuts after 25 s (8)
- PASS: hold 1430-1488 1.93 s reason data (<= 1.0 s; 2-6 s only for data / walk-off / split)
- FAIL: mean scene length 3.65 s; state change target every 1.6 s (listed: 0.62/s)
- NA-STAGE: kineticcheck runs on the video at gate2

## 426 print lines
- FAIL: lap_var_1080 median 412 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 3.32 (>= 1.5; Rick median 2.16) [M1]; lowest S15 1.92
- PASS: tritan shift 5.4 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 3.7 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.3 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
- PASS: S01 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.17
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- FAIL: bright red emissive HSV S p95 1.00 (<= 0.88; 0 = no red emissive) [M1]
- FAIL: B or R > 250 share: median 1.6 %, worst scene 8.1 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | dark | 0.246 | 0.045 | 0.788 | 0.655 | 0.200 |
| S02 | dark | 0.264 | 0.059 | 0.840 | 0.638 | 0.212 |
| S03 | dark | 0.309 | 0.091 | 0.971 | 0.524 | 0.225 |
| S04 | dark | 0.278 | 0.050 | 0.858 | 0.598 | 0.210 |
| S05 | dark | 0.272 | 0.045 | 0.942 | 0.435 | 0.209 |
| S06 | dark | 0.323 | 0.064 | 0.886 | 0.478 | 0.201 |
| S07 | dark | 0.311 | 0.046 | 0.867 | 0.401 | 0.202 |
| S08 | day | 0.440 | 0.086 | 0.933 | 0.352 | 0.779 |
| S09 | day | 0.506 | 0.099 | 0.883 | 0.305 | 0.762 |
| S10 | day | 0.433 | 0.065 | 0.890 | 0.474 | 0.785 |
| S11 | day | 0.449 | 0.065 | 0.907 | 0.383 | 0.790 |
| S12 | day | 0.519 | 0.120 | 0.977 | 0.499 | 0.942 |
| S13 | day | 0.547 | 0.097 | 0.929 | 0.422 | 0.850 |
| S14 | lit | 0.337 | 0.038 | 0.743 | 0.546 | 0.188 |
| S15 | day | 0.555 | 0.109 | 0.912 | 0.174 | 0.798 |
| S16 | day | 0.498 | 0.116 | 0.870 | 0.421 | 0.806 |
| S17 | lit | 0.280 | 0.050 | 0.574 | 0.496 | 0.183 |
| S18 | lit | 0.296 | 0.060 | 0.907 | 0.477 | 0.188 |
