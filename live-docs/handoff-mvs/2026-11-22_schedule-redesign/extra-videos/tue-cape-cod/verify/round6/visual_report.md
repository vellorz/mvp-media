# Cape Cod round 6: visual style vs Rick (slice 1 of 5)

Video: /root/cc/out/cc_r6_2k.mp4 (1440x2560, 1817 frames, 19 shots). Independent verifier, 2026-11-23. Every number below was measured again on round 6. No verdict is copied from round 5. Scratch files are only in /tmp/claude-verify-visual-r6/. Both blends (cc6b for S05/S08/S09/S10/S17, cc5 for the rest) were opened read-only with `blender -b` to list faces per shot. Neither was saved.

## Inputs and method

**Spec read:**
- COMMON_r6.md.
- RULES_CONSOLIDATED_idjjf0.md, rules 307-310 and 332-364.
- SCORECARD_ITEMS.md.
- Master guide on disk, sha256 96e9ec66… (v1.32). Sections read: top block, c, e, m.1, m.2, m.4, m.6, x.3, x.8, v1.7, v1.8 be.1-be.13, and addenda v1.21-v1.32 (bi-cq).
- scene_cc.py COMBOS list.

**Rick frames (viewed in place, never copied):** 96 frames, none of them in round 5's sample.
- #10: f361-384 (bell yard at night, snow) and f1441-1464 (woman in a chair, lavender face, hair bun).
- #14: f169-192 (throne hall, emperor and guards, reaction cascade) and f1561-1584 (top-down golden machine).

**Our frames:**
- All 7 r6 contact sheets: 303 f6 stills covering every shot.
- 73 full 2K frames: 20, 60, 90, 110, 150, 180, 230, 265, 300, 345, 400, 420, 440, 462, 480, 495, 510, 520, 545, 570, 600, 630, 660, 670, 690, 711, 720, 750, 790, 820, 860, 900, 930, 950, 975, 990, 1014, 1026, 1044, 1050, 1062, 1080, 1100, 1110, 1122, 1128, 1135, 1160, 1190, 1230, 1270, 1300, 1350, 1380, 1405, 1420, 1430, 1460, 1490, 1530, 1550, 1580, 1590, 1620, 1650, 1680, 1700, 1720, 1740, 1755, 1780, 1800, 1812.
- Per-frame strips at 2K: 440-455, 660-683, 726-749, 820-835, 1078-1093, 1618-1633.
- r5 2K frames, for round-5 vs round-6 colour checks on unchanged clips.

**Tools:**
- **Grade and edge:**
  - rick-spec/metrics.py on cc_r6_small, all 1817 frames. Calibrated on the 73 2K frames: sat 0.368 at 2K vs 0.362 on the small file.
  - render/qa/edge.py on 24 f6 stills (every 13th from f_000) and on all 303.
- **Heads:**
  - Auto detector plus a seeded fill of light pixels (holes filled). H = widest row.
  - 72 rays for ink: lit side is screen-right ±30°, shaded side is 150-210°. Ink = run of luma < 110.
  - Ink colour = darker half of the ray pixels. Rule 308 probe = darkest 2 % and darkest 25 % of an annulus 0.97-1.12 r.
  - Skin = median of the eroded fill.
- **Bodies:** rulers every 0.25 H from the chin on 2K crops, plus foot crops with 20 px ticks.
- **Paint:** Laplacian variance of 100x100 patches at 1080x1920. Ink, white, sky and caption-band patches are excluded.
- **Hot orange:** HSV hue 8-40°, saturation > 0.75 inside the face disc.

## Scorecard

| ID | PASS/FAIL | evidence (frame numbers, numbers) |
|---|---|---|
| C1 [C] | PASS | Every head is a flat disc with a plum ring and drawn features; there is no shaded figurine head (2K f60, f462, f570, f690, f950, f1128, f1190, f1460, f1590, f1720). Circularity 0.86-0.88. |
| C2 | FAIL (near; unchanged) | **27 clean heads.** Lit side median 9.0 px and shaded side 15.2 px at 1080 W. As % of H: lit 3.81 % (2.7-4.1), shaded 6.62 % (6.0-7.0), ratio 1.75. The thick side is screen-left on all 27.<br>**Against the guide (x.3):** 3.1-3.7 / 6.1 % of H, so the asymmetry is right but about 0.5 % H heavy.<br>**Against the clone target (shaded 13-16 ±3 px):** shaded is over 19 px on 7 of 27: f60 20.6, f90 24.6, f570 20.2, f860 19.5, f1680 19.1, f1700 22.5, f1720 21.8.<br>**Heads in the 5 new cc6b shots:** f462 10/17.5, f690 12/20.3, f711 11.5/20, f950 10/16, f1590 13/23 (px at 1440). |
| C3 | FAIL | **Scored against rule 309 (28-36 % W)**, the latest rule, and RULES_CLONE_v2/x.3 give the same band. Guide m.4 (Rick's newest medium shots 15-30 %) passes all 44.<br>**44 medium heads, % W:** f60 31.8, f90 32.6, f230 24.8, f265 28.0, f462 17.6, f480 19.4, f495 19.9, f520 24.3, f545 28.1, f570 30.6, f600 18.1, f630 20.2, f660 21.9, f670 22.1, f690 21.7 (sailor 29.0), f711 20.6, f720 20.3, f750 19.0, f820 19.5/16.8, f860 28.5, f950 16.7, f975 18.8, f990 17.6, f1110 22.2, f1122 24.3, f1128 24.9, f1135 25.3, f1160 28.3, f1190 31.7, f1230 32.6, f1460 31.6, f1490 29.1, f1530 17.5, f1550 17.2, f1580 23.6, f1590 23.5, f1620 21.0, f1650 17.5, f1680 26.9, f1700 32.8, f1720 30.5, f1740 22.7.<br>**Result: 14 of 44 in band, median 23.1 %.** Round 5: 14 of 33, median 24.8. The new S09 framing (f950-990, 16.7-18.8 %) pulls the median down. |
| C7 | PASS | Our own generic cast: Pilgrims (capotain), sailors (red beanie, sash), Nauset and Wampanoag men (mantle and strap), the elder, townsfolk, tourists. None of Rick's characters: not the #14 emperor or guards, not the #10 woman. |
| L1 | PASS | Mean luma 0.539. Shot range S06 0.402 to S09 0.672; S09 and S07 (0.658) sit at m.4's 0.65 day ceiling. |
| L2 | **FAIL (narrow; improved)** | **Mean saturation 0.364 (0.368 on 2K), under 0.37.** Round 5 was 0.334.<br>Day shots are still grey: S18 0.197, S01 0.246, S10 0.262, S12 0.291, S17 0.295, S09 0.306, S14 0.309.<br>High: S06 0.668, S15 0.618, S03 0.565. |
| L3 | PASS | p2 mean 0.129, min 0.086; 0 frames under 0.05. |
| L4 | PASS (weak) | p98 mean 0.910. 103 frames under 0.84: S04 273-352 (min 0.776, unchanged), plus the dissolves 209, 503-508, 579-582, 1245-1248, 1438-1442, 1511-1514. |
| L5 [C] | PASS | edge.py: **28.8 %** on 24 stills (low f_221 21.4, f_234 23.4, f_026 23.8) and 30.0 % on all 303. |
| L6 | PASS | metrics.py edge 0.317. S08 0.418, S19 0.444, S14 0.413 are over 0.35 on their own. |
| L7 | PASS | Palette flips: day S09 → lilac dusk S10 (f1002 → f1014), dusk S12 → blue bay S13 (f1320 → f1332), day S14 → candle S15 (f1434 → f1446), day S18 → shop S19 (f1758 → f1764). |
| L8 | PASS (weak) | Right-hand key with shadows falling left (f600, f1080, f1620). Candle bloom f1446-1506, bulb strip f1788-1812, god rays S09 f768-900.<br>There is no DOF: the tree wall f1014-1140 and the dunes f1590-1700 are sharp, where Rick #10 f361-384 softens the house and fence.<br>Shadows are hard-edged polygon wedges beside the feet: f950, f1590, f1650, f600, f820. |
| L9 | FAIL | Wide sets stay sparse, far under 20 props:<br>- S10 f1014-1140: sand plus a tree wall.<br>- S13 f1332-1410: hull, mast, sail.<br>- S17 f1578-1700: rock, pier, dune.<br>- S09 f930-1002: sign, two figures.<br>Rick #14 f169-192 (tufted crest wall, gold throne, carpet, halberds, guards) and #10 f361-384 (roof, bell, fence, gravestones, house, snow) carry 20-30+ elements. No foreground layer in S01, S10, S13, S17 or S18. |
| P2 | PASS | High angle S03 f216-270 and S15 f1446-1500. Water level S04 f342-384. Through-object S08 rail and mast f720-762 and S12 grass. Pull-out S09. |
| P3 [C] | PASS | Every shot checked on the sheets.<br>- **S06 502-583:** one signer at the barrel, partial heads at the left edge.<br>- **S08 654-765:** the sailor in front (head 29.0 % W at f690) and the Pilgrim behind and to the left (21.7 %), feet at different depths. This is a staggered pair, not a row; both now fully visible (round-5 occlusion fixed).<br>- **S10 1005-1140:** three Nauset men at clearly different depths (f1044: head widths 127 / 153 px and a far one; feet at different y). From f1080 there is one close man plus one far man.<br>- **S17 1567-1712:** the elder alone.<br>- **S09 f930-1002:** a Pilgrim and the Wampanoag man side by side, both facing camera at near-equal depth (heads 16.7 and ~17 % W). This is a pair beside a sign, not a row of three or more; Rick #14 f169-192 frames a facing trio too.<br>- **S03 f216-270:** two seated Pilgrims at a high angle. A pair, not a row. |
| P4 | PASS | 15+ sets (rock beach, sea, chart cabin, bow, signing hold, dunes, deck rail, Corn Hill, Nauset shore, barricade, First Encounter sign, shallop, journal desk, wharf rock, shop). Hero props ≥ 5: 1620 stone, route sign, chart, anchor, compact page, CORN HILL sign, corn basket, journal, poster. |
| P5 | PASS | Facts are in-world props: 1620 carving (f0-30, f1416-1434, f1746-1758), CAPE COD/PLYMOUTH sign (f108-120), compact page (f510-570), CORN HILL (f918-1008), FIRST ENCOUNTER BEACH (f1254-1320), journal (f1446-1500). No overlays. |
| R06 [C] | PASS | See C1. |
| R07 [C] | **FAIL** | 36 of 44 medium heads are under 30 % W, and 30 are under 28 %: f950 16.7, f820 16.8, f1550 17.2, f1530 17.5, f1650 17.5, f462 17.6, f990 17.6, f600 18.1. Known engine gap; not fixed. |
| R19 [C] | PASS | p2 min 0.086, p98 mean 0.910; the S04 dip (0.776) is far above Salzburg's 0.67. |
| R20 [C] | PASS | edge.py 28.8-30.0 %, metrics 0.317. |
| R21 [C] | PASS | No frontal eye-level row (see P3). |
| R22 [C] | PASS (weak) | Light changes per shot. DOF is weak (see L8). |

## Extra rows: owner items, rounds 4-6 rules

| ID | PASS/FAIL | evidence |
|---|---|---|
| Must-have 3: sets and bodies [C] | **FAIL** | **Pass:**<br>- Curved noodle arms: f60 and f1716 raised, f1624-1633 pointing, f672 akimbo, f600 and f1590 hanging.<br>- Dark round mittens, no fingers, small foot nubs.<br>- Day ink plum (43-48, 24-26, 49-53).<br>- Outline asymmetry 1.75x.<br>**Fail:**<br>- Legs over 1.31 H on S01/S18, S05 and S10 (next row).<br>- S03/S06 crimson ink (ink row).<br>- Sparse sets (L9). |
| Rule 336 body lengths [C] (unit H = head-fill WIDTH) | **FAIL** (per character; video medians pass) | Torso / visible legs, ±0.05 H, feet read on tick crops:<br>- f462 S05 pilgrimC (H 254 px) 1.00 / **1.38**<br>- f495 same man (H 287) 1.00 / **1.33**<br>- f600 S07 (H 261) 1.00 / 1.10<br>- f690 S08 Pilgrim (H 314) hem behind the rail / ~1.31<br>- f820 S09 pilgrimC (H 281) 1.00 / 1.18<br>- f950 S09 Wampanoag (H 241) 1.00 / 1.25<br>- f1110 S10 Nauset (H 320) 1.08 / **1.38** (chin 1379, hem ≈1725, feet 2167)<br>- f1590 elder (H 339) 1.00 / 1.20<br>- f1650 elder (H 252) 1.00 / 1.29<br>- f60 S01 pilgrimA (H 458) 1.05 / **≥1.55** (feet near the frame edge)<br>- f1720 S18 pilgrimA (H 439) 1.05 / **≥1.45**<br>**Medians: torso 1.00 H (≥ 0.90 PASS), legs 1.29 H (≥ 1.15 PASS).** 5 of 11 are outside 0.93-1.31. New in round 6: the S05 Pilgrim (cc6b) is at 1.33-1.38, and I read the S10 close man at 1.38 (round 5 read 1.25 on the same clip; my foot crop puts the feet at y 2167). |
| Rule 329 parts on frames | PASS | Head, torso, both arms, mittens, both legs and feet are on every ruler frame. No missing limb in the 303 stills. |
| Ink, rule 308 [C] (re-measured after the r6 crimson pull) | **FAIL** | Rule band is RGB (40-75, 20-55, 40-65) with sat ≤ 0.5. Darkest 25 % / darkest 2 % of the ring:<br>**S03:**<br>- f230 (60, 25, 40) sat 0.58 / (49, 23, 38)<br>- f265 (62, 25, 39) 0.60 / (47, 22, 39)<br>- Round 5: (64-67, 25, 38-39) sat 0.61-0.63.<br>- Improved, but still maroon: B under 40, sat 0.58-0.60, and the eye fills read crimson at 2K.<br>**S11:**<br>- f1160 (55, 26, 48) sat 0.53, f1190 (58, 26, 47) 0.55, f1230 (56, 25, 47) 0.55.<br>- Round 5: (64-67, 20-21, 31-33) sat 0.67-0.70.<br>- **Fixed to plum in hue.** Sat is 0.03-0.05 over the cap, and the darkest 2 % is still maroon (66-69, 23-24, 29) at the hat brim.<br>**S06:**<br>- f570 (89, 30, 48) sat 0.66 (round 5: 90, 30, 48).<br>- f520/f545 (66-67, 27, 49-50) sat 0.59-0.60.<br>- **Still crimson, unchanged.**<br>**Day and new shots are plum:** f690 (47, 25, 52) 0.52, f950 (45, 24, 50), f1128 (39, 24, 46) 0.48, f1620 (43, 25, 49) 0.49, f1460 (43, 23, 46) 0.50. |
| Rule 335a / 355 skin on graded frames [C] | **FAIL** | Target: G/R 0.92 and B/R 0.86, each within ±0.04. Rick warm (250, 230, 208) is 0.92 / 0.83.<br>**Pilgrim face medians by shot:**<br>- S01 f60 0.88/0.78, f90 0.89/0.80<br>- S03 f230 0.93/0.74<br>- S05 f462 0.91/0.81<br>- S06 f545 0.89/0.72<br>- S07 f600 0.87/0.76, f630 0.91/0.80<br>- S08 f690 0.86/0.75<br>- S09 f820 0.86/0.73, f860 0.86/0.73<br>- S11 f1160 0.89/0.84 (pass)<br>- S13 f1350-1405 0.94/0.88 (pass)<br>- S15 f1460 0.83/0.63, f1490 0.88/0.70<br>- S16 f1530 0.89/0.73<br>- S17 f1590 0.85/0.69, f1700 0.89/0.73<br>- S18 f1720 0.90/0.81<br>**Only S11 and S13 pass;** the B/R median is about 0.75 (round 5: 0.745). Not improved by the narrower skin mask.<br>**New orange-face defect, S10:** the close Nauset face (f1104-1140) now has hot-orange blotches round its rim: **7.0-7.8 % of face pixels at (200-206, 69-80, 1-14)**, against 0.1-0.2 % on the same frames in round 5 (f1110, f1122, f1128, f1135). The face interior is unchanged (163, 100, 74; G/R 0.61, B/R 0.45). This breaks rule 355's "no orange faces". The cause is the narrowed skin mask: the darker Nauset skin falls out of it, so the grade saturates the edge. |
| Wampanoag / Nauset respect [C] | **FAIL [C] (new regression)** | **Good:**<br>- No feathers, headdress, war paint or caricature.<br>- Plain mantle and strap, short dark hair or a bun, same build as the Pilgrims (torso 1.00 H).<br>- S09 f936-1002: the Wampanoag man stands beside the Pilgrim, same size, friendly `open_smile`/`happy`.<br>- S10 close face is now `skeptical` (f1122-1140: one raised brow, half-lid eyes, flat off-centre mouth). It reads as wary, not sly, so the round-5 point is fixed.<br>- S11 1141-1252 shows only a Pilgrim and arrows in the barricade; no Native threat pose.<br>**Bad (round-6 grade):**<br>- All three Nauset men in S10 (f1014-1140) now wear **traffic-cone orange mantles, (222-224, 86-88, 0)**. Round 5 had deerskin brown (163, 103, 62) on the same clip.<br>- Three identical saturated orange garments read as a uniform or costume, not as clothing, and are the loudest thing in the dusk palette.<br>- The close face has orange rim blotches (see the skin row).<br>- This undoes the round-5 "natural, varied" fix for the most visible Native close-up in the film. |
| Pilgrims generic, no logos, uniforms or likenesses | PASS (note) | Generic hats, collars, beanies; shop sign "PRINTS & POSTERS"; no brand marks in 303 stills.<br>Note: the S11 Pilgrim's vest is saturated (216, 55, 14) and reads like a modern life vest (f1146-1248). It is unchanged from round 5. |
| No black boxes or rectangles [C] | PASS (notes) | 0 of 303 stills have more than 3 % of pixels under luma 18 (max 0.55 %, f174). No row has a mean under 22.<br>Dark plates that read as slabs:<br>- FIRST ENCOUNTER sign board (37, 27, 47), luma 0.145, up to about 30 % of frame at f1254-1272. It is a lettered prop, so it passes rule 317.<br>- S19 plum soffit band (f1788-1812).<br>- S10 ground-card seam, a hard horizontal light/dark edge across the frame at y ≈ 2160 (f1110). |
| Set paint, rule 307 | **FAIL (S11)** | Median Laplacian / share of patches ≥ 75:<br>- S01 f60 118/58 %<br>- S02 f150 260/70 %<br>- S03 f230 389/92 %<br>- S05 f420 169/78 %, f480 170/92 %<br>- S06 f545 171/99 %<br>- S07 f630 126/66 %<br>- S08 f720 190/87 %<br>- S09 f820 122, f900 101, f990 111<br>- S10 f1062 272/87 %<br>- **S11 f1160 50/41 %, f1190 47/39 %, f1230 58/44 %**<br>- S12 f1270 289/65 %<br>- S13 f1380 233/75 %<br>- S14 f1430 109/65 %<br>- S15 f1460 97, f1490 89<br>- S16 f1530 152/68 %<br>- S17 f1620 118, f1680 131<br>- S18 f1740 174/65 %<br>- S19 f1780 421/90 %<br>S04 f300 reads 15 because only flat sea and sky patches survive the filter (no wall or floor), so it is not scored. Set-edge lines are thin (2-4 px). |
| Rule 332 faces | PASS | Faces visible per shot, read from both blends:<br>- 25+ distinct library faces.<br>- Per featured character: elder 9 in S17 alone, pilgrimC 10 in S09, nausetC 6 in S10.<br>On screen I count at least 16: happy f60, grin f1740, shock O f495, worried f1110, skeptical f1128, angry_squint f1182, side_eye f906, deadpan f1590, laugh f1650, surprise f1692, annoyed f672, sigh f740, open_smile f990, proud f1460, determined f1230, excited f824. |
| Rule 333a turned faces, off-centre mouths | PASS | Mouths sit off-centre: f1128 right, f1590 right, f690 sailor left, f1740 left, f570 right. cast.json turn 0.35-0.45 with matching mouth_side for all 15 characters. |
| Rule 333 hat tilt 4-12° | PASS | cast.json hat_tilt is 5-9° in absolute value. Brims are visibly tilted at f230, f570, f1460, f1590. |
| Rules 333a(b)/333b/334: hats from the library, hat3d [C] | **FAIL** | Not fixed (known). Capotain, fedora, tricorn and sunhat are drawn one-off in cast.py lines 113-123, not taken from the library.<br>The elder's tricorn reads as a flat plate with a yellow edge line (f1590, f1700 crops). Hair shows as a band under the brims (f60, f1720). |
| Hair / facial hair approved (333b/333c) | PASS | goatee (pilgrimA), chevron (pilgrimB), whitebeard (pilgrimD), walrus (master), fullbeard (sailorA), curled (sailorB), pencil (townA), sidepart (pilgrimC), curly (townB). Nothing is banned. |
| Rule 356 head and torso on the same frame (cc6b shots only) | PASS | akimbo_scold, sailorA: face, head tilt, lean and arms all change on f672 (strip 660-683). dip_talk, Pilgrim: face, head dip and torso on f740. |
| Rule 357 arm within 3 f of the head | PASS | f672 same frame. eureka_point_up: arm out f822, up f823, face and tilt f824 (2 f). turn_and_point, elder: face f1623, arm f1624 (1 f). |
| Rule 358 legs planted | PASS | Feet unchanged through f672-683, f740-749, f822-835 and f1620-1633. |
| Rule 359 lean 10-30°, in steps | PASS (weak) | The sailor's lean builds over f672-674 at about 8-12°. The elder's lean is barely visible (< 5°, f1624-1633). |
| Rule 360 head tilt with turns | PASS | Tilts at f672 (sailor), f740 (Pilgrim), f824 (pilgrimC). |
| Rule 361 arm timing, one arm | PASS | Elder: one arm, out in 1-2 f (f1623-1624). Eureka: one arm in 2 f. The akimbo uses both arms by design. |
| Rule 362 combos per video | PASS (weak) | scene_cc.py bakes 12 combo uses in the five cc6b shots (glance_shift x2, akimbo_scold, cross_arms_huff, laugh_lean_back, dip_talk, eureka_point_up, turn_and_point x2, panic_clutch, point_out_tilt, startle_recoil). Only **7 are on screen** (f440, f672, f740, f822, f846, f1080, f1620), which is 5 kinds. The sailorB combos in S08 and the three S17 townsfolk combos (f1626-1628) are off screen. The 14 cc5 shots have none. The target (≥ 8 uses of ≥ 5 kinds) is [INFERRED]; on-screen uses are one short. |
| Rule 363 living library | N/A | A process rule; it cannot be scored from frames. |
| Rule 364 | info | [uncertain] fields; not scored. |
| Rule 326 | info | SailorA's big fullbeard (f660-762) and pilgrimA's goatee wedge (f30-90, f1710-1758); both are approved under 333c. |

## Round-5 FAILs: status in round 6

| Round-5 FAIL | Round 6 |
|---|---|
| C2 outline | **Not fixed.** Lit 3.81 % / shaded 6.62 % of H; 7 of 27 over 19 px. |
| C3 head size | **Not fixed.** 14 of 44, median 23.1 % (round 5: 24.8 %). |
| L2 saturation | **Improved, not fixed.** 0.334 → 0.364; day shots still 0.20-0.31. |
| L9 sparse sets | **Not fixed.** |
| R07 [C] | **Not fixed.** Known. |
| Must-have 3 [C] | **Not fixed.** Legs over band on 5 of 11; S03/S06 ink still red. |
| Rule 336 legs [C] | **Not fixed.** S01/S18 unchanged. A new over-band case on S05 (cc6b) at 1.33-1.38. S10 close man at 1.38. |
| Ink 308 [C] | **Partly fixed.** S11 is now plum in hue (sat 0.53-0.55). S03 improved (sat 0.58-0.60) but is still maroon. S06 (sat 0.66) is unchanged. |
| Nauset respect | **The round-5 point is fixed** (`skeptical` reads wary). **A worse new fault appeared:** saturated orange mantles and orange face-rim blotches from the r6 grade. |
| Paint 307 (S11) | **Not fixed.** 47-58 median now (my patch filter; round 5 read 72-79). |
| Hats library [C] | **Not fixed.** Known. |
| Skin 335a/355 [C] | **Not fixed.** Median about 0.88 / 0.75, and the S10 orange rim is new. |

## Other defects in this slice

- **S10 f1014-1140:** traffic-orange mantles on all three Nauset men, (222-224, 86-88, 0); round 5 had (163, 103, 62). Orange speckle around the close man's face rim flickers frame to frame (f1082-1093 strip). This is the most visible regression in round 6.
- **S10 f1110:** a hard horizontal ground-card seam across the frame at y ≈ 2160, just under the feet.
- **Hard-edged polygon shadows** beside the feet in the cc6b and cc5 day shots (f600, f820, f950, f1590, f1650). They read as cut-out wedges, not soft contact shadows.
- **S05 f450-468:** the second Pilgrim walks out past the right edge, and a hat sliver stays at the edge for about 0.5 s.
- **S10 f1056-1062:** a far Nauset man is partly cut by the right edge.
- **S03 f216-270 and S06 f510-576:** eye fills read crimson-maroon at 2K, not ink-dark.
- **S11 f1146-1248:** the vest reads as an orange life vest (216, 55, 14).
- **Unchanged from round 5:** S04 dull sea (p98 0.78-0.83 for 2.6 s), S19 plum soffit band, S13 flat grey sail slab, cloud cards with heavy blue-grey rings, perfect-circle heads.

## Closeness to Rick

**Overall: about 67 %** (round 5: 68 %).

**Gains:**
- S05/S08/S09 faces no longer hidden.
- Coordinated combos on the 5 cc6b shots look like Rick's one-movement beats (f672, f740, f822, f1624).
- S11 ink plum.
- Saturation up 0.03.
- S10 close face reads as wary.

**Loss:** the S10 grade made the Nauset scene loud orange with orange face-rim speckle. That is worse than round 5's flat brown, and it lands in the most sensitive shot.

**Three biggest remaining visual gaps:**

1. **Character drawing and scale.**
   - Ours: perfect-circle heads at a median 23.1 % W in medium shots, one-off flat hats (elder's plate tricorn f1590-1700), a hair band under the brim (f60, f1720).
   - Rick: #14 f169-192 has medium heads about 35-40 % W with a 3D-shaded official hat on a flat head. #10 f1441-1464 has a big head with a dark hair-bun mass and a lavender shade band.
2. **Sparse, flat wide sets with no foreground and no DOF.**
   - Ours: f1014-1140 (sand plus tree wall), f1332-1410 (shallop), f1590-1700 (rock and pier).
   - Rick: #14 f169-192 throne hall (tufted crest wall, gold throne, carpet, halberds, guards) and #10 f361-384 bell yard (shingle roof, bell, fence, gravestones, blue house, snow, soft background).
3. **Colour control.**
   - Ours: grey day exteriors (S18 sat 0.197, S01 0.246, S10 0.262), hot-orange S10 mantles and face rim (f1104-1140), Pilgrim skin still yellow (B/R about 0.75; f1460 0.63), crimson ink in S03/S06 (f230, f570).
   - Rick: #10 f361-384 is a saturated controlled night palette; #10 f1441-1464 has a clean lavender-tinted face with dark plum ink.

## Summary table

| ID | Result |
|---|---|
| C1 | PASS |
| C2 | FAIL |
| C3 | FAIL |
| C7 | PASS |
| L1 | PASS |
| L2 | FAIL (narrow) |
| L3 | PASS |
| L4 | PASS (weak) |
| L5 | PASS |
| L6 | PASS |
| L7 | PASS |
| L8 | PASS (weak) |
| L9 | FAIL |
| P2 | PASS |
| P3 | PASS |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | PASS |
| R21 | PASS |
| R22 | PASS (weak) |
| Must-have 3 | FAIL [C] |
| Rule 336 bodies | FAIL [C] |
| Rule 329 parts | PASS |
| Ink 308 | FAIL [C] |
| Skin 335a/355 | FAIL [C] |
| Nauset respect | FAIL [C] (new) |
| Generic / no logos | PASS |
| No black boxes | PASS |
| Paint 307 | FAIL (S11) |
| Rule 332 faces | PASS |
| Rule 333a turned faces | PASS |
| Hat tilt 333 | PASS |
| Hats library / hat3d | FAIL [C] |
| Hair / facial hair | PASS |
| 356 | PASS |
| 357 | PASS |
| 358 | PASS |
| 359 | PASS (weak) |
| 360 | PASS |
| 361 | PASS |
| 362 | PASS (weak) |
| 363 | N/A |
| 364, 326 | info |

**Count:**
- Scorecard, 23 rows: 18 PASS, 5 FAIL (1 critical: R07).
- Extra rows, 21 scored: 14 PASS, 7 FAIL (6 critical).
- **Total, 44 scored rows: 32 PASS, 12 FAIL, 7 critical.**
