# Cape Cod round 2: visual style vs Rick (slice 1 of 5)

Video: /root/cc/out/cc_r2_2k.mp4, 1817 frames, 19 shots. Independent verifier, 2026-11-22. Every number below was measured again for round 2; nothing is carried over from round 1.

## What I looked at and how I measured

**Spec read:**
- Guide v1.7 (sha256 37670bcf…, checked): top core findings, sections c, e, m.1, m.2, m.4, m.6, x.3, x.8, ab, ah, am and the v1.7 addendum.
- RULES_CLONE_v2 section 3.
- RULES_CONSOLIDATED: the Rick-clone revision and rules 306-322.
- SCORECARD_ITEMS.

**Rick frames:** viewed in place and never copied.
- #10: sheet f577-600 (24 frames), plus frames-540 0150, 0900, 1300 and 1650.
- #14: sheet f841-864 (24 frames), plus frames-540 0200, 1000, 1400 and 1800.

**Our frames:**
- All 303 six-frame samples, through sheet_0..7 (every shot).
- 53 full 2K frames covering all 19 shots: 30, 60, 80, 110, 150, 180, 230, 260, 300, 360, 400, 470, 490, 540, 570, 620, 640, 690, 730, 760, 790, 820, 850, 900, 960, 990, 1030, 1060, 1104, 1120, 1135, 1170, 1196, 1230, 1270, 1300, 1350, 1370, 1400, 1428, 1460, 1490, 1530, 1560, 1600, 1640, 1680, 1700, 1730, 1745, 1770, 1790, 1806.
- Extra 2K frames: 324, 1020, 1260, 1420, 1446, 1785, 1812.
- All were saved to my scratchpad only.

**Tools:**
- rick-spec/metrics.py over all 1817 frames.
- render/qa/edge.py on 24 evenly spaced f6 stills.
- My own head tool:
  - It finds the head as a near-white disc (circularity ≥ 0.8).
  - It casts 72 rays and measures the run of ink (luma < 110) beyond the fill edge.
  - It reports the screen-right side (±30°) and screen-left side separately.
  - Ink colour is the median RGB of the ring pixels. I also checked raw pixels on a scan line through the head centre.
  - Caption-letter false hits (y 1780-1840, w ≈ 64) were dropped.
- Body proportions: 2K crops with rulers every 0.25 H (H = head-fill width, measured from the top of the head fill).
- Laplacian variance:
  - 100x100 patches at 1080x1920, one frame per shot.
  - Excluded: sky, ink (more than 3 % of pixels under luma 45), white areas and the caption band.
- Near-black scans:
  - Luma < 18/255, opened, on all 303 samples and on the 2K frames.
  - Full-width stripe scan (rows with more than 60 % of pixels under 22/255).

## Scorecard

| ID | PASS/FAIL | evidence (frame numbers, numbers) |
|---|---|---|
| C1 | PASS | Every head is a flat near-white disc with an ink ring and simple dot, arc or O eyes, with no shaded figurine heads. Checked on f60, 80, 260, 470, 540, 620, 690, 820, 900, 1060, 1196, 1490, 1600, 1730. |
| C2 | FAIL | **Ring measure at 2K, lit (screen-right) / shaded (screen-left), px:** f60 19.5/28; f80 23/30; f540 16/27; f570 17/30; f620 11/19; f640 11.5/21; f820 17.5/30; f900 17.5/28; f1600 14/24.5; f1680 13/22; f1700 15/27.5; f1730 15.5/25; f1745 13.5/21. That is 13 heads.<br>**At 1080 W:** lit 8.3-17.3 px, shaded 14.3-22.5 px. The clone target is 7-10 / 13-16 (±3).<br>- Lit side over 13 px on f60 (14.6), f80 (17.3), f820 and f900 (13.1).<br>- Shaded side over 19 px on 7 of 13 heads (f60 21.0, f80 22.5, f540 20.3, f570 22.5, f820 22.5, f900 21.0, f1700 20.6).<br>**As % of head width:** lit 3.8-5.1 % and shaded 6.6-7.1 %, against Rick's 3.1-3.7 % and 6.1 % (x.3).<br>**Asymmetry:** right (ratio 1.6-1.8). The thick side is screen-left on all 13 heads. That fits the right-hand key in the exteriors (shadows fall lower left at f900 and f1600). It is unconfirmed for S06.<br>**Scorecard window (8-13 px @1440, monoline):** retired by the clone rules (clone rules win). It would also fail.<br>The lines read about 15-25 % too heavy. Post local contrast (CLAR 0.45) darkens the pixels next to the ink and widens the runs. |
| C3 | FAIL | Scored against **rule 309 / v1.7 (28-36 % W)**. RULES_CLONE_v2 says the same.<br>**Medium-shot speaking heads, % W:** f60 28.4, f80 31.4, f260 26.9, f470 24.3, f540 27.2, f570 30.7, f620 19.2, f640 21.0, f690 33.4, f730 33.5, f760 31.5, f820 29.9, f900 27.2, f990 23.5, f1120 16.8, f1135 18.1, f1170 26.0, f1196 28.3, f1230 29.0, f1490 35.9, f1530 21.9, f1600 24.4, f1680 22.7, f1700 27.5, f1730 25.9, f1745 21.3.<br>**10 of 26** are inside 28-36 (median 26.5 %). Round 1 had 3 of 16 (median 24.9 %).<br>Against the scorecard's 30-39: 7 of 26.<br>(Guide m.4 says Rick's newest videos often run 15-30 % in medium shots; rule 309 is later and wins.) |
| C7 | PASS | All characters are our own generic bean figures: Pilgrims in hats and collars, sailors in red caps, Nauset men in orange tunics, an elder in a brown coat. None is a Rick character, and there is no nightcap, emperor, grave-bell or guard cast (compared with #10 f577-600 and #14 f200). |
| L1 | PASS | Mean luma 0.534 (metrics.py, 1817 f). S07 0.650, S09 0.656, S01 0.620, S17 0.627 and S18 0.614 are bright day exteriors, which m.4 allows up to 0.65. |
| L2 | PASS | Mean saturation 0.391. Low shots: S18 0.216, S01 0.260, S17 0.308, S14 0.315, S09 0.325. |
| L3 | **FAIL** | **Mean p2 0.038**, against ≥ 0.05. **1354 of 1817 frames** are under 0.05, and the minimum is 0.000 (f20).<br>**Shot means:** S01 0.010, S18 0.012, S09 0.017, S08 0.024, S17 0.028.<br>Round 1 had a mean of 0.072. The cause is the new post `finish()`, which applies CLAR 0.45 unsharp at sigma 24 px and then a dark-chroma limit. It drives the day-shot ink and black coats to RGB (0,0,0); see the ink row. |
| L4 | PASS | Mean p98 0.930. 40 frames are under 0.84 (dissolves 209-213, 271-275, 507 with a minimum of 0.725, 580, 1246, 1438-1441). Every shot mean is ≥ 0.855. |
| L5 **[C]** | PASS | edge.py on 24 stills (f_000 … f_302): mean **32.0 %**. The lowest are f_026 (156) 25.3 and f_065 (390) 26.1. |
| L6 | PASS | metrics.py edge mean 0.334, inside 0.20-0.35 but near the top. S02 0.211 is the lowest; S19 0.442 and S14 0.434 are over. |
| L7 | PASS | The palette flips across joins: day beige S09 → lilac dusk S10 (1005-1012), dusk wharf S12 → blue bay S13 (1322), day S14 → warm candle interior S15 (1436), and day S18 → warm shop S19 (1759). |
| L8 | PASS (weak) | **Present:** a motivated sun key with cast contact shadows (f900 and f1600 shadows fall lower left), candle bloom in S15 (f1446-1506), lit bulbs in S19 (f1782-1812) and horizon haze in S02/S04.<br>**Weak:** DOF is barely used. The dunes and sea stay sharp behind medium shots (f620, f1600, f1680), where Rick drops the background out (#10 f900). |
| L9 | FAIL | **Wide sets are still sparse:**<br>- S09 beach (f850-1002): Corn Hill sign, basket, mat, ship, about 8 tufts. That is about 12 props.<br>- S10 (f1014-1140): tree wall, sand and about 8 tufts.<br>- S17 (f1578-1700): rock, railing and dune.<br>- S13 (f1332-1410): hull, mast, sail and water.<br>Rick #14 f841-864 has a gate, banners, stalls, crowd, carts and a crest: 30+ props.<br>**No foreground layer:** S01 f30-90, S07 f600-654, S17 f1578-1700 and S19 f1788-1812. |
| P2 | PASS | At least 4 angle types:<br>- High / top-down: S03 chart table f216-270, S15 journal f1446-1500.<br>- Low / water-level: S04 f342-384.<br>- Through-object foreground: S08 mast post f660-762, S10 grass f1056-1074, S12 grass f1254-1290.<br>- Macro: S15 candle and page. |
| P3 **[C]** | PASS | Every shot was checked on the sheets.<br>- **S06 502-583:** one centred signer behind a barrel, with an edge-cut partial head at the left; not a row.<br>- **S08 654-765:** a sailor in the foreground (33.5 % W) and a Pilgrim behind, staggered in depth and size.<br>- **S10 1005-1140:** one Nauset man from 1044 on. At 1014-1038 there are 3 to 5 distant figures; at f1020 two near ones sit at the edges and one is farther back in the middle, so they are staggered, not one row (watch item).<br>- **S17 1567-1712:** the elder alone.<br>- **S13 1332-1410:** the three crew now stand staggered in depth and overlapping on the shallop (f1370, f1400), not side by side. **The round-1 fault is fixed.**<br>- **S03 216-270:** two sailors behind the chart, one cut by the frame edge, at different depths. |
| P4 | PASS | **Sets (12+):** 1620 rock beach, Mayflower at sea, chart cabin, open sea, bow and anchor, deck, below-deck signing, dunes, ship rail, Corn Hill beach, Nauset shore, barricade, First Encounter sign, bay and shallop, journal desk, 1741 wharf, shop.<br>**Hero props (≥ 5):** 1620 rock, route sign, chart, anchor, compact page, Corn Hill sign, corn basket, First Encounter sign, journal, poster. |
| P5 | PASS | Facts appear as in-world props: the 1620 carving, CAPE COD / PLYMOUTH sign (f108-126), compact page, CORN HILL sign (f918-1008, now lettered), FIRST ENCOUNTER BEACH sign and the journal. There are no arrows, overlays or date cards. |
| R06 **[C]** | PASS | No shaded figurine heads (C1 evidence). |
| R07 **[C]** | **FAIL** | 16 of 26 medium-shot heads are under 28 % W, and 18 of 26 are under 30 % (C3 list). Examples: f620 19.2, f1120 16.8, f1530 21.9, f1745 21.3. |
| R19 **[C]** | **FAIL** | **Crushed blacks are back:** shot-mean p2 is 0.010 (S01) and 0.012 (S18), against Salzburg's 0.004 and the 0.05 floor. Frames reach p2 0.000 (f20).<br>Head ink and Pilgrim coats in day shots are pure (0,0,0): f60, f900, f1600, f1680, f1745.<br>p98 is fine (0.930). |
| R20 **[C]** | PASS | edge.py 32.0 % (Salzburg 19.7 %). metrics.py edge 0.334. |
| R21 **[C]** | PASS | No frontal eye-level row (P3). S13 is now staggered. |
| R22 **[C]** | PASS (weak) | The light is not flat: keys and shadows change per shot (S11 orange dusk key, S15 candle pool, S19 bulb strip). DOF is weak (L8). |

## Extra rows: owner items in this slice

| ID | PASS/FAIL | evidence |
|---|---|---|
| Must-have 3: sets and bodies **[C]** | **FAIL** | **8 full-body frames,** measured from the top of the head fill (chin at about 0.83 H):<br>- f60: torso to junction 1.95 H, legs 1.35, total 3.30<br>- f620: 1.88, legs 1.17, total 3.05<br>- f900: 1.90, legs 1.08, total 3.00<br>- f1120 (Nauset): 1.95, legs 1.27, total 3.22<br>- f1196: 1.90, legs 1.12, total 3.02<br>- f1600: 1.88, legs 1.2-1.34 (stride), total 3.1-3.2<br>- f1730: 1.95, legs 1.30, total 3.25<br>- f490: 1.95, legs 1.30, total 3.25<br>**Torso** (chin to junction) is about 1.05-1.12 H. **Legs** are 1.08-1.35, with 5-6 of 8 inside 1.1-1.3 and all under the 1.40 cap (rule 310). **Total** is 3.00-3.30, all 8 inside 2.9-3.35. **Proportions are fixed since round 1.**<br>**Still failing:**<br>1. **Arms are straight sticks**, not curved noodles: f60 raised arm, f620 and f900 splayed hanging arms, f1120, f1196, f1600.<br>2. **Ink is pure black** in day shots (next row).<br>**What matches:** dark round mittens about 10 % H, no fingers, small dark foot nubs about 0.08-0.12 H (f490, f1600), and asymmetric outlines. |
| Ink, rule 308 **[C]** / "not black" | **FAIL** | **Ring-median RGB per shot:**<br>- Day shots are black: S01 f60 (5,1,1), f80 (7,1,2); S07 f620 (1,0,0); S09 f820 (3,0,0), f900 (1,0,0); S13 f1370 (2,0,2); S16 f1530 (2,0,0); S17 f1600 (0,0,0), f1680 (0,0,0); S18 f1745 (3,0,1).<br>- Raw scan lines through the head centre at f60 and f900 read (0,0,0) across the whole 25-30 px ring.<br>- S08 f690-760 (9-15,2-4,3-6) and S10 f1104-1135 (17-21,4-5,5-6) are near black and red-tinted.<br>- Interiors and dusk are saturated: S03 f260 (79,35,43), saturation 0.56; S06 f540/f570 (103-115,41-46,52-55), saturation 0.60; S11 f1196 (56,17,14), saturation 0.75; S15 f1490 (61,32,28), saturation 0.54.<br>Rule 308 needs (40-75, 20-55, 40-65) with saturation ≤ 0.5, and the guide says "never pure black". No shot passes.<br>**Day shots are worse than round 1**, which measured (45,0,30) at f60. The r2 `finish()` clarity pass crushes the line to 0 before the chroma limit can act. |
| Wampanoag / Nauset respect | PASS | **Nauset men** (S10 f1014-1140; 2K f1020, 1060, 1104, 1120, 1135): dark hair, a plain orange tunic with a brown strap and a bow on the back. They have the same bean build and proportions as the Pilgrims (f1120 legs 1.27, total 3.22). There are no feathers, headdress, war paint or caricature, and the face is wary or neutral.<br>**S09 940-1012:** an orange-tunic figure at the right edge, same build and partial.<br>**S11 1141-1252:** a Pilgrim with a musket at the barricade. Arrows appear only stuck in the barricade, and no native character is shown in a threat pose.<br>Minor: the three Nauset men at f1020 are identical clones (see defects). |
| Pilgrims generic, no logos, uniforms or likenesses | PASS | Hats, collars and buttons; sailors have generic red caps and sashes. The shop sign reads the generic "PRINTS & POSTERS" (f1764-1782). No brand marks in any of the 303 samples. |
| No black boxes or rectangles **[C]** | **FAIL** | **New, or not caught in round 1: S01 0-96 and S18 1716-1758** have a full-width flat black stripe across the beach behind the character.<br>- f30: y 1643-1692, mean luma 21<br>- f60: y 1751-1812<br>- f80: y 1734-1798<br>- f1730: y 1611-1671, mean luma 6.3<br>- f1745: y 1543-1595, mean luma 4.1<br>That is 2.0-2.5 % of the frame height across the full width, with no texture. It reads as a black bar (seen at f30 and f1745 crops).<br>**S02/S04 Mayflower hull:** a near-black mass, 5.3 % of the frame under luma 0.07 at f324 (rule 317 allows 3 %), with stripe runs of 18-20 rows at f144-204 and f324-330.<br>**Fixed since round 1:**<br>- The S15 wedge (f1446 is now 0.3 %).<br>- The S19 band at 1782-1812 is now visibly textured dark shingle (median RGB (32,14,1), 4.8-5.2 % H, about half of it under 0.07, so about 2.5 % of the frame). That is borderline under 3 %. |
| Set paint detail, rule 307 (Laplacian ≥ 75) | FAIL (1 shot) | **Median per shot:** S01 156, S02 104, S03 253, S04 309, S05 107, S06 150, S07 99, S08 103, S09 91 (52 % of patches ≥ 75), S10 325, **S11 f1196 47 (43 % ≥ 75)**, S12 320, S13 193, S14 103, S15 174, S16 125, S17 136, S18 114, S19 169.<br>18 of 19 shots pass, against 5 of 13 frames in round 1.<br>Note: much of the gain comes from the post clarity pass, not from painted textures. The S01/S17/S18 dune card still reads as a noise texture (f1680).<br>Set-edge lines are thin, about 2-4 px. |

Must-haves 1 (scene time) and 2 (music bed) are scored by the shots and audio slices.

## Round-1 FAILs: status in round 2

| Round-1 FAIL | Round 2 |
|---|---|
| C2 outline | **Not fixed.** Ratio still 1.6-1.8. Lines are slightly heavier (shaded 14-22.5 px at 1080). |
| C3 head size | **Not fixed, improved.** 10 of 26 in 28-36 (was 3 of 16). |
| L5 edge density [C] | **Fixed.** 32.0 % (was 22.9). |
| L9 sparse sets, no foreground | **Not fixed.** |
| P3 / R21 S13 frontal row [C] | **Fixed.** The crew is staggered. |
| R07 small medium-shot faces [C] | **Not fixed.** 16 of 26 heads under 28 %. |
| R20 edge [C] | **Fixed.** |
| Must-have 3 bodies [C] | **Partly fixed.** Legs and total height are in range; arms are still straight sticks and the ink is now black. |
| Ink 308 [C] | **Not fixed, worse** in day shots (pure black). |
| No black boxes [C] | **Partly fixed.** S15 and S19 are fixed; the hull is still there; new S01/S18 black stripe. |
| Paint 307 | **Mostly fixed.** Only S11 fails. |

**New FAILs in round 2:** L3 and R19 [C]. Both are crushed blacks caused by the post clarity pass.

## Other defects in this slice

- **Possible lettering crop (rule G6):** the S18 "1620" carving is cut by the bottom frame edge at f1746-1758.
- **Identical clones:** the three Nauset men at f1014-1038 (2K f1020) share one design and pose. The "crowds varied" rule is a standing rule. With natives in particular, identical clones risk reading as a faceless group.
- **Clouds:** the S01/S17/S18 cloud cards still carry heavy blue-grey outlines (f0-90, f1680-1758), thicker than any set line in Rick.
- **S13 sail (f1332-1410):** reads as a flat beige concrete slab.
- **Head shape:** all heads are perfect circles (h/w about 0.83 from the fill box, with no hair silhouettes). Rick's heads are bean-shaped with hair masses (#10 f577-600, #10 f1300, #14 f200).
- **Ink side mismatch:** S10 f1104-1135 rays read the right side as thicker (27-40 px against 24-28), but only 2-3 valid rays, so it is unreliable. Recorded, not scored.

## Closeness to Rick

**Overall: about 60 %** (round 1: about 55 %).
- **Better:** body proportions, edge density and surface detail, and the S13 row.
- **Worse:** ink and blacks. The clarity pass made the whole film harsher and blacker than Rick's soft plum-lined look.

**The three biggest visual gaps:**

1. **Black, crushed ink and darks.**
   - Ours: f60, f900, f1600 and f1745 head rings at (0,0,0); p2 0.010 in S01 and 0.012 in S18; f1730/f1745 black stripe.
   - Rick: #10 f577-600 (dull plum outlines, lifted darks under lantern light) and #10 f1300 (dark brown-plum ink in daylight).
2. **Sparse wide sets with no foreground and little depth of field.**
   - Ours: S09 f900, S10 f1060, S17 f1680, S13 f1370.
   - Rick: #14 f841-864 (gate street with 30+ props, banners and crowd), #14 f1400 (packed vista with a foreground tree, props and camp), #10 f900 (heavy background blur).
3. **Character drawing.** Ours have straight stick arms, perfect-circle hairless heads and plain costume blocks.
   - Ours: f620, f900, f1196, f1600.
   - Rick: #10 f577-600 (curved noodle arms gripping a shovel, bean heads with hair, patterned coats) and #14 f200 (guards with textured armour and props in hand).

Medium-shot framing (C3/R07: ours f620 19 % W and f1745 21 % W, against Rick #10 f577-600 at about 30-35 % W) is the next gap after these three.

## Summary table

| ID | Result |
|---|---|
| C1 | PASS |
| C2 | FAIL |
| C3 | FAIL |
| C7 | PASS |
| L1 | PASS |
| L2 | PASS |
| L3 | FAIL |
| L4 | PASS |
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
| R19 | FAIL [C] |
| R20 | PASS |
| R21 | PASS |
| R22 | PASS (weak) |
| Must-have 3 | FAIL [C] |
| Ink 308 / not black | FAIL [C] |
| Native respect | PASS |
| Generic / no logos | PASS |
| No black boxes | FAIL [C] |
| Paint 307 | FAIL (S11 only) |

**Count:**
- Scorecard items: 23 scored, 17 PASS, 6 FAIL (2 of them critical: R07 and R19).
- Extra rows: 6 scored, 2 PASS, 4 FAIL (3 of them critical).
- Total: 29 rows, 19 PASS, 10 FAIL, 5 critical.
