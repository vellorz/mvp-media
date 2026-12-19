# LOOKCHECK reykjavik stage stills

STYLE: 5 of 28 rows PASS, FAIL list: 1 Tone envelope by genre / beat (FAIL); 2 Chromatic black floor (FAIL); 5 Vignette class (FAIL); 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 8 Surface texture / detail gate (FAIL); 9 Costume texture (PENDING); 10 Character shading + flat heads (FAIL); 11 Directional rim light (PENDING); 12 Pale sticker rim (PENDING); 13 Outdoor directional cast shadow (PENDING); 14 Indoor window/lamp light + shadow (PENDING); 15 Specular + bloom, reflective hero (FAIL); 16 Foreground bokeh + macro DOF (FAIL); 17 2D FX overlay cards (FAIL); 18 Comic floods / hue swaps / rubber limbs (FAIL); 20 Diegetic data and world text (PENDING); 21 Head size + taller build (FAIL); 22 Prop state log + easter eggs (PENDING); 23 Encode and colour fidelity (NA-STAGE); 24 Caption plate + scrim (FAIL); 25 Print lines: thumb, colour-blind, safe zones (FAIL); 28 Limb freedom (noodle limbs) (PENDING)
SHOT LIST (432 A): 13 of 14 PASS. PACING (435 F + kinetic): 30 of 33 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **FAIL** | S08 | #05 t39.0s, #19 t29.0s | FAIL: S08 dark luma 0.448 p2 0.118 (band 0.12-0.3) [M2] |
| 2 | Chromatic black floor | 397e | M | **FAIL** | S08 | #24 t55.0s, #08 t65.0s | FAIL: S08 darkest 0.5 % rgb [51, 12, 13] chroma 39 hue 359 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF] |
| 3 | Saturation | 397d | M | **PASS** | S04 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.391 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.47, S02 0.46, S03 0.26, S04 0.20, S05 0.28, S06 0.25, S07 0.46, S08 0.47, S09 0.49, S10 0.48, S11 0.50, S12 0.48, S13 0.21, S14 0.49, S15 0.24, S16 0.46, S17 0.47 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S01 | #10 t5.0s, #22 t53.0s | note: S03 exterior with no sky in frame (declared) |
| 5 | Vignette class | 398/415 | M | **FAIL** | S08 | #17 t33.0s, #21 t37.0s | FAIL: S08 pool corner/centre 0.803 (0.05-0.4) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S10 | #08 t57.0s, #21 t35.0s | NA-STAGE: relight tree lights pop on as the wrap tears (S10) luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S06 | #08 t57.0s, #03 t43.0s | FAIL: S06 bookseller contour lit 7.0 px / shadow 32.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **FAIL** | S01 | #08 t69.0s, #22 t55.0s | FAIL: lap_var_1080 median 697 (>= 700 for heavy) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PENDING** | S01 | #21 t35.0s, #07 t21.0s | PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S05 | #21 t35.0s, #23 t21.0s | FAIL: S05 fisher torso falloff 0.0 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PENDING** | S01 | #21 t35.0s, #23 t21.0s | PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 12 | Pale sticker rim | 433 | V+S | **PENDING** | S02 | #08 t57.0s, #03 t43.0s | PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **PENDING** | S03 | #21 t35.0s, #23 t21.0s | PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PENDING** | S01 | #21 t35.0s, #23 t21.0s | PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **FAIL** | S04 | #08 t57.0s, #21 t35.0s | FAIL: reflective hero 'wet harbour quay stones' roughness 0.28 (0.04-0.12, read from the blend) |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **FAIL** | S09 | #21 t35.0s, #01 t49.0s | FAIL: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **FAIL** | S01 | #04 t47.0s, #15 t33.0s | FAIL: 8 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **FAIL** | S03 | #08 t57.0s, #03 t43.0s | FAIL: gag 'stamped toy crates hop back toward the ship one by one (S03)' 40 f (60-120 f = 2-4 s) |
| 19 | Skin and warm colour protection | 355/369 | M | **PASS** | S02 | #08 t57.0s, #03 t43.0s | PASS: S02 bookseller G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PENDING** | S01 | #09 t61.0s, #19 t23.0s | PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 21 | Head size + taller build | 406/412 | M | **FAIL** | S12 | #21 t35.0s, #23 t21.0s | FAIL: S12 medium head 13 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PENDING** | S01 | #17 t3.0s, #13 t43.0s | PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number) |
| 23 | Encode and colour fidelity | 434c | M | **NA-STAGE** | S14 | #08 t57.0s, #03 t43.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **FAIL** | S04 | #08 t57.0s, #03 t43.0s | FAIL: S04 caption WCAG at 360 px 2.54 (>= 3.0), raw plate L 0.51 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **FAIL** | S03 | #08 t57.0s, #03 t43.0s | FAIL: S03 focal face out of top 14 % / right 16 % (inside platform chrome) |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #04 t47.0s, #23 t23.0s | PASS: S01 palette #a5795c #7b583e #d59f86 #3e2310 #efdbce vs Rick #04 t47.0 #873b14 #342226 #d79161 #f9d39d #f9f6f0: hue distance 0 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 grain sigma 0.08 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) FAIL
- PASS: S01 lit luma 0.476 p2 0.086 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S02 lit luma 0.461 p2 0.120 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S03 day luma 0.448 p2 0.095 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S04 day luma 0.556 p2 0.099 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05 day luma 0.627 p2 0.084 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S06 day luma 0.548 p2 0.082 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S07 lit luma 0.521 p2 0.125 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S08 dark luma 0.448 p2 0.118 (band 0.12-0.3) [M2]
- PASS: S08 speaking face p98 0.930 (>= 0.85, 397b) [M2]
- PASS: S09 lit luma 0.471 p2 0.099 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 lit luma 0.460 p2 0.074 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 lit luma 0.441 p2 0.104 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 lit luma 0.486 p2 0.121 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 day luma 0.540 p2 0.090 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S14 lit luma 0.455 p2 0.102 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S15 day luma 0.458 p2 0.099 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16 lit luma 0.470 p2 0.124 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S17 dark luma 0.448 p2 0.104 (band 0.12-0.3) [M2]
- PASS: S17 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: whole-video luma 0.484 vs daylight 0.38-0.62 [M2]
- PASS: highest scene p98 median 0.957 (<= 0.985, 414)
### Row 2 Chromatic black floor (397e) FAIL
- PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S02 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S03 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S04 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S06 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S07 pure-black share 0.00 % (< 0.1 %, 317/414)
- FAIL: S08 darkest 0.5 % rgb [51, 12, 13] chroma 39 hue 359 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S09 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S10 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S11 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S12 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S13 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S14 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S15 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S16 pure-black share 0.00 % (< 0.1 %, 317/414)
- FAIL: S17 darkest 0.5 % rgb [43, 4, 3] chroma 40 hue 1 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.391 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.47, S02 0.46, S03 0.26, S04 0.20, S05 0.28, S06 0.25, S07 0.46, S08 0.47, S09 0.49, S10 0.48, S11 0.50, S12 0.48, S13 0.21, S14 0.49, S15 0.24, S16 0.46, S17 0.47
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- note: S03 exterior with no sky in frame (declared)
- note: S04 exterior with no sky in frame (declared)
- note: S05 exterior with no sky in frame (declared)
- note: S06 exterior with no sky in frame (declared)
- note: S08 exterior with no sky in frame (declared)
- note: S13 exterior with no sky in frame (declared)
- note: S15 exterior with no sky in frame (declared)
- note: S17 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) FAIL
- PASS: S01 pool corner/centre 0.362 (0.05-0.4) [M2]
- PASS: S02 pool corner/centre 0.361 (0.05-0.4) [M2]
- PASS: S03 daylight corner/centre 0.823 (0.7-0.9) [M2]
- PASS: S04 daylight corner/centre 0.816 (0.7-0.9) [M2]
- PASS: S05 daylight corner/centre 0.820 (0.7-0.9) [M2]
- PASS: S06 daylight corner/centre 0.825 (0.7-0.9) [M2]
- PASS: S07 pool corner/centre 0.367 (0.05-0.4) [M2]
- FAIL: S08 pool corner/centre 0.803 (0.05-0.4) [M2]
- PASS: S09 pool corner/centre 0.357 (0.05-0.4) [M2]
- PASS: S10 pool corner/centre 0.355 (0.05-0.4) [M2]
- PASS: S11 pool corner/centre 0.358 (0.05-0.4) [M2]
- PASS: S12 pool corner/centre 0.356 (0.05-0.4) [M2]
- PASS: S13 daylight corner/centre 0.800 (0.7-0.9) [M2]
- PASS: S14 pool corner/centre 0.371 (0.05-0.4) [M2]
- PASS: S15 daylight corner/centre 0.822 (0.7-0.9) [M2]
- PASS: S16 pool corner/centre 0.358 (0.05-0.4) [M2]
- FAIL: S17 pool corner/centre 0.794 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight tree lights pop on as the wrap tears (S10) 944-962 = 18 f (15-33 f)
- NA-STAGE: relight tree lights pop on as the wrap tears (S10) luma curve (-40..+60 %) needs the video
- PASS: relight market lights pop on at Today (S17) 1500-1520 = 20 f (15-33 f)
- NA-STAGE: relight market lights pop on at Today (S17) luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 0.47 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S02 thin set+cast ink coverage 3.22 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S02 bookseller contour lit 6.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 4.61 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S03 customs contour lit 7.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S04 thin set+cast ink coverage 2.51 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S04 bookseller contour lit 7.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S04 fisher contour lit 7.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 2.15 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S05 fisher contour lit 7.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 thin set+cast ink coverage 1.67 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- FAIL: S06 bookseller contour lit 7.0 px / shadow 32.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 3.17 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S07 bookseller contour lit 5.0 px / shadow 9.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S08 thin set+cast ink coverage 10.38 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S08 bookseller contour lit 5.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S09 thin set+cast ink coverage 5.38 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S09 dad contour lit 5.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S09 kid contour lit 5.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S09 mom contour lit 5.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 thin set+cast ink coverage 4.33 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S10 kid contour lit 5.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 2.41 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- FAIL: S11 kid contour lit 5.0 px / shadow 33.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S12 thin set+cast ink coverage 3.36 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S12 bookseller contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S13 thin set+cast ink coverage 3.38 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S13 fisher contour lit 7.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S13 kid1 contour lit 7.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S14 thin set+cast ink coverage 6.51 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- FAIL: S14 bookseller contour lit 6.0 px / shadow 21.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S15 thin set+cast ink coverage 3.79 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S15 customs contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 thin set+cast ink coverage 2.45 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
- PASS: S16 bookseller contour lit 7.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 printer contour lit 7.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S17 thin set+cast ink coverage 2.35 % @360 (Rick heavy frames p5-p95 0.44-6.84 %, median 3.20 %) [CAL on Rick 01-25 by tier]
### Row 8 Surface texture / detail gate (399/413/434a) FAIL
- FAIL: lap_var_1080 median 697 (>= 700 for heavy) [M1, lap1080.py exact]
- PASS: Sobel>60 at 120 px 32.5 % (storybook >= 30 %) [M1, CAL]
- per scene lap: S01 103, S17 317, S08 355, S15 473, S07 499, S03 551, S06 615, S16 646, S11 697, S04 708, S02 787, S05 842, S10 919, S13 931, S12 955, S14 972, S09 1305
### Row 9 Costume texture (411c) PENDING
- PENDING: verifier answer missing for row 9 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 10 Character shading + flat heads (411a) FAIL
- PASS: S02 bookseller torso falloff 13.9 % (cylinder 10-15 %) [M1]
- PASS: S02 bookseller head flat: luma std 0.004 (<= 0.05), rgb [255, 235, 219] cream order True [INF]
- PASS: S03 customs torso falloff 13.8 % (cylinder 10-15 %) [M1]
- PASS: S03 customs head flat: luma std 0.036 (<= 0.05), rgb [198, 182, 170] cream order True [INF]
- PASS: S04 bookseller torso falloff 13.1 % (cylinder 10-15 %) [M1]
- PASS: S04 fisher torso falloff 13.7 % (cylinder 10-15 %) [M1]
- PASS: S04 bookseller head flat: luma std 0.033 (<= 0.05), rgb [217, 199, 186] cream order True [INF]
- PASS: S04 fisher head flat: luma std 0.023 (<= 0.05), rgb [216, 198, 185] cream order True [INF]
- FAIL: S05 fisher torso falloff 0.0 % (cylinder 10-15 %) [M1]
- PASS: S05 fisher head flat: luma std 0.024 (<= 0.05), rgb [216, 198, 186] cream order True [INF]
- PASS: S06 bookseller torso falloff 14.1 % (cylinder 10-15 %) [M1]
- PASS: S06 bookseller head flat: luma std 0.020 (<= 0.05), rgb [154, 140, 135] cream order True [INF]
- PASS: S07 bookseller torso falloff 13.3 % (cylinder 10-15 %) [M1]
- PASS: S07 bookseller head flat: luma std 0.040 (<= 0.05), rgb [203, 187, 175] cream order True [INF]
- PASS: S08 bookseller torso falloff 13.1 % (cylinder 10-15 %) [M1]
- PASS: S08 bookseller head flat: luma std 0.015 (<= 0.05), rgb [254, 234, 219] cream order True [INF]
- PASS: S09 dad torso falloff 12.4 % (cylinder 10-15 %) [M1]
- PASS: S09 kid torso falloff 12.7 % (cylinder 10-15 %) [M1]
- PASS: S09 mom torso falloff 12.6 % (cylinder 10-15 %) [M1]
- PASS: S09 dad head flat: luma std 0.035 (<= 0.05), rgb [200, 184, 172] cream order True [INF]
- PASS: S09 kid head flat: luma std 0.008 (<= 0.05), rgb [255, 234, 219] cream order True [INF]
- PASS: S09 mom head flat: luma std 0.029 (<= 0.05), rgb [228, 209, 196] cream order True [INF]
- PASS: S10 kid torso falloff 13.5 % (cylinder 10-15 %) [M1]
- PASS: S10 kid head flat: luma std 0.010 (<= 0.05), rgb [254, 234, 219] cream order True [INF]
- PASS: S11 kid torso falloff 12.9 % (cylinder 10-15 %) [M1]
- PASS: S11 kid head flat: luma std 0.017 (<= 0.05), rgb [235, 216, 202] cream order True [INF]
- PASS: S12 bookseller torso falloff 13.9 % (cylinder 10-15 %) [M1]
- PASS: S12 bookseller head flat: luma std 0.026 (<= 0.05), rgb [252, 232, 217] cream order True [INF]
- PASS: S13 fisher torso falloff 12.2 % (cylinder 10-15 %) [M1]
- PASS: S13 kid1 torso falloff 13.5 % (cylinder 10-15 %) [M1]
- PASS: S13 fisher head flat: luma std 0.029 (<= 0.05), rgb [216, 199, 186] cream order True [INF]
- PASS: S13 kid1 head flat: luma std 0.029 (<= 0.05), rgb [194, 179, 167] cream order True [INF]
- PASS: S14 bookseller torso falloff 13.8 % (cylinder 10-15 %) [M1]
- PASS: S14 bookseller head flat: luma std 0.012 (<= 0.05), rgb [252, 232, 217] cream order True [INF]
- PASS: S15 customs torso falloff 12.1 % (cylinder 10-15 %) [M1]
- PASS: S15 customs head flat: luma std 0.029 (<= 0.05), rgb [241, 221, 207] cream order True [INF]
- PASS: S16 bookseller torso falloff 13.2 % (cylinder 10-15 %) [M1]
- FAIL: S16 printer torso falloff 0.0 % (cylinder 10-15 %) [M1]
- PASS: S16 bookseller head flat: luma std 0.036 (<= 0.05), rgb [220, 202, 189] cream order True [INF]
- PASS: S16 printer head flat: luma std 0.039 (<= 0.05), rgb [150, 77, 56] cream order True [INF]
### Row 11 Directional rim light (411b) PENDING
- PENDING: verifier answer missing for row 11 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 12 Pale sticker rim (433) PENDING
- PENDING: verifier answer missing for row 12 (a verifier who did not build the video answers PASS/FAIL with a frame number)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) PENDING
- PENDING: shadowcheck_outdoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 14 Indoor window/lamp light + shadow (429) PENDING
- PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PENDING: verifier answer missing for row 14 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 15 Specular + bloom, reflective hero (404/420) FAIL
- PASS: S01 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.949 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.950 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.947 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.949 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.954 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.952 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S14 p98 peak 0.934 (real highlight spike 0.93-1.0) [M1]
- PASS: S15 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S16 p98 peak 0.949 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.950 (real highlight spike 0.93-1.0) [M1]
- FAIL: reflective hero 'wet harbour quay stones' roughness 0.28 (0.04-0.12, read from the blend)
- FAIL: hero material roughness 0.1-0.3 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) FAIL
- FAIL: 1 foreground-bokeh shots = 6 % (>= 1 on a close-up/OTS, <= 25 %)
- FAIL: S09 occluder blur sigma ~0.0 px @1080 (6-14) [INF measurer]
- FAIL: 1 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) FAIL
- FAIL: 8 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'shop lamp flare' 14 f (1-23 f), border 3 px (2-4)
- FAIL: FX 'red X on the toy crates' 40 f (1-23 f), border 3 px (2-4)
- FAIL: FX 'catalogue flaps through letter slots' 58 f (1-23 f), border 3 px (2-4)
- PASS: FX 'wrap flies off' 16 f (1-23 f), border 3 px (2-4)
- PASS: FX 'spark on the found book' 20 f (1-23 f), border 3 px (2-4)
- FAIL: FX 'question mark' 34 f (1-23 f), border 3 px (2-4)
- FAIL: FX 'red X on the toy crates' 30 f (1-23 f), border 3 px (2-4)
- FAIL: FX 'green check on the paper rolls' 40 f (1-23 f), border 3 px (2-4)
- PENDING: verifier answer missing for row 17 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 18 Comic floods / hue swaps / rubber limbs (430) FAIL
- PASS: 2 gag cards (max 2)
- FAIL: gag 'stamped toy crates hop back toward the ship one by one (S03)' 40 f (60-120 f = 2-4 s)
- PASS: gag 'bookseller noodle arms wrap twice round his book stack (S06, gags.noodle)' 60 f (60-120 f = 2-4 s)
- FAIL: gag 'bookseller noodle arms wrap twice round his book stack (S06, gags.noodle)' overlaps speaking/lip-sync scenes ['S05']
- PENDING: verifier answer missing for row 18 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 19 Skin and warm colour protection (355/369) PASS
- PASS: S02 bookseller G/R 0.922 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 bookseller G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 fisher G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S05 fisher G/R 0.920 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S07 bookseller G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 bookseller G/R 0.921 B/R 0.862 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S09 dad G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S09 kid G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S09 mom G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 kid G/R 0.920 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S11 kid G/R 0.919 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S12 bookseller G/R 0.921 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S13 fisher G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S13 kid1 G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S14 bookseller G/R 0.920 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S15 customs G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16 bookseller G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16 printer G/R 0.921 B/R 0.862 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PENDING
- PENDING: verifier answer missing for row 20 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 21 Head size + taller build (406/412) FAIL
- PASS: S02 medium head 15 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 close head 37 % W (35-75 % W) [M2]
- PASS: S06 close head 41 % W (35-75 % W) [M2]
- PASS: S09 medium head 18 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S09 medium head 15 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S09 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S10 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S11 close head 55 % W (35-75 % W) [M2]
- FAIL: S12 medium head 13 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- FAIL: S13 medium head 13 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S13 medium head 16 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- FAIL: S14 close head 29 % W (35-75 % W) [M2]
- FAIL: S16 medium head 12 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- FAIL: S16 medium head 10 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PENDING: upright build in H (BODY336 / rigcheck) missing in --probes
### Row 22 Prop state log + easter eggs (405/423) PENDING
- PENDING: verifier answer missing for row 22 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 23 Encode and colour fidelity (434c) NA-STAGE
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.84 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.1 %, worst scene 1.6 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) FAIL
- PASS: S01 caption WCAG at 360 px 3.71 (>= 3.0), raw plate L 0.18
- PASS: S01 stroke 6 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 3.67 (>= 3.0), raw plate L 0.29
- PASS: S02 stroke 6 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 3.07 (>= 3.0), raw plate L 0.21
- PASS: S03 stroke 6 px (4-6 px mitred, 186)
- FAIL: S04 caption WCAG at 360 px 2.54 (>= 3.0), raw plate L 0.51
- PASS: S04 stroke 6 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 4.05 (>= 3.0), raw plate L 0.31
- PASS: S05 stroke 6 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 3.72 (>= 3.0), raw plate L 0.27
- PASS: S06 stroke 6 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.61 (>= 3.0), raw plate L 0.27
- PASS: S07 stroke 6 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 3.32 (>= 3.0), raw plate L 0.23
- PASS: S08 stroke 6 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.05 (>= 3.0), raw plate L 0.20
- PASS: S09 stroke 6 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 3.65 (>= 3.0), raw plate L 0.19
- PASS: S10 stroke 6 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 3.79 (>= 3.0), raw plate L 0.32
- PASS: S11 stroke 6 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 3.83 (>= 3.0), raw plate L 0.29
- PASS: S12 stroke 6 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 3.31 (>= 3.0), raw plate L 0.20
- PASS: S13 stroke 6 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 3.66 (>= 3.0), raw plate L 0.22
- PASS: S14 stroke 6 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 3.79 (>= 3.0), raw plate L 0.20
- PASS: S15 stroke 6 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 4.15 (>= 3.0), raw plate L 0.27
- PASS: S16 stroke 6 px (4-6 px mitred, 186)
- PASS: S17 caption WCAG at 360 px 4.06 (>= 3.0), raw plate L 0.32
- PASS: S17 stroke 6 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) FAIL
- PASS: thumbnail lap_120 / lap_1080 median 3.43 (>= 1.5; Rick median 2.16) [M1]; lowest S12 1.55
- PASS: tritan shift 6.2 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 3.9 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.4 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- FAIL: S03 focal face out of top 14 % / right 16 % (inside platform chrome)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- FAIL: S12 focal face out of top 14 % / right 16 % (inside platform chrome)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
### Row 26 Palette and hue family (397/413) PASS
- PASS: S01 palette #a5795c #7b583e #d59f86 #3e2310 #efdbce vs Rick #04 t47.0 #873b14 #342226 #d79161 #f9d39d #f9f6f0: hue distance 0 deg (<= 20) [INF]
- PASS: S02 palette #9c7958 #785030 #d6a77b #3c2b2e #eedabe vs Rick #06 t49.0 #65ac33 #508b29 #473526 #e69645 #e4cdb2: hue distance 0 deg (<= 20) [INF]
- PASS: S03 palette #5b504c #33202f #747d86 #92a4be #d9dee5 vs Rick #07 t23.0 #bd8d61 #8b503d #422a38 #e7d0b1 #536682: hue distance 5 deg (<= 20) [INF]
- PASS: S04 palette #67789b #969dab #3b3237 #b9bdca #e2e1e8 vs Rick #02 t53.0 #445270 #6b708e #9c92b0 #edafd0 #262038: hue distance 1 deg (<= 20) [INF]
- PASS: S05 palette #c0cad6 #e3e2e9 #2d2420 #758bc1 #486187 vs Rick #16 t3.0 #7b4629 #e1d9cf #262c3b #d37045 #5887c8: hue distance 0 deg (<= 20) [INF]
- PASS: S06 palette #7487ae #b2b3b9 #dfdee3 #2e1c22 #555259 vs Rick #03 t3.0 #da693e #8a656d #99b2e0 #5c303f #6588cc: hue distance 1 deg (<= 20) [INF]
- PASS: S07 palette #ab8b58 #7d6444 #4d3926 #deb377 #efe3b4 vs Rick #22 t55.0 #e6bb6d #b57f3b #d7d7e0 #6e91d4 #52473c: hue distance 0 deg (<= 20) [INF]
- PASS: S08 palette #c9a552 #382834 #7c6759 #2e5670 #e7d9c3 vs Rick #07 t37.0 #281122 #7b2e1a #502132 #f7cfae #bb3b2b: hue distance 6 deg (<= 20) [INF]
- PASS: S09 palette #3a412c #5f8d60 #c5d0af #915235 #cd835f vs Rick #24 t11.0 #262f24 #97948b #707f47 #c2ccda #729dd1: hue distance 7 deg (<= 20) [INF]
- PASS: S10 palette #512619 #a19c78 #696b52 #a75330 #dadeb6 vs Rick #11 t7.0 #dabc92 #482317 #7f7c68 #dadeef #d48f1c: hue distance 4 deg (<= 20) [INF]
- PASS: S11 palette #9d4c2e #4c281f #5a684b #e8dacc #97978c vs Rick #10 t45.0 #623521 #875766 #caced0 #65ab25 #2688e6: hue distance 3 deg (<= 20) [INF]
- PASS: S12 palette #a57d59 #785a40 #d1a277 #4e3422 #dfd1b4 vs Rick #01 t3.0 #57905e #286ecc #334339 #b57f50 #a4b6b6: hue distance 0 deg (<= 20) [INF]
- PASS: S13 palette #a4a7b2 #74757e #382c33 #dadbe4 #647fb0 vs Rick #03 t53.0 #628fde #21172c #663d4b #92637e #d89b9b: hue distance 1 deg (<= 20) [INF]
- PASS: S14 palette #7c5840 #aa7a5c #442c23 #caa683 #f0e2cc vs Rick #16 t1.0 #935530 #503831 #e2e1e1 #67a3e6 #de7a55: hue distance 0 deg (<= 20) [INF]
- PASS: S15 palette #301f30 #58504f #98a5b9 #73787d #d8dbe2 vs Rick #03 t9.0 #39183a #afbcdf #72a0e0 #5b3044 #cb8f72: hue distance 1 deg (<= 20) [INF]
- PASS: S16 palette #7e6340 #4e3d28 #bd954c #99927e #e6cf8f vs Rick #22 t19.0 #9c8253 #79562a #2b2325 #524138 #d2c9c5: hue distance 0 deg (<= 20) [INF]
- PASS: S17 palette #906560 #28598d #ccc3b5 #3d2b29 #4e92c1 vs Rick #03 t29.0 #63271c #252649 #4b7fd4 #7d565f #aeb1c7: hue distance 5 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) PASS
- PASS: S01 grain sigma 0.08 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S02 grain sigma 0.32 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S03 grain sigma 0.19 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S04 grain sigma 0.20 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S05 grain sigma 0.10 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S06 grain sigma 0.13 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S07 grain sigma 0.23 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S08 grain sigma 0.54 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S09 grain sigma 0.30 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S10 grain sigma 0.42 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S11 grain sigma 0.16 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S12 grain sigma 0.40 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S13 grain sigma 0.22 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S14 grain sigma 0.34 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S15 grain sigma 0.14 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S16 grain sigma 0.42 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
- PASS: S17 grain sigma 0.12 % (inked: none (<= 0.6 %)) by spatial residual in flat patches (counts set texture too; give still_seed2 to separate) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) PENDING
- PASS: shot list limbs.noodle: every arm and leg is one curved tube, no elbow or knee joint (cast.py noodle()) (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: round mitten, no fingers or thumb (cast.py mitt()) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: ghost smear: outgoing arm drawing lingers 2 f on every pose landing, frames 51,69,74,90,108,127,151,160,164,170,174,180,201,221,251,277,287,316,318,340 (ghost smear 1-4 f on fast limbs (frames listed)) [S]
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
- PASS: 1-2 easter eggs per act ([2, 1, 1])
- PASS: PROP_STATE and ORIGIN_PROPS columns present
- FAIL: opener transient within 2 f of the first action (435 target 1 f; 425 max 3)
- PASS: portal/occluder archetype not used in an earlier video: none (approved library moves only)

## F. Pacing (435) and kinetic (385 / 434b)
- PASS: hook {'type': 'flip', 'speed': 120.0, 't': 1.0} (flip >= 40 px/f, or shock inside 1.5 s)
- PASS: dissolve at 94 7 f (5-8)
- PASS: dissolve at 176 7 f (5-8)
- PASS: dissolve at 304 7 f (5-8)
- PASS: dissolve at 410 7 f (5-8)
- PASS: dissolve at 486 7 f (5-8)
- PASS: dissolve at 540 7 f (5-8)
- PASS: dissolve at 674 7 f (5-8)
- PASS: dissolve at 759 7 f (5-8)
- PASS: dissolve at 886 7 f (5-8)
- PASS: dissolve at 998 7 f (5-8)
- PASS: dissolve at 1024 7 f (5-8)
- PASS: dissolve at 1109 7 f (5-8)
- PASS: dissolve at 1159 7 f (5-8)
- PASS: dissolve at 1249 7 f (5-8)
- PASS: dissolve at 1398 7 f (5-8)
- PASS: dissolve at 1494 7 f (5-8)
- PASS: whip at 94 12 f (10-12)
- PASS: whip at 176 12 f (10-12)
- PASS: whip at 304 12 f (10-12)
- PASS: whip at 540 12 f (10-12)
- PASS: whip at 674 12 f (10-12)
- PASS: whip at 759 12 f (10-12)
- PASS: whip at 1024 12 f (10-12)
- PASS: whip at 1109 12 f (10-12)
- PASS: whip at 1159 12 f (10-12)
- PASS: whip at 1249 12 f (10-12)
- PASS: whip at 1398 12 f (10-12)
- PASS: whip at 1494 12 f (10-12)
- PASS: portals + dives + relights 3 in 57.0 s = 3.2 per 60 s (>= 3)
- FAIL: CLASSIC FLOW: 2 hard cuts
- FAIL: mean scene length 3.54 s; state change target every 1.6 s (listed: 0.6/s)
- NA-STAGE: kineticcheck runs on the video at gate2

## 426 print lines
- FAIL: lap_var_1080 median 697 (>= 700 for heavy) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 3.43 (>= 1.5; Rick median 2.16) [M1]; lowest S12 1.55
- PASS: tritan shift 6.2 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 3.9 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.4 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- FAIL: S03 focal face out of top 14 % / right 16 % (inside platform chrome)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S08 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S11 focal face out of top 14 % / right 16 % (ok)
- FAIL: S12 focal face out of top 14 % / right 16 % (inside platform chrome)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15 focal face out of top 14 % / right 16 % (ok)
- PASS: S16 focal face out of top 14 % / right 16 % (ok)
- PENDING: relative pause detector (250-3500 Hz, ~10 dB under VO median): None
- PASS: S01 caption WCAG at 360 px 3.71 (>= 3.0), raw plate L 0.18
- PASS: S01 stroke 6 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.84 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.1 %, worst scene 1.6 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | lit | 0.476 | 0.086 | 0.957 | 0.466 | 0.362 |
| S02 | lit | 0.461 | 0.120 | 0.949 | 0.463 | 0.361 |
| S03 | day | 0.448 | 0.095 | 0.950 | 0.264 | 0.823 |
| S04 | day | 0.556 | 0.099 | 0.948 | 0.199 | 0.816 |
| S05 | day | 0.627 | 0.084 | 0.947 | 0.281 | 0.820 |
| S06 | day | 0.548 | 0.082 | 0.948 | 0.247 | 0.825 |
| S07 | lit | 0.521 | 0.125 | 0.957 | 0.459 | 0.367 |
| S08 | dark | 0.448 | 0.118 | 0.949 | 0.467 | 0.803 |
| S09 | lit | 0.471 | 0.099 | 0.954 | 0.486 | 0.357 |
| S10 | lit | 0.460 | 0.074 | 0.957 | 0.478 | 0.355 |
| S11 | lit | 0.441 | 0.104 | 0.957 | 0.496 | 0.358 |
| S12 | lit | 0.486 | 0.121 | 0.952 | 0.478 | 0.356 |
| S13 | day | 0.540 | 0.090 | 0.951 | 0.212 | 0.800 |
| S14 | lit | 0.455 | 0.102 | 0.934 | 0.488 | 0.371 |
| S15 | day | 0.458 | 0.099 | 0.948 | 0.236 | 0.822 |
| S16 | lit | 0.470 | 0.124 | 0.949 | 0.464 | 0.358 |
| S17 | dark | 0.448 | 0.104 | 0.950 | 0.466 | 0.794 |
