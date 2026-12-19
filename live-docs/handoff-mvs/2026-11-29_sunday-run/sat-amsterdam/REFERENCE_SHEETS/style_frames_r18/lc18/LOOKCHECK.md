# LOOKCHECK amsterdam stage stills

STYLE: 21 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 10 Character shading + flat heads (FAIL); 16 Foreground bokeh + macro DOF (FAIL); 19 Skin and warm colour protection (FAIL); 23 Encode and colour fidelity (NA-STAGE); 28 Limb freedom (noodle limbs) (FAIL)
SHOT LIST (432 A): 14 of 14 PASS. PACING (435 F + kinetic): 16 of 17 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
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

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) PASS
- PASS: S01 day luma 0.480 p2 0.097 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S02 lit luma 0.452 p2 0.094 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S03 lit luma 0.600 p2 0.121 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S04 day luma 0.493 p2 0.095 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05 lit luma 0.442 p2 0.090 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S06 lit luma 0.437 p2 0.077 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S07 lit luma 0.434 p2 0.075 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S08 day luma 0.601 p2 0.084 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.555 p2 0.084 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 dark luma 0.184 p2 0.085 (band 0.12-0.3) [M2]
- PASS: S10 speaking face p98 0.994 (>= 0.85, 397b) [M2]
- PASS: S11 lit luma 0.472 p2 0.100 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 day luma 0.489 p2 0.080 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 lit luma 0.436 p2 0.083 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S14 day luma 0.550 p2 0.092 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S15a day luma 0.543 p2 0.066 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16b day luma 0.510 p2 0.092 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S17a lit luma 0.539 p2 0.131 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S17b lit luma 0.425 p2 0.066 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S18 lit luma 0.421 p2 0.097 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: whole-video luma 0.466 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.948 (<= 0.985, 414)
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
- PASS: S10 darkest 0.5 % rgb [31, 7, 28] chroma 24 hue 308 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S11 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S12 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S13 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S14 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S15a pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S16b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S17a pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S17b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S18 pure-black share 0.00 % (< 0.1 %, 317/414)
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.462 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.39, S02 0.52, S03 0.33, S04 0.48, S05 0.49, S06 0.50, S07 0.50, S08 0.48, S09 0.50, S10 0.52, S11 0.48, S12 0.52, S13 0.52, S14 0.44, S15a 0.39, S16b 0.40, S17a 0.35, S17b 0.49, S18 0.47
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- note: S01 exterior with no sky in frame (declared)
- PASS: S04 sky zenith-horizon hue shift 0 deg, luma step 0.18 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S08 sky zenith-horizon hue shift 0 deg, luma step 0.15 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S09 sky zenith-horizon hue shift 158 deg, luma step 0.26 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S10 sky zenith-horizon hue shift 55 deg, luma step 0.25 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S12 exterior with no sky in frame (declared)
- PASS: S14 sky zenith-horizon hue shift 6 deg, luma step 0.11 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S15a sky zenith-horizon hue shift 11 deg, luma step 0.38 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S16b sky zenith-horizon hue shift 4 deg, luma step 0.16 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S18 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) PASS
- PASS: S01 daylight corner/centre 0.792 (0.7-0.9) [M2]
- PASS: S02 pool corner/centre 0.284 (0.05-0.4) [M2]
- PASS: S03 pool corner/centre 0.278 (0.05-0.4) [M2]
- PASS: S04 daylight corner/centre 0.845 (0.7-0.9) [M2]
- PASS: S05 pool corner/centre 0.286 (0.05-0.4) [M2]
- PASS: S06 pool corner/centre 0.269 (0.05-0.4) [M2]
- PASS: S07 pool corner/centre 0.333 (0.05-0.4) [M2]
- PASS: S08 open corner/centre 0.986 (0.95-1.05) [M2]
- PASS: S09 open corner/centre 1.001 (0.95-1.05) [M2]
- PASS: S10 pool corner/centre 0.280 (0.05-0.4) [M2]
- PASS: S11 pool corner/centre 0.269 (0.05-0.4) [M2]
- PASS: S12 daylight corner/centre 0.712 (0.7-0.9) [M2]
- PASS: S13 pool corner/centre 0.322 (0.05-0.4) [M2]
- PASS: S14 daylight corner/centre 0.775 (0.7-0.9) [M2]
- PASS: S15a daylight corner/centre 0.785 (0.7-0.9) [M2]
- PASS: S16b daylight corner/centre 0.828 (0.7-0.9) [M2]
- PASS: S17a pool corner/centre 0.313 (0.05-0.4) [M2]
- PASS: S17b pool corner/centre 0.283 (0.05-0.4) [M2]
- PASS: S18 pool corner/centre 0.331 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight S18 bookshop window lights up 1828-1852 = 24 f (15-33 f)
- NA-STAGE: relight S18 bookshop window lights up luma curve (-40..+60 %) needs the video
- PASS: relight S11 fire flares as the parcels land 1016-1034 = 18 f (15-33 f)
- NA-STAGE: relight S11 fire flares as the parcels land luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 5.27 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S01 teach contour lit 6.0 px / shadow 6.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 thin set+cast ink coverage 2.61 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S02 teach contour lit 10.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 1.54 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S04 thin set+cast ink coverage 7.57 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S04 kidB contour lit 5.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 4.66 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S05 friendA contour lit 7.0 px / shadow 10.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 thin set+cast ink coverage 1.75 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S06 teach contour lit 1.0 px / shadow 2.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 3.73 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S07 teach contour lit 7.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 thin set+cast ink coverage 4.19 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S09 thin set+cast ink coverage 5.11 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S09 saint contour lit 5.0 px / shadow 3.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 thin set+cast ink coverage 1.55 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S10 saint contour lit 4.0 px / shadow 13.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 1.38 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S12 thin set+cast ink coverage 4.96 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S12 teach contour lit 8.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S13 thin set+cast ink coverage 3.45 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S13 teach contour lit 8.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S14 thin set+cast ink coverage 5.28 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S14 friendA contour lit 5.0 px / shadow 10.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S15a thin set+cast ink coverage 3.33 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S15a friendB contour lit 9.0 px / shadow 41.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16b thin set+cast ink coverage 6.80 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S16b dad contour lit 9.0 px / shadow 19.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S17a thin set+cast ink coverage 0.51 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S17b thin set+cast ink coverage 3.26 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S17b mum contour lit 5.0 px / shadow 13.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S18 thin set+cast ink coverage 5.18 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
### Row 8 Surface texture / detail gate (399/413/434a) PASS
- PASS: lap_var_1080 median 635 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: Sobel>60 share 16.8 %, at 120 px 29.9 % (printed; 434a names floors for PBR and storybook only)
- per scene lap: S03 97, S17a 200, S11 201, S06 435, S10 529, S08 566, S17b 591, S02 603, S18 622, S09 635, S16b 671, S15a 687, S13 715, S12 771, S01 794, S07 797, S05 881, S04 1267, S14 1289
### Row 9 Costume texture (411c) PASS
- PASS: verifier: The teacher's blue vest has quilt-channel stitching drawn inside the sprite. FriendA's green waistcoat has a chevron weave, the dad has plaid and the S17 kids have knit patterns. (frame 470)
### Row 10 Character shading + flat heads (411a) FAIL
- FAIL: S01 teach torso falloff 8.0 % (cylinder 10-15 %) [M1]
- PASS: S01 teach head flat: luma std 0.022 (<= 0.05), rgb [216, 198, 180] cream order True [INF]
- FAIL: S02 teach torso falloff 8.7 % (cylinder 10-15 %) [M1]
- PASS: S02 teach head flat: luma std 0.024 (<= 0.05), rgb [241, 229, 210] cream order True [INF]
- FAIL: S04 kidB torso falloff 23.8 % (cylinder 10-15 %) [M1]
- PASS: S04 kidB head flat: luma std 0.024 (<= 0.05), rgb [177, 158, 148] cream order True [INF]
- FAIL: S05 friendA torso falloff 17.4 % (cylinder 10-15 %) [M1]
- PASS: S05 friendA head flat: luma std 0.010 (<= 0.05), rgb [52, 32, 61] cream order False [INF]
- FAIL: S06 teach torso falloff 8.2 % (cylinder 10-15 %) [M1]
- PASS: S06 teach head flat: luma std 0.022 (<= 0.05), rgb [243, 139, 125] cream order True [INF]
- FAIL: S07 teach torso falloff 15.2 % (cylinder 10-15 %) [M1]
- PASS: S07 teach head flat: luma std 0.023 (<= 0.05), rgb [243, 236, 220] cream order True [INF]
- FAIL: S09 saint torso falloff 5.7 % (cylinder 10-15 %) [M1]
- PASS: S09 saint head flat: luma std 0.032 (<= 0.05), rgb [136, 128, 119] cream order True [INF]
- FAIL: S10 saint torso falloff 0.9 % (cylinder 10-15 %) [M1]
- PASS: S10 saint head flat: luma std 0.018 (<= 0.05), rgb [243, 240, 234] cream order True [INF]
- FAIL: S12 teach torso falloff 25.6 % (cylinder 10-15 %) [M1]
- PASS: S12 teach head flat: luma std 0.020 (<= 0.05), rgb [217, 199, 182] cream order True [INF]
- PASS: S13 teach torso falloff 10.3 % (cylinder 10-15 %) [M1]
- PASS: S13 teach head flat: luma std 0.010 (<= 0.05), rgb [243, 237, 223] cream order True [INF]
- FAIL: S14 friendA torso falloff 6.2 % (cylinder 10-15 %) [M1]
- PASS: S14 friendA head flat: luma std 0.012 (<= 0.05), rgb [54, 33, 63] cream order False [INF]
- FAIL: S15a friendB torso falloff 3.8 % (cylinder 10-15 %) [M1]
- PASS: S15a friendB head flat: luma std 0.027 (<= 0.05), rgb [196, 183, 170] cream order True [INF]
- FAIL: S16b dad torso falloff 28.1 % (cylinder 10-15 %) [M1]
- PASS: S16b dad head flat: luma std 0.031 (<= 0.05), rgb [190, 170, 157] cream order True [INF]
- PASS: S17b mum torso falloff 13.5 % (cylinder 10-15 %) [M1]
- PASS: S17b mum head flat: luma std 0.028 (<= 0.05), rgb [217, 201, 185] cream order True [INF]
### Row 11 Directional rim light (411b) PASS
- PASS: verifier: There is a thin warm-cream rim (about 2-3 px) on the left (key) side of the teacher's head, vest and legs only, matching the warm sun. (frame 40)
### Row 12 Pale sticker rim (433) PASS
- PASS: verifier: An even pale off-white rim of 2-4 px wraps the seated saint on the dark night ground and reads in a 120 px thumbnail. No halos in hair gaps or on the S18 poster. (frame 900)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) PASS
- PASS: shadowcheck_outdoor: PASS: dshadowcheck S04 200-320 step 12 had 3 FLICKER lines (friendB, kidA); dense recheck 284-312 step 2: FAILS 0, friendB twin area 753 -> 665 -> 763 over f296-304 = an arm gesture, smooth, not a pop; HOLE 0, tint 0.325
- PASS: verifier: The dad and the kids each cast one crisp silhouette shadow, legs and body readable, all falling down-left on the cobbles. No blobs. (frame 1600)
### Row 14 Indoor window/lamp light + shadow (429) PASS
- PASS: shadowcheck_indoor: PASS: dshadowcheck S05 350-410 (window sun twins, 3 characters): FAILS 0, hole <= 0.5 %, tint 0.411
- PASS: verifier: The fire is in frame as the light source. The middle kid and the blue-cap kid cast crisp directional leg shadows straight toward camera across the lit rug. (frame 1760)
### Row 15 Specular + bloom, reflective hero (404/420) PASS
- PASS: S01 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.941 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.935 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.935 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.941 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.943 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.941 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.936 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.945 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.936 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S14 p98 peak 0.948 (real highlight spike 0.93-1.0) [M1]
- PASS: S15a p98 peak 0.943 (real highlight spike 0.93-1.0) [M1]
- PASS: S16b p98 peak 0.938 (real highlight spike 0.93-1.0) [M1]
- PASS: S17a p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S17b p98 peak 0.945 (real highlight spike 0.93-1.0) [M1]
- PASS: S18 p98 peak 0.941 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'rain puddle on the night quay (paper boat afloat)' roughness 0.06 (0.04-0.12, read from the blend)
- PASS: hero material roughness 0.08-0.22 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) FAIL
- PASS: 1 foreground-bokeh shots = 5 % (>= 1 on a close-up/OTS, <= 25 %)
- FAIL: S06 occluder blur sigma ~14.5 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PASS
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'S11 soot puffs' 22 f (1-23 f), border 3 px (2-4)
- PASS: FX 'S13 music notes' 22 f (1-23 f), border 3 px (2-4)
- PASS: FX 'S15 contraption burst puff' 18 f (1-23 f), border 3 px (2-4)
- PASS: FX 'S15 steamer whistle steam' 22 f (1-23 f), border 3 px (2-4)
- PASS: verifier: The S15 steam plume and second puff, the S11 soot puff (flat grey, offset lobe) and the S13 notes all have dark 2-3 px borders and flat stepped fills, with nothing volumetric. (frame 1440)
### Row 18 Comic floods / hue swaps / rubber limbs (430) PASS
- PASS: 2 gag cards (max 2)
- PASS: gag 'S06 blush hue flood' 66 f (60-120 f = 2-4 s)
- PASS: gag 'S15 friendA noodle arms' 60 f (60-120 f = 2-4 s)
- PASS: verifier: The blush flood turns only the teacher's face salmon, with a sweat drop and clenched teeth. The grade is untouched, the shot is non-speaking, and it lasts about 2.2 s, one of 2 cards in the video. (frame 470)
### Row 19 Skin and warm colour protection (355/369) FAIL
- PASS: S01 teach G/R 0.912 B/R 0.830 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S02 teach G/R 0.929 B/R 0.855 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 kidB G/R 0.896 B/R 0.836 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S05 friendA G/R 0.929 B/R 0.880 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S07 teach G/R 0.947 B/R 0.878 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S09 saint G/R 0.926 B/R 0.847 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S10 saint G/R 0.757 B/R 0.542 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S12 teach G/R 0.910 B/R 0.832 (within 0.04 of [0.92, 0.86]) [M2]
- FAIL: S13 teach G/R 0.971 B/R 0.909 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S14 friendA G/R 0.899 B/R 0.834 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S16b dad G/R 0.891 B/R 0.824 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S17b mum G/R 0.926 B/R 0.855 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PASS
- PASS: verifier: The number beat is a whole calendar page before the tear: DECEMBER has about 70 px caps and the '4' is about 475 px tall, centred on the sheet. BOEKHANDEL, the S01 '1850' plaque and the chalkboard '1850' are readable. Small secondary text (the poster, SINT NIKOLAAS, 'a b c') is under 24 px. (frame 1672)
### Row 21 Head size + taller build (406/412) PASS
- PASS: S01 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S02 medium head 28 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 24 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 close head 53 % W (35-75 % W) [M2]
- PASS: S07 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S12 medium head 22 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S13 medium head 21 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S14 medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S17b medium head 17 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: upright build 3.77 H (3.7-4.05 H)
### Row 22 Prop state log + easter eggs (405/423) PASS
- PASS: verifier: The toy steamboat sits on the S17 mantel, and its funnel and cabin show on the S07 shelf, mostly hidden behind the striped kid's head. The SINT NIKOLAAS 1850 book goes from held (S07) to on a stand (S18). Not visible: the carrot in the S11 clog, the book in the S12 window, and the S18 paper boat. (frame 1760)
### Row 23 Encode and colour fidelity (434c) NA-STAGE
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.5 %, worst scene 1.0 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 4.34 (>= 3.0), raw plate L 0.16
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 3.97 (>= 3.0), raw plate L 0.25
- PASS: S02 stroke 5 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 3.02 (>= 3.0), raw plate L 0.34
- PASS: S03 stroke 5 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 4.47 (>= 3.0), raw plate L 0.15
- PASS: S04 stroke 5 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 4.20 (>= 3.0), raw plate L 0.16
- PASS: S05 stroke 5 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 4.20 (>= 3.0), raw plate L 0.19
- PASS: S06 stroke 5 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 4.23 (>= 3.0), raw plate L 0.16
- PASS: S07 stroke 5 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 4.56 (>= 3.0), raw plate L 0.27
- PASS: S08 stroke 5 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.29 (>= 3.0), raw plate L 0.17
- PASS: S09 stroke 5 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 4.41 (>= 3.0), raw plate L 0.14
- PASS: S10 stroke 5 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 3.93 (>= 3.0), raw plate L 0.22
- PASS: S11 stroke 5 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 4.00 (>= 3.0), raw plate L 0.17
- PASS: S12 stroke 5 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 4.25 (>= 3.0), raw plate L 0.16
- PASS: S13 stroke 5 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 4.22 (>= 3.0), raw plate L 0.24
- PASS: S14 stroke 5 px (4-6 px mitred, 186)
- PASS: S15a caption WCAG at 360 px 4.32 (>= 3.0), raw plate L 0.17
- PASS: S15a stroke 5 px (4-6 px mitred, 186)
- PASS: S16b caption WCAG at 360 px 4.46 (>= 3.0), raw plate L 0.13
- PASS: S16b stroke 5 px (4-6 px mitred, 186)
- PASS: S17a caption WCAG at 360 px 4.01 (>= 3.0), raw plate L 0.32
- PASS: S17a stroke 5 px (4-6 px mitred, 186)
- PASS: S17b caption WCAG at 360 px 4.29 (>= 3.0), raw plate L 0.18
- PASS: S17b stroke 5 px (4-6 px mitred, 186)
- PASS: S18 caption WCAG at 360 px 4.28 (>= 3.0), raw plate L 0.30
- PASS: S18 stroke 5 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PASS
- PASS: thumbnail lap_120 / lap_1080 median 3.74 (>= 1.5; Rick median 2.16) [M1]; lowest S04 2.04
- PASS: tritan shift 6.4 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 5.5 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 5.0 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15a focal face out of top 14 % / right 16 % (ok)
- PASS: S16b focal face out of top 14 % / right 16 % (ok)
- PASS: S17b focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS [CAL]: 49 micro-pauses 150-400 ms on the mix (same detector on Rick 01-25 reads 23-69, median 50); swing 15.3 dB
### Row 26 Palette and hue family (397/413) PASS
- PASS: S01 palette #787b65 #3586bd #c5c5bc #3b323d #cb5427 vs Rick #10 t43.0 #804218 #5b345b #bfc7cd #7f993e #2e92f0: hue distance 8 deg (<= 20) [INF]
- PASS: S02 palette #88542d #4e321e #e7dcc7 #d07e42 #919088 vs Rick #01 t57.0 #80a1d4 #2e2122 #68916e #4b6247 #de8a4a: hue distance 0 deg (<= 20) [INF]
- PASS: S03 palette #eee5c7 #a69b86 #5d3412 #cfc0a1 #7c7160 vs Rick #17 t23.0 #b08843 #a59226 #847227 #d39461 #88776d: hue distance 1 deg (<= 20) [INF]
- PASS: S04 palette #694b33 #65a1bd #a9927b #b0d2d9 #096c93 vs Rick #12 t41.0 #92a46b #5f7b88 #bd9580 #372835 #f0c9a5: hue distance 1 deg (<= 20) [INF]
- PASS: S05 palette #805a38 #493324 #bf7f46 #e9e0ce #989687 vs Rick #16 t39.0 #d6866c #f7b57c #925e7c #86593e #faedd3: hue distance 0 deg (<= 20) [INF]
- PASS: S06 palette #905f3c #432a23 #c09282 #e4dccb #1696c7 vs Rick #03 t37.0 #c33f1b #f08c3e #9d877f #4e2f2b #dfd4d4: hue distance 0 deg (<= 20) [INF]
- PASS: S07 palette #7d5d3b #482f20 #c4854b #e8dfce #939887 vs Rick #05 t37.0 #b48b68 #675850 #d7b086 #9a5b47 #f6f3db: hue distance 0 deg (<= 20) [INF]
- PASS: S08 palette #e1e0c7 #0c7fba #99cde9 #3e1e27 #999080 vs Rick #21 t33.0 #382428 #8eb5d0 #a0562a #628596 #e5dfd1: hue distance 2 deg (<= 20) [INF]
- PASS: S09 palette #1e79a6 #dfdcc6 #93bad5 #2a2d39 #998d7e vs Rick #04 t3.0 #b1e4fc #3d97fa #f16e24 #7282bb #472929: hue distance 2 deg (<= 20) [INF]
- PASS: S10 palette #2e1b31 #5b1818 #dfe0e7 #345bdd #a46171 vs Rick #04 t35.0 #1e3dc0 #240f26 #7e2f3a #ba8179 #b3b4e8: hue distance 4 deg (<= 20) [INF]
- PASS: S11 palette #8d4f35 #ad755e #d1a28c #4c2f1f #eddbd1 vs Rick #11 t15.0 #bcb9b5 #7e7c86 #d05d26 #271b2d #8d3311: hue distance 0 deg (<= 20) [INF]
- PASS: S12 palette #8f7f76 #b74e24 #449ad1 #2d3f36 #d8d5c8 vs Rick #01 t33.0 #155bc2 #ede9e4 #648395 #424534 #a96a4a: hue distance 2 deg (<= 20) [INF]
- PASS: S13 palette #7f5d39 #4c2f1f #c28347 #eae2d0 #8c9686 vs Rick #05 t37.0 #b48b68 #675850 #d7b086 #9a5b47 #f6f3db: hue distance 0 deg (<= 20) [INF]
- PASS: S14 palette #bf743f #76b5dd #c6c9c4 #798276 #5b3e35 vs Rick #04 t17.0 #d3943c #c5dced #381c16 #96592e #113c5e: hue distance 1 deg (<= 20) [INF]
- PASS: S15a palette #462422 #837a71 #93c2d8 #4f9ac7 #d7e9ed vs Rick #04 t3.0 #b1e4fc #3d97fa #f16e24 #7282bb #472929: hue distance 2 deg (<= 20) [INF]
- PASS: S16b palette #79665b #6cabc6 #c4dcdc #3a2d36 #118cc6 vs Rick #12 t41.0 #92a46b #5f7b88 #bd9580 #372835 #f0c9a5: hue distance 4 deg (<= 20) [INF]
- PASS: S17a palette #866c50 #bba186 #4d392c #ece4da #df6040 vs Rick #19 t17.0 #d9bb9b #4e170f #eedeca #7e4225 #be7a4d: hue distance 0 deg (<= 20) [INF]
- PASS: S17b palette #6b492d #a38b76 #2c201f #ba5e2f #e5d0c1 vs Rick #07 t19.0 #c7a487 #3c99f9 #98625d #493e4d #cedbe8: hue distance 1 deg (<= 20) [INF]
- PASS: S18 palette #623d2a #292a29 #ac9e86 #9e6a45 #e9dcc9 vs Rick #14 t49.0 #a87f61 #745b4f #d9a36d #4f3f3a #f9dbaa: hue distance 0 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) PASS
- PASS: S01 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S02 grain sigma 0.50 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S03 grain sigma 0.25 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S04 grain sigma 0.25 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S05 grain sigma 0.30 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S06 grain sigma 0.27 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S07 grain sigma 0.33 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S08 grain sigma 0.22 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S09 grain sigma 0.20 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S10 grain sigma 0.24 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S11 grain sigma 0.42 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S12 grain sigma 0.34 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S13 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S14 grain sigma 0.25 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S15a grain sigma 0.25 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S16b grain sigma 0.26 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S17a grain sigma 0.44 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S17b grain sigma 0.37 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S18 grain sigma 0.30 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) FAIL
- PASS: shot list limbs.noodle: arms: one smooth quadratic tube per arm (cast.pose_arm, rule 438), legs filled tubes LW 36/41 (438 +20 %); no elbow corner (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: 100 px mitten disc, zero fingers (cast.pose_arm / arm()) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: every arm pose swap shows a 1-frame _m in-between card with 2 trailing ghost drawings (alpha 70/130) [INFERRED from Rick #01 #06 #22 #28]; S15 friendA noodle stretch 1428-1488 (ghost smear 1-4 f on fast limbs (frames listed)) [S]
- FAIL: S01 teach leg tube 12.0 px on a 144 px head = 16.7 px at Rick's 200 px head (12-15, 438) [INF measurer]
- NOT_MEASURABLE: S02 teach: legs not visible (mask: 0 limb px in the lower leg band, reach 45 px vs torso 257 px; arms or a sliver above a desk / furniture), width not measurable here: verifier judges leg width in this shot
- PASS: S05 friendA leg tube 12.0 px on a 199 px head = 12.1 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S06 teach leg tube 36.0 px on a 450 px head = 16.0 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S07 teach leg tube 11.0 px on a 172 px head = 12.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S12 teach leg tube 13.0 px on a 188 px head = 13.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S13 teach leg tube 12.0 px on a 179 px head = 13.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S14 friendA leg tube 9.0 px on a 146 px head = 12.3 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S17b mum leg tube 20.0 px on a 139 px head = 28.7 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: verifier: The S10 saint now has filled curved tube arms (pale fill of about 7 px inside a dark and white outline, about 13 px overall) ending in round mittens, and the right mitten closes around the crozier shaft. In the S14 hold, friendB's arms are solid dark tubes with mittens, and the S15 ghost-arm gag is present. Minor: S14's legs show doubled inner contour lines. (frame 900)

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
- PASS: 1-2 easter eggs per act ([1, 1, 2])
- PASS: PROP_STATE and ORIGIN_PROPS columns present
- PASS: opener transient within 1 f of the first action (435 target 1 f; 425 max 3)
- PASS: portal/occluder archetype not used in an earlier video: paper-tear page portal (the sketch page rips open onto the 1850 harbour, S03 -> S04)

## F. Pacing (435) and kinetic (385 / 434b)
- PASS: hook {'type': 'flip', 'speed': 44, 't': 0.3} (flip >= 40 px/f, or shock inside 1.5 s)
- PASS: dissolve at 66 6 f (5-8)
- PASS: dissolve at 118 6 f (5-8)
- PASS: portal at 158 8 f, peak 300 px/f (6-10 f, 250-360)
- PASS: whip at 320 11 f (10-12)
- PASS: dissolve at 426 6 f (5-8)
- PASS: dissolve at 500 6 f (5-8)
- PASS: portal at 606 8 f, peak 280 px/f (6-10 f, 250-360)
- PASS: dissolve at 728 6 f (5-8)
- PASS: dissolve at 1237 6 f (5-8)
- PASS: whip at 1452 11 f (10-12)
- PASS: whip at 1560 11 f (10-12)
- PASS: whip at 1698 11 f (10-12)
- PASS: portals + dives + relights 5 in 64.7 s = 4.6 per 60 s (>= 3)
- PASS: MODERN ESCALATION: 8 planned 1 f cuts after 25 s (8)
- PASS: mean scene length 3.22 s; state change target every 1.6 s (listed: 0.62/s)
- NA-STAGE: kineticcheck runs on the video at gate2

## 426 print lines
- PASS: lap_var_1080 median 635 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 3.74 (>= 1.5; Rick median 2.16) [M1]; lowest S04 2.04
- PASS: tritan shift 6.4 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 5.5 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 5.0 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: S01 focal face out of top 14 % / right 16 % (ok)
- PASS: S02 focal face out of top 14 % / right 16 % (ok)
- PASS: S04 focal face out of top 14 % / right 16 % (ok)
- PASS: S05 focal face out of top 14 % / right 16 % (ok)
- PASS: S06 focal face out of top 14 % / right 16 % (ok)
- PASS: S07 focal face out of top 14 % / right 16 % (ok)
- PASS: S09 focal face out of top 14 % / right 16 % (ok)
- PASS: S10 focal face out of top 14 % / right 16 % (ok)
- PASS: S12 focal face out of top 14 % / right 16 % (ok)
- PASS: S13 focal face out of top 14 % / right 16 % (ok)
- PASS: S14 focal face out of top 14 % / right 16 % (ok)
- PASS: S15a focal face out of top 14 % / right 16 % (ok)
- PASS: S16b focal face out of top 14 % / right 16 % (ok)
- PASS: S17b focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS [CAL]: 49 micro-pauses 150-400 ms on the mix (same detector on Rick 01-25 reads 23-69, median 50); swing 15.3 dB
- PASS: S01 caption WCAG at 360 px 4.34 (>= 3.0), raw plate L 0.16
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.5 %, worst scene 1.0 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | day | 0.480 | 0.097 | 0.942 | 0.387 | 0.792 |
| S02 | lit | 0.452 | 0.094 | 0.941 | 0.522 | 0.284 |
| S03 | lit | 0.600 | 0.121 | 0.935 | 0.332 | 0.278 |
| S04 | day | 0.493 | 0.095 | 0.935 | 0.479 | 0.845 |
| S05 | lit | 0.442 | 0.090 | 0.942 | 0.493 | 0.286 |
| S06 | lit | 0.437 | 0.077 | 0.941 | 0.498 | 0.269 |
| S07 | lit | 0.434 | 0.075 | 0.943 | 0.498 | 0.333 |
| S08 | day | 0.601 | 0.084 | 0.941 | 0.482 | 0.986 |
| S09 | day | 0.555 | 0.084 | 0.936 | 0.505 | 1.001 |
| S10 | dark | 0.184 | 0.085 | 0.945 | 0.522 | 0.280 |
| S11 | lit | 0.472 | 0.100 | 0.936 | 0.477 | 0.269 |
| S12 | day | 0.489 | 0.080 | 0.942 | 0.523 | 0.712 |
| S13 | lit | 0.436 | 0.083 | 0.942 | 0.524 | 0.322 |
| S14 | day | 0.550 | 0.092 | 0.948 | 0.435 | 0.775 |
| S15a | day | 0.543 | 0.066 | 0.943 | 0.392 | 0.785 |
| S16b | day | 0.510 | 0.092 | 0.938 | 0.396 | 0.828 |
| S17a | lit | 0.539 | 0.131 | 0.942 | 0.350 | 0.313 |
| S17b | lit | 0.425 | 0.066 | 0.945 | 0.487 | 0.283 |
| S18 | lit | 0.421 | 0.097 | 0.941 | 0.469 | 0.331 |
