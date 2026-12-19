# Cape Cod round 3: visual style vs Rick (slice 1 of 5)

Video: /root/cc/out/cc_r3_2k.mp4 (1440x2560, 1817 frames, 19 shots). Independent verifier, 2026-11-22. Every number below was measured again on round 3; no verdict is carried over from round 2.

## Inputs and method

**Spec read:**
- Master guide: top block, c, e, m.1, m.2, m.4, m.6, x.3, x.8, ab, ah, am, the v1.7 addendum and the v1.8 addendum.
  - The file's sha256 is now 3ae7443f…/c24c366a… (v1.8/v1.9 appended). The v1.8 header confirms that v1.7 (37670bcf…) precedes it byte for byte.
- RULES_CLONE_v2 (rule 55, outline and ink lines).
- RULES_CONSOLIDATED: the Rick-clone revision and rules 306-317.
- SCORECARD_ITEMS.

**Rick frames:** viewed in place and never copied.
- #10: sheet f1081-1104 (24 frames), sheet f1297-1320 (24 frames), frames-540/0450.
- #14: sheet f193-216 (24 frames), frames-540/1100 and 1500.

**Our frames:**
- All 61 sheet stills (r3/sheet_0..6, every 30 f, all 19 shots).
- 57 full 2K frames: 30, 60, 90, 110, 150, 180, 240, 265, 300, 345, 420, 450, 480, 520, 545, 570, 600, 630, 690, 720, 750, 800, 840, 870, 900, 930, 990, 1020, 1050, 1080, 1110, 1135, 1170, 1200, 1230, 1270, 1300, 1350, 1380, 1405, 1420, 1430, 1470, 1500, 1530, 1560, 1590, 1620, 1650, 1680, 1700, 1720, 1740, 1755, 1780, 1800, 1812.
- Extra 2K frames: 1008, 1014, 1026, 1038.
- All 303 f6 samples for the black scans.
- Scratch files are only in /tmp/claude-verify-visual-r3/.

**Tools:**
- rick-spec/metrics.py over all 1817 frames.
- render/qa/edge.py on 24 evenly spaced f6 stills.
- My own head-ring tool:
  - It finds a near-white disc with circularity ≥ 0.72.
  - It casts 72 rays and measures the run of luma < 110 beyond the fill.
  - Screen-right ±30° counts as the lit side, screen-left 150-210° as the shaded side.
  - Ink is the median RGB of the ring pixels.
- Row scans for heads the tool missed.
- Body rulers every 0.25 H on 2K crops.
- Laplacian variance on 100x100 patches at 1080x1920. Excluded: ink patches, white patches, blue or lilac sky and the caption band.
- Black scans: luma < 0.07 share, and full-width rows (more than 60 % of a row under 22/255).

## Scorecard

| ID | PASS/FAIL | evidence (frame numbers, numbers) |
|---|---|---|
| C1 [C] | PASS | Every head is a flat near-white disc with an ink ring and simple dot or arc eyes, with no shaded figurine heads (2K crops f60, f545; stills f240, f690, f900, f1110, f1200, f1470, f1620, f1740). |
| C2 | FAIL | **Ring measure at 2K, lit (screen-right) / shaded (screen-left), px:** f60 19/27; f480 18/24; f520 14/24; f545 15/27; f570 17/30; f630 11/20; f900 17/27; f1590 14/26; f1620 14/25; f1680 13/23; f1700 16/27; f1720 19/30; f1740 14/22. That is 13 heads, all 13 rays valid on each side.<br>**At 1080 W:** lit 8.3-14.3 px and shaded 15.0-22.5 px. The clone target is 7-10 / 13-16 (±3).<br>- Lit side over 13 px on f60, f480 and f1720 (14.3, 13.5, 14.3).<br>- Shaded side over 19 px on 8 of 13 heads (f60 20.3, f545 20.3, f570 22.5, f900 20.3, f1590 19.5, f1700 20.3, f1720 22.5).<br>**As % of head width:** lit 4.0-4.6 % and shaded 6.6-7.4 % (f60 4.6/6.6, f545 3.7/6.7, f1720 4.3/6.8), against Rick's 3.1-3.7 / 6.1 (x.3).<br>**Asymmetry is right:** ratio 1.4-1.8, with the thick side screen-left on all 13, which fits the right-hand sun (shadows fall left at f600 and f900).<br>The scorecard monoline window (8-13 px @1440) is retired by the clone rules, which win.<br>**Not fixed since round 2:** the lines are still about 15-30 % too heavy. |
| C3 | FAIL | Scored against **rule 309 (28-36 % W), the later rule.** RULES_CLONE_v2 rule 55 and v1.3 x.3 give the same range.<br>**Medium-shot speaking heads, % W (31 heads):** f60 28.4, f240 21.6, f265 23.8, f480 25.1, f520 24.4, f545 28.1, f570 30.7, f600 18.1, f630 20.2, f690 33.4, f750 25.5, f800 16.2, f840 28.2, f900 27.2, f990 23.5, f1110 15.5, f1135 18.1, f1170 26.0, f1200 28.3, f1230 29.0, f1470 35.2, f1500 31.7, f1530 21.9, f1590 25.8, f1620 25.1, f1650 20.9, f1680 22.4, f1700 27.5, f1720 30.5, f1740 22.7, f1755 20.4.<br>**10 of 31** are inside 28-36, and the median is 25.1 % (round 2: 10 of 26, median 26.5).<br>Against the scorecard's 30-39: 5 of 31.<br>(Guide m.4: Rick's newest medium shots are often 15-30 %. The later rule 309 wins.) |
| C7 | PASS | All characters are our own generic figures: Pilgrims in black hats and collars, sailors in red caps and sashes, Nauset men in orange tunics, and an elder in a brown vest. There is no Rick cast (nightcap man #10 f450, emperor and guards #14 f193-216). |
| L1 | PASS | Mean luma 0.531. Shots: S07 0.651 and S09 0.654 (day exteriors, inside m.4's 0.65 allowance); the lowest is S03 0.357. |
| L2 | PASS | Mean saturation 0.405. Shot outliers: S06 0.698 and S03 0.652 at the top, S18 0.203 at the bottom. |
| L3 | PASS | **Mean p2 0.106, and 0 of 1817 frames are under 0.05** (the minimum is 0.063, in S03 and S19). |
| L4 | PASS | Mean p98 0.919. 40 frames are under 0.84: the dissolves 209-213, 272-277, 504-508, 579-581, 1246-1248 and 1438-1441, plus **S04 336-350** (a water-level shot, 15 f, minimum 0.714). Every shot mean is ≥ 0.856. |
| L5 [C] | PASS | edge.py on 24 stills: mean **33.0 %**. The lowest are f_066 (396) 22.9 and f_039 (234) 24.9. |
| L6 | **FAIL** | metrics.py edge mean **0.361**, over 0.20-0.35 (guide e: 0.21-0.34).<br>Shots over the band: S14 0.503, S08 0.462, S19 0.456, S17 0.412, S18 0.410, S12 0.403, S16 0.396, S07 0.382, S01 0.377, S05 0.363, S06 0.365, S10 0.351.<br>Cause: the post local-contrast pass (CLAR 0.8, sigma 24 px) adds halos and edges. Round 2 was 0.334. |
| L7 | PASS | The palette flips across joins: day beige S09 → lilac dusk S10 (f990 → f1020), dusk S12 → blue bay S13 (f1320 → f1350), day S14 → candle interior S15 (f1430 → f1470), and day S18 → shop S19 (f1755 → f1780). |
| L8 | PASS (weak) | **Present:** a right-hand sun key with contact shadows falling left (f600, f900, f1620), candle bloom (f1470-1500), lit bulb strip (f1780-1812) and haze on the S02 horizon.<br>**Weak:** almost no DOF. The trees at f1020-1140 and the dunes at f1590-1700 stay sharp behind the characters, where Rick's #10 f1081-1104 drops focus. |
| L9 | FAIL | **Wide sets are still sparse:**<br>- S10 f1020: sand, about 8 tufts and a tree wall.<br>- S09 f900-990: sign, basket, mat, distant ship and tufts.<br>- S13 f1350-1405: hull, mast, sail and water.<br>- S17 f1590-1700: rock, pier and dune.<br>That is under 15 props each, against more than 20 in the spec and Rick's #14 f193-216 throne hall with 30+ props.<br>**No foreground layer:** S01 f30-110, S13 f1350-1405, S17 f1590-1700, S18 f1720-1755 and S19 f1780-1812. |
| P2 | PASS | At least 4 angle types:<br>- High: S03 chart table f240-265.<br>- Top-down / macro: S15 journal and candle f1470-1500.<br>- Low / water-level: S04 f345-360.<br>- Through-object foreground: S08 beam and mast f690-750, S10 grass f1050, S12 grass f1270-1300. |
| P3 [C] | **FAIL** (borderline) | Every shot was checked:<br>- **S06 502-583:** one signer behind a barrel, with a partial head cut at the left edge (f520-570). Not a row.<br>- **S08 654-765:** a sailor in the foreground (33.4 % W) with a Pilgrim behind at about 17 % W (f690). Staggered.<br>- **S17 1567-1712:** the elder alone (f1590-1700).<br>- **S13:** three crew overlapping at different depths (f1380).<br>- **S03:** two sailors at different depths (f240).<br>- **The failure is S10 1008-1035:** three identical Nauset men stand across the frame, all facing the camera at eye level.<br>&nbsp;&nbsp;- At 2K f1014 their tunic centres are at x 151 / 698 / 1286, with feet at y 1348 / 1306 / 1343.<br>&nbsp;&nbsp;- Tunic widths are 52 / 48 / 52 px, so the middle man is only about 8 % farther away.<br>&nbsp;&nbsp;- That makes a spaced frontal row in a wide shot, about 0.9 s long. The side men leave the frame by f1038, and from 1044 one man stands alone.<br>Round 2 called this "staggered (watch)". I measure it as a near-equal-depth row. |
| P4 | PASS | **Sets (12+):** 1620 rock beach, ship at sea, chart cabin, open sea, bow and anchor, deck, below-deck signing, dunes, deck rail, Corn Hill beach, Nauset shore, barricade, First Encounter sign, bay and shallop, journal desk, wharf rock, shop.<br>**Hero props (≥ 5):** 1620 stone, route sign, chart, anchor, compact page, CORN HILL sign, corn basket, FIRST ENCOUNTER sign, journal, poster. |
| P5 | PASS | Facts appear as in-world props: the 1620 carving (f0, f1420, f1755, whole in frame), the CAPE COD / PLYMOUTH sign (f120), the compact page (f570), CORN HILL (f930-990), FIRST ENCOUNTER BEACH (f1260-1320) and the journal (f1470). There are no arrows or overlays. |
| R06 [C] | PASS | No shaded figurine heads (C1). |
| R07 [C] | **FAIL** | 21 of 31 medium-shot heads are under 28 % W (C3). Examples: f1110 15.5, f800 16.2, f600 18.1, f1135 18.1, f1755 20.4. |
| R19 [C] | PASS | **Crushed blacks are fixed:** p2 has a mean of 0.106 and a minimum of 0.063, and no frame is under 0.05.<br>p98 has a mean of 0.919, with only S04 336-350 and the dissolves under 0.84. |
| R20 [C] | PASS | edge.py 33.0 % (Salzburg 19.7 %). Note: metrics edge 0.361 is now over the top of the band (L6). |
| R21 [C] | FAIL (borderline) | Same as P3: S10 1008-1035, three frontal Nauset men at near-equal depth. No other shot has a frontal row. |
| R22 [C] | PASS (weak) | The light changes per shot: dusk lilac S10-S12, candle pool S15 and bulb strip S19, with cast shadows. DOF is weak (L8). |

## Extra rows: owner items in this slice

| ID | PASS/FAIL | evidence |
|---|---|---|
| Must-have 3: sets and bodies [C] | **FAIL** | **10 full-body frames on 0.25 H rulers** (H = head-fill width, measured from the top of the head circle):<br>- f600: torso junction 2.05, feet 3.30<br>- f900: 2.05, 3.30<br>- f1170: 2.10, 3.30<br>- f1590: 2.05, 3.30<br>- f1620: 2.05, about 3.40<br>- f1740: 2.05, 3.30<br>- f450: 2.00, about 3.30<br>- f800: 2.05, about 3.30<br>- f1110 (Nauset): 2.15, about 3.60 from the circle top, about 3.40 from the hair top<br>- f1135: 2.15, feet below the crop<br>**Torso** (chin to junction) is 1.05-1.15 H. **Legs** are 1.20-1.30 on 8 frames; on f1110 they are about 1.45, over rule 310's 1.40, because the low camera stretches them. **Total** is 3.30-3.40 (f1620 and f1110 are just over 3.35).<br>**Still failing:** the arms are straight sticks. Every hanging arm is a straight splayed line with no elbow (f600, f900, f1110, f1170, f1590), and the raised and pointing arms are straight rods too (f60, f1620, f1720). Guide x.3: 85 of 113 of Rick's arms are curved noodles.<br>**What matches:** dark round mittens about 10-12 % H, no fingers, small dark foot nubs, and the outline asymmetry. |
| Ink, rule 308 [C] / "not black" | **FAIL** | **"Not black" is fixed.** Day-shot ring medians are plum:<br>- f30, f60, f90 (36,19-20,39)<br>- f600, f630 (36-37,19,39)<br>- f690, f720 (41-42,19-20,39-41)<br>- f900 (38,20,41); f1050-1135 (46-51,20-23,41-44)<br>- f1350-1405 (38,20,40); f1590-1755 (36-38,19-20,39-40)<br>Their saturation is 0.49-0.57. That sits on or 1-4 units below rule 308's floor (40-75, 20-55, 40-65) with saturation ≤ 0.5: a marginal miss, but it reads as dark plum, close to Rick's #321c2a.<br>**Interiors and dusk are still crimson:**<br>- S03 f240/265 (85-86,20-22,36-37), saturation 0.74-0.76<br>- **S06 f520-570 (92-111,20-28,43-45), saturation 0.72-0.78**<br>- S11 f1170-1230 (60-68,15-18,29-33), saturation 0.70-0.78<br>- S15 f1470-1500 (52-74,18-24,30-34), saturation 0.65-0.68<br>These are clearly outside 308. The f545 crop shows a maroon-red ring with a pale halo inside it. |
| Wampanoag / Nauset respect | PASS | **Nauset men** (S10 f1014-1140; 2K f1020, 1050, 1080, 1110, 1135): a plain orange tunic, a brown strap, a bow on the back and a dark bob of hair. There are no feathers, headdress, war paint or caricature. Their build matches the Pilgrims (torso junction 2.15 against 2.05). The faces are wary or stern, the same face kit as everyone else.<br>**S09 940-1012:** an orange-tunic figure partly at the right edge (f960, f990), same build.<br>**S11 1141-1252:** a Pilgrim with a musket at the barricade, arrows only stuck in the wall (f1170-1230), and no native shown in a threat pose.<br>Minor: the three S10 men at f1014 are identical clones (see P3). |
| Pilgrims generic, no logos, uniforms or likenesses | PASS | Hats, white collars and buttons; sailors have generic red caps and sashes. The shop sign reads the generic "PRINTS & POSTERS" (f1780). No brand marks in any of the 61 stills or 57 2K frames. |
| No black boxes or rectangles [C] | **FAIL** (marginal, S19 only) | **The S01/S18 black stripe is fixed:** 0 full-width dark rows in all 303 f6 samples outside S19 (f30, 60, 90 and 1720-1755 are clean).<br>**The S02/S04 hull is fixed:** its luma < 0.07 share is under 0.7 % on every sample; the highest anywhere outside S19 is S03 f216 at 2.6 %.<br>**S19 1794-1816 has a new full-width dark band**: the soffit or shingle strip above the poster window.<br>- 2K f1812: rows 259-395, which is 5.4 % of the frame height, median RGB (32,14,1), luma std 3.1.<br>- It is faintly textured shingle but reads as a black bar on the sheet (f1800).<br>- The luma < 0.07 share is over rule 317's 3 % on **f1806-1816 (3.00-3.21 %)**, the final hold. |
| Set paint detail, rule 307 (Laplacian ≥ 75) | PASS | **Median per shot (one 2K frame each):** S01 130, S02 160, S03 460, S04 776, S05 93, S06 146, S07 139, S08 180, S09 86 (52 % of patches ≥ 75), S10 369, S11 144 (fixed; was 47), S12 502, S13 271, S14 139, S15 155, S16 137, S17 162, S18 93, S19 148.<br>All 19 shots pass, and no shot has more than half its patches under 75.<br>Note: much of this comes from the CLAR pass, not from painted marks. The dune cards (S01, S17, S18) still read as noise texture.<br>Set-edge lines are thin, about 2-4 px, except the cloud cards (heavy blue-grey rings, f0-110, f1590-1755). |
| Rule 326 (info only, not scored) | info | Big mustaches on the S03 sailor (f240, f265), the S06 signer (f545, wide pale mustache), the S07/S08 Pilgrim (f630, f690), the S11 musketman (f1170-1230) and the S15 writer (f1470). The Nauset men wear a dark helmet-bob mass behind the head (f1110). There are no women. |

Must-haves 1 (scene time) and 2 (music bed) are scored by the shots and audio slices.

## Round-2 FAILs: status in round 3

| Round-2 FAIL | Round 3 |
|---|---|
| C2 outline | **Not fixed.** Lit 8.3-14.3 / shaded 15-22.5 px @1080 (round 2: 8.3-17.3 / 14.3-22.5). The ratio is right; the lines are too heavy. |
| C3 head size | **Not fixed.** 10 of 31 heads in 28-36, median 25.1 % (round 2: 10 of 26, 26.5 %). |
| L3 crushed p2 | **Fixed.** Mean 0.106, 0 frames under 0.05. |
| L9 sparse sets, no foreground | **Not fixed.** |
| R07 [C] | **Not fixed.** 21 of 31 heads under 28 %. |
| R19 [C] | **Fixed.** |
| Must-have 3 bodies [C] | **Partly.** Proportions hold. The arms are still straight sticks, and S10 legs stretch to about 1.45 H. |
| Ink 308 [C] | **Partly.** The black ink is gone (day shots plum at about (36-42,19-21,39-43)). Interiors and dusk are still crimson, at saturation 0.65-0.78. |
| No black boxes [C] | **Mostly fixed.** The S01/S18 stripe and the hull are fixed. A new S19 band is at 3.0-3.2 % on f1806-1816. |
| Paint 307 (S11) | **Fixed.** S11 median 144. |

**New FAILs in round 3:**
- L6: edge 0.361.
- P3/R21: S10 1008-1035 row. This is a re-measure; round 2 called it "watch".
- The S19 band, under the box row.

## Other defects in this slice

- **Local-contrast halos.** A bright glow band of about 10-20 px at 2K surrounds dark figures against the sky and sea (f60 crop around the hat and head, f1710, f1720, f1740). There is also a pale inner halo inside the head ink in interiors (f545). Rick's renders are smooth, with no such halos (#10 f450, #14 f1500). This also drives L6 over the band.
- **Identical clones:** the three Nauset men at f1008-1035 share one design and pose (standing rule "crowds varied").
- **Head shape:** still perfect circles, circularity 0.77-0.89. No head has a hair silhouette except the Nauset men; hats sit on top as flat cards. Rick's heads are bean-shaped with hair (#10 f1297-1320, bun and bean head; #14 f193-216).
- **S04 336-350:** p98 down to 0.714 (dull highlights) on the water-level shot.
- **S13 sail** (f1350-1405): reads as a flat beige concrete slab with grid lines.
- **Round-3 claims checked:**
  - S18 carving framed: the 1620 is whole at f1755.
  - S17 elder points: straight-arm point at f1620-1700.
  - Hull reads as brown wood: f390-420 planks.
  - The waterline stripe is gone: no dark rows in S01/S18.
  - S13 crew staggered: f1380.

## Closeness to Rick

**Overall: about 63 %** (round 2: about 60 %). The crushed blacks, black ink, black stripes and the S11 paint are fixed. The character drawing and set density have not moved, and the clarity pass now over-sharpens.

**The three biggest remaining visual gaps:**

1. **Character drawing.** Ours have straight stick arms, hairless perfect-circle heads, outlines 15-30 % too heavy and crimson ink in interiors.
   - Ours: f545, f900, f1110, f1620, f1720.
   - Rick: #10 f1297-1320 (bean head with a bun, curved arm on the shovel, dark plum ink) and #14 f193-216 (bent arms, patterned armour, hair and hat shapes).
2. **Sparse wide sets with no foreground or DOF.**
   - Ours: f1020, f1380, f1650, f900.
   - Rick: #14 f193-216 (throne hall with 30+ props), #14 f1100 (packed night vista with a foreground tree, props and frogs), #10 f450 (attic full of props).
3. **Harsh post look.** Halos, edge density 0.361 over the band, and noise-textured dune cards.
   - Ours: f60, f1710, f1720, f1740.
   - Rick: #10 f450 and #14 f1500 (soft, smooth render with painted detail and no halos).

Medium-shot framing (R07: ours f1110 15.5 % W and f800 16.2 % W, against Rick #10 f450 at about 40 % W) comes next.

## Summary table

| ID | Result |
|---|---|
| C1 | PASS |
| C2 | FAIL |
| C3 | FAIL |
| C7 | PASS |
| L1 | PASS |
| L2 | PASS |
| L3 | PASS |
| L4 | PASS |
| L5 | PASS |
| L6 | FAIL |
| L7 | PASS |
| L8 | PASS (weak) |
| L9 | FAIL |
| P2 | PASS |
| P3 | FAIL [C] (borderline) |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | PASS |
| R21 | FAIL [C] (borderline) |
| R22 | PASS (weak) |
| Must-have 3 | FAIL [C] |
| Ink 308 / not black | FAIL [C] |
| Native respect | PASS |
| Generic / no logos | PASS |
| No black boxes | FAIL [C] (marginal, S19 f1806-1816) |
| Paint 307 | PASS |
| Rule 326 | info |

**Count:**
- Scorecard items: 23 scored, 16 PASS, 7 FAIL (3 of them critical: P3, R07 and R21).
- Extra rows: 6 scored, 3 PASS, 3 FAIL (all 3 critical).
- Total: 29 rows, 19 PASS, 10 FAIL, 6 critical.
