# LOOKCHECK london_style1 stage stills

STYLE: 19 of 28 rows PASS, FAIL list: 6 In-shot relights (NA-STAGE); 7 Set-ink tier + character ink (FAIL); 9 Costume texture (FAIL); 10 Character shading + flat heads (FAIL); 11 Directional rim light (FAIL); 12 Pale sticker rim (FAIL); 18 Comic floods / hue swaps / rubber limbs (FAIL); 23 Encode and colour fidelity (NA-STAGE); 28 Limb freedom (noodle limbs) (FAIL)
SHOT LIST (432 A): 14 of 14 PASS. PACING (435 F + kinetic): 6 of 8 PASS.

Rick index: 713 frames from 24 videos; calibration CALIBRATION.json

## Style matrix rows (STYLE_ENFORCEMENT_MATRIX.md)

| # | element | rule | type | status | our scene | Rick frames | first non-PASS line (or first line) |
|---|---|---|---|---|---|---|---|
| 1 | Tone envelope by genre / beat | 414/397 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 dark luma 0.231 p2 0.056 (band 0.12-0.3) [M2] |
| 2 | Chromatic black floor | 397e | M | **PASS** | S01 | #24 t55.0s, #08 t65.0s | PASS: S01 darkest 0.5 % rgb [16, 10, 27] chroma 17 hue 262 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF] |
| 3 | Saturation | 397d | M | **PASS** | S15 | #16 t39.0s, #11 t9.0s | PASS: mean saturation 0.471 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.66, S02 0.68, S03 0.63, S04 0.59, S05 0.62, S06 0.45, S07 0.38, S08 0.36, S09 0.42, S10 0.45, S11 0.37, S12 0.54, S13 0.40, S14 0.40, S15 0.21, S16 0.50, S17 0.39, S18 0.43 |
| 4 | Sky and ambient colour gradient | 397/400/414 | M+S | **PASS** | S01 | #10 t5.0s, #22 t53.0s | PASS: S01 sky zenith-horizon hue shift 11 deg, luma step 0.20 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF] |
| 5 | Vignette class | 398/415 | M | **PASS** | S01 | #17 t33.0s, #21 t37.0s | PASS: S01 pool corner/centre 0.205 (0.05-0.4) [M2] |
| 6 | In-shot relights | 400 | M | **NA-STAGE** | S05 | #19 t29.0s, #08 t43.0s | NA-STAGE: relight Savoy door opens, warm flood on the wet street luma curve (-40..+60 %) needs the video |
| 7 | Set-ink tier + character ink | 399/413/434f | M+S | **FAIL** | S01 | #05 t39.0s, #19 t29.0s | FAIL: S01 cmdo contour lit 3.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer] |
| 8 | Surface texture / detail gate | 399/413/434a | M | **PASS** | S17 | #02 t51.0s, #16 t25.0s | PASS: lap_var_1080 median 777 (>= 600 for hybrid) [M1, lap1080.py exact] |
| 9 | Costume texture | 411c | V+S | **FAIL** | S10 | #21 t35.0s, #07 t21.0s | FAIL: verifier: Not passing, with little visible change from round 21. What holds: the officers' pinstripe stays on the navy tunic cloth only (S05 470, S06 560, S07 680), the knit yokes read as knit (S01, S02, S08, S11 kidA), and visM's legs in S16 1630 are now plain ink, so the rivet pattern no longer runs onto the legs. That part of the change shows. Still failing: (1) In S10 996 and 1012 the mayor's coat is still flat red with grey-white cross-shaped speckle smudges around the buttons. There are no dark lines running across the cloth in two directions, so it does not read as tartan. (2) In S11 1100 kidB's coat is still a cream-orange-red gradient with faint ghost checks and a stray smile-like mark on the lower coat, not the check he wears in S08 760. (3) In S18 1768 and 1790 the vendor's 'apron stripes' do not read as stripes. The green apron has white panels crossed by a brown speckled lattice that looks like dotted dirt or stitching. Rick's costumes (r22, r24) carry one clean, even, solid-line pattern that reads at phone size and stays the same from shot to shot. Fix: draw the mayor's coat as solid red with 2-3 px dark crimson/navy lines in both directions plus one thin cream line, with no speckle layer. Lock kidB's S11 coat to the S08 check material and remove the mark on it. Give the vendor flat solid vertical apron stripes at least 3 px wide in two colours, with no dithered brown dots. (frame S10 996) |
| 10 | Character shading + flat heads | 411a | M+S | **FAIL** | S01 | #22 t31.0s, #24 t57.0s | FAIL: S01 cmdo torso falloff 16.3 % (cylinder 10-15 %) [M1] |
| 11 | Directional rim light | 411b | V+S | **FAIL** | S16 | #21 t35.0s, #23 t21.0s | FAIL: verifier: Partly improved, still failing on the declared frame. Better: in S04 380 the commando and dockB now show a wider warm cream line on the right (key) side of the head and body, and a thinner one on the left, so the wide shot has some direction. S01 60, S06 560 and S07 680 also show a lighter right edge. Still failing: in S16 1630 visM carries nearly the same thin pale-cream line on both the left and right edges of his head, cap and vest. The gold on the ink ring shows only as a faint peach glow inside the head on the right, not as a band outside the ink. At phone size he reads as having an even sticker outline, not light coming from the right. Rick's r22 rim is a single warm line on the key side only, clearly brighter and wider than anything on the shadow side. Fix: in S16, put a 3-4 px warm cream-gold band outside the ink on the right side of visM and visW, and cut the left side back to the thin cool row 12 rim. Check that the band survives the grade. (frame S16 1630) |
| 12 | Pale sticker rim | 433 | V+S | **FAIL** | S18 | #08 t57.0s, #03 t43.0s | FAIL: verifier: Improved, still not passing. Better: the shadow-side rim is now an unbroken thin pale line on most heads (S01 60, S02 200, S04 380 dockers and commando, S16 1630 visM, S18 vendor head), with no dashes there, close to Rick's r05 and r19 halo. Still failing: (1) The S18 vendor's outline is still a mid plum-lilac line. Measured, its darkest pixels average about RGB 85/56/88, against about 39/20/42 for visM in S16, so he still reads as a faded print beside the rest of the cast, even with a pale rim outside it. (2) In S06 560 offA's raised arms have the rim only in short pieces: it runs across the top of the mittens and stops, the arms below have almost none, and his left body edge still has ragged dark bites with loose white flecks. Rick's sticker rim is one thin, unbroken pale line outside a dark ink line on every character. Fix: put the S18 vendor (both 1768 and 1790) on the same near-black plum ink as the cast, at least as dark as RGB 45/25/50. In S06, carry the solid rim down both raised arms and the left side of offA, and clean the bitten ink edge. (frame S18 1768) |
| 13 | Outdoor directional cast shadow | 410 | M+V | **PASS** | S08 | #21 t35.0s, #23 t21.0s | PASS: shadowcheck_outdoor: PASS: dshadowcheck round 10 (style layer applied per shot, day shots S08 S10 S11 S13 S15 S16, 14 frames): no holes, S11 kidA/kidB overlap now 0.00 (was 0.113), tint median 0.369 inside the 0.30-0.45 band; S16 cast now throws sun shadows (1604). Two FLICKER flags at f1060 (S10_lordm, S11_kidB) are first appearances: both had no shadow in the previous sample (1030) because they were off screen / in the other shot, not a standing shadow changing. |
| 14 | Indoor window/lamp light + shadow | 429 | M+V | **PASS** | S14 | #21 t35.0s, #23 t21.0s | PASS: shadowcheck_indoor: PASS: S14 has no characters; boxes cast crisp one-direction lamp shadows (verifier row 14 PASS) |
| 15 | Specular + bloom, reflective hero | 404/420 | M | **PASS** | S05 | #19 t29.0s, #08 t43.0s | PASS: S01 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1] |
| 16 | Foreground bokeh + macro DOF | 401/419/434e | M+V | **PASS** | S18 | #21 t35.0s, #01 t49.0s | PASS: 2 foreground-bokeh shots = 11 % (>= 1 on a close-up/OTS, <= 25 %) |
| 17 | 2D FX overlay cards | 402/422 | V+S | **PASS** | S17 | #04 t47.0s, #15 t33.0s | PASS: 4 named 2D FX cards (435 target 4; range 1-4) |
| 18 | Comic floods / hue swaps / rubber limbs | 430 | V+S | **FAIL** | S16 | #08 t57.0s, #03 t43.0s | FAIL: verifier: The flood passes again: S16 1618 has a flat warm sunburst behind the cast, like Rick's r08 gag floods. The stretch arm has changed only a little. It now bows slightly, but it still reads as a long, nearly straight tube rising from visW's waist to the mitten, not a clearly drooping rubber limb. The declared change to the smear ghosts does not show. There are no flat faded-plum arm copies. The still shows the same two sparse trails of small grey-brown beads and dashes under the arm, which read as a dotted motion line or dirt, and their tail runs into visW's coat at the waist. Rick's r08 and r03 gag limbs are clearly elastic, and their smears are clean flat shapes. Fix: check that the new ghost pass is in the render that made these stills. Draw each ghost as one filled arm-shaped silhouette in flat faded plum at about 55 % and 32 % opacity, offset back along the motion, with no dots. Make the mid-span sag at least 10-15 % of the arm's length so it reads at phone size. (frame S16 1618) |
| 19 | Skin and warm colour protection | 355/369 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 cmdo G/R 0.933 B/R 0.863 (within 0.04 of [0.92, 0.86]) [M2] |
| 20 | Diegetic data and world text | 403/424 | V+S | **PASS** | S16 | #09 t61.0s, #19 t23.0s | PASS: verifier: Holds. World text is solid and legible, on the level of Rick's r19 and r09: the S16 1630 sign and gold '21 m' numerals, the S03 TIL KONGEN / God Jul! tag, FRED! 1945 (S08), the 1947 numerals (S09), the S15 plaque, SPY NOVEL (S05), the S13 and S17 JOLLY CHEERY signs, the clock face (S17 1712) and the LONDON poster (S18). Open notes, all unchanged from round 21: (1) in S18 1790 the 'commando' caption still covers 'KONGEN' on the tag; (2) in S18 1768 the tag's hole end still touches the left frame edge; (3) the S13 1290 sign is too small to read on a phone. Fix: move the S18 tag about 6 % lower and inward. (frame S16 1630) |
| 21 | Head size + taller build | 406/412 | M | **PASS** | S01 | #22 t31.0s, #24 t57.0s | PASS: S01 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2] |
| 22 | Prop state log + easter eggs | 405/423 | V | **PASS** | S18 | #17 t3.0s, #13 t43.0s | PASS: verifier: Holds. The TIL KONGEN tag is tied to the tree in S03 280 and pays off on the stall counter in S18 1768 and 1790. The Oslo tree stands with the saw in S10 996 and 1012, lies felled by its stump in S10 1055 and rides on the ship's deck in S12 1200. The 1942 tree is carried by the officers in S06 560. The SPY NOVEL egg (S05 470) and the 1947 numerals (S09 805) are on screen. This matches how Rick's r22 and r17 pay props off in frame. Minor, unchanged: the tag lies on the counter with no string, and the 1790 caption covers part of it. (frame S18 1768) |
| 23 | Encode and colour fidelity | 434c | M | **NA-STAGE** | S07 | #05 t39.0s, #19 t29.0s | NA-STAGE: GOP needs the encode (checked at gate2) |
| 24 | Caption plate + scrim | 434d/186 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 caption WCAG at 360 px 4.87 (>= 3.0), raw plate L 0.26 |
| 25 | Print lines: thumb, colour-blind, safe zones | 426/434g | M | **PASS** | S15 | #08 t57.0s, #03 t43.0s | PASS: thumbnail lap_120 / lap_1080 median 2.25 (>= 1.5; Rick median 2.16) [M1]; lowest S15 0.64 |
| 26 | Palette and hue family | 397/413 | M+S | **PASS** | S01 | #08 t73.0s, #19 t3.0s | PASS: S01 palette #212623 #121f64 #623824 #3857ac #d6d3d7 vs Rick #08 t73.0 #15309c #141941 #a88472 #6f7ec7 #c1cbef: hue distance 1 deg (<= 20) [INF] |
| 27 | Grain and surface noise | 413/399 | M | **PASS** | S01 | #05 t39.0s, #19 t29.0s | PASS: S01 grain sigma 0.57 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF] |

## Every line per row
### Row 1 Tone envelope by genre / beat (414/397) PASS
- PASS: S01 dark luma 0.231 p2 0.056 (band 0.12-0.3) [M2]
- PASS: S01 speaking face p98 0.970 (>= 0.85, 397b) [M2]
- PASS: S02 dark luma 0.247 p2 0.060 (band 0.12-0.3) [M2]
- PASS: S02 speaking face p98 0.971 (>= 0.85, 397b) [M2]
- PASS: S03 dark luma 0.271 p2 0.060 (band 0.12-0.3) [M2]
- PASS: S03 dark beat with no face in frame (speaking false, faces_in_frame false): 397b face lift not applicable
- PASS: S04 dark luma 0.254 p2 0.048 (band 0.12-0.3) [M2]
- PASS: S04 speaking face p98 0.994 (>= 0.85, 397b) [M2]
- PASS: S05 dark luma 0.278 p2 0.040 (band 0.12-0.3) [M2]
- PASS: S05 speaking face p98 0.958 (>= 0.85, 397b) [M2]
- PASS: S06 dark luma 0.230 p2 0.045 (band 0.12-0.3) [M2]
- PASS: S06 speaking face p98 0.975 (>= 0.85, 397b) [M2]
- PASS: S07 dark luma 0.278 p2 0.044 (band 0.12-0.3) [M2]
- PASS: S07 speaking face p98 0.964 (>= 0.85, 397b) [M2]
- PASS: S08 day luma 0.427 p2 0.080 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S09 day luma 0.444 p2 0.080 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S10 day luma 0.451 p2 0.074 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S11 day luma 0.440 p2 0.077 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S12 day luma 0.558 p2 0.124 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S13 day luma 0.548 p2 0.077 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S14 lit luma 0.439 p2 0.078 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S15 day luma 0.530 p2 0.118 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S16 day luma 0.449 p2 0.071 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S17 lit luma 0.428 p2 0.140 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: S18 lit luma 0.419 p2 0.102 (band 0.4-0.65, p2>=0.06) [M2]
- PASS: whole-video luma 0.381 vs mixed 0.3-0.54 [M2]
- PASS: highest scene p98 median 0.969 (<= 0.985, 414)
### Row 2 Chromatic black floor (397e) PASS
- PASS: S01 darkest 0.5 % rgb [16, 10, 27] chroma 17 hue 262 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S02 darkest 0.5 % rgb [14, 10, 26] chroma 16 hue 255 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S03 darkest 0.5 % rgb [15, 5, 26] chroma 21 hue 269 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S04 darkest 0.5 % rgb [15, 8, 24] chroma 16 hue 266 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S05 darkest 0.5 % rgb [6, 1, 23] chroma 22 hue 253 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S06 darkest 0.5 % rgb [13, 9, 26] chroma 17 hue 255 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
- PASS: S07 darkest 0.5 % rgb [12, 9, 28] chroma 19 hue 249 pure-black 0.00 % (tinted indigo/plum/umber, no #000) [M1/INF]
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
- PASS: mean saturation 0.471 (0.29-0.66, Rick median 0.46) [M2]; per scene S01 0.66, S02 0.68, S03 0.63, S04 0.59, S05 0.62, S06 0.45, S07 0.38, S08 0.36, S09 0.42, S10 0.45, S11 0.37, S12 0.54, S13 0.40, S14 0.40, S15 0.21, S16 0.50, S17 0.39, S18 0.43
### Row 4 Sky and ambient colour gradient (397/400/414) PASS
- PASS: S01 sky zenith-horizon hue shift 11 deg, luma step 0.20 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S02 sky zenith-horizon hue shift 3 deg, luma step 0.16 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S03 exterior with no sky in frame (declared)
- PASS: S04 sky zenith-horizon hue shift 10 deg, luma step 0.15 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S05 exterior with no sky in frame (declared)
- note: S06 exterior with no sky in frame (declared)
- note: S07 exterior with no sky in frame (declared)
- note: S08 exterior with no sky in frame (declared)
- PASS: S09 sky zenith-horizon hue shift 39 deg, luma step 0.29 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S10 sky zenith-horizon hue shift 41 deg, luma step 0.01 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S11 sky zenith-horizon hue shift 18 deg, luma step 0.07 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S12 sky zenith-horizon hue shift 14 deg, luma step 0.29 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- PASS: S13 sky zenith-horizon hue shift 4 deg, luma step 0.14 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S15 exterior with no sky in frame (declared)
- note: S16 exterior with no sky in frame (declared)
- PASS: S17 sky zenith-horizon hue shift 41 deg, luma step 0.31 (>= 15 deg or >= 0.10; flat single-colour sky fails) [INF]
- note: S18 exterior with no sky in frame (declared)
### Row 5 Vignette class (398/415) PASS
- PASS: S01 pool corner/centre 0.205 (0.05-0.4) [M2]
- PASS: S02 pool corner/centre 0.208 (0.05-0.4) [M2]
- PASS: S03 pool corner/centre 0.154 (0.05-0.4) [M2]
- PASS: S04 pool corner/centre 0.208 (0.05-0.4) [M2]
- PASS: S05 pool corner/centre 0.053 (0.05-0.4) [M2]
- PASS: S06 pool corner/centre 0.223 (0.05-0.4) [M2]
- PASS: S07 pool corner/centre 0.192 (0.05-0.4) [M2]
- PASS: S08 daylight corner/centre 0.775 (0.7-0.9) [M2]
- PASS: S09 daylight corner/centre 0.807 (0.7-0.9) [M2]
- PASS: S10 daylight corner/centre 0.801 (0.7-0.9) [M2]
- PASS: S11 daylight corner/centre 0.844 (0.7-0.9) [M2]
- PASS: S12 open corner/centre 1.031 (0.95-1.05) [M2]
- PASS: S13 daylight corner/centre 0.765 (0.7-0.9) [M2]
- PASS: S14 pool corner/centre 0.270 (0.05-0.4) [M2]
- PASS: S15 daylight corner/centre 0.792 (0.7-0.9) [M2]
- PASS: S16 daylight corner/centre 0.826 (0.7-0.9) [M2]
- PASS: S17 pool corner/centre 0.336 (0.05-0.4) [M2]
- PASS: S18 pool corner/centre 0.360 (0.05-0.4) [M2]
### Row 6 In-shot relights (400) NA-STAGE
- PASS: 2 relights in the shot list (435 target 2; range 1-2)
- PASS: relight Savoy door opens, warm flood on the wet street 440-462 = 22 f (15-33 f)
- NA-STAGE: relight Savoy door opens, warm flood on the wet street luma curve (-40..+60 %) needs the video
- PASS: relight Trafalgar tree lights on at 6 PM (ambient dims, bulbs hot) 1716-1734 = 18 f (15-33 f)
- NA-STAGE: relight Trafalgar tree lights on at 6 PM (ambient dims, bulbs hot) luma curve (-40..+60 %) needs the video
### Row 7 Set-ink tier + character ink (399/413/434f) FAIL
- PASS: S01 thin set+cast ink coverage 1.84 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S01 cmdo contour lit 3.0 px / shadow 18.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S02 thin set+cast ink coverage 1.65 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S02 cmdo contour lit 9.0 px / shadow 25.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S03 thin set+cast ink coverage 1.11 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S04 thin set+cast ink coverage 1.97 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S04 dockA contour lit 2.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S04 dockB contour lit 2.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S04 cmdo contour lit 2.0 px / shadow 11.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 thin set+cast ink coverage 1.69 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S05 offA contour lit 8.0 px / shadow 33.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S05 offB contour lit 7.0 px / shadow 15.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 thin set+cast ink coverage 2.75 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S06 offA contour lit 9.0 px / shadow 20.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S06 offB contour lit 7.0 px / shadow 16.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S07 thin set+cast ink coverage 1.01 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S07 offB contour lit 21.0 px / shadow 33.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 thin set+cast ink coverage 5.55 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S08 kidA contour lit 7.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 visW contour lit 4.0 px / shadow 16.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 visM contour lit 6.0 px / shadow 20.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S08 kidB contour lit 4.0 px / shadow 14.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S09 thin set+cast ink coverage 3.84 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S10 thin set+cast ink coverage 6.72 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S10 mayor contour lit 4.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S10 lordm contour lit 6.0 px / shadow 11.5 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S11 thin set+cast ink coverage 5.66 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S11 kidA contour lit 12.0 px / shadow 12.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S11 kidB contour lit 15.0 px / shadow 17.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S12 thin set+cast ink coverage 5.92 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S13 thin set+cast ink coverage 2.64 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S14 thin set+cast ink coverage 8.29 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S15 thin set+cast ink coverage 2.05 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S16 thin set+cast ink coverage 5.55 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S16 visW contour lit 11.0 px / shadow 17.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- FAIL: S16 visM contour lit 24.0 px / shadow 19.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
- PASS: S17 thin set+cast ink coverage 1.15 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- PASS: S18 thin set+cast ink coverage 8.15 % @360 (Rick hybrid frames p5-p95 0.62-8.56 %, median 2.98 %) [CAL on Rick 01-25 by tier]
- FAIL: S18 vendor contour lit 0.0 px / shadow 1.0 px (4-8 / 8-20 px @1080, 434f; outer-silhouette measurer, not yet checked on Rick heads) [M1 band, INF measurer]
### Row 8 Surface texture / detail gate (399/413/434a) PASS
- PASS: lap_var_1080 median 777 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: Sobel>60 share 18.0 %, at 120 px 24.7 % (printed; 434a names floors for PBR and storybook only)
- per scene lap: S17 323, S03 434, S07 463, S01 549, S02 557, S05 569, S18 726, S14 774, S06 776, S12 779, S04 847, S13 888, S10 1155, S08 1424, S16 1433, S11 1433, S09 2718, S15 3020
### Row 9 Costume texture (411c) FAIL
- FAIL: verifier: Not passing, with little visible change from round 21. What holds: the officers' pinstripe stays on the navy tunic cloth only (S05 470, S06 560, S07 680), the knit yokes read as knit (S01, S02, S08, S11 kidA), and visM's legs in S16 1630 are now plain ink, so the rivet pattern no longer runs onto the legs. That part of the change shows. Still failing: (1) In S10 996 and 1012 the mayor's coat is still flat red with grey-white cross-shaped speckle smudges around the buttons. There are no dark lines running across the cloth in two directions, so it does not read as tartan. (2) In S11 1100 kidB's coat is still a cream-orange-red gradient with faint ghost checks and a stray smile-like mark on the lower coat, not the check he wears in S08 760. (3) In S18 1768 and 1790 the vendor's 'apron stripes' do not read as stripes. The green apron has white panels crossed by a brown speckled lattice that looks like dotted dirt or stitching. Rick's costumes (r22, r24) carry one clean, even, solid-line pattern that reads at phone size and stays the same from shot to shot. Fix: draw the mayor's coat as solid red with 2-3 px dark crimson/navy lines in both directions plus one thin cream line, with no speckle layer. Lock kidB's S11 coat to the S08 check material and remove the mark on it. Give the vendor flat solid vertical apron stripes at least 3 px wide in two colours, with no dithered brown dots. (frame S10 996)
### Row 10 Character shading + flat heads (411a) FAIL
- FAIL: S01 cmdo torso falloff 16.3 % (cylinder 10-15 %) [M1]
- PASS: S01 cmdo head flat: luma std 0.006 (<= 0.05), rgb [255, 238, 220] cream order True [INF]
- FAIL: S02 cmdo torso falloff 22.7 % (cylinder 10-15 %) [M1]
- PASS: S02 cmdo head flat: luma std 0.007 (<= 0.05), rgb [255, 238, 220] cream order True [INF]
- FAIL: S04 dockA torso falloff 34.4 % (cylinder 10-15 %) [M1]
- FAIL: S04 dockB torso falloff 6.2 % (cylinder 10-15 %) [M1]
- FAIL: S04 cmdo torso falloff 2.7 % (cylinder 10-15 %) [M1]
- PASS: S04 dockA head flat: luma std 0.014 (<= 0.05), rgb [255, 238, 222] cream order True [INF]
- PASS: S04 dockB head flat: luma std 0.027 (<= 0.05), rgb [252, 242, 237] cream order True [INF]
- PASS: S04 cmdo head flat: luma std 0.012 (<= 0.05), rgb [255, 238, 222] cream order True [INF]
- FAIL: S05 offA torso falloff 1.2 % (cylinder 10-15 %) [M1]
- FAIL: S05 offB torso falloff 21.7 % (cylinder 10-15 %) [M1]
- PASS: S05 offA head flat: luma std 0.004 (<= 0.05), rgb [13, 9, 28] cream order False [INF]
- PASS: S05 offB head flat: luma std 0.041 (<= 0.05), rgb [215, 199, 186] cream order True [INF]
- FAIL: S06 offA torso falloff 20.2 % (cylinder 10-15 %) [M1]
- FAIL: S06 offB torso falloff 7.4 % (cylinder 10-15 %) [M1]
- PASS: S06 offA head flat: luma std 0.022 (<= 0.05), rgb [255, 240, 226] cream order True [INF]
- PASS: S06 offB head flat: luma std 0.010 (<= 0.05), rgb [255, 238, 220] cream order True [INF]
- FAIL: S07 offB torso falloff 33.9 % (cylinder 10-15 %) [M1]
- PASS: S07 offB head flat: luma std 0.013 (<= 0.05), rgb [44, 26, 52] cream order False [INF]
- PASS: S08 kidA torso falloff 13.3 % (cylinder 10-15 %) [M1]
- PASS: S08 visW torso falloff 13.4 % (cylinder 10-15 %) [M1]
- FAIL: S08 visM torso falloff 0.0 % (cylinder 10-15 %) [M1]
- FAIL: S08 kidB torso falloff 36.7 % (cylinder 10-15 %) [M1]
- PASS: S08 kidA head flat: luma std 0.029 (<= 0.05), rgb [245, 226, 210] cream order True [INF]
- PASS: S08 visW head flat: luma std 0.027 (<= 0.05), rgb [255, 238, 223] cream order True [INF]
- PASS: S08 visM head flat: luma std 0.027 (<= 0.05), rgb [228, 219, 211] cream order True [INF]
- PASS: S08 kidB head flat: luma std 0.021 (<= 0.05), rgb [255, 242, 232] cream order True [INF]
- FAIL: S10 mayor torso falloff 21.3 % (cylinder 10-15 %) [M1]
- FAIL: S10 lordm torso falloff 1.7 % (cylinder 10-15 %) [M1]
- PASS: S10 mayor head flat: luma std 0.022 (<= 0.05), rgb [245, 225, 211] cream order True [INF]
- PASS: S10 lordm head flat: luma std 0.026 (<= 0.05), rgb [237, 218, 204] cream order True [INF]
- PASS: S11 kidA torso falloff 12.7 % (cylinder 10-15 %) [M1]
- FAIL: S11 kidB torso falloff 28.3 % (cylinder 10-15 %) [M1]
- PASS: S11 kidA head flat: luma std 0.023 (<= 0.05), rgb [227, 208, 195] cream order True [INF]
- PASS: S11 kidB head flat: luma std 0.029 (<= 0.05), rgb [194, 178, 166] cream order True [INF]
- FAIL: S16 visW torso falloff 22.3 % (cylinder 10-15 %) [M1]
- PASS: S16 visM torso falloff 14.1 % (cylinder 10-15 %) [M1]
- PASS: S16 visW head flat: luma std 0.010 (<= 0.05), rgb [255, 238, 222] cream order True [INF]
- PASS: S16 visM head flat: luma std 0.018 (<= 0.05), rgb [255, 241, 225] cream order True [INF]
- FAIL: S18 vendor torso falloff 17.3 % (cylinder 10-15 %) [M1]
- PASS: S18 vendor head flat: luma std 0.008 (<= 0.05), rgb [255, 241, 230] cream order True [INF]
### Row 11 Directional rim light (411b) FAIL
- FAIL: verifier: Partly improved, still failing on the declared frame. Better: in S04 380 the commando and dockB now show a wider warm cream line on the right (key) side of the head and body, and a thinner one on the left, so the wide shot has some direction. S01 60, S06 560 and S07 680 also show a lighter right edge. Still failing: in S16 1630 visM carries nearly the same thin pale-cream line on both the left and right edges of his head, cap and vest. The gold on the ink ring shows only as a faint peach glow inside the head on the right, not as a band outside the ink. At phone size he reads as having an even sticker outline, not light coming from the right. Rick's r22 rim is a single warm line on the key side only, clearly brighter and wider than anything on the shadow side. Fix: in S16, put a 3-4 px warm cream-gold band outside the ink on the right side of visM and visW, and cut the left side back to the thin cool row 12 rim. Check that the band survives the grade. (frame S16 1630)
### Row 12 Pale sticker rim (433) FAIL
- FAIL: verifier: Improved, still not passing. Better: the shadow-side rim is now an unbroken thin pale line on most heads (S01 60, S02 200, S04 380 dockers and commando, S16 1630 visM, S18 vendor head), with no dashes there, close to Rick's r05 and r19 halo. Still failing: (1) The S18 vendor's outline is still a mid plum-lilac line. Measured, its darkest pixels average about RGB 85/56/88, against about 39/20/42 for visM in S16, so he still reads as a faded print beside the rest of the cast, even with a pale rim outside it. (2) In S06 560 offA's raised arms have the rim only in short pieces: it runs across the top of the mittens and stops, the arms below have almost none, and his left body edge still has ragged dark bites with loose white flecks. Rick's sticker rim is one thin, unbroken pale line outside a dark ink line on every character. Fix: put the S18 vendor (both 1768 and 1790) on the same near-black plum ink as the cast, at least as dark as RGB 45/25/50. In S06, carry the solid rim down both raised arms and the left side of offA, and clean the bitten ink edge. (frame S18 1768)
- sheet shows the frame at 120 px width as well
### Row 13 Outdoor directional cast shadow (410) PASS
- PASS: shadowcheck_outdoor: PASS: dshadowcheck round 10 (style layer applied per shot, day shots S08 S10 S11 S13 S15 S16, 14 frames): no holes, S11 kidA/kidB overlap now 0.00 (was 0.113), tint median 0.369 inside the 0.30-0.45 band; S16 cast now throws sun shadows (1604). Two FLICKER flags at f1060 (S10_lordm, S11_kidB) are first appearances: both had no shadow in the previous sample (1030) because they were off screen / in the other shot, not a standing shadow changing.
- PASS: verifier: Holds. In S08 760 every character casts a hard-edged shadow in one direction, and kidA's shows head, body and arms. S10 996, 1012 and 1055 and S11 1100 agree with a single sun, and the trees in S09 805 and S10 throw long, matching shadows across the snow. At night S04 380 throws soft deck shadows from the dockers in one direction. This matches Rick's r22 and r24 grounding. Weak spots, unchanged: S16 1630 shadows are still thin leg streaks with little body shape, and the commando in S01 60 and S02 200 casts almost nothing on the deck. (frame S08 760)
### Row 14 Indoor window/lamp light + shadow (429) PASS
- PASS: shadowcheck_indoor: PASS: S14 has no characters; boxes cast crisp one-direction lamp shadows (verifier row 14 PASS)
- PASS: verifier: Unchanged and still passing. One warm window key throws a four-pane patch with mullions on the floor, the brass knob casts a crisp shadow, and the boxes cast shadows in one direction on the back panel, in line with Rick's r21 and r23 window light. S18 1768 and 1790 stay warm and lamp-lit (two overhead lamps visible in 1790), and the stall, boxes and vendor agree with them. S05 470 has a warm doorway glow behind the officers. Minor, unchanged: the floor patch is still close to clipped white; bring it down to about 90 % white. (frame S14 1360)
### Row 15 Specular + bloom, reflective hero (404/420) PASS
- PASS: S01 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S02 p98 peak 0.942 (real highlight spike 0.93-1.0) [M1]
- PASS: S03 p98 peak 0.945 (real highlight spike 0.93-1.0) [M1]
- PASS: S04 p98 peak 0.943 (real highlight spike 0.93-1.0) [M1]
- PASS: S05 p98 peak 0.961 (real highlight spike 0.93-1.0) [M1]
- PASS: S06 p98 peak 0.944 (real highlight spike 0.93-1.0) [M1]
- PASS: S07 p98 peak 0.943 (real highlight spike 0.93-1.0) [M1]
- PASS: S08 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S09 p98 peak 0.969 (real highlight spike 0.93-1.0) [M1]
- PASS: S10 p98 peak 0.964 (real highlight spike 0.93-1.0) [M1]
- PASS: S11 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S12 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S13 p98 peak 0.959 (real highlight spike 0.93-1.0) [M1]
- PASS: S14 p98 peak 0.964 (real highlight spike 0.93-1.0) [M1]
- PASS: S15 p98 peak 0.965 (real highlight spike 0.93-1.0) [M1]
- PASS: S16 p98 peak 0.952 (real highlight spike 0.93-1.0) [M1]
- PASS: S17 p98 peak 0.951 (real highlight spike 0.93-1.0) [M1]
- PASS: S18 p98 peak 0.960 (real highlight spike 0.93-1.0) [M1]
- PASS: reflective hero 'rain-wet paving and deck puddles' roughness 0.08 (0.04-0.12, read from the blend)
- PASS: hero material roughness 0.08-0.22 (0.08-0.22)
### Row 16 Foreground bokeh + macro DOF (401/419/434e) PASS
- PASS: 2 foreground-bokeh shots = 11 % (>= 1 on a close-up/OTS, <= 25 %)
- PASS: S07 occluder blur sigma ~9.0 px @1080 (6-14) [INF measurer]
- PASS: S18 occluder blur sigma ~9.5 px @1080 (6-14) [INF measurer]
- PASS: 2 prop macros (435 target 2, cap 2)
### Row 17 2D FX overlay cards (402/422) PASS
- PASS: 4 named 2D FX cards (435 target 4; range 1-4)
- PASS: FX 'sawdust spray' 18 f (1-23 f), border 3 px (2-4)
- PASS: FX 'tree lights spark burst' 12 f (1-23 f), border 3 px (2-4)
- PASS: FX 'snow burst when the tree lands' 13 f (1-23 f), border 3 px (2-4)
- PASS: FX 'funnel smoke puffs' 20 f (1-23 f), border 3 px (2-4)
- PASS: verifier: Holds. In S17 1724 the inked white rays and yellow dots sit behind the top cone and stop at its silhouette. The sawdust chips and rays at the cut (S10 996, 1012), the snow rings around the stump (S10 1055) and the inked smoke-puff chain (S12 1200) are all flat inked cards with a dark border that read at phone size, like Rick's r04 and r15 cards. Minor, unchanged: the 1055 snow rings are still mostly thin outline ellipses with little burst direction; a radial puff would read stronger. (frame S17 1724)
### Row 18 Comic floods / hue swaps / rubber limbs (430) FAIL
- PASS: 1 gag cards (max 2)
- PASS: gag 'noodle arm stretch (430 rubber limb)' 62 f (60-120 f = 2-4 s)
- FAIL: verifier: The flood passes again: S16 1618 has a flat warm sunburst behind the cast, like Rick's r08 gag floods. The stretch arm has changed only a little. It now bows slightly, but it still reads as a long, nearly straight tube rising from visW's waist to the mitten, not a clearly drooping rubber limb. The declared change to the smear ghosts does not show. There are no flat faded-plum arm copies. The still shows the same two sparse trails of small grey-brown beads and dashes under the arm, which read as a dotted motion line or dirt, and their tail runs into visW's coat at the waist. Rick's r08 and r03 gag limbs are clearly elastic, and their smears are clean flat shapes. Fix: check that the new ghost pass is in the render that made these stills. Draw each ghost as one filled arm-shaped silhouette in flat faded plum at about 55 % and 32 % opacity, offset back along the motion, with no dots. Make the mid-span sag at least 10-15 % of the arm's length so it reads at phone size. (frame S16 1618)
### Row 19 Skin and warm colour protection (355/369) PASS
- PASS: S01 cmdo G/R 0.933 B/R 0.863 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S02 cmdo G/R 0.933 B/R 0.863 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 dockA G/R 0.933 B/R 0.871 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 dockB G/R 0.909 B/R 0.850 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S04 cmdo G/R 0.933 B/R 0.871 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S05 offA G/R 0.917 B/R 0.861 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S05 offB G/R 0.920 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S06 offA G/R 0.929 B/R 0.875 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S06 offB G/R 0.933 B/R 0.863 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S07 offB G/R 0.926 B/R 0.871 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 kidA G/R 0.924 B/R 0.857 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 visW G/R 0.933 B/R 0.871 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 visM G/R 0.920 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S08 kidB G/R 0.914 B/R 0.831 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 mayor G/R 0.919 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S10 lordm G/R 0.920 B/R 0.860 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S11 kidA G/R 0.919 B/R 0.857 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S11 kidB G/R 0.918 B/R 0.859 (within 0.04 of [0.92, 0.86]) [M2]
- PASS: S18 vendor G/R 0.945 B/R 0.898 (within 0.04 of [0.92, 0.86]) [M2]
### Row 20 Diegetic data and world text (403/424) PASS
- PASS: verifier: Holds. World text is solid and legible, on the level of Rick's r19 and r09: the S16 1630 sign and gold '21 m' numerals, the S03 TIL KONGEN / God Jul! tag, FRED! 1945 (S08), the 1947 numerals (S09), the S15 plaque, SPY NOVEL (S05), the S13 and S17 JOLLY CHEERY signs, the clock face (S17 1712) and the LONDON poster (S18). Open notes, all unchanged from round 21: (1) in S18 1790 the 'commando' caption still covers 'KONGEN' on the tag; (2) in S18 1768 the tag's hole end still touches the left frame edge; (3) the S13 1290 sign is too small to read on a phone. Fix: move the S18 tag about 6 % lower and inward. (frame S16 1630)
### Row 21 Head size + taller build (406/412) PASS
- PASS: S01 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S02 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 29 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S05 medium head 23 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 27 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S06 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S07 close head 53 % W (35-75 % W) [M2]
- PASS: S11 medium head 25 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S11 medium head 20 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S16 medium head 28 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: S18 medium head 19 % W (15-30 % W (matrix; 406 says 15-36, stricter wins)) [M2]
- PASS: upright build 3.76 H (3.7-4.05 H)
### Row 22 Prop state log + easter eggs (405/423) PASS
- PASS: verifier: Holds. The TIL KONGEN tag is tied to the tree in S03 280 and pays off on the stall counter in S18 1768 and 1790. The Oslo tree stands with the saw in S10 996 and 1012, lies felled by its stump in S10 1055 and rides on the ship's deck in S12 1200. The 1942 tree is carried by the officers in S06 560. The SPY NOVEL egg (S05 470) and the 1947 numerals (S09 805) are on screen. This matches how Rick's r22 and r17 pay props off in frame. Minor, unchanged: the tag lies on the counter with no string, and the 1790 caption covers part of it. (frame S18 1768)
### Row 23 Encode and colour fidelity (434c) NA-STAGE
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 1.3 %, worst scene 5.5 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)
### Row 24 Caption plate + scrim (434d/186) PASS
- PASS: S01 caption WCAG at 360 px 4.87 (>= 3.0), raw plate L 0.26
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- PASS: S02 caption WCAG at 360 px 4.19 (>= 3.0), raw plate L 0.24
- PASS: S02 stroke 5 px (4-6 px mitred, 186)
- PASS: S03 caption WCAG at 360 px 4.19 (>= 3.0), raw plate L 0.32
- PASS: S03 stroke 5 px (4-6 px mitred, 186)
- PASS: S04 caption WCAG at 360 px 4.86 (>= 3.0), raw plate L 0.14
- PASS: S04 stroke 5 px (4-6 px mitred, 186)
- PASS: S05 caption WCAG at 360 px 4.65 (>= 3.0), raw plate L 0.24
- PASS: S05 stroke 5 px (4-6 px mitred, 186)
- PASS: S06 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.15
- PASS: S06 stroke 5 px (4-6 px mitred, 186)
- PASS: S07 caption WCAG at 360 px 3.76 (>= 3.0), raw plate L 0.18
- PASS: S07 stroke 5 px (4-6 px mitred, 186)
- PASS: S08 caption WCAG at 360 px 4.84 (>= 3.0), raw plate L 0.26
- PASS: S08 stroke 5 px (4-6 px mitred, 186)
- PASS: S09 caption WCAG at 360 px 4.02 (>= 3.0), raw plate L 0.34
- PASS: S09 stroke 5 px (4-6 px mitred, 186)
- PASS: S10 caption WCAG at 360 px 4.86 (>= 3.0), raw plate L 0.27
- PASS: S10 stroke 5 px (4-6 px mitred, 186)
- PASS: S11 caption WCAG at 360 px 4.64 (>= 3.0), raw plate L 0.29
- PASS: S11 stroke 5 px (4-6 px mitred, 186)
- PASS: S12 caption WCAG at 360 px 4.58 (>= 3.0), raw plate L 0.17
- PASS: S12 stroke 5 px (4-6 px mitred, 186)
- PASS: S13 caption WCAG at 360 px 4.68 (>= 3.0), raw plate L 0.17
- PASS: S13 stroke 5 px (4-6 px mitred, 186)
- PASS: S14 caption WCAG at 360 px 4.70 (>= 3.0), raw plate L 0.28
- PASS: S14 stroke 5 px (4-6 px mitred, 186)
- PASS: S15 caption WCAG at 360 px 4.49 (>= 3.0), raw plate L 0.17
- PASS: S15 stroke 5 px (4-6 px mitred, 186)
- PASS: S16 caption WCAG at 360 px 4.83 (>= 3.0), raw plate L 0.22
- PASS: S16 stroke 5 px (4-6 px mitred, 186)
- PASS: S17 caption WCAG at 360 px 4.29 (>= 3.0), raw plate L 0.20
- PASS: S17 stroke 5 px (4-6 px mitred, 186)
- PASS: S18 caption WCAG at 360 px 4.80 (>= 3.0), raw plate L 0.23
- PASS: S18 stroke 5 px (4-6 px mitred, 186)
### Row 25 Print lines: thumb, colour-blind, safe zones (426/434g) PASS
- PASS: thumbnail lap_120 / lap_1080 median 2.25 (>= 1.5; Rick median 2.16) [M1]; lowest S15 0.64
- PASS: tritan shift 5.6 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 4.3 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.9 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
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
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS: 6 of 6 VO pauses (>= 0.25 s) sit >= 10 dB under the VO median in 250-3500 Hz (10.6-24.3 dB) on the r20 remix (Stockholm recipe: STATIC -7 dB bed scoop 250-3500 Hz, no ducking or pumping; SFX -16 dB and VO breath -14 dB inside gap interiors only, 40 ms in from word edges; bed 15 dB under VO). Script render-test/style1/audio/remix20.py; the final mix uses it [INF detector audio/pausedet.py]
### Row 26 Palette and hue family (397/413) PASS
- PASS: S01 palette #212623 #121f64 #623824 #3857ac #d6d3d7 vs Rick #08 t73.0 #15309c #141941 #a88472 #6f7ec7 #c1cbef: hue distance 1 deg (<= 20) [INF]
- PASS: S02 palette #322220 #0f2869 #3655a8 #246938 #d6d2d7 vs Rick #03 t31.0 #69281d #3b2427 #68464a #f4eeef #7f88a4: hue distance 1 deg (<= 20) [INF]
- PASS: S03 palette #14111f #032917 #f3eccb #0c32e6 #855b62 vs Rick #05 t41.0 #48221f #2e3e3d #8d856d #f5f1ed #b7aac9: hue distance 14 deg (<= 20) [INF]
- PASS: S04 palette #2a1f29 #102072 #776557 #3558c2 #d8dad8 vs Rick #25 t33.0 #2d252c #373d53 #86553b #f4e5d9 #8e8688: hue distance 4 deg (<= 20) [INF]
- PASS: S05 palette #190d19 #7a2b16 #eac28a #b48258 #f0ebd5 vs Rick #25 t21.0 #322a32 #444d69 #6d4a3a #ba8558 #f0e3d4: hue distance 4 deg (<= 20) [INF]
- PASS: S06 palette #191a2b #31374f #505876 #0534a9 #ecdcd3 vs Rick #04 t57.0 #2949cc #13249f #3368e6 #121775 #9aa9e4: hue distance 0 deg (<= 20) [INF]
- PASS: S07 palette #232230 #454c64 #f4e4da #baa599 #094cbc vs Rick #06 t45.0 #233fa1 #182355 #58528c #9d7c7a #ecb992: hue distance 1 deg (<= 20) [INF]
- PASS: S08 palette #516378 #7f91a3 #2a2535 #8b4633 #ced0d3 vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 1 deg (<= 20) [INF]
- PASS: S09 palette #563880 #a27db0 #c4bec7 #172f31 #b18d2e vs Rick #11 t31.0 #cfd1d2 #51b2ca #35303c #1c92aa #ad7749: hue distance 8 deg (<= 20) [INF]
- PASS: S10 palette #152f24 #5d6e80 #949da8 #156f44 #ccd3dc vs Rick #22 t61.0 #d5cec8 #436556 #ac9e89 #4480d3 #93a8d4: hue distance 2 deg (<= 20) [INF]
- PASS: S11 palette #15332a #6c7b8a #47555e #97a3b1 #cad2dc vs Rick #01 t5.0 #226ccf #659164 #d8c6ac #2f3837 #69a4dd: hue distance 6 deg (<= 20) [INF]
- PASS: S12 palette #c5e7f1 #185879 #60b1ea #26759d #362938 vs Rick #02 t21.0 #2b445c #567b91 #bbc3c6 #70bdd4 #f9f8fa: hue distance 1 deg (<= 20) [INF]
- PASS: S13 palette #5d8fce #222d27 #85817a #e4eef3 #b7d0e8 vs Rick #12 t21.0 #6990ca #a4b6cc #dabe77 #629a7c #383442: hue distance 1 deg (<= 20) [INF]
- PASS: S14 palette #9e7d5b #6b503d #372520 #c3a486 #efede4 vs Rick #09 t7.0 #a98073 #c68644 #eea351 #5c4b67 #663b1d: hue distance 0 deg (<= 20) [INF]
- PASS: S15 palette #969492 #7a7875 #c18933 #383336 #d5c6ac vs Rick #16 t33.0 #dfd7b6 #a6a791 #977746 #5f4429 #dba54b: hue distance 0 deg (<= 20) [INF]
- PASS: S16 palette #036819 #a2978a #677066 #2d2530 #d3c7bd vs Rick #12 t13.0 #75a97d #6285b8 #bbbfc9 #d7c344 #2f2a35: hue distance 11 deg (<= 20) [INF]
- PASS: S17 palette #403e4e #806e7f #b887ca #18826e #f1ddec vs Rick #12 t47.0 #9db4d8 #35528f #507eca #4f9389 #2e2b42: hue distance 13 deg (<= 20) [INF]
- PASS: S18 palette #6d563c #a87e54 #3e3123 #a69f91 #efe7dc vs Rick #14 t47.0 #eab27a #837044 #b08b61 #fbddb1 #52483d: hue distance 0 deg (<= 20) [INF]
### Row 27 Grain and surface noise (413/399) PASS
- PASS: S01 grain sigma 0.57 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S02 grain sigma 0.51 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S03 grain sigma 0.33 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S04 grain sigma 0.31 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S05 grain sigma 0.36 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S06 grain sigma 0.48 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S07 grain sigma 0.30 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S08 grain sigma 0.25 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S09 grain sigma 0.19 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S10 grain sigma 0.31 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S11 grain sigma 0.27 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S12 grain sigma 0.19 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S13 grain sigma 0.18 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S14 grain sigma 0.39 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S15 grain sigma 0.35 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S16 grain sigma 0.53 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S17 grain sigma 0.32 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
- PASS: S18 grain sigma 0.45 % (inked: none (<= 0.6 %)) by seed-pair render noise (set texture cancels) [INF]
### Row 28 Limb freedom (noodle limbs) (438/430) FAIL
- PASS: shot list limbs.noodle: arm cards and single-limb pose cards bend 40-72 deg about the drawn arm midpoint (no elbow); legs eroded to 12-15 px incl. ink ring (limbs are curved tubes with no fixed elbow or knee) [S]
- PASS: shot list limbs.mitten_hands: round mittens, zero fingers (cast) (mitten hands, zero fingers) [S]
- PASS: shot list limbs.smear: 2 lagged ghost copies (55 %, 32 %) on the saw stroke 1008-1014 (trail 0.16/0.32 m) and the noodle stretch 1614-1620 (arm on screen from 1612; still 1618), comic flood 1614-1621 (ghost smear 1-4 f on fast limbs (frames listed)) [S]
- PASS: S01 cmdo leg tube 13.0 px on a 208 px head = 12.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- PASS: S02 cmdo leg tube 13.0 px on a 208 px head = 12.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- NOT_MEASURABLE: S05 offA: legs leave the frame (box bottom 0.99), width not measurable here: verifier judges leg width in this shot
- FAIL: S05 offB leg tube 15.0 px on a 197 px head = 15.2 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S06 offA leg tube 17.0 px on a 227 px head = 15.0 px at Rick's 200 px head (12-15, 438) [INF measurer]
- NOT_MEASURABLE: S07 offB: legs not visible (mask: 311 character px below the torso; behind the counter / foreground / frame edge), width not measurable here: verifier judges leg width in this shot
- PASS: S11 kidA leg tube 14.0 px on a 208 px head = 13.5 px at Rick's 200 px head (12-15, 438) [INF measurer]
- FAIL: S16 visW leg tube 12.0 px on a 158 px head = 15.2 px at Rick's 200 px head (12-15, 438) [INF measurer]
- NOT_MEASURABLE: S18 vendor: legs not visible (mask: 0 character px below the torso; behind the counter / foreground / frame edge), width not measurable here: verifier judges leg width in this shot
- FAIL: verifier: Close, still failing on the gag frame. Holds: legs are thin single tubes at about Rick's width on every hero, and the ordinary arms are soft curved tubes with no elbow corners (S01 60 commando, S08 760 kids, S10 1055 raised arms, S16 1630 visM's pointing arm). Still failing: (1) The S16 1618 stretch arm, the declared gag, still reads as a near-straight rod with only a gentle bow. The doubled droop is not visible at phone size. (2) In S10 1012 the saw-stroke ghost is still a grey speckle rectangle beside the mayor's legs, not a lagged copy of a limb. Rick's limbs are thin, curved single tubes in every pose, and his gag limbs (r08, r03) sag and bend clearly. Fix: give the S16 stretch arm a visible mid-span sag of at least 10-15 % of its length, and replace the S10 1012 speckle patch with flat 55 % and 32 % copies of the mayor's arm. (frame S16 1618)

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
- PASS: lap_var_1080 median 777 (>= 600 for hybrid) [M1, lap1080.py exact]
- PASS: thumbnail lap_120 / lap_1080 median 2.25 (>= 1.5; Rick median 2.16) [M1]; lowest S15 0.64
- PASS: tritan shift 5.6 % (<= 8.0 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: protan shift 4.3 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
- PASS: deutan shift 3.9 % (<= 6.5 %) [CAL x1.2, rank 0.56; Rick median 6.7 %]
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
- PASS: S18 focal face out of top 14 % / right 16 % (ok)
- PASS: relative pause detector (250-3500 Hz, ~10 dB under VO median): PASS: 6 of 6 VO pauses (>= 0.25 s) sit >= 10 dB under the VO median in 250-3500 Hz (10.6-24.3 dB) on the r20 remix (Stockholm recipe: STATIC -7 dB bed scoop 250-3500 Hz, no ducking or pumping; SFX -16 dB and VO breath -14 dB inside gap interiors only, 40 ms in from word edges; bed 15 dB under VO). Script render-test/style1/audio/remix20.py; the final mix uses it [INF detector audio/pausedet.py]
- PASS: S01 caption WCAG at 360 px 4.87 (>= 3.0), raw plate L 0.26
- PASS: S01 stroke 5 px (4-6 px mitred, 186)
- NA-STAGE: GOP needs the encode (checked at gate2)
- PASS: bright red emissive HSV S p95 0.85 (<= 0.88; 0 = no red emissive) [M1]
- PASS: B or R > 250 share: median 1.3 %, worst scene 5.5 % (<= 8 %) [M1]
- NA-STAGE: red chroma bleed is an encode artefact (checked at gate2 on the final encode)

## Per-scene tone
| scene | beat | luma | p2 | p98 | sat | vig |
|---|---|---|---|---|---|---|
| S01 | dark | 0.231 | 0.056 | 0.942 | 0.665 | 0.205 |
| S02 | dark | 0.247 | 0.060 | 0.942 | 0.676 | 0.208 |
| S03 | dark | 0.271 | 0.060 | 0.945 | 0.635 | 0.154 |
| S04 | dark | 0.254 | 0.048 | 0.943 | 0.592 | 0.208 |
| S05 | dark | 0.278 | 0.040 | 0.961 | 0.616 | 0.053 |
| S06 | dark | 0.230 | 0.045 | 0.944 | 0.455 | 0.223 |
| S07 | dark | 0.278 | 0.044 | 0.943 | 0.379 | 0.192 |
| S08 | day | 0.427 | 0.080 | 0.965 | 0.362 | 0.775 |
| S09 | day | 0.444 | 0.080 | 0.969 | 0.418 | 0.807 |
| S10 | day | 0.451 | 0.074 | 0.964 | 0.447 | 0.801 |
| S11 | day | 0.440 | 0.077 | 0.965 | 0.373 | 0.844 |
| S12 | day | 0.558 | 0.124 | 0.965 | 0.541 | 1.031 |
| S13 | day | 0.548 | 0.077 | 0.959 | 0.399 | 0.765 |
| S14 | lit | 0.439 | 0.078 | 0.964 | 0.396 | 0.270 |
| S15 | day | 0.530 | 0.118 | 0.965 | 0.207 | 0.792 |
| S16 | day | 0.449 | 0.071 | 0.952 | 0.499 | 0.826 |
| S17 | lit | 0.428 | 0.140 | 0.951 | 0.387 | 0.336 |
| S18 | lit | 0.419 | 0.102 | 0.960 | 0.428 | 0.360 |
