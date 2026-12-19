# LOOKCHECK stockholm stage stills

STYLE: 13 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 9 Costume texture (PENDING); 10 Character shading + flat heads (FAIL); 11 Directional rim light (PENDING); 12 Pale sticker rim (PENDING); 13 Outdoor directional cast shadow (PENDING); 14 Indoor window/lamp light + shadow (PENDING); 17 2D FX overlay cards (PENDING); 18 Comic floods / hue swaps / rubber limbs (PENDING); 20 Diegetic data and world text (PENDING); 22 Prop state log + easter eggs (PENDING); 23 Encode and colour fidelity (NA-STAGE); 27 Grain and surface noise (FAIL); 28 Limb freedom (noodle limbs) (FAIL)
SHOT LIST (432 A): 13 of 14 PASS. PACING (435 F + kinetic): 30 of 34 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 lit luma 0.597 p2 0.137 (band 0.4-0.65, p2>=0.06) [M2] |
| 2 | Chromatic black floor | 397e | M | **PASS** | S01 | #24 t55.0s, #08 t65.0s | PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414) |
| 3 | Saturation | 397d | M | **PASS** | S15 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.428 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.43, S02 0.45, S03 0.44, S04 0.45, S05 0.31, S06 0.46, S07 0.41, S08 0.41, S09 0.44, S10 0.47, S11 0.50, S12 0.49, S13 0.46, S14 0.49, S15 0.24, S16 0.51, S17 0.31 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S07 | #10 t5.0s, #22 t53.0s | note: S05 exterior with no sky in frame (declared) |
| 5 | Vignette class | 398/415 | M | **PASS** | S01 | #17 t33.0s, #21 t37.0s | PASS: S01 pool corner/centre 0.360 (0.05-0.4) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S12 | #08 t57.0s, #21 t35.0s | NA-STAGE: relight POP flash (S12) luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S06 | #08 t57.0s, #03 t43.0s | FAIL: S06 nephew contour lit 6.0 px / shadow 27.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **PASS** | S01 | #08 t69.0s, #22 t55.0s | PASS: lap_var_1080 median 1017 (>= 700 for heavy) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PENDING** | S01 | #21 t35.0s, #07 t21.0s | PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S10 | #21 t35.0s, #23 t21.0s | FAIL: S10 lawyer torso falloff 20.4 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PENDING** | S01 | #21 t35.0s, #23 t21.0s | PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 12 | Pale sticker rim | 433 | V+S | **PENDING** | S02 | #08 t57.0s, #03 t43.0s | PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **PENDING** | S05 | #21 t35.0s, #23 t21.0s | PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PENDING** | S01 | #21 t35.0s, #23 t21.0s | PENDING: verifier answer missing for row 14 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **PASS** | S14 | #08 t57.0s, #21 t35.0s | PASS: S01 p98 peak 0.952 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **PASS** | S08 | #21 t35.0s, #01 t49.0s | PASS: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PENDING** | S01 | #04 t47.0s, #15 t33.0s | PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **PENDING** | S02 | #08 t57.0s, #03 t43.0s | PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 19 | Skin and warm colour protection | 355/369 | M | **PASS** | S02 | #08 t57.0s, #03 t43.0s | PASS: S02 aunt G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PENDING** | S01 | #09 t61.0s, #19 t23.0s | PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 21 | Head size + taller build | 406/412 | M | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: S03 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PENDING** | S01 | #17 t3.0s, #13 t43.0s | PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 23 | Encode and colour fidelity | 434c | M | **NA-STAGE** | S17 | #08 t57.0s, #03 t43.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 caption WCAG at 360 px 3.46 (>= 3.0), raw plate L 0.36 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PASS** | S16 | #08 t57.0s, #03 t43.0s | PASS: thumbnail lap_120 / lap_1080 median 2.54 (>= 1.5; Rick median 2.16) [M1]; lowest S16 2.02 |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #14 t1.0s, #07 t5.0s | PASS: S01 palette #bfb082 #eedaa7 #978668 #673c28 #a45b22 vs Rick #14 t1.0 #8c868c #816951 #533c32 #f1d787 #c19c65: hue distance 1 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **FAIL** | S08 | #08 t57.0s, #03 t43.0s | FAIL: S08 grain sigma 1.15 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) PASS
- PASS: S01 lit luma 0.597 p2 0.137 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S02 lit luma 0.459 p2 0.107 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S03 lit luma 0.467 p2 0.102 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S04 lit luma 0.458 p2 0.104 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05 day luma 0.474 p2 0.096 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S06 lit luma 0.436 p2 0.100 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S07 day luma 0.526 p2 0.081 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S08 lit luma 0.461 p2 0.110 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 lit luma 0.505 p2 0.104 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 lit luma 0.443 p2 0.109 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 lit luma 0.430 p2 0.168 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 lit luma 0.456 p2 0.127 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 lit luma 0.497 p2 0.124 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S14 lit luma 0.420 p2 0.112 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S15 lit luma 0.604 p2 0.124 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16 lit luma 0.429 p2 0.102 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S17 day luma 0.488 p2 0.115 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: whole-video luma 0.476 vs daylight 0.38-0.62 [M2]
- PASS: highest scene p98 median 0.957 (<= 0.985, 414)
### Row 2 Chromatic black floor (397e) PASS
- PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S02 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S03 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S04 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S06 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S07 pure-black share 0.00 % (< 0.1 %, 317/414)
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
- note: no dark beat in the shot list, so only the no-pure-black line applies
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.428 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.43, S02 0.45, S03 0.44, S04 0.45, S05 0.31, S06 0.46, S07 0.41, S08 0.41, S09 0.44, S10 0.47, S11 0.50, S12 0.49, S13 0.46, S14 0.49, S15 0.24, S16 0.51, S17 0.31
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- note: S05 exterior with no sky in frame (declared)
- PASS: S07 sky zenith-horizon hue shift 52 deg, luma step 0.24 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S17 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) PASS
- PASS: S01 pool corner/centre 0.360 (0.05-0.4) [M2]
- PASS: S02 pool corner/centre 0.353 (0.05-0.4) [M2]
- PASS: S03 pool corner/centre 0.362 (0.05-0.4) [M2]
- PASS: S04 pool corner/centre 0.365 (0.05-0.4) [M2]
- PASS: S05 daylight corner/centre 0.821 (0.7-0.9) [M2]
- PASS: S06 pool corner/centre 0.355 (0.05-0.4) [M2]
- PASS: S07 daylight corner/centre 0.818 (0.7-0.9) [M2]
- PASS: S08 pool corner/centre 0.361 (0.05-0.4) [M2]
- PASS: S09 pool corner/centre 0.360 (0.05-0.4) [M2]
- PASS: S10 pool corner/centre 0.369 (0.05-0.4) [M2]
- PASS: S11 pool corner/centre 0.362 (0.05-0.4) [M2]
- PASS: S12 pool corner/centre 0.359 (0.05-0.4) [M2]
- PASS: S13 pool corner/centre 0.364 (0.05-0.4) [M2]
- PASS: S14 pool corner/centre 0.374 (0.05-0.4) [M2]
- PASS: S15 pool corner/centre 0.358 (0.05-0.4) [M2]
- PASS: S16 pool corner/centre 0.359 (0.05-0.4) [M2]
- PASS: S17 daylight corner/centre 0.780 (0.7-0.9) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight POP flash (S12) 1240-1256 = 16 f (15-33 f)
- NA-STAGE: relight POP flash (S12) luma curve (-40..+60 %) needs the video
- PASS: relight hall lights up on prize day (S14) 1404-1430 = 26 f (15-33 f)
- NA-STAGE: relight hall lights up on prize day (S14) luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 1.29 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S02 thin set+cast ink coverage 6.00 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S02 aunt contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 6.65 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S03 helper contour lit 7.0 px / shadow 17.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 inventor contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S04 thin set+cast ink coverage 5.24 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S04 aunt contour lit 6.5 px / shadow 17.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S04 nephew contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S04 niece contour lit 8.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 6.78 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S05 helper contour lit 7.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 thin set+cast ink coverage 6.49 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S06 aunt contour lit 7.0 px / shadow 19.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S06 nephew contour lit 6.0 px / shadow 27.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 4.14 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S07 helper contour lit 5.0 px / shadow 8.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 thin set+cast ink coverage 3.80 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S08 aunt contour lit 8.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 helper contour lit 5.0 px / shadow 8.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 lawyer contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 state contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S09 thin set+cast ink coverage 3.34 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S09 aunt contour lit 6.0 px / shadow 19.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 thin set+cast ink coverage 4.67 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S10 aunt contour lit 6.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 helper contour lit 6.0 px / shadow 8.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 lawyer contour lit 6.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 1.15 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S12 thin set+cast ink coverage 1.47 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S13 thin set+cast ink coverage 2.46 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S14 thin set+cast ink coverage 4.76 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S14 gM contour lit 7.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S14 laureate contour lit 7.0 px / shadow 13.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S15 thin set+cast ink coverage 1.81 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S16 thin set+cast ink coverage 5.13 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S16 inventor contour lit 7.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 witA contour lit 7.0 px / shadow 20.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 witB contour lit 7.0 px / shadow 17.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S17 thin set+cast ink coverage 2.43 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
### Row 8 Surface texture / detail gate (399/413/434a) PASS
- PASS: lap_var_1080 median 1017 (>= 700 for heavy) [M1, lap1080.py exact]
- PASS: Sobel>60 at 120 px 35.3 % (storybook >= 30 %) [M1, CAL]
- per scene lap: S01 95, S13 110, S15 203, S11 215, S12 245, S07 810, S08 935, S09 976, S17 1017, S05 1108, S02 1254, S10 1318, S03 1322, S04 1459, S16 1468, S14 1483, S06 1561
### Row 9 Costume texture (411c) PENDING
- PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 10 Character shading + flat heads (411a) FAIL
- PASS: S02 aunt torso falloff 13.2 % (cylinder 10-15 %) [M1]
- PASS: S02 aunt head flat: luma std 0.003 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S03 helper torso falloff 11.8 % (cylinder 10-15 %) [M1]
- PASS: S03 inventor torso falloff 13.4 % (cylinder 10-15 %) [M1]
- PASS: S03 helper head flat: luma std 0.023 (<= 0.05), rgb [221, 203, 190] cream order True [INF]
- PASS: S03 inventor head flat: luma std 0.027 (<= 0.05), rgb [211, 194, 182] cream order True [INF]
- PASS: S04 aunt torso falloff 11.9 % (cylinder 10-15 %) [M1]
- PASS: S04 nephew torso falloff 13.7 % (cylinder 10-15 %) [M1]
- PASS: S04 niece torso falloff 14.4 % (cylinder 10-15 %) [M1]
- PASS: S04 aunt head flat: luma std 0.009 (<= 0.05), rgb [255, 234, 219] cream order True [INF]
- PASS: S04 nephew head flat: luma std 0.026 (<= 0.05), rgb [251, 231, 216] cream order True [INF]
- PASS: S04 niece head flat: luma std 0.004 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S05 helper torso falloff 14.5 % (cylinder 10-15 %) [M1]
- PASS: S05 helper head flat: luma std 0.007 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S06 aunt torso falloff 14.0 % (cylinder 10-15 %) [M1]
- PASS: S06 nephew torso falloff 13.4 % (cylinder 10-15 %) [M1]
- PASS: S06 aunt head flat: luma std 0.029 (<= 0.05), rgb [209, 192, 180] cream order True [INF]
- PASS: S06 nephew head flat: luma std 0.016 (<= 0.05), rgb [251, 231, 216] cream order True [INF]
- PASS: S07 helper torso falloff 14.1 % (cylinder 10-15 %) [M1]
- PASS: S07 helper head flat: luma std 0.007 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S08 aunt torso falloff 12.3 % (cylinder 10-15 %) [M1]
- PASS: S08 helper torso falloff 14.2 % (cylinder 10-15 %) [M1]
- PASS: S08 lawyer torso falloff 13.1 % (cylinder 10-15 %) [M1]
- PASS: S08 state torso falloff 14.1 % (cylinder 10-15 %) [M1]
- PASS: S08 aunt head flat: luma std 0.004 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S08 helper head flat: luma std 0.028 (<= 0.05), rgb [242, 223, 208] cream order True [INF]
- PASS: S08 lawyer head flat: luma std 0.008 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S08 state head flat: luma std 0.012 (<= 0.05), rgb [255, 234, 219] cream order True [INF]
- PASS: S09 aunt torso falloff 12.7 % (cylinder 10-15 %) [M1]
- PASS: S09 aunt head flat: luma std 0.032 (<= 0.05), rgb [234, 134, 104] cream order True [INF]
- PASS: S10 aunt torso falloff 12.6 % (cylinder 10-15 %) [M1]
- PASS: S10 helper torso falloff 13.7 % (cylinder 10-15 %) [M1]
- FAIL: S10 lawyer torso falloff 20.4 % (cylinder 10-15 %) [M1]
- PASS: S10 aunt head flat: luma std 0.034 (<= 0.05), rgb [202, 186, 174] cream order True [INF]
- PASS: S10 helper head flat: luma std 0.015 (<= 0.05), rgb [248, 228, 213] cream order True [INF]
- PASS: S10 lawyer head flat: luma std 0.034 (<= 0.05), rgb [195, 179, 168] cream order True [INF]
- PASS: S14 gM torso falloff 11.6 % (cylinder 10-15 %) [M1]
- PASS: S14 laureate torso falloff 14.1 % (cylinder 10-15 %) [M1]
- PASS: S14 gM head flat: luma std 0.008 (<= 0.05), rgb [254, 233, 218] cream order True [INF]
- PASS: S14 laureate head flat: luma std 0.006 (<= 0.05), rgb [254, 233, 218] cream order True [INF]
- PASS: S16 inventor torso falloff 12.8 % (cylinder 10-15 %) [M1]
- PASS: S16 witA torso falloff 13.9 % (cylinder 10-15 %) [M1]
- PASS: S16 witB torso falloff 12.8 % (cylinder 10-15 %) [M1]
- PASS: S16 inventor head flat: luma std 0.009 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S16 witA head flat: luma std 0.027 (<= 0.05), rgb [247, 228, 213] cream order True [INF]
- PASS: S16 witB head flat: luma std 0.005 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
### Row 11 Directional rim light (411b) PENDING
- PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 12 Pale sticker rim (433) PENDING
- PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) PENDING
- PASS: shadowcheck_outdoor: PASS dshadowcheck outdoor gate 0 fails (shared-rig/dshadow/gate/DSHADOWCHECK_outdoor.txt)
- PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 14 Indoor window/lamp light + shadow (429) PENDING
- PASS: shadowcheck_indoor: PASS dshadowcheck indoor gate 0 fails (shared-rig/dshadow/gate/DSHADOWCHECK_indoor.txt)
- PENDING: verifier answer missing for row 14 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 15 Specular + bloom, reflective hero (404/420) PASS
- PASS: S01 p98 peak 0.952 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.934 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.944 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.934 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.946 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.946 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.946 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.956 (real highlight spike 0.93-1.0) [M1]
- PASS: S14 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S15 p98 peak 0.946 (real highlight spike 0.93-1.0) [M1]
- PASS: S16 p98 peak 0.934 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.934 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'lacquered red prize-hall stage' roughness 0.08 (0.04-0.12, read from the blend)
- PASS: hero material roughness 0.08-0.2 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) PASS
- PASS: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %)
- PASS: S08 occluder blur sigma ~9.0 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PENDING
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'fuse spark' 20 f (1-23 f), border 3 px (2-4)
- PASS: FX 'second fizz' 20 f (1-23 f), border 3 px (2-4)
- PASS: FX 'steam puffs over the rage face' 18 f (1-23 f), border 3 px (2-4)
- PASS: FX 'POP puff' 12 f (1-23 f), border 3 px (2-4)
- PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 18 Comic floods / hue swaps / rubber limbs (430) PENDING
- PASS: 2 gag cards (max 2)
- PASS: gag 'aunt rubber noodle arms: they stretch out 2.3x across the parlour toward the lamp, flail and snap back (S02, gags.noodle; r23: description matched to the animation)' 60 f (60-120 f = 2-4 s)
- PASS: gag 'aunt rage-red face (hue swap)' 62 f (60-120 f = 2-4 s)
- PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 19 Skin and warm colour protection (355/369) PASS
- PASS: S02 aunt G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S03 helper G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S03 inventor G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 aunt G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 nephew G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 niece G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S05 helper G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S06 aunt G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S06 nephew G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S07 helper G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 aunt G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 helper G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 lawyer G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 state G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 aunt G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 helper G/R 0.919 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 lawyer G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S14 gM G/R 0.917 B/R 0.858 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S14 laureate G/R 0.917 B/R 0.858 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16 inventor G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16 witA G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16 witB G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PENDING
- PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 21 Head size + taller build (406/412) PASS
- PASS: S03 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S03 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 24 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S09 medium head 29 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 15 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: upright build 3.75 H (3.7-4.05 H)
### Row 22 Prop state log + easter eggs (405/423) PENDING
- PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 23 Encode and colour fidelity (434c) NA-STAGE
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.84 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.8 %, worst scene 3.7 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 3.46 (>= 3.0), raw plate L 0.36
- PASS: S01 stroke 6 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 4.13 (>= 3.0), raw plate L 0.18
- PASS: S02 stroke 6 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 4.05 (>= 3.0), raw plate L 0.19
- PASS: S03 stroke 6 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 3.77 (>= 3.0), raw plate L 0.20
- PASS: S04 stroke 6 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 3.96 (>= 3.0), raw plate L 0.21
- PASS: S05 stroke 6 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 3.42 (>= 3.0), raw plate L 0.26
- PASS: S06 stroke 6 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.60 (>= 3.0), raw plate L 0.19
- PASS: S07 stroke 6 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 3.59 (>= 3.0), raw plate L 0.31
- PASS: S08 stroke 6 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.13 (>= 3.0), raw plate L 0.34
- PASS: S09 stroke 6 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 3.20 (>= 3.0), raw plate L 0.21
- PASS: S10 stroke 6 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 3.90 (>= 3.0), raw plate L 0.26
- PASS: S11 stroke 6 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 3.99 (>= 3.0), raw plate L 0.40
- PASS: S12 stroke 6 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 4.77 (>= 3.0), raw plate L 0.14
- PASS: S13 stroke 6 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 3.74 (>= 3.0), raw plate L 0.21
- PASS: S14 stroke 6 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 3.65 (>= 3.0), raw plate L 0.38
- PASS: S15 stroke 6 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 3.68 (>= 3.0), raw plate L 0.22
- PASS: S16 stroke 6 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PASS
- PASS: thumbnail lap_120 / lap_1080 median 2.54 (>= 1.5; Rick median 2.16) [M1]; lowest S16 2.02
- PASS: tritan shift 6.1 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 5.6 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 5.1 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S03 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS 20/20 VO gaps read as pauses in the mix (38 pauses >=150 ms at >=10 dB under VO median -22.7 dBFS, 250-3500 Hz) [pausedet.py on mix.wav] (r22 mix: static bed mid scoop -7 dB, gap clean-up of SFX tails/VO breaths, bed 15 dB under VO; no ducking)
### Row 26 Palette and hue family (397/413) PASS
- PASS: S01 palette #bfb082 #eedaa7 #978668 #673c28 #a45b22 vs Rick #14 t1.0 #8c868c #816951 #533c32 #f1d787 #c19c65: hue distance 1 deg (<= 20) [INF]
- PASS: S02 palette #7e5843 #ac7056 #51382c #b29f79 #e8d0a7 vs Rick #03 t57.0 #c5a492 #cb6e46 #67393d #efe5d4 #8ca7d7: hue distance 0 deg (<= 20) [INF]
- PASS: S03 palette #714c31 #927256 #3e2724 #e4d8c2 #b7a68e vs Rick #03 t37.0 #c33f1b #f08c3e #9d877f #4e2f2b #dfd4d4: hue distance 1 deg (<= 20) [INF]
- PASS: S04 palette #836650 #52382a #bea17f #cc6f5a #edd8c8 vs Rick #23 t11.0 #dcb27f #4476b4 #442819 #bf8958 #855a3a: hue distance 0 deg (<= 20) [INF]
- PASS: S05 palette #a59a86 #292439 #70665d #dacfbf #0e5595 vs Rick #07 t35.0 #c27d50 #402a3b #534b6f #777aa5 #f7d6ac: hue distance 4 deg (<= 20) [INF]
- PASS: S06 palette #795040 #482a29 #ac725b #caa18d #eedcce vs Rick #04 t43.0 #ecc5c0 #a493c7 #501f1d #303b53 #bf5428: hue distance 0 deg (<= 20) [INF]
- PASS: S07 palette #d8cdb3 #2b2d40 #928570 #208fbd #7bc9dc vs Rick #06 t27.0 #7b9cc8 #87868e #e5d6bc #2f324f #b39b36: hue distance 2 deg (<= 20) [INF]
- PASS: S08 palette #586e56 #97a275 #3c362b #e6d3bf #824d2c vs Rick #22 t45.0 #629338 #6c6f5c #b39d6d #30402f #e9e4e5: hue distance 3 deg (<= 20) [INF]
- PASS: S09 palette #617049 #8ca96b #402a21 #e2c9ab #be7c66 vs Rick #15 t59.0 #77bde8 #a59287 #6b9d33 #dcdcd9 #4a403f: hue distance 4 deg (<= 20) [INF]
- PASS: S10 palette #4e3626 #939d77 #915c37 #596a4a #e5d3b9 vs Rick #11 t3.0 #767d64 #b2a69d #3d2d27 #cf6e27 #f6f1f0: hue distance 1 deg (<= 20) [INF]
- PASS: S11 palette #b2363b #394e75 #6077a4 #ece5d2 #b19a82 vs Rick #01 t63.0 #775e51 #6f8dcc #dbd7df #c4a181 #511719: hue distance 1 deg (<= 20) [INF]
- PASS: S12 palette #4868a8 #344371 #e8e2d4 #b8afa3 #ac1a2d vs Rick #03 t17.0 #562330 #825f65 #d9672f #7a9cdd #f5eef0: hue distance 2 deg (<= 20) [INF]
- PASS: S13 palette #895c3d #e1a886 #b07e69 #5c3927 #e7e6e2 vs Rick #15 t3.0 #885434 #573324 #ba6537 #c99263 #e5d6cc: hue distance 0 deg (<= 20) [INF]
- PASS: S14 palette #473d49 #597cb4 #9b755c #c42b2f #e0d6c5 vs Rick #03 t9.0 #39183a #afbcdf #72a0e0 #5b3044 #cb8f72: hue distance 5 deg (<= 20) [INF]
- PASS: S15 palette #9aab9c #f0e6c0 #321e2e #b3cec1 #7d867b vs Rick #14 t31.0 #fdc397 #280e22 #ee8880 #71383d #fef1cf: hue distance 3 deg (<= 20) [INF]
- PASS: S16 palette #95654f #bf8060 #71432e #402224 #ebd3bd vs Rick #16 t13.0 #70442f #c6724c #68b1f4 #e2ddd2 #6a9062: hue distance 0 deg (<= 20) [INF]
- PASS: S17 palette #31232b #a8a19c #e3d2c4 #756c5e #2e6096 vs Rick #07 t15.0 #d8af7e #42323b #e74741 #79696e #62aff0: hue distance 2 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) FAIL
- PASS: S01 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S02 grain sigma 0.33 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S03 grain sigma 0.42 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S04 grain sigma 0.31 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S05 grain sigma 0.37 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S06 grain sigma 0.35 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S07 grain sigma 0.38 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S08 grain sigma 1.15 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S09 grain sigma 0.34 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S10 grain sigma 0.34 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S11 grain sigma 0.40 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S12 grain sigma 0.33 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S13 grain sigma 0.27 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S14 grain sigma 0.41 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S15 grain sigma 0.17 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S16 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S17 grain sigma 0.22 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) FAIL
- PASS: shot list limbs.noodle: every arm and leg is one curved tube, no elbow or knee joint (cast.py noodle(), rule 438 widths LW 15-17 with a trouser fill, AW 26) (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: round mitten, no fingers or thumb (cast.py mitt()) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: ghost smear: outgoing arm drawing lingers 2 f at 0.45/0.2 on every pose landing, frames 137,140,143,146,149,156,238,255,263,285,332,341,353,367,478,480,502,522,538,568 (ghost smear 1-4 f on fast limbs (frames listed)) [S]
- FAIL: S03 helper leg tube 15.0 px on a 187 px head = 16.1 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S03 inventor leg tube 10.0 px on a 168 px head = 11.9 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S05 helper leg tube 9.0 px on a 145 px head = 12.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S06 aunt leg tube 16.0 px on a 197 px head = 16.3 px at Rick's 200 px head (12-15, 438) [INF measurer]
- NOT_MEASURABLE: S08 helper: legs leave the frame (box bottom 1.00), width not measurable here: verifier judges leg width in this shot
- FAIL: S08 lawyer leg tube 13.0 px on a 106 px head = 24.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S10 helper leg tube 9.0 px on a 212 px head = 8.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PENDING: verifier answer missing for row 28 (a verifier who did not build the video answers PASS/FAIL with a frame number)

## A. Shot list (432 A)
- PASS: genre envelope named: daylight
- PASS: every scene has a beat type
- PASS: every scene has a vignette class
- PASS: one set-ink tier named: heavy
- PASS: look 410: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 411: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 412: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 429: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 430: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: look 433: used (used, or 'not needed: <reason>'; an unfinished gate is not a reason, 431)
- PASS: 1-2 easter eggs per act ([1, 2, 1])
- PASS: PROP_STATE and ORIGIN_PROPS columns present
- FAIL: opener transient within 2 f of the first action (435 target 1 f; 425 max 3)
- PASS: portal/occluder archetype not used in an earlier video: vertical paper tear portal (Rick #17), S10 -> S11

## F. Pacing (435) and kinetic (385 / 434b)
- PASS: hook {'type': 'flip', 'speed': 141.8, 't': 1.0} (flip >= 40 px/f, or shock inside 1.5 s)
- PASS: dissolve at 82 7 f (5-8)
- PASS: dissolve at 164 7 f (5-8)
- PASS: dissolve at 312 7 f (5-8)
- PASS: dissolve at 454 7 f (5-8)
- PASS: dissolve at 556 5 f (5-8)
- PASS: dissolve at 640 7 f (5-8)
- PASS: dissolve at 770 7 f (5-8)
- PASS: dissolve at 900 5 f (5-8)
- PASS: dissolve at 978 5 f (5-8)
- FAIL: portal at 1080 9 f, peak 0 px/f (6-10 f, 250-360)
- PASS: dissolve at 1204 5 f (5-8)
- PASS: dissolve at 1288 7 f (5-8)
- PASS: dissolve at 1394 7 f (5-8)
- PASS: dissolve at 1560 7 f (5-8)
- PASS: dissolve at 1662 7 f (5-8)
- PASS: dissolve at 1770 7 f (5-8)
- PASS: whip at 82 12 f (10-12)
- PASS: whip at 164 12 f (10-12)
- PASS: whip at 312 12 f (10-12)
- PASS: whip at 454 12 f (10-12)
- PASS: whip at 556 12 f (10-12)
- PASS: whip at 640 12 f (10-12)
- PASS: whip at 770 12 f (10-12)
- PASS: whip at 900 12 f (10-12)
- PASS: whip at 978 12 f (10-12)
- PASS: whip at 1204 12 f (10-12)
- PASS: whip at 1394 12 f (10-12)
- PASS: whip at 1662 12 f (10-12)
- PASS: whip at 1770 12 f (10-12)
- PASS: portals + dives + relights 5 in 64.7 s = 4.6 per 60 s (>= 3)
- FAIL: CLASSIC FLOW: 2 hard cuts
- FAIL: mean scene length 3.98 s; state change target every 1.6 s (listed: 0.62/s)
- NA-STAGE: kineticcheck runs on the video at gate2

## 426 print lines
- PASS: lap_var_1080 median 1017 (>= 700 for heavy) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 2.54 (>= 1.5; Rick median 2.16) [M1]; lowest S16 2.02
- PASS: tritan shift 6.1 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 5.6 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 5.1 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S03 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS 20/20 VO gaps read as pauses in the mix (38 pauses >=150 ms at >=10 dB under VO median -22.7 dBFS, 250-3500 Hz) [pausedet.py on mix.wav] (r22 mix: static bed mid scoop -7 dB, gap clean-up of SFX tails/VO breaths, bed 15 dB under VO; no ducking)
- PASS: S01 caption WCAG at 360 px 3.46 (>= 3.0), raw plate L 0.36
- PASS: S01 stroke 6 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.84 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.8 %, worst scene 3.7 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | lit | 0.597 | 0.137 | 0.952 | 0.426 | 0.360 |
| S02 | lit | 0.459 | 0.107 | 0.934 | 0.455 | 0.353 |
| S03 | lit | 0.467 | 0.102 | 0.951 | 0.435 | 0.362 |
| S04 | lit | 0.458 | 0.104 | 0.948 | 0.450 | 0.365 |
| S05 | day | 0.474 | 0.096 | 0.948 | 0.313 | 0.821 |
| S06 | lit | 0.436 | 0.100 | 0.957 | 0.457 | 0.355 |
| S07 | day | 0.526 | 0.081 | 0.944 | 0.415 | 0.818 |
| S08 | lit | 0.461 | 0.110 | 0.934 | 0.410 | 0.361 |
| S09 | lit | 0.505 | 0.104 | 0.948 | 0.435 | 0.360 |
| S10 | lit | 0.443 | 0.109 | 0.946 | 0.475 | 0.369 |
| S11 | lit | 0.430 | 0.168 | 0.946 | 0.503 | 0.362 |
| S12 | lit | 0.456 | 0.127 | 0.946 | 0.492 | 0.359 |
| S13 | lit | 0.497 | 0.124 | 0.956 | 0.458 | 0.364 |
| S14 | lit | 0.420 | 0.112 | 0.948 | 0.494 | 0.374 |
| S15 | lit | 0.604 | 0.124 | 0.946 | 0.238 | 0.358 |
| S16 | lit | 0.429 | 0.102 | 0.934 | 0.508 | 0.359 |
| S17 | day | 0.488 | 0.115 | 0.934 | 0.308 | 0.780 |
