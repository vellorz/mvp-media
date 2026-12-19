# dc16f VISUAL verifier report

Video: /root/dc/out/dc16f/dc16f_2k.mp4 (sha256 913154c5...ce88 checked, 1440x2560, 2087 f). Every number below comes from my own measurements on the graded 2K frames, or from frames I looked at. For before/after I decoded the same frames from /root/dc/out/dc16/dc16_2k.mp4. I used no builder probe as evidence. Body unit is head WIDTH (H). Outline widths are scaled to 1080 wide.

## Method
- **Whole video:** all 348 f6f frames viewed as 15 contact sheets.
- **2K frames extracted:** 186-216 (every 6), 234 270 312 348 380 400 405 408 410 411 456 612 618 690 1100 1110 1134 1154 1158 1164 1170 1530 1540 1560 1584 1590 1734 1776 1800 1806 1830 1860 1884 1896 1912 1920 1940 1956 1974 1980 1992 2004 2040 2064 2086. For dc16: 198 234 270 312 1584 1734 1776 1806 1860 1920.
- **Arms:** traced the arm centre line at 2K (dark runs 20-45 px thick, inside a band of ±25 px around the chord). I fit a quadratic and report sagitta / chord.
- **Bodies:**
  - H = widest head row including the outline (automatic row scan).
  - Torso = bottom of the head outline to the hem/crotch at the body centre (middle of the hem outline).
  - Legs = hem to the lowest sole pixel.
  - Read from column scans plus grid overlays. Reading error is about ±0.04 H. My split point puts the hem about 0.05-0.1 H lower than the dc16 verifier did, so I also give torso+legs (head bottom to sole), which does not depend on the split.
- **Ink:** blackhat(31) > 60 and luma < 90 line pixels over the whole frame, every 12th frame, both videos, by shot. "Clear violet" = hue 250-285, S > 0.3 and B-R >= 12. "Sat violet" = B > 1.3R, S > 0.5 and B > 50. Near-black = max < 30.
- **Skin, probe (a):** centre 30 % of each facebox (bridge16/facebox15.json, identical to the frozen copy), lum > 140, every 3rd frame.
- **Skin, probe (b):** pixels with S < 0.4 and max > 153 within 0.7 r of the box.
- **Skin, direct cheek patches:** used for S16, where the boxes are stale.

## Previous dc16 FAILs re-checked

| dc16 FAIL | dc16f status | Evidence |
|---|---|---|
| R336 body medians (CRITICAL) | **NOT FIXED** (improved in S19/S20) | dc16f readings, torso / legs in H: S03 f234 0.99/1.07 (H 371); S04 mailman f312 0.73/0.98 (H 412); S16 soldier f1584 0.84/1.37 (H 146); S19 soldier f1734 0.85/1.15 (H 444), f1776 0.88/1.20 (H 432), f1806 0.82/0.99 (H 431), f1860 0.78/0.93 (H 410); S20 dadT f1920 0.80/0.90 (H 493), f1956 0.82/0.94 (H 500). **Medians: torso 0.82 H (floor 0.90), legs 0.99 H (floor 1.15). Both FAIL.** Even adding the ~0.1 H the other split would give, legs stay under 1.15. Head bottom to sole, dc16 to dc16f: f1860 1.49 to 1.71 H; f1920 1.57 to 1.70 H. The milder S19/S20 angle gained 8-15 %, which is not enough. Per-character band: f1920 legs 0.90 FAIL (< 0.93); f1860 0.93 at the floor; f1956 0.94. |
| R350 straight S03 pointing arm (CRITICAL) | **NOT FIXED** (improved) | lean_reach replaces point_out, but the reaching arm still reads straight. Sagitta / chord: f192 3.3 % (10.4/311 px), f198 3.1 % (9.7/319), f204 3.2 % (10.6/335). dc16 was 1.5 %. Floor 6 % "in every pose". Other extended arms do curve: f456 clerk, f612 editor arms out, f1800 soldier (2K crops). |
| 354b(c) S16 box shadow (CRITICAL) | **NOT FIXED, and a new glitch** | f1584 ground under the soldier is still a band with straight edges, rows y 1715-1740 and x about 590-910 (about 320 px wide; the stance is about 100 px). Mean luma 56-68 against 75-88 for the cobbles around it (dc16: 51-64). It is only 3-5 luma lighter. The top and bottom edges are abrupt: luma 79 to 56 at y 1710-1715, and 58 to 82 at y 1740-1745. **New:** the band is now grainy, dithered speckle. Mean abs Laplacian is 67.5 in the band against 35.7 above it and 29.8 below it; dc16 was 37.6, with no speckle. The same speckle sits under the townswoman (f1560 crop, x 380-580, y 1600-1660). It reads as a noisy dark rectangle, not a contact blob. |
| Must-have 3: sets and bodies (CRITICAL) | **NOT FIXED** | R336 medians fail, one straight arm, and the S16 band. Ink colour passes (see below). |
| presD lilac rim, S11 (minor) | NOT FIXED (S11 not re-rendered) | f1154/1158/1164/1170: 5.5-7.8 k lilac pixels per frame, median (176-187, 168-178, 198-209), hue about 262. 2K crop f1158 x850-1450, y1600-2050. |
| Outline thick side (minor) | NOT FIXED | Head-ring scans in dc16f: thick 18.8-27 and thin 7.5-13.5 (f234, 1734, 1776, 1806, 1920). The ratio is about 2 (good); the thick side is still over Rick's 13-16. |
| R345 groups / tangents (minor) | NOT FIXED | S20 f1896-1912: dadT's head covers most of kidT's face (2K crop x700-1440, y500-1240). S04 and S09 ratios unchanged. |
| Frame-edge cuts (minor) | NOT FIXED | S12 clerk absent during his beat (f1272-1308). S21 boy half off the left edge (f1998-2004). The S03 reach mitten touches the left edge (f192-204, mitten x about 20-45). |
| Ink 308 numeric box (minor, post) | NOT FIXED (violet fixed) | Line saturation median 0.46-0.65 (box asks <= 0.5). G < 21 on 18-59 % of line pixels (dc16: 21-71 %). |
| kepi3d hat not on 333a/b/c lists (minor) | NOT FIXED | cast.json mailman "hat3d": "kepi3d". Soldiers also wear kepis (S04, S16, S19). 333c's approved hats are bowler3d, tophat3d, cowboy3d, flatcap3d, trucker and beanie3d (333b). |
| S16 leaves crossing the soldier's face (other defect) | NOT FIXED | f1560: 6 or more orange leaves on the cheek and mouth. |

## Ink after the post cap (both videos, same probe)

| Shot | dc16f median RGB | sat | clear violet % (dc16) | sat violet % (dc16) | near-black % |
|---|---|---|---|---|---|
| S02 | 60,24,32 | 0.57 | 0.2 (2.0) | 0.2 (1.5) | 3.2 |
| S04 | 44,22,35 | 0.53 | 0.3 (3.7) | 0.2 (3.0) | 2.3 |
| S05 | 42,23,40 | 0.50 | 0.2 (3.9) | 0.3 (3.1) | 2.1 |
| S12 | 37,20,28 | 0.53 | 0.2 (3.0) | 0.0 (0.3) | 19.0 (15.3) |
| S15 | 37,23,40 | 0.46 | 1.7 (20.2) | 1.0 (13.3) | 11.4 |
| S16 | 58,25,27 | 0.61 | 0.2 (1.5) | 0.1 (0.4) | 1.0 |
| S19 | 49,22,33 | 0.57 | 0.8 (2.2) | 0.3 (1.2) | 8.8 |
| S20 | 43,22,41 | 0.52 | 0.3 (5.0) | 6.0 (10.1) | 3.1 |
| S21 | 53,46,38 | 0.55 | 0.2 (2.5) | 7.4 (8.8) | 5.3 |

- Clear violet is now 0.0-1.7 % in every shot; it was up to 20 %.
- Median hue is 276-291 (plum) or about 24 (maroon, S02/S16/S17).
- The S20 and S21 saturated-violet pixels are grandT's purple dress and the poster's blue sky, not ink.
- No visible banding or colour shift from the cap: the S15 NOV header is still navy, and the S12 desk is unchanged (2K f1470 and f1300 compared with dc16).
- Ink must-have: **PASS** (plum, not black, not violet).

## Skin (rule 355 window: G/R 0.92 ±0.04, B/R 0.86 ±0.04)

- 17 of 18 cast shots are inside the window on probes a and b. The numbers match dc16:
  - S03 0.953/0.870 and 0.935/0.852.
  - S04 0.948/0.865.
  - S19 0.918/0.841.
  - S20 0.907/0.839.
  - S21 0.909/0.839.
- S09 and S13 sit at the edge on one probe, as before.
- **S16:** box probe 0.906/0.796 (FAIL). Direct cheek patches:
  - Soldier: f1584 0.945/0.831 (pass); f1560 0.964/0.854 (G/R edge).
  - **Townswoman, now on camera:** f1560 cheek (x420-500, y1320-1345) 0.913/**0.799**, and f1540 0.925/0.819. Her face is yellower than the window (B/R 0.82 floor; 335a warm target 0.83 ±0.03).

## Changed shots, regressions scan
- **S03:** lean_reach reads clearly; the clerk's whole body is in frame except the mitten at the edge. The arm is still near-straight (above). Caption "each state" sits on the torso, not the face (f198).
- **S04:** the double take (f400-410) snaps back to the stern face at 411 on the cut. No glitch. The body tilt in 400-410 reads as a startle, and the hands are whole.
- **S16:**
  - The townswoman's startle_recoil (f1530: arms up, shock lines) reads well. Her hair is ponytail with bangs (approved).
  - Regressions: the speckled ground band, and her skin B/R 0.80.
- **S19:** heads in depth are fine. The milder angle is visible (feet are now lower in frame), but the legs are still short (f1806 0.99, f1860 0.93 H).
- **S20:**
  - grandT and momT moved left; both are whole in frame (f1896-1974).
  - dadT's stubble is now dots (stubbledots, approved in 333b; f1920, f1956).
  - kidT's face is mostly hidden behind dadT (f1896-1912).
- **S21 / last frames:**
  - The poster is whole, with its border and the "U S A" bottom text, at f2040-2086.
  - At f2086, the lamp chimney (2K x about 180-260, y 1610 and down) overlaps the lower-left corner of the poster frame (frame edge about x 240). It covers the frame only, not the art.
  - The lamp globe has no ink outline (style).
  - The boy is half cut at the left edge (f2004).
- **Faces (332):** at least 16 distinct library faces seen on screen: smug f72, skeptical f150, sigh f60, panic f396, groan f402, angry f438, wink_grin f648, content f702, manic_grin f846, grit f954, side_eye f1020, worried f1326, look_up/stunned f1530, laugh f1734, open_smile f1770, cry_laugh f1920. Editor has 6 or more and clerk 6 or more. cast.json union is 22. PASS.
- **Hair and facial hair (333):** facial hair is chevron, curled, toothbrush, king, pencil, walrus, goatee, droop and stubbledots. Hair is bun, ponytail, bangs, messy/spiky, bowl and sidepart. None is banned. PASS.
- **R329 (all parts present):** head, torso, two arms, two mittens, two legs and feet on every full-body figure (f234 312 1530 1560 1584 1734 1806 1860 1920 1956). PASS.
- **R367 (overlapping shadows):** I found no frame with two characters' feet within one head width on open floor:
  - S16: the pair is 210-260 px apart with H 146-150 (f1530, f1560, f1584).
  - S04 is split by the counter.
  - S19 and S20 stand or sit behind tables.
  - PASS (no qualifying pairs). The S16 single-character bands are graded under 354b(c).

## Table

| ID | PASS/FAIL | Evidence |
|---|---|---|
| R336 body medians | FAIL (CRITICAL, render) | Median torso 0.82 H, legs 0.99 H, n=9; f1920 legs 0.90 out of band |
| R350 noodle arms | FAIL (CRITICAL, render) | S03 lean_reach sagitta 3.1-3.3 % (f192/198/204) against 6 %; mittens and no fingers pass |
| 354b(c) box shadows | FAIL (CRITICAL, render) | S16 f1584: 320x25 px straight-edged band, luma 56-68 against 75-88; new speckle (Laplacian 67.5 against 35.7) |
| Must-have 3 (sets and bodies) | FAIL (CRITICAL) | Rows above. Ink passes |
| Ink colour (plum, not black, not violet) | PASS | Clear violet <= 1.7 % in all shots; hue 276-291 or about 24 |
| Ink 308 numeric box | FAIL (minor, post) | Sat 0.46-0.65; G < 21 on 18-59 % |
| presD lilac rim | FAIL (minor, render) | 5.5-7.8 k px (183,174,207), f1154-1170 |
| Outline weight | FAIL (minor) | Thick 19-27 / thin 7.5-13.5 at 1080; ratio about 2 |
| Skin 335a/355 | FAIL (minor, render) | 17/18 shots pass; S16 townswoman cheek B/R 0.799 (f1560), 0.819 (f1540) |
| R329 parts | PASS | 8 parts on every full-body figure (frames above) |
| R332 faces (14+, 4 per featured) | PASS | 16 or more on screen; 22 in the library union |
| R333/334 hair, facial hair | PASS | All approved; stubbledots f1920 |
| R333 hats | FAIL (minor) | kepi3d is not on the approved lists |
| R353 head angles | PASS | S20 turns f1896 to f1920 to f1956; S03 f186 3/4 to f216 front |
| 354b(a)(b)(d) | PASS | No see-through arms, clipped mittens or buried feet (f198 234 400-411 1158 1584 1734 1806 1920) |
| R367 overlapping shadows | PASS (no qualifying pairs) | S16 pair 1.4 H or more apart; groups behind counters or tables |
| R345 groups / tangents | FAIL (minor) | kidT's face hidden by dadT f1896-1912 |
| Frame-edge cuts | FAIL (minor) | S12 clerk absent 1272-1308; S21 boy half cut 1998-2004 |
| Poster visibility | PASS with minor | Whole, with border and USA text, f2040-2086; lamp chimney overlaps the frame corner at f2086 |
| Rendering glitches | FAIL (CRITICAL, render) | S16 speckled shadow (counted in 354b(c)); leaves over the soldier's face f1560 (minor) |

Count: 20 rows. 8 PASS, 4 CRITICAL FAIL (R336, R350, 354b(c) with speckle, MH3), 8 minor FAIL.

VERDICT: FAIL

**Criticals, all render-level (none is post-level):**
- R336 leg/torso medians, 0.99 / 0.82 H, from S19/S20 and the S04 high camera.
- R350 S03 lean_reach arm at 3.2 % sagitta.
- 354b(c) S16 ground band, still a rectangle and now speckled.
- Must-have 3.

**Minors:**
- Post: ink 308 numeric box.
- Render:
  - presD lilac rim.
  - Thick outline.
  - S16 townswoman skin B/R 0.80.
  - kepi3d hat.
  - S20 kid hidden behind dadT.
  - Frame-edge cuts (S12, S21).
  - Lamp chimney over the poster frame corner f2086.
  - Leaves over the soldier's face f1560.
