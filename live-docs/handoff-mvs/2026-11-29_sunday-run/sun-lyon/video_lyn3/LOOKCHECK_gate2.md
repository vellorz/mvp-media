# LOOKCHECK lyon stage gate2

STYLE: 13 of 28 rows PASS, FAIL list: 1 Tone envelope by genre / beat (FAIL); 5 Vignette class (FAIL); 6 In-shot relights (FAIL); 7 Set-ink tier + character ink (FAIL); 10 Character shading + flat heads (FAIL); 11 Directional rim light (FAIL); 13 Outdoor directional cast shadow (FAIL); 14 Indoor window/lamp light + shadow (PENDING); 15 Specular + bloom, reflective hero (FAIL); 18 Comic floods / hue swaps / rubber limbs (FAIL); 19 Skin and warm colour protection (FAIL); 23 Encode and colour fidelity (FAIL); 24 Caption plate + scrim (FAIL); 27 Grain and surface noise (FAIL); 28 Limb freedom (noodle limbs) (FAIL)
SHOT LIST (432 A): 14 of 14 PASS. PACING (435 F + kinetic): 12 of 16 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **FAIL** | S06 | #08 t57.0s, #03 t43.0s | FAIL: S06 day luma 0.431 p2 0.051 (band 0.4-0.65, p2>=0.06) [M2] |
| 2 | Chromatic black floor | 397e | M | **PASS** | S11 | #24 t55.0s, #08 t65.0s | PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414) |
| 3 | Saturation | 397d | M | **PASS** | S08 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.363 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.26, S02 0.28, S03 0.20, S04 0.26, S05 0.39, S05b 0.47, S06 0.27, S06b 0.31, S07 0.24, S08 0.12, S09 0.30, S10 0.28, S11 0.34, S12 0.28, S13 0.42, S14 0.27, S15 0.37, S16 0.42, S17 0.47, S18 0.49, S19 0.57, S20 0.57, S21 0.53, S22 0.55, S23 0.42 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S01 | #10 t5.0s, #22 t53.0s | PASS: S01 sky zenith-horizon hue shift 86 deg, luma step 0.02 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF] |
| 5 | Vignette class | 398/415 | M | **FAIL** | S06 | #03 t45.0s, #14 t53.0s | FAIL: S06 daylight corner/centre 0.982 (0.7-0.9) [M2] |
| 6 | In-shot relights | 400 | M | **FAIL** | S11 | #19 t29.0s, #08 t43.0s | FAIL: relight clouds part, stars ambient change -63 % (-40..+60 %, visible >= 10 %) [M1] |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S01 | #08 t57.0s, #03 t43.0s | FAIL: S01 arch contour lit 2.8 px / shadow 3.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **PASS** | S13 | #02 t51.0s, #16 t25.0s | PASS: lap_var_1080 median 699 (>= 600 for pbr) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **PASS** | S21 | #22 t31.0s, #24 t57.0s | PASS: verifier: Pattern inside the sprite on every hero: orange diamond-quilt knit, green plaid with satchel, mayor's brocade waistcoat with chain, archbishop vertical-stripe cassock (2x crop) (frame 1290) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S01 | #21 t35.0s, #23 t21.0s | FAIL: S01 mc torso falloff 6.8 % (cel crescent >= 10 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **FAIL** | S15 | #22 t31.0s, #24 t57.0s | FAIL: verifier: Edge light is a uniform all-round halo, the same width and colour on lit and shadow sides; the window-backlit archbishop (f280) has no lit-side-only rim. Tint follows ambient, but there is no directional rim (frame 900) |
| 12 | Pale sticker rim | 433 | V+S | **PASS** | S21 | #05 t39.0s, #19 t29.0s | PASS: verifier: Even 2-4 px pale cream sticker rim on all four characters in the dark street, readable at thumbnail size, no hair-gap halo (frame 1290) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **FAIL** | S01 | #21 t35.0s, #23 t21.0s | FAIL: shadowcheck_outdoor: FAIL: S04/S05 shadows-only probe, 24 fails (shadow overlaps 0.10-0.20 > 0.10 limit for arch/carter pairs, S05 arch flicker at f264 dissolve edge); no holes, tint median 0.362 |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PENDING** | S05 | #21 t35.0s, #23 t21.0s | PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **FAIL** | S14 | #19 t29.0s, #08 t43.0s | FAIL: S14 p98 peak 0.928 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **PASS** | S06b | #21 t35.0s, #01 t49.0s | PASS: 1 foreground-bokeh shots = 4 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PASS** | S03 | #04 t47.0s, #15 t33.0s | PASS: 4 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **FAIL** | S15 | #05 t39.0s, #19 t29.0s | FAIL: verifier: Rubber-arm stretches in 3 shots (S04 f210, S15 f900, S21 f1290), over the max of 2, and they are not named 2-4 s cards; the S15 arm also runs through the neighbouring character and off frame. No colour flood or hue swap (frame 900) |
| 19 | Skin and warm colour protection | 355/369 | M | **FAIL** | S04 | #08 t57.0s, #03 t43.0s | FAIL: S04 arch G/R 0.856 B/R 0.771 (within 0.04 of [0.839, 0.698]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PASS** | S06 | #09 t61.0s, #19 t23.0s | PASS: verifier: The story number (8 Sept to 8 Dec 1852) is a 3D wall calendar whose page flips; the FETE 8 SEPT 1852 sign is a 3D prop. Main numerals are far above 24 px (the '1852' on the calendar is small, near the limit) (frame 330) |
| 21 | Head size + taller build | 406/412 | M | **PASS** | S01 | #21 t35.0s, #23 t21.0s | PASS: S02 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PASS** | S22 | #22 t31.0s, #17 t29.0s | PASS: verifier: Persistent fete programme prop: sign in S02, dropped on the ground in S15 (f915), lying soaked in the empty street in S22 (f1390); the LYON poster closes the video (frame 1390) |
| 23 | Encode and colour fidelity | 434c | M | **FAIL** | S07 | #08 t57.0s, #03 t43.0s | FAIL: bright red emissive HSV S p95 0.89 (<= 0.88; 0 = no red emissive) [M1] |
| 24 | Caption plate + scrim | 434d/186 | M | **FAIL** | S12 | #05 t39.0s, #19 t29.0s | FAIL: S12 caption WCAG at 360 px 2.26 (>= 3.0), raw plate L 0.21 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PASS** | S01 | #08 t57.0s, #03 t43.0s | PASS: thumbnail lap_120 / lap_1080 median 4.09 (>= 1.5; Rick median 2.16) [M1]; lowest S01 1.19 |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #12 t21.0s, #09 t27.0s | PASS: S01 palette #837988 #70a2d6 #5b85b2 #504960 #ddddde vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 1 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **FAIL** | S01 | #08 t57.0s, #03 t43.0s | FAIL: S01 grain sigma 10.76 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) FAIL
- PASS: S01 day luma 0.582 p2 0.160 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S02 day luma 0.537 p2 0.069 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S03 day luma 0.572 p2 0.223 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S04 day luma 0.469 p2 0.067 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05 day luma 0.475 p2 0.118 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S05b day luma 0.469 p2 0.112 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S06 day luma 0.431 p2 0.051 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S06b day luma 0.542 p2 0.060 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S07 day luma 0.467 p2 0.054 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S08 day luma 0.529 p2 0.114 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.496 p2 0.104 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S10 day luma 0.462 p2 0.058 (band 0.4-0.65, p2>=0.06) [M2]
- FAIL: S11 storm luma 0.329 p2 0.028 (band 0.12-0.3) [M2]
- PASS: S11 speaking face p98 0.997 (>= 0.85, 397b) [M2]
- PASS: S12 storm luma 0.219 p2 0.027 (band 0.12-0.3) [M2]
- PASS: S12 speaking face p98 0.975 (>= 0.85, 397b) [M2]
- PASS: S13 storm luma 0.278 p2 0.046 (band 0.12-0.3) [M2]
- PASS: S13 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S14 storm luma 0.212 p2 0.025 (band 0.12-0.3) [M2]
- PASS: S14 speaking face p98 0.961 (>= 0.85, 397b) [M2]
- PASS: S15 storm luma 0.243 p2 0.027 (band 0.12-0.3) [M2]
- PASS: S15 speaking face p98 0.955 (>= 0.85, 397b) [M2]
- PASS: S16 dark luma 0.203 p2 0.028 (band 0.12-0.3) [M2]
- PASS: S16 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S17 dark luma 0.162 p2 0.027 (band 0.12-0.3) [M2]
- PASS: S17 speaking face p98 0.964 (>= 0.85, 397b) [M2]
- PASS: S18 dark luma 0.180 p2 0.025 (band 0.12-0.3) [M2]
- PASS: S18 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S19 dark luma 0.191 p2 0.029 (band 0.12-0.3) [M2]
- PASS: S19 speaking face p98 0.955 (>= 0.85, 397b) [M2]
- PASS: S20 dark luma 0.162 p2 0.028 (band 0.12-0.3) [M2]
- PASS: S20 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S21 dark luma 0.165 p2 0.028 (band 0.12-0.3) [M2]
- PASS: S21 speaking face p98 0.965 (>= 0.85, 397b) [M2]
- PASS: S22 dark luma 0.159 p2 0.028 (band 0.12-0.3) [M2]
- PASS: S22 speaking face p98 0.950 (>= 0.85, 397b) [M2]
- PASS: S23 dark luma 0.205 p2 0.029 (band 0.12-0.3) [M2]
- PASS: S23 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: whole-video luma 0.303 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.961 (<= 0.985, 414)
- PASS: darkest 1-second stretch 0.134 (printed, 415/C)
### Row 2 Chromatic black floor (397e) PASS
- PASS: S01 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S02 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S03 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S04 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S05b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S06 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S06b pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S07 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S08 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S09 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S10 pure-black share 0.00 % (< 0.1 %, 317/414)
- PASS: S11 darkest 0.5 % rgb [6, 2, 10] chroma 8 hue 270 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S12 darkest 0.5 % rgb [8, 3, 10] chroma 7 hue 283 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S13 darkest 0.5 % rgb [10, 6, 13] chroma 7 hue 274 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S14 darkest 0.5 % rgb [6, 3, 10] chroma 7 hue 266 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S15 darkest 0.5 % rgb [4, 2, 10] chroma 8 hue 255 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S16 darkest 0.5 % rgb [6, 0, 10] chroma 10 hue 276 pure-black 0.03 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S17 darkest 0.5 % rgb [9, 4, 11] chroma 7 hue 283 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S18 darkest 0.5 % rgb [8, 4, 12] chroma 8 hue 270 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S19 darkest 0.5 % rgb [11, 1, 10] chroma 10 hue 307 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S20 darkest 0.5 % rgb [9, 4, 11] chroma 7 hue 283 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S21 darkest 0.5 % rgb [9, 4, 11] chroma 7 hue 283 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S22 darkest 0.5 % rgb [9, 3, 11] chroma 8 hue 285 pure-black 0.01 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S23 darkest 0.5 % rgb [10, 5, 11] chroma 6 hue 290 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
### Row 3 Saturation (397d) PASS
- PASS: mean saturation 0.363 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.26, S02 0.28, S03 0.20, S04 0.26, S05 0.39, S05b 0.47, S06 0.27, S06b 0.31, S07 0.24, S08 0.12, S09 0.30, S10 0.28, S11 0.34, S12 0.28, S13 0.42, S14 0.27, S15 0.37, S16 0.42, S17 0.47, S18 0.49, S19 0.57, S20 0.57, S21 0.53, S22 0.55, S23 0.42
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- PASS: S01 sky zenith-horizon hue shift 86 deg, luma step 0.02 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S02 sky zenith-horizon hue shift 0 deg, luma step 0.35 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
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
- PASS: S13 sky zenith-horizon hue shift 1 deg, luma step 0.30 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S14 exterior with no sky in frame (declared)
- PASS: S15 sky zenith-horizon hue shift 6 deg, luma step 0.33 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S16 exterior with no sky in frame (declared)
- note: S17 exterior with no sky in frame (declared)
- PASS: S18 sky zenith-horizon hue shift 63 deg, luma step 0.11 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S19 exterior with no sky in frame (declared)
- note: S20 exterior with no sky in frame (declared)
- note: S21 exterior with no sky in frame (declared)
- note: S22 exterior with no sky in frame (declared)
- note: S23 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) FAIL
- PASS: S01 daylight corner/centre 0.820 (0.7-0.9) [M2]
- PASS: S02 daylight corner/centre 0.829 (0.7-0.9) [M2]
- PASS: S03 daylight corner/centre 0.779 (0.7-0.9) [M2]
- PASS: S04 daylight corner/centre 0.870 (0.7-0.9) [M2]
- PASS: S05 iris corner/centre 0.337 (0.05-0.4) [M2]
- PASS: S05b iris corner/centre 0.334 (0.05-0.4) [M2]
- FAIL: S06 daylight corner/centre 0.982 (0.7-0.9) [M2]
- PASS: S06b daylight corner/centre 0.862 (0.7-0.9) [M2]
- PASS: S07 daylight corner/centre 0.799 (0.7-0.9) [M2]
- PASS: S08 daylight corner/centre 0.796 (0.7-0.9) [M2]
- PASS: S09 daylight corner/centre 0.825 (0.7-0.9) [M2]
- FAIL: S10 daylight corner/centre 0.932 (0.7-0.9) [M2]
- PASS: S11 daylight corner/centre 0.710 (0.7-0.9) [M2]
- PASS: S12 pool corner/centre 0.271 (0.05-0.4) [M2]
- PASS: S13 pool corner/centre 0.268 (0.05-0.4) [M2]
- PASS: S14 pool corner/centre 0.290 (0.05-0.4) [M2]
- PASS: S15 pool corner/centre 0.237 (0.05-0.4) [M2]
- PASS: S16 pool corner/centre 0.125 (0.05-0.4) [M2]
- PASS: S17 pool corner/centre 0.214 (0.05-0.4) [M2]
- PASS: S18 pool corner/centre 0.243 (0.05-0.4) [M2]
- PASS: S19 pool corner/centre 0.248 (0.05-0.4) [M2]
- PASS: S20 pool corner/centre 0.291 (0.05-0.4) [M2]
- PASS: S21 pool corner/centre 0.244 (0.05-0.4) [M2]
- PASS: S22 pool corner/centre 0.276 (0.05-0.4) [M2]
- PASS: S23 pool corner/centre 0.274 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) FAIL
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight storm rolls in 650-680 = 30 f (15-33 f)
- PASS: relight storm rolls in ambient change -33 % (-40..+60 %, visible >= 10 %) [M1]
- PASS: relight clouds part, stars 990-1020 = 30 f (15-33 f)
- FAIL: relight clouds part, stars ambient change -63 % (-40..+60 %, visible >= 10 %) [M1]
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 3.86 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S01 mc contour lit 5.6 px / shadow 8.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S01 arch contour lit 2.8 px / shadow 3.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 thin set+cast ink coverage 6.12 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S02 arch contour lit 2.8 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 tw contour lit 6.6 px / shadow 8.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 3.09 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S04 thin set+cast ink coverage 8.30 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S04 arch contour lit 4.7 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S04 carter contour lit 8.3 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 1.09 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S05 arch contour lit 0.0 px / shadow 9.1 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05b thin set+cast ink coverage 1.58 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S06 thin set+cast ink coverage 7.79 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S06 doubt contour lit 3.6 px / shadow 10.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S06 tw contour lit 6.6 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06b thin set+cast ink coverage 5.74 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S06b doubt contour lit 0.9 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 9.55 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S07 mc contour lit 10.5 px / shadow 0.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S08 thin set+cast ink coverage 0.16 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S09 thin set+cast ink coverage 5.97 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S09 tm contour lit 5.6 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 thin set+cast ink coverage 10.44 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S10 b3 contour lit 7.2 px / shadow 4.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S10 kid contour lit 6.6 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S10 b1 contour lit 0.0 px / shadow 7.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 7.97 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S11 mc contour lit 0.9 px / shadow 7.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S12 thin set+cast ink coverage 8.04 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S12 r1 contour lit 0.9 px / shadow 12.4 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S13 thin set+cast ink coverage 0.67 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S14 thin set+cast ink coverage 4.68 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S14 tp contour lit 0.9 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S15 thin set+cast ink coverage 4.22 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S15 mc contour lit 0.9 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S15 tw contour lit 8.6 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S15 kid contour lit 10.5 px / shadow 10.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S16 thin set+cast ink coverage 3.96 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S17 thin set+cast ink coverage 4.32 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S17 kid contour lit 6.6 px / shadow 6.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S17 tw contour lit 2.8 px / shadow 8.6 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S18 thin set+cast ink coverage 3.34 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S19 thin set+cast ink coverage 4.91 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S19 c0 contour lit 7.2 px / shadow 9.1 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S19 c2 contour lit 7.2 px / shadow 0.9 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S19 c3 contour lit 7.5 px / shadow 14.3 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S19 c4 contour lit 12.7 px / shadow 9.1 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S20 thin set+cast ink coverage 2.93 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- PASS: S21 thin set+cast ink coverage 2.32 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S21 tw contour lit 5.6 px / shadow 4.7 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S22 thin set+cast ink coverage 2.85 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
- FAIL: S22 tm contour lit 8.6 px / shadow 10.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S22 kid contour lit 12.4 px / shadow 12.1 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S22 tw contour lit 4.7 px / shadow 2.8 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S23 thin set+cast ink coverage 2.07 % @360 (Rick pbr frames p5-p95 0.83-11.62 %, median 3.86 %) [CAL on Rick 01-25 by tier]
### Row 8 Surface texture / detail gate (399/413/434a) PASS
- PASS: lap_var_1080 median 699 (>= 600 for pbr) [M1, lap1080.py exact]
- PASS: Sobel>60 share 16.4 % (PBR >= 15 %) [M1, CAL]
- per scene lap: S13 65, S08 102, S18 261, S06b 282, S23 377, S05 391, S20 393, S01 394, S05b 424, S09 533, S21 593, S02 610, S22 694, S15 824, S19 862, S17 931, S03 1067, S14 1112, S16 1171, S04 1183, S12 1356, S11 1465, S10 1733, S07 1857, S06 2060
### Row 9 Costume texture (411c) PASS
- PASS: verifier: Pattern inside the sprite on every hero: orange diamond-quilt knit, green plaid with satchel, mayor's brocade waistcoat with chain, archbishop vertical-stripe cassock (2x crop) (frame 1290)
### Row 10 Character shading + flat heads (411a) FAIL
- FAIL: S01 mc torso falloff 6.8 % (cel crescent >= 10 %) [M1]
- PASS: S01 arch torso falloff 10.7 % (cel crescent >= 10 %) [M1]
- PASS: S01 mc head flat: luma std 0.026 (<= 0.05), rgb [118, 108, 127] cream order False [INF]
- PASS: S01 arch head flat: luma std 0.032 (<= 0.05), rgb [103, 94, 116] cream order False [INF]
- PASS: S02 arch torso falloff 66.6 % (cel crescent >= 10 %) [M1]
- PASS: S02 tw torso falloff 56.8 % (cel crescent >= 10 %) [M1]
- PASS: S02 arch head flat: luma std 0.011 (<= 0.05), rgb [203, 172, 140] cream order True [INF]
- PASS: S02 tw head flat: luma std 0.017 (<= 0.05), rgb [189, 160, 131] cream order True [INF]
- FAIL: S04 arch torso falloff 0.0 % (cel crescent >= 10 %) [M1]
- PASS: S04 carter torso falloff 37.1 % (cel crescent >= 10 %) [M1]
- PASS: S04 arch head flat: luma std 0.008 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S04 carter head flat: luma std 0.008 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S05 arch torso falloff 17.2 % (cel crescent >= 10 %) [M1]
- PASS: S05 arch head flat: luma std 0.006 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- FAIL: S06 doubt torso falloff 0.3 % (cel crescent >= 10 %) [M1]
- PASS: S06 tw torso falloff 10.5 % (cel crescent >= 10 %) [M1]
- PASS: S06 doubt head flat: luma std 0.015 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S06 tw head flat: luma std 0.019 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S06b doubt torso falloff 49.1 % (cel crescent >= 10 %) [M1]
- PASS: S06b doubt head flat: luma std 0.011 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S07 mc torso falloff 40.4 % (cel crescent >= 10 %) [M1]
- PASS: S07 mc head flat: luma std 0.015 (<= 0.05), rgb [38, 31, 40] cream order False [INF]
- PASS: S09 tm torso falloff 50.1 % (cel crescent >= 10 %) [M1]
- PASS: S09 tm head flat: luma std 0.015 (<= 0.05), rgb [222, 187, 153] cream order True [INF]
- PASS: S10 b3 torso falloff 42.4 % (cel crescent >= 10 %) [M1]
- PASS: S10 kid torso falloff 17.0 % (cel crescent >= 10 %) [M1]
- FAIL: S10 b1 torso falloff 0.0 % (cel crescent >= 10 %) [M1]
- PASS: S10 b3 head flat: luma std 0.007 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S10 kid head flat: luma std 0.010 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S10 b1 head flat: luma std 0.009 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S11 mc torso falloff 15.1 % (cel crescent >= 10 %) [M1]
- PASS: S11 mc head flat: luma std 0.018 (<= 0.05), rgb [13, 9, 15] cream order False [INF]
- PASS: S12 r1 torso falloff 31.4 % (cel crescent >= 10 %) [M1]
- PASS: S12 r1 head flat: luma std 0.017 (<= 0.05), rgb [243, 243, 239] cream order True [INF]
- PASS: S14 tp torso falloff 31.4 % (cel crescent >= 10 %) [M1]
- PASS: S14 tp head flat: luma std 0.010 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S15 mc torso falloff 77.8 % (cel crescent >= 10 %) [M1]
- PASS: S15 tw torso falloff 59.8 % (cel crescent >= 10 %) [M1]
- PASS: S15 kid torso falloff 42.0 % (cel crescent >= 10 %) [M1]
- PASS: S15 mc head flat: luma std 0.015 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S15 tw head flat: luma std 0.031 (<= 0.05), rgb [123, 104, 84] cream order True [INF]
- PASS: S15 kid head flat: luma std 0.039 (<= 0.05), rgb [132, 111, 90] cream order True [INF]
- PASS: S17 kid torso falloff 16.7 % (cel crescent >= 10 %) [M1]
- PASS: S17 tw torso falloff 44.3 % (cel crescent >= 10 %) [M1]
- PASS: S17 kid head flat: luma std 0.007 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S17 tw head flat: luma std 0.011 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S19 c0 torso falloff 65.8 % (cel crescent >= 10 %) [M1]
- PASS: S19 c2 torso falloff 27.6 % (cel crescent >= 10 %) [M1]
- PASS: S19 c3 torso falloff 61.3 % (cel crescent >= 10 %) [M1]
- PASS: S19 c4 torso falloff 54.1 % (cel crescent >= 10 %) [M1]
- PASS: S19 c0 head flat: luma std 0.009 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S19 c2 head flat: luma std 0.007 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S19 c3 head flat: luma std 0.020 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S19 c4 head flat: luma std 0.030 (<= 0.05), rgb [235, 200, 165] cream order True [INF]
- PASS: S21 tw torso falloff 58.9 % (cel crescent >= 10 %) [M1]
- PASS: S21 tw head flat: luma std 0.008 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S22 tm torso falloff 62.3 % (cel crescent >= 10 %) [M1]
- PASS: S22 kid torso falloff 63.0 % (cel crescent >= 10 %) [M1]
- PASS: S22 tw torso falloff 56.7 % (cel crescent >= 10 %) [M1]
- PASS: S22 tm head flat: luma std 0.023 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S22 kid head flat: luma std 0.024 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
- PASS: S22 tw head flat: luma std 0.009 (<= 0.05), rgb [240, 204, 168] cream order True [INF]
### Row 11 Directional rim light (411b) FAIL
- FAIL: verifier: Edge light is a uniform all-round halo, the same width and colour on lit and shadow sides; the window-backlit archbishop (f280) has no lit-side-only rim. Tint follows ambient, but there is no directional rim (frame 900)
### Row 12 Pale sticker rim (433) PASS
- PASS: verifier: Even 2-4 px pale cream sticker rim on all four characters in the dark street, readable at thumbnail size, no hair-gap halo (frame 1290)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) FAIL
- FAIL: shadowcheck_outdoor: FAIL: S04/S05 shadows-only probe, 24 fails (shadow overlaps 0.10-0.20 > 0.10 limit for arch/carter pairs, S05 arch flicker at f264 dissolve edge); no holes, tint median 0.362
- PENDING: verifier answer missing for row 13 (a verifier who did not build the video answers PASS/FAIL with a frame number)
### Row 14 Indoor window/lamp light + shadow (429) PENDING
- PENDING: shadowcheck_indoor result missing in --probes (shadowcheck.py / dshadowcheck.py, shadows-only pass)
- PASS: verifier: Visible window throws a pane-shaped sun patch on floor and wall; the archbishop casts one directional shadow away from the window (frame 270)
### Row 15 Specular + bloom, reflective hero (404/420) FAIL
- PASS: S01 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.953 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S05b p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S06b p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.960 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.950 (real highlight spike 0.93-1.0) [M1]
- FAIL: S14 p98 peak 0.928 (real highlight spike 0.93-1.0) [M1]
- PASS: S15 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S16 p98 peak 0.962 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.957 (real highlight spike 0.93-1.0) [M1]
- PASS: S18 p98 peak 0.953 (real highlight spike 0.93-1.0) [M1]
- PASS: S19 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S20 p98 peak 0.945 (real highlight spike 0.93-1.0) [M1]
- PASS: S21 p98 peak 0.952 (real highlight spike 0.93-1.0) [M1]
- PASS: S22 p98 peak 0.955 (real highlight spike 0.93-1.0) [M1]
- PASS: S23 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'wet cobbles (puddles)' roughness 0.06 (0.04-0.12, read from the blend)
- PASS: hero material roughness 0.15-0.15 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) PASS
- PASS: 1 foreground-bokeh shots = 4 % (>= 1 on a close-up/OTS, <= 25 %)
- PASS: S06b occluder blur sigma ~8.0 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PASS
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'flood splash' 12 f (1-23 f), border 3 px (2-4)
- PASS: FX 'rain streaks burst' 20 f (1-23 f), border 3 px (2-4)
- PASS: FX 'trumpet water gush' 14 f (1-23 f), border 3 px (2-4)
- PASS: FX 'window glow sparkle' 21 f (1-23 f), border 3 px (2-4)
- PASS: verifier: Flat stepped white splash card with a dark border, about 14 f (f140-153); also trumpet spray card (f810) and sparkle (f1205). All flat, no volumetric smoke. Border is thin (~1-2 px) and the rain streaks run ~25 f, both borderline (frame 144)
### Row 18 Comic floods / hue swaps / rubber limbs (430) FAIL
- PASS: 2 gag cards (max 2)
- PASS: gag 'archbishop rubber arms at the crate' 68 f (60-120 f = 2-4 s)
- PASS: gag 'townswoman rubber arms at the cancellation' 70 f (60-120 f = 2-4 s)
- FAIL: verifier: Rubber-arm stretches in 3 shots (S04 f210, S15 f900, S21 f1290), over the max of 2, and they are not named 2-4 s cards; the S15 arm also runs through the neighbouring character and off frame. No colour flood or hue swap (frame 900)
### Row 19 Skin and warm colour protection (355/369) FAIL
- PASS: S01 mc G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S01 arch G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S02 arch G/R 0.848 B/R 0.693 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S02 tw G/R 0.845 B/R 0.693 (within 0.04 of [0.839, 0.698]) [M2]
- FAIL: S04 arch G/R 0.856 B/R 0.771 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S04 carter G/R 0.802 B/R 0.669 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S05 arch G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06 doubt G/R 0.850 B/R 0.702 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06 tw G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S06b doubt G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S07 mc G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S09 tm G/R 0.842 B/R 0.689 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 b3 G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 kid G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S10 b1 G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- FAIL: S11 mc G/R 0.856 B/R 0.794 (within 0.04 of [0.839, 0.698]) [M2]
- FAIL: S12 r1 G/R 0.855 B/R 0.815 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S14 tp G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 mc G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 tw G/R 0.847 B/R 0.687 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S15 kid G/R 0.847 B/R 0.693 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S17 kid G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S17 tw G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c0 G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c2 G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c3 G/R 0.847 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S19 c4 G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S21 tw G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 tm G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 kid G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
- PASS: S22 tw G/R 0.850 B/R 0.700 (within 0.04 of [0.839, 0.698]) [M2]
### Row 20 Diegetic data and world text (403/424) PASS
- PASS: verifier: The story number (8 Sept to 8 Dec 1852) is a 3D wall calendar whose page flips; the FETE 8 SEPT 1852 sign is a 3D prop. Main numerals are far above 24 px (the '1852' on the calendar is small, near the limit) (frame 330)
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
### Row 22 Prop state log + easter eggs (405/423) PASS
- PASS: verifier: Persistent fete programme prop: sign in S02, dropped on the ground in S15 (f915), lying soaked in the empty street in S22 (f1390); the LYON poster closes the video (frame 1390)
### Row 23 Encode and colour fidelity (434c) FAIL
- PASS: max GOP 15 f (<= 15) [M1]
- FAIL: bright red emissive HSV S p95 0.89 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.7 %, worst scene 1.5 % (<= 8 %) [M1]
- PASS: red chroma bleed Cr p90 4.32 (<= 6.0) [CAL weak, rank 0.32]
### Row 24 Caption plate + scrim (434d/186) FAIL
- PASS: S01 caption WCAG at 360 px 4.49 (>= 3.0), raw plate L 0.17
- PASS: S01 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.23
- PASS: S02 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 3.16 (>= 3.0), raw plate L 0.37
- PASS: S03 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 3.34 (>= 3.0), raw plate L 0.35
- PASS: S04 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 3.34 (>= 3.0), raw plate L 0.33
- PASS: S05 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S05b caption WCAG at 360 px 4.64 (>= 3.0), raw plate L 0.30
- PASS: S05b stroke 5.0 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 3.38 (>= 3.0), raw plate L 0.37
- PASS: S06 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S06b caption WCAG at 360 px 4.25 (>= 3.0), raw plate L 0.33
- PASS: S06b stroke 5.0 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.14 (>= 3.0), raw plate L 0.36
- PASS: S07 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 4.10 (>= 3.0), raw plate L 0.21
- PASS: S08 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.28 (>= 3.0), raw plate L 0.24
- PASS: S09 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 3.86 (>= 3.0), raw plate L 0.31
- PASS: S10 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 4.24 (>= 3.0), raw plate L 0.33
- PASS: S11 stroke 5.0 px (4-6 px mitred, 186)
- FAIL: S12 caption WCAG at 360 px 2.26 (>= 3.0), raw plate L 0.21
- PASS: S12 stroke 5.0 px (4-6 px mitred, 186)
- FAIL: S13 caption WCAG at 360 px 1.12 (>= 3.0), raw plate L 0.40
- PASS: S13 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 3.79 (>= 3.0), raw plate L 0.33
- PASS: S14 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 4.04 (>= 3.0), raw plate L 0.31
- PASS: S15 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 4.73 (>= 3.0), raw plate L 0.27
- PASS: S16 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S17 caption WCAG at 360 px 4.87 (>= 3.0), raw plate L 0.30
- PASS: S17 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S18 caption WCAG at 360 px 4.68 (>= 3.0), raw plate L 0.36
- PASS: S18 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S19 caption WCAG at 360 px 4.00 (>= 3.0), raw plate L 0.28
- PASS: S19 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S20 caption WCAG at 360 px 3.84 (>= 3.0), raw plate L 0.33
- PASS: S20 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S21 caption WCAG at 360 px 3.96 (>= 3.0), raw plate L 0.23
- PASS: S21 stroke 5.0 px (4-6 px mitred, 186)
- PASS: S22 caption WCAG at 360 px 4.45 (>= 3.0), raw plate L 0.27
- PASS: S22 stroke 5.0 px (4-6 px mitred, 186)
- FAIL: S23 caption 'it anyway.' not found in its box on the frame
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PASS
- PASS: thumbnail lap_120 / lap_1080 median 4.09 (>= 1.5; Rick median 2.16) [M1]; lowest S01 1.19
- PASS: tritan shift 3.0 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 2.6 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 2.4 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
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
- PASS: S01 palette #837988 #70a2d6 #5b85b2 #504960 #ddddde vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 1 deg (<= 20) [INF]
- PASS: S02 palette #9b95a2 #6390cb #646179 #d5d4d9 #312943 vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 4 deg (<= 20) [INF]
- PASS: S03 palette #776e62 #cfbeaa #a79b89 #e6e7e1 #4d503e vs Rick #10 t41.0 #edd7af #a19583 #2a1c22 #d69449 #846041: hue distance 0 deg (<= 20) [INF]
- PASS: S04 palette #615249 #8c7972 #313127 #b0a49e #e2dcd4 vs Rick #05 t55.0 #c4461b #f0bebc #c7a7cc #ae7b58 #545832: hue distance 2 deg (<= 20) [INF]
- PASS: S05 palette #7c5441 #4f3129 #aa7d61 #ecebe6 #cda992 vs Rick #23 t27.0 #744e39 #9e7454 #3e2822 #cc9e75 #f5e2d2: hue distance 1 deg (<= 20) [INF]
- PASS: S05b palette #ca9570 #8d644a #4b282a #e7e8e6 #4286df vs Rick #01 t57.0 #80a1d4 #2e2122 #68916e #4b6247 #de8a4a: hue distance 1 deg (<= 20) [INF]
- PASS: S06 palette #30232e #604d53 #847b80 #aeabab #e5dfd5 vs Rick #05 t53.0 #636735 #672f97 #fb896b #ec577c #ab3e9d: hue distance 2 deg (<= 20) [INF]
- PASS: S06b palette #ece8dd #291e30 #685061 #d5af86 #717cb1 vs Rick #03 t15.0 #9b7a6a #2a1f2f #d4d4e4 #5e4355 #5c8de0: hue distance 6 deg (<= 20) [INF]
- PASS: S07 palette #2a1e26 #aca3a3 #dcd3cb #5e4950 #85777b vs Rick #02 t63.0 #f398b7 #decfdb #cf5d88 #928793 #463340: hue distance 1 deg (<= 20) [INF]
- PASS: S08 palette #837678 #9c8f8e #4a353e #bab3b0 #eae9e5 vs Rick #02 t47.0 #dd6695 #e987c4 #b7567e #8b9dd7 #564268: hue distance 0 deg (<= 20) [INF]
- PASS: S09 palette #6c6b83 #5e89ba #3e3952 #aaa8b4 #e2e3e5 vs Rick #03 t5.0 #4073cb #18359e #7faae3 #4e4883 #bc5771: hue distance 4 deg (<= 20) [INF]
- PASS: S10 palette #351d28 #aea4a6 #867780 #56495e #e0d7cf vs Rick #02 t49.0 #d73983 #ec58b2 #ccaadd #6d69a2 #5c242a: hue distance 1 deg (<= 20) [INF]
- PASS: S11 palette #1b1116 #53484c #4a7dc9 #867e83 #dbdcdc vs Rick #19 t3.0 #0f193b #263361 #664875 #b25c88 #dfb2a9: hue distance 6 deg (<= 20) [INF]
- PASS: S12 palette #150f14 #342e35 #5a5357 #908a8d #d5d3d2 vs Rick #09 t37.0 #353752 #161427 #8e6153 #3e6c96 #bc97b6: hue distance 0 deg (<= 20) [INF]
- PASS: S13 palette #16284c #494d5e #6c7180 #241d1e #d8dadb vs Rick #01 t27.0 #1e2447 #243875 #60546e #9b8488 #b4c6ea: hue distance 0 deg (<= 20) [INF]
- PASS: S14 palette #160f14 #3b3336 #675c5a #918a89 #d3cdc6 vs Rick #07 t43.0 #2d1325 #7c3326 #f1cebf #4d2d4d #a0777d: hue distance 0 deg (<= 20) [INF]
- PASS: S15 palette #16192a #3e3b46 #626169 #96959a #dfdad4 vs Rick #08 t37.0 #192570 #160f2a #5a5fa3 #c7aba5 #7c3934: hue distance 1 deg (<= 20) [INF]
- PASS: S16 palette #0e0a13 #0d6dec #432c43 #e3ddea #907e8f vs Rick #08 t51.0 #18365c #281928 #a25520 #645882 #edaa79: hue distance 3 deg (<= 20) [INF]
- PASS: S17 palette #160b0f #39211a #654d41 #9a8377 #e2d5c7 vs Rick #15 t27.0 #5b240c #79390f #604d54 #af9182 #89706c: hue distance 1 deg (<= 20) [INF]
- PASS: S18 palette #0f0b16 #2b2838 #5a5566 #e7e7e8 #9fa1a5 vs Rick #10 t49.0 #301a41 #3d2e78 #7e67ab #774a76 #9d9ce8: hue distance 1 deg (<= 20) [INF]
- PASS: S19 palette #1b0f0f #3d2316 #653e24 #8c7a6f #e2d1be vs Rick #24 t53.0 #221c1c #392b23 #64472d #f2cea0 #be7f45: hue distance 1 deg (<= 20) [INF]
- PASS: S20 palette #180c15 #422016 #5d4064 #9e829b #e5dee3 vs Rick #14 t21.0 #34202d #57435d #6e382e #a34f40 #c99171: hue distance 4 deg (<= 20) [INF]
- PASS: S21 palette #170c0e #3c2115 #604637 #978375 #e4dbd1 vs Rick #14 t25.0 #362126 #753e25 #be673a #807974 #f1eede: hue distance 1 deg (<= 20) [INF]
- PASS: S22 palette #160c0e #381e12 #5d3d25 #8d7768 #e2d5c6 vs Rick #09 t15.0 #0e0b13 #3a2329 #773d22 #b86a32 #f6ddc7: hue distance 1 deg (<= 20) [INF]
- PASS: S23 palette #1b0e14 #412d2a #7c6352 #bbab9e #eeece6 vs Rick #15 t27.0 #5b240c #79390f #604d54 #af9182 #89706c: hue distance 2 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) FAIL
- FAIL: S01 grain sigma 10.76 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S02 grain sigma 5.82 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S03 grain sigma 10.49 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S04 grain sigma 8.74 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S05 grain sigma 6.72 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S05b grain sigma 12.25 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S06 grain sigma 10.24 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S06b grain sigma 12.44 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S07 grain sigma 14.20 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S08 grain sigma 4.37 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S09 grain sigma 7.79 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S10 grain sigma 8.39 % (PBR <= 1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S11 grain sigma 20.61 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S12 grain sigma 6.84 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S13 grain sigma 4.22 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S14 grain sigma 2.58 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S15 grain sigma 8.15 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S16 grain sigma 19.32 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S17 grain sigma 6.47 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S18 grain sigma 4.24 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S19 grain sigma 3.83 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S20 grain sigma 1.94 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S21 grain sigma 3.32 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S22 grain sigma 7.20 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
- FAIL: S23 grain sigma 16.10 % (PBR dark beat 0.5-1.5 %) by seed-pair render noise (set texture cancels) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) FAIL
- PASS: shot list limbs.noodle: curved tube arms and legs, no fixed elbow or knee (rig 411/412, limbs +20 % rule 438) (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: mitten hands, no fingers (rig) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: [[690, 693], [912, 915], [1240, 1243]] (ghost smear 1-4 f on fast limbs (frames listed)) [S]
- PASS: S02 arch leg tube 17.0 px on a 228 px head = 14.9 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S04 arch leg tube 16.0 px on a 222 px head = 14.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S05 arch leg tube 15.0 px on a 229 px head = 13.1 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S06 doubt leg tube 18.0 px on a 233 px head = 15.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S07 mc leg tube 15.0 px on a 194 px head = 15.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S09 tm leg tube 15.0 px on a 241 px head = 12.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S10 b3 leg tube 17.0 px on a 233 px head = 14.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S12 r1 leg tube 14.0 px on a 241 px head = 11.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S14 tp leg tube 14.0 px on a 205 px head = 13.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S15 mc leg tube 16.0 px on a 235 px head = 13.6 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S17 kid leg tube 15.0 px on a 241 px head = 12.4 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S19 c0 leg tube 15.0 px on a 190 px head = 15.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S21 tw leg tube 14.0 px on a 189 px head = 14.8 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S22 tm leg tube 13.0 px on a 181 px head = 14.3 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PENDING: verifier answer missing for row 28 (a verifier who did not build the video answers PASS/FAIL with a frame number)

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
- FAIL: moving % 34.6 (target 90, floor 80)
- FAIL: fast (>= 20 px/f) % 4.9 (target 20, floor 8)
- FAIL: p90 px/f 3.7 (target 30, floor 18)
- PASS: hook peak 198.0 px/f (>= 40)
- FAIL: longest still 6.6 s (<= 1.0 s outside named 421 holds; check the shot-list holds)

## 426 print lines
- PASS: lap_var_1080 median 699 (>= 600 for pbr) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 4.09 (>= 1.5; Rick median 2.16) [M1]; lowest S01 1.19
- PASS: tritan shift 3.0 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 2.6 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 2.4 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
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
- PASS: S01 caption WCAG at 360 px 4.49 (>= 3.0), raw plate L 0.17
- PASS: S01 stroke 5.0 px (4-6 px mitred, 186)
- PASS: max GOP 15 f (<= 15) [M1]
- FAIL: bright red emissive HSV S p95 0.89 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 0.7 %, worst scene 1.5 % (<= 8 %) [M1]
- PASS: red chroma bleed Cr p90 4.32 (<= 6.0) [CAL weak, rank 0.32]

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | day | 0.582 | 0.160 | 0.951 | 0.263 | 0.820 |
| S02 | day | 0.537 | 0.069 | 0.949 | 0.281 | 0.829 |
| S03 | day | 0.572 | 0.223 | 0.951 | 0.203 | 0.779 |
| S04 | day | 0.469 | 0.067 | 0.961 | 0.260 | 0.870 |
| S05 | day | 0.475 | 0.118 | 0.961 | 0.393 | 0.337 |
| S05b | day | 0.469 | 0.112 | 0.961 | 0.466 | 0.334 |
| S06 | day | 0.431 | 0.051 | 0.961 | 0.272 | 0.982 |
| S06b | day | 0.542 | 0.060 | 0.961 | 0.308 | 0.862 |
| S07 | day | 0.467 | 0.054 | 0.959 | 0.237 | 0.799 |
| S08 | day | 0.529 | 0.114 | 0.951 | 0.119 | 0.796 |
| S09 | day | 0.496 | 0.104 | 0.951 | 0.298 | 0.825 |
| S10 | day | 0.462 | 0.058 | 0.961 | 0.282 | 0.932 |
| S11 | storm | 0.329 | 0.028 | 0.954 | 0.337 | 0.710 |
| S12 | storm | 0.219 | 0.027 | 0.948 | 0.277 | 0.271 |
| S13 | storm | 0.278 | 0.046 | 0.950 | 0.423 | 0.268 |
| S14 | storm | 0.212 | 0.025 | 0.908 | 0.275 | 0.290 |
| S15 | storm | 0.243 | 0.027 | 0.950 | 0.374 | 0.237 |
| S16 | dark | 0.203 | 0.028 | 0.949 | 0.416 | 0.125 |
| S17 | dark | 0.162 | 0.027 | 0.953 | 0.473 | 0.214 |
| S18 | dark | 0.180 | 0.025 | 0.949 | 0.486 | 0.243 |
| S19 | dark | 0.191 | 0.029 | 0.943 | 0.573 | 0.248 |
| S20 | dark | 0.162 | 0.028 | 0.941 | 0.572 | 0.291 |
| S21 | dark | 0.165 | 0.028 | 0.951 | 0.532 | 0.244 |
| S22 | dark | 0.159 | 0.028 | 0.948 | 0.546 | 0.276 |
| S23 | dark | 0.205 | 0.029 | 0.946 | 0.419 | 0.274 |
