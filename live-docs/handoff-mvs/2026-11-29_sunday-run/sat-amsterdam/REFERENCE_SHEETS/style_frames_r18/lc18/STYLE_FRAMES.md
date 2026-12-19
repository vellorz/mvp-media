# STYLE FRAMES

STYLE: 21 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 10 Character shading + flat heads (FAIL); 16 Foreground bokeh + macro DOF (FAIL); 19 Skin and warm colour protection (FAIL); 23 Encode and colour fidelity (NA-STAGE); 28 Limb freedom (noodle limbs) (FAIL)

Each sheet/row_XX.jpg: our frame (left) beside two Rick frames, PASS/FAIL and the measured value. STYLE_SHEET.jpg = all rows on one page.

| # | element | rule | type | status | our scene | Rick frames | value |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 day luma 0.480 p2 0.097 (band 0.4-0.65, p2>=0.06) [M2] |
| 2 | Chromatic black floor | 397e | M | **PASS** | S10 | #24 t55.0s, #08 t65.0s | PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414) |
| 3 | Saturation | 397d | M | **PASS** | S03 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.462 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.39, S02 0.52, S03 0.33, S04 0.48, S05 0.49, S06 0.50, S07 0.50, S08 0.48, S09 0.50, S10 0.52, S11 0.48, S12 0.52, S13 0.52, S14 0.44, S15a 0.39, S16b 0.40, S17a 0.35, S17b 0.49, S18 0.47 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S04 | #10 t5.0s, #22 t53.0s | note: S01 exterior with no sky in frame (declared) |
| 5 | Vignette class | 398/415 | M | **PASS** | S01 | #03 t45.0s, #14 t53.0s | PASS: S01 daylight corner/centre 0.792 (0.7-0.9) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S11 | #08 t57.0s, #21 t35.0s | NA-STAGE: relight S18 bookshop window lights up luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S01 | #08 t57.0s, #03 t43.0s | FAIL: S01 teach contour lit 6.0 px / shadow 6.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **PASS** | S03 | #02 t51.0s, #16 t25.0s | PASS: lap_var_1080 median 635 (>= 600 for hybrid) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PASS** | S06 | #21 t35.0s, #07 t21.0s | PASS: verifier: The teacher's blue vest has quilt-channel stitching drawn inside the sprite. FriendA's green waistcoat has a chevron weave, the dad has plaid and the S17 kids have knit patterns. (frame 470) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S01 | #21 t35.0s, #23 t21.0s | FAIL: S01 teach torso falloff 8.0 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: verifier: There is a thin warm-cream rim (about 2-3 px) on the left (key) side of the teacher's head, vest and legs only, matching the warm sun. (frame 40) |
| 12 | Pale sticker rim | 433 | V+S | **PASS** | S10 | #05 t39.0s, #19 t29.0s | PASS: verifier: An even pale off-white rim of 2-4 px wraps the seated saint on the dark night ground and reads in a 120 px thumbnail. No halos in hair gaps or on the S18 poster. (frame 900) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: shadowcheck_outdoor: PASS: dshadowcheck S04 200-320 step 12 had 3 FLICKER lines (friendB, kidA); dense recheck 284-312 step 2: FAILS 0, friendB twin area 753 -> 665 -> 763 over f296-304 = an arm gesture, smooth, not a pop; HOLE 0, tint 0.325 |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: shadowcheck_indoor: PASS: dshadowcheck S05 350-410 (window sun twins, 3 characters): FAILS 0, hole <= 0.5 %, tint 0.411 |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **PASS** | S18 | #08 t57.0s, #21 t35.0s | PASS: S01 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **FAIL** | S06 | #21 t35.0s, #01 t49.0s | FAIL: S06 occluder blur sigma ~14.5 px @1080 (6-14) [INF measurer] |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PASS** | S01 | #04 t47.0s, #15 t33.0s | PASS: 4 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **PASS** | S06 | #08 t57.0s, #03 t43.0s | PASS: 2 gag cards (max 2) |
| 19 | Skin and warm colour protection | 355/369 | M | **FAIL** | S10 | #05 t39.0s, #19 t29.0s | FAIL: S10 saint G/R 0.757 B/R 0.542 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PASS** | S01 | #09 t61.0s, #19 t23.0s | PASS: verifier: The number beat is a whole calendar page before the tear: DECEMBER has about 70 px caps and the '4' is about 475 px tall, centred on the sheet. BOEKHANDEL, the S01 '1850' plaque and the chalkboard '1850' are readable. Small secondary text (the poster, SINT NIKOLAAS, 'a b c') is under 24 px. (frame 1672) |
| 21 | Head size + taller build | 406/412 | M | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: S01 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PASS** | S01 | #17 t3.0s, #13 t43.0s | PASS: verifier: The toy steamboat sits on the S17 mantel, and its funnel and cabin show on the S07 shelf, mostly hidden behind the striped kid's head. The SINT NIKOLAAS 1850 book goes from held (S07) to on a stand (S18). Not visible: the carrot in the S11 clog, the book in the S12 window, and the S18 paper boat. (frame 1760) |
| 23 | Encode and colour fidelity | 434c | M | **NA-STAGE** | S17b | #08 t57.0s, #03 t43.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 caption WCAG at 360 px 4.34 (>= 3.0), raw plate L 0.16 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PASS** | S04 | #08 t57.0s, #03 t43.0s | PASS: thumbnail lap_120 / lap_1080 median 3.74 (>= 1.5; Rick median 2.16) [M1]; lowest S04 2.04 |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #10 t43.0s, #07 t29.0s | PASS: S01 palette #787b65 #3586bd #c5c5bc #3b323d #cb5427 vs Rick #10 t43.0 #804218 #5b345b #bfc7cd #7f993e #2e92f0: hue distance 8 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: S01 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF] |
