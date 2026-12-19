# Cape Cod round 1: visual style vs Rick (slice 1 of 5)

Video: /root/cc/out/cc_r1_2k.mp4, 1817 frames, 19 shots. Independent verifier, 2026-11-22.

## What I looked at and how I measured

**Spec read:**
- Guide v1.7 (sha256 37670bcf…, matches COMMON.md): core findings, sections c, e, m.1, m.2, m.4, m.6, x.3, x.8 and the v1.7 addendum.
- RULES_CLONE_v2 sections 2 and 3, and RENDER_SPEC_v1.5.
- RULES_CONSOLIDATED: the Rick-clone revision and rules 306-322.
- SCORECARD_ITEMS.

**Rick frames:** viewed in place and never copied.
- #10: sheets f385-408 and f1153-1176 (48 frames), plus frames-540 0600, 0900 and 1450.
- #14: sheets f241-264 and f841-864 (48 frames), plus frames-540 0500, 1000 and 1700.

**Our frames:**
- All 303 six-frame samples, through sheet_0..7 (every shot).
- 30 full 2K frames: 60, 80, 230, 470, 540, 620, 700, 760, 790, 850, 900, 980, 996, 1060, 1104, 1120, 1135, 1180, 1196, 1235, 1370, 1416, 1428, 1460, 1524, 1540, 1600, 1680, 1730, 1740.
- These were extracted to my scratchpad only, never to the project.

**Tools:**
- rick-spec/metrics.py over all 1817 frames.
- render/qa/edge.py on 24 evenly spaced stills.
- My own head ring measure (72 rays around the head fill, run length of ink pixels with luma < 110). It reports the right-hand side (the lit side) and the left-hand side (the shaded side) separately.
- Ink colour = median RGB of the ink ring.
- Body proportions: legs traced to the feet, grid in head widths (H = head fill width).
- Laplacian variance on 100x100 patches at 1080x1920, excluding sky, ink, white areas and the caption band.
- Near-black scan of all 303 samples (luma < 20/255, opened 7x7 to drop lines).

## Scorecard

| ID | PASS/FAIL | evidence (frame numbers, numbers) |
|---|---|---|
| C1 | PASS | Every head is a flat near-white disc with a dark ink ring and simple dot or arc eyes. There are no shaded figurine heads. Checked on f60, 80, 470, 540, 620, 900, 1120, 1196, 1600, 1680, 1740. |
| C2 | FAIL | **Ring measure at 2K, lit / shaded px:** f60 17.5/27.5; f470 13/23; f540 14/27; f620 11/19; f900 17/28; f1120 10/19; f1600 13/23; f1680 13/24.5; f1730 15.5/25; f1740 13.5/21.5.<br>**As % of head width:** lit 3.6-4.3 %, shaded 6.3-7.5 %, ratio 1.6-1.9. Rick (x.3): 3.1-3.7 % and 6.1 %.<br>**At 1080 W:** lit 7.5-13 px, which is OK. Shaded 14-21 px against the clone window of 13-16 (+3). f60 (20.6), f540 (20.3) and f900 (21.0) are over it.<br>**Scorecard window (8-13 px @1440, monoline):** retired by the clone rules (the clone rules win). The thick side also fails that window.<br>The asymmetry is right. The shaded side is about 15 % too heavy. |
| C3 | FAIL | Scored against **rule 309 / v1.7 (28-36 % W)**. RULES_CLONE_v2 says the same; the older scorecard range is 30-39.<br>**Medium-shot heads, % W:** f60 28.4, f80 32.4, f470 25.3, f540 27.2, f620 19.2, f700 16.0, f760 17.1, f900 27.2, f980 21.0, f1120 19.5, f1196 28.2, f1540 26.1, f1600 23.6, f1680 24.8, f1730 25.8, f1740 22.5.<br>Only 3 of 16 are inside 28-36 (f60, f80, f1196). Median 24.9 %. |
| C7 | PASS | All characters are generic bean figures: Pilgrims in hats and collars, one Nauset man, sailors. None is a Rick character, and there is no nightcap, emperor or grave-bell cast (Rick #10 f385-408, #14 f500 compared). |
| L1 | PASS | Mean luma 0.515 (metrics.py, 1817 f). S01 0.577, S07 0.599, S09 0.606 and S17 0.583 are above 0.56. They are day exteriors, which m.4 allows up to 0.65. |
| L2 | PASS | Mean saturation 0.413. Six shots are under 0.37: S01 0.266, S07 0.328, S09 0.310, S14 0.292, S17 0.293, S18 0.249. The pale day shots read washed out next to Rick #14 f841. |
| L3 | PASS | Mean p2 0.072; every shot mean is ≥ 0.053. 307 of 1817 frames sit under 0.05, with a minimum of 0.027 (S15 1443-1484). |
| L4 | PASS | Mean p98 0.914; every shot mean is ≥ 0.852. 39 frames are under 0.84: dissolves 504-508 and 578-582 (0.698), and S15 1438-1453 (0.74). |
| L5 **[C]** | **FAIL** | edge.py on 24 stills (f_000 … f_302): mean **22.9 %** against ≥ 28 %. Lowest stills: f_223 (1338) 13.2, f_066 (396) 15.2, f_171 (1026) 17.9, f_079 (474) 18.1. |
| L6 | PASS | metrics.py edge mean 0.234, inside 0.20-0.35. S13 0.107, S05 0.173, S02 0.176 and S15 0.196 are under 0.20. |
| L7 | PASS | The palette flips across joins: day beige S09 → lilac dusk S10 (1005-1012), dusk → orange S11 (1141), day → warm candle interior S15 (1436), and day → warm shop S19 (1759). |
| L8 | PASS (weak) | **Present:** a motivated key with cast contact shadows (f900, f1600 shadows fall to the lower left), candle bloom in S15 (f1476-1506), lit bulbs in S19 (f1782+), and horizon haze in S02/S04/S13.<br>**Weak:** DOF is barely used. Backgrounds stay sharp in medium shots (f540, f620, f1600) where Rick blurs heavily (#10 f1450, f900). |
| L9 | FAIL | **Wide sets are sparse:**<br>- S09 beach (f850-1002): a post, a basket, a mat and about 6 grass tufts, under 10 props.<br>- S10 (f1014-1098): tree wall, sand and grass.<br>- S01/S18: rock and 2-4 posts.<br>- S13 (f1332-1410): hull and water.<br>Rick #14 f841-864 has stalls, banners, crowd, carts and a crest, with 30+ props.<br>**No foreground layer:** S01 f54-90, S05 f444-504, S13, S14 f1416-1434, S19. |
| P2 | PASS | At least 4 angle types seen: high/top-down (S03 chart f216-270, S15 journal f1446-1500), low/water-level (S04 f342-384, S14 ground-level f1416-1434), through-object foreground (S08 mast and crate f660-762, S10 grass f1044-1098), and macro (S15 candle and page). |
| P3 **[C]** | **FAIL** | **S13 1332-1410:** three characters stand in one row on the shallop. They face the camera, side-on and eye-level, and their heads share a screen row (f1370 head centres y = 1162, 1165, 1168 px, x = 273, 486, 678). This also breaks rule 291.<br>**Other shots checked:**<br>- S06 502-583: one central signer, edge-cut extras, not a row.<br>- S08 654-765: one sailor plus a half head at the right edge.<br>- S10 1005-1140: one man per frame.<br>- S17 1567-1712: the elder alone.<br>- S09 768-790: four characters staggered in depth. |
| P4 | PASS | Sets (12+): rock, sea, chart cabin, bow/deck, below deck, dunes, Corn Hill, dawn camp, beach sign, bay, journal desk, 1741 wharf, shop.<br>Hero-prop close-ups (6+): 1620 rock, chart, anchor, compact page, journal, FIRST ENCOUNTER sign, poster. |
| P5 | PASS | Facts appear as in-world props: the 1620 carving, the FIRST ENCOUNTER BEACH sign, the compact page and the journal. There are no arrows, overlays or date cards. |
| R06 **[C]** | PASS | No shaded 3D figurine heads; same evidence as C1. |
| R07 **[C]** | **FAIL** | 13 of 16 medium-shot heads are under 28 % W (C3 list). 11 of 16 are under 25 %, e.g. f620 19.2, f700 16.0, f1120 19.5. Small medium-shot faces are repeated. |
| R19 **[C]** | PASS | Nothing close to Salzburg (p2 0.004, p98 0.67). The worst frames are p2 0.027 (S15) and p98 0.698 (dissolve frames 504-508). Shot means are p2 ≥ 0.053 and p98 ≥ 0.852. |
| R20 **[C]** | **FAIL** | edge.py 22.9 %, nearer to Salzburg's 19.7 % than to the 28 % floor. 6 of 24 stills are at or under 19.7: f_066 15.2, f_079 18.1, f_171 17.9, f_223 13.2, f_026 19.3, f_249 19.3. The sets are sparse (L9). |
| R21 **[C]** | **FAIL** | Frontal eye-level row in S13 1332-1410 (P3). |
| R22 **[C]** | PASS (weak) | The light is not flat. Keys and shadows change per shot: S06 vignette 0.38, S11 orange key, S15 candle pool. DOF is weak (see L8). |

## Extra rows: owner items in this slice

| ID | PASS/FAIL | evidence |
|---|---|---|
| Must-have 3: sets and bodies **[C]** | **FAIL** | **8 full-body frames,** measured from the top of the head fill, with H = head width.<br>**Torso** (chin at 0.83 H → leg junction) is 1.05-1.20 H. That is close.<br>**Legs to the feet:**<br>- f60: 1.41<br>- f620: 1.49<br>- f760: 1.45<br>- f900: 1.33<br>- f1120: 1.33<br>- f1540: 1.50<br>- f1600: 1.55<br>- f1740: 1.34<br>The target is 1.1-1.3, and rule 310 caps legs at ≤ 1.40. Five of 8 break the cap.<br>**Total height** is 3.32-3.55 H against a target of 2.9-3.35. 6 of 8 are over it.<br>**Arms are straight sticks:** f60 raised arm, f620, f1120 and f1740 hanging arms. Rick's are curved noodles (#10 f600, #14 f1000).<br>**What matches:** mittens are dark round balls about 8-10 % H, there are no fingers, the ink is not black, and the outline is asymmetric. |
| Ink, rule 308 **[C]** | **FAIL** | **Ink-ring median RGB:** f60 (45,0,30), f470 (50,2,50), f1600 (49,0,30), f1740 (43,1,30). The HSV saturation of all four is 0.96-1.00.<br>**Worst shots:**<br>- S11 f1180/f1196: (135,29,2), bright orange-red.<br>- S06 f540: (136,71,64).<br>- S08 f700/f760: (65,6,1), dark red.<br>Rule 308 needs RGB (40-75, 20-55, 40-65) with saturation ≤ 0.5. Rick is (72,53,61) and (46,28,54).<br>None of it is black. It is plum or maroon, but far too saturated, and the green channel is about 0. |
| Wampanoag / Nauset respect | PASS | **Nauset man** (S10 f1060, 1104, 1120, 1135): dark hair, a plain orange-brown tunic with a strap, and a bow on his back. He has the same bean build as the Pilgrims. There are no feathers, headdress, war paint or caricature, and his wary face fits the line.<br>**Wampanoag figure** in S09 f948-1002: same build, plain tunic, only partly in frame.<br>**S11 1141-1252** shows a Pilgrim firing back. Arrows appear only stuck in the barricade, never in a native character's hands as a threat pose. |
| Pilgrims generic, no logos, uniforms or likenesses | PASS | Hats, collars and buttons only. The shop sign reads the generic "PRINTS & POSTERS" (f1764-1782). No brand marks were seen in any of the 303 samples. |
| No black boxes or rectangles **[C]** | **FAIL** | **S19 payoff, 1782-1812:** a flat near-black horizontal band under the bulb strip. It takes 5.9-6.8 % of the frame as a solid dark blob, against rule 317's ≤ 3 %.<br>**S15, 1446-1482:** a near-black wedge at the bottom right (6-7.9 % blob).<br>**S02/S04 Mayflower hull, 126-204 and 282-336:** an untextured near-black silhouette (3-5.6 %).<br>**S14 f1416-1434:** a floating flat dark-brown stepped block at the right edge, plus flat untextured posts.<br>**S16 1518-1560 wharf posts and S01 f102-114 dock posts:** flat dark-maroon rectangles with no texture or ink. |
| Set paint detail, rule 307 (Laplacian ≥ 75) | FAIL | **Median Laplacian per frame:**<br>- Passing: S01 f60 124, S06 f540 122, S07 f620 117, S09 f900 83, S17 f1680 95.<br>- Failing: S05 f470 45 (0 % of patches ≥ 75), S10 f1104 60, S11 f1180/f1196 22-27, S13 f1370 16, S14 f1428 48, S15 f1460 39, S18 f1730/f1740 26.<br>Set-edge lines are thin, about 2-4 px, which is fine. The S01/S17/S18 dune card reads as a pixelated noise texture rather than painted marks (f80). |

Must-haves 1 (scene time) and 2 (music bed) are scored by the shots and audio slices.

## Other defects in this slice

- **Plan vs picture: crowds and props in script.md are not on screen.**
  - S01 0-114 shows no tourists and no route sign; a lone tourist face pops in at f102-114.
  - S07 576-662 has one Pilgrim, not "a line of Pilgrims with a spyglass".
  - S17 1567-1712 has no gasping townsfolk.
  - S18 1702-1758 has no tourists.
  - The S09 "CORN HILL sign" is a blank T-post (f918-1008).
- **Hair blocks:** the S01/S18 Pilgrim's hair fringe is square notches under the hat brim (f80). It does not read as drawn hair.
- **Feet:** legs end in bare stick tips with no dark foot shape (f60, f620, f1600). Rick's feet are about 15 % H (#10 f600).
- **Head ring sides:** the thick side is screen-left in all 10 measured heads. That fits the right-side key in the exteriors (shadows fall to the lower left at f900 and f1600). I could not confirm it follows the light in S06 and S11.
- **Clouds:** the sky cloud cards have heavy blue-grey outlines (f0-90, f1740), thicker than any set line in Rick.

## Closeness to Rick

**Overall: about 55 %.**
- **Close:** characters (head discs, ink ring asymmetry, faces, mittens, torso).
- **Far:** sets (sparse, plainly CG, little paint) and framing (small medium-shot heads, one frontal row).

**The three biggest visual gaps:**

1. **Sparse, unpainted sets.**
   - Ours: S09 f900, S10 f1044, S13 f1370 (Laplacian 16), S11 f1196 (Laplacian 27).
   - Rick: #14 f841-864 (gate street with 30+ props) and #10 f1153-1176 (wallpaper, rug, curtains, window crowd).
2. **Body build and limbs.** Our characters have straight stick arms, legs of 1.33-1.57 H and no feet.
   - Ours: f60, f620, f1600, f1740.
   - Rick: #10 f600 (curved noodle arms, shorter legs, dark feet) and #14 f1000.
3. **Ink and atmosphere.** The ink is saturated, the backgrounds stay sharp, and there are flat black CG areas.
   - Ours: S11 f1196 ink (135,29,2), f1806 black band, f150 black hull, f1600 sharp background.
   - Rick: #10 f1450 and f900 (dull plum ink, heavy background blur, painted lit interior) and #14 f1000 (night tint on ink and head).

Medium-shot framing (C3/R07: ours f620 19 % W against Rick #10 f600 about 34 % W) is the next gap after these three.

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
| L5 | FAIL [C] |
| L6 | PASS |
| L7 | PASS |
| L8 | PASS (weak) |
| L9 | FAIL |
| P2 | PASS |
| P3 | FAIL [C] |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL [C] |
| R19 | PASS |
| R20 | FAIL [C] |
| R21 | FAIL [C] |
| R22 | PASS (weak) |
| Must-have 3 | FAIL [C] |
| Ink 308 | FAIL [C] |
| Native respect | PASS |
| Generic / no logos | PASS |
| No black boxes | FAIL [C] |
| Paint 307 | FAIL |

**Count:**
- Scorecard items: 23 scored, 15 PASS, 8 FAIL (5 of them critical).
- Extra rows: 6 scored, 2 PASS, 4 FAIL (3 of them critical).
- Total: 29 rows, 17 PASS, 12 FAIL, 8 critical.
