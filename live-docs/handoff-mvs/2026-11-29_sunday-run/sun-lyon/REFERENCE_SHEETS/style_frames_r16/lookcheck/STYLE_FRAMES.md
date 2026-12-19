# STYLE FRAMES

STYLE: 18 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 9 Costume texture (FAIL); 10 Character shading + flat heads (FAIL); 13 Outdoor directional cast shadow (FAIL); 14 Indoor window/lamp light + shadow (PENDING); 18 Comic floods / hue swaps / rubber limbs (FAIL); 22 Prop state log + easter eggs (FAIL); 23 Encode and colour fidelity (NA-STAGE); 28 Limb freedom (noodle limbs) (FAIL)

Each sheet/row_XX.jpg: our frame (left) beside two Rick frames, PASS/FAIL and the measured value. STYLE_SHEET.jpg = all rows on one page.

| # | element | rule | type | status | our scene | Rick frames | value |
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
