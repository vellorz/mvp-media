# dc16j VISUAL verifier report (fix round 3)

Video: /root/dc/out/dc16j/dc16j_2k.mp4. I checked the sha256 (fa711634...133b): 1440x2560, 2087 frames.
- Every number is my own measurement on graded 2K frames unless it is labelled "rig" (BODY336, rule 336b).
- Raw render frames come from /root/dc/render/dc16m3 and are used only to tell a render fault from a post fault.
- Body unit = head WIDTH (H).

## Method
- **Whole video:** all 348 f6j frames viewed as 15 contact sheets.
- **2K frames extracted:**
  - S02: 90-160.
  - S04: 296-410 every 6, plus every frame 322-336.
  - S18: 1650, 1668-1688 (mostly every 2 frames), 1692, 1700, 1720.
  - Others: 40 192 198 204 246 270 282 353 906 942 1060 1100 1116 1124 1150 1158 1290 1320 1338 1350 1362 1380 1392-1434 1541 1590 1740 1770 1806 1809 1830 1866 1896-1956 1980 1992 1998 2004 2086.
- **Probes:**
  - Skin: facebox15 probe every 3rd frame, plus direct face patches.
  - Ink: blackhat line pixels every 12th frame.
  - Camera: Farneback optical flow on every frame of the small copy.
  - Captions against faces: an automatic probe, with every hit checked by eye.
  - Head-ring outline widths.

## dc16g VISUAL FAILs re-checked

| dc16g FAIL | dc16j status | Evidence |
|---|---|---|
| R336b legs median (CRITICAL) | **NOT FIXED** (known, named by the builder) | BODY336_frames.txt is unchanged (Nov 24 06:37): MEDIAN torso 0.96 H, **legs 1.14 H < 1.15**, RESULT_336B FAIL. Excluding S19/S20 and dresses it is also 1.14 H (n=11). |
| Must-have 3 (CRITICAL) | **NOT FIXED** (only the legs median) | Arms, mittens, no fingers and ink all pass (below). |
| S04 sack objects (CRITICAL) | **FIXED** | f320: the sack has a gathered neck and a "U.S. MAIL" label, and stands on the floor beside the mailman. f338/f356: the heap is flat envelope cards with red seals, with no boulder, no cloud puffs and no dust. The mailman holds a small brown mail case f302-f329 (2K crops s04z/s04seq). |
| R350 S14 insert arm (minor) | **NOT FIXED** for the curve; the shading is FIXED | f1392-1434: the mitten is now a flat plum ink blob, unlit with no banding. The arm is a flat plum band, but its two edges are straight and parallel the whole way into the frame edge (f1416 2K crop). There is no noodle bow. |
| Ink 308 numeric box (minor) | NOT FIXED | Line saturation median is 0.46-0.62 by shot (box ≤ 0.5). |
| Outline thick side (minor) | NOT FIXED / borderline | f246 clerk head ring at 1080 scale: thin side 7.5-12.8, thick side 14.2-16.5 (ratio about 1.3-1.9). |
| Skin S16 (minor) | NOT FIXED (not re-rendered) | Probe B/R 0.795 / 0.815. f1541 patch 0.827. |
| S07 quill parked (minor) | Known, cutaway | f630-666: it is the feather card now, but parked. |
| S18 proclamation upright (minor) | **FIXED** | See S18 below. |
| S16 leaves over face (minor) | NOT FIXED (not re-rendered) | f1590: orange leaves across the mailman's cheek and mouth. |
| S19 goatee, blank head, orange pile (minor) | **PARTLY FIXED** | Goatee replaced by a chevron mustache (f1740). The foreground is now a chair back (f1740-1866), not the orange pile. greyA still shows a blank back-of-head card at f1806. |
| S11 lilac rim (minor) | NOT FIXED (S11 re-rendered) | f1158 crop x850-1440, y1600-2050: **3,387** lilac px, median (190,182,215). dc16g was 1,398. |
| kepi3d hat (minor) | NOT FIXED | Mailman f320/f1541; S19 soldiers. |
| R345 groups (minor) | IMPROVED / remains | S20: kidT fully visible f1928-1956 and half behind dadT at f1916. |
| Frame-edge cuts (minor) | NOT FIXED | S03 reach arm exits the left edge f192. The S12 clerk is off frame 1272-1308 (lamp and pie only; S12 was re-rendered). The S21 boy is cut by the left edge f1998-2004. |
| Poster lamp at the frame corner (minor) | **FIXED** | f2086: the lamp stands on the sideboard below the poster frame. The poster is whole, with border, title and USA. |
| S02 cloud-puff basket (minor) | **PARTLY FIXED** | See S02 below. |

## EYEPASS eye16g N1-N10

| # | Status | Evidence |
|---|---|---|
| N1 S02 basket top flips | **FIXED** (no flip) | The top is the same in f90, 102, 108, 114, 120, 126, 135, 140 and 150. **New minor:** the top is a flat, solid brown disc level with the rim. The balls sit on that surface with contact shadows and are never hidden by the front rim (f126-150), so the bin reads as a closed drum or stool with paper on it, not papers inside a bin. |
| N2 S02 cloud-puff letters | **FIXED** | f114-150: faceted white crumpled-paper balls with outlines, two to three of them, and they stay put. At f120 one is still a half-open flat sheet. |
| N3 S04 boulder + cloud mail | **FIXED** | See the table above. |
| N4 inkwell quill a stick with a flag | **FIXED** | Feather card in the inkwell: S02 f90, S11 f1060/1116/1150, S01/S10/S13 inkwells, S18 f1668. |
| N5 S07 "wrote" | Known cutaway | Not re-litigated. |
| N6 S18 stamp sideways | **FIXED** | f1668: stamp on the pad, face down. Wind-up f1674-1676 (off frame). f1678: descending, about 15 deg tilt. **f1680: face down, red face on the flat proclamation**, which lies on a dark leather blotter pad. f1681-1686: impact burst. The red circled YES imprint appears under the stamp face from f1682-1683 and reads clearly at f1686-1700 after the lift. The free (left) arm hangs (f1672, f1688). The stamp arm bows. |
| N7 S19 foreground, goatee, egg turkey | **FIXED** except the blank head (minor) | f1740: the turkey has drumsticks with white frills and a platter with green and red garnish, and reads as a roast turkey. Minor: the crease line reads a little like a frown face. |
| N8 S20 crescent / striped stick | Crescent **FIXED** | f1916: momT holds nothing. The clap dashes at f1928 are known (round-8 clap fx). |
| N9 writing fist cut flat | **FIXED** | f40, f906, f942, f1350, f1380 2K crops: the fist is a full round disc above the sheet, and only the nib touches the paper. |
| N10 S12 pie steam puff | Known | f1290-1308. |

## S04 detail (f296-410)
- **PASS:**
  - The mail heap is envelopes only, with no paper-block mounds, puffs or dust (f338-410).
  - The sack has a neck and a U.S. MAIL label (f320, f338, f356, and the S03 dressing at f282).
  - The mailman's held case reads as a small brown mail case with an envelope (f302-f329).
- **New minor, continuity pop:** the held mail case is in the right mitten at f329 and gone at f330. In that same frame a larger envelope pile appears behind his legs. There is no dumping motion between the two frames (every frame 322-336 checked; the camera flow is steady at 16-17 luma diff per frame, so this is not a cut).
- **Minor:**
  - The sack neck is a flared open cone with a white interior, and I see no tie at 2K (f320 zoom). It reads like a jug mouth; the label rescues it.
  - At f338 an envelope lies over his left foot: the paper is on top of the foot, with no pass-through.

## Rule 336b spot-checks
- I accept the rig numbers: torso median 0.96 H, legs 1.14 H.
- The S04 mailman (rig 0.94 / 1.12 H) and the S03 clerk (0.95 / 1.17 H) are unchanged by the re-render. The frames look the same as dc16g, where my spot-checks agreed within ±0.07 H.
- S19/S20 (pitched) are judged separately: S20 kidT legs 0.88 H.

## Other checks
- **Skin (335a), G/R / B/R:**
  - The probe passes in 16 of 18 shots: S01 0.917/0.845, S02 0.926/0.854, S03 0.953/0.870, S04 0.948/0.865, S10 0.917/0.835, S11 0.921/0.850, S12 0.908/0.833, S18 0.917/0.843, S19 0.924/0.853, S20 0.903/0.837, S21 0.909/0.839.
  - **S13 FAILS (new regression, minor):** probe 0.904/0.820 (box) and 0.903/0.815. Direct face patches at f1320/1338/1350/1362/1380 are all B/R **0.812-0.815** (floor 0.82). dc16g S13 was 0.848.
  - The S13 grade params are identical to dc16g. The raw render S13 f1350 face is 0.883/0.776, so the warmer face comes from the render; it is post-fixable.
  - S16 fails as before.
- **Ink:**
  - Median line colour is plum or maroon in every shot (e.g. S04 44,22,35; S14 50,23,31; S18 53,22,31).
  - Clear violet is 0.0-1.7 % per shot (S15 1.7 %).
  - Sat-violet in S20 (5.8 %) and S21 (7.4 %) is grandT's dress and the poster.
  - Not black, not violet: PASS.
- **Arms:** the writing and stamp arms visibly bow (S01 f40, S10 f906/942, S13 f1380, S18 f1680/1688), and the S03 reach arm bows (f192). The only straight arm is the S14 insert (minor).
- **Mittens:** round mittens with no fingers on every figure checked. The S14 mitten is a flat ink blob.
- **R344 captions vs faces:**
  - The probe flagged 73 frame hits. Every candidate checked by eye (f172, 222, 284, 350, 388, 2000, and the S05 run 422-492 on the contact sheets) shows the caption on the chest, below the chin or over the wall.
  - No caption covers eyes or mouth. PASS.
- **Camera:**
  - The camera is moving on **99.5 %** of frames (optical-flow median > 0.02 px at 270 px wide). The longest still run is 3 frames (f412).
  - Spikes are only at the S11 whip-pan, at dissolve tails (S12 1235, S17 1604-1606, S20 1978-1980), and from hand or character motion (S14, S04).
  - Shots: 19 % under 2 s, 24 % over 4 s, median 3.17 s. Dissolves are all 7 f; S04/05, S06/07, S13/14 and S14/15 are cuts.
- **R367/367c shadows:** no doubled or overlapping pairs. The S04 counter splits the pair, and S19/S20 figures stand behind tables. There are no card, limb or stamp silhouettes on desks or walls: S01 f40, S10 f906/942, S13 f1380, S18 f1668-1700 (the stamp casts nothing on the pad), S04 f320-356. PASS.
- **R376 structures:** S02 bin, S04 counter and crate, S18 desk, blotter pad, inkwell and calendar, and S19/S20 tables are all planted, with no float or tilt. PASS.
- **R329 / R332:**
  - All 8 parts are present on f246 clerk, f320 mailman, f1740 soldier and f1916 dadT.
  - At least 18 distinct faces, including smug f72, skeptical f198, laugh f240, shock f282, grit f396, angry f438, wink f648, squint-grin f816, cry-laugh f1920 and wink f2004. PASS.
- **Hair, facial hair:** library sets. The S19 greyA chevron mustache is a library type. PASS.
- **Poster:** whole, with border, WASHINGTON, D.C. title and USA bottom text, f2046-2086. PASS.

## Table (criticals first)

| ID | PASS/FAIL | Evidence |
|---|---|---|
| R336b body medians (rig) | FAIL (CRITICAL, render; known) | Rig legs median 1.14 H < 1.15 (also 1.14 without S19/S20 and dresses). Torso 0.96 passes |
| Must-have 3 (sets and bodies) | FAIL (CRITICAL) | Only the R336b legs median fails. Curved arms, mittens, no fingers, plum ink, ≤ 1.7 % violet all pass |
| 375 S04 sack and heap | PASS | Envelope-only heap f338-410. Labelled sack f320/338/356. Mail case f302-329 |
| 375/Q5 S18 stamp | PASS | Face-down contact on the flat proclamation f1680-1684. YES imprint from f1682. Free arm hangs f1672/1688 |
| S02 bin z-fight (N1) | PASS | Top identical f90-150 |
| S02 paper balls (N2) | PASS | Crumpled balls stay f114-150 |
| S02 bin reads as a closed drum | FAIL (minor, render) | Solid flat top. Balls sit on it, never hidden by the rim (f126-150) |
| S19/S20 turkey (N7) | PASS | Frilled drumsticks and garnish platter f1740, f1916 |
| S20 mom plate (N8) | PASS | Empty hands f1916 |
| Writing fist lift (N9) | PASS | Round fists clear the page f40/906/942/1350/1380 |
| Inkwell quills (N4) | PASS | Feather card in every inkwell |
| S14 mitten | PASS | Flat unlit plum blob, no banding f1392-1434 |
| R350 S14 insert arm | FAIL (minor, render) | Straight parallel-edged band, no bow, f1416 |
| R350 noodle arms elsewhere | PASS | Visible bows S01/S03/S10/S13/S18 |
| S04 mail case pop | FAIL (minor, render; new) | Case in the mitten f329, gone f330 while the envelope pile pops in |
| S04 sack neck/tie | FAIL (minor, render) | Flared open neck, no visible tie (f320 zoom) |
| Skin 335a S13 | FAIL (minor, render origin; new regression) | Face B/R 0.812-0.815 f1320-1380 (dc16g 0.848). Raw 0.776 |
| Skin 335a S16 | FAIL (minor; carried) | B/R 0.795-0.827 |
| Skin 335a, other 16 shots | PASS | G/R 0.903-0.953, B/R 0.833-0.870 |
| Ink colour | PASS | Plum/maroon medians, clear violet ≤ 1.7 % |
| Ink 308 numeric box | FAIL (minor, post) | Sat 0.46-0.62 |
| Outline weight | FAIL (minor) | Thick side 14.2-16.5 at 1080, thin 7.5-12.8 (f246) |
| R344 captions vs faces | PASS | No caption on eyes or mouth; every probe hit checked |
| Camera smoothness | PASS | 99.5 % moving, longest still 3 f, no unexplained spikes |
| R367 / R367c shadows | PASS | No overlapping pairs, no card shadows |
| R376 structures planted | PASS | Bin, counter, desk, pad and tables seated |
| R329 parts / R332 faces | PASS | 8 parts; ≥ 18 faces |
| R333/334 hair, facial hair | PASS | Library; chevron mustache |
| R333 hats (kepi3d) | FAIL (minor, carried) | Mailman, soldiers |
| S19 greyA blank back-of-head | FAIL (minor, carried) | f1806 |
| S11 lilac rim | FAIL (minor; worse count) | 3,387 px f1158 (dc16g 1,398) |
| S16 leaves over face | FAIL (minor, carried) | f1590 |
| Frame-edge cuts / groups | FAIL (minor, carried) | S03 f192, S12 1272-1308, S21 f1998-2004; kidT f1916 |
| Poster visibility | PASS | Whole, lamp clear of the frame f2086 |

Count: 34 rows. 19 PASS, 15 FAIL: 2 CRITICAL (R336b legs median, Must-have 3; both the known 0.01 H rig miss) and 13 minor.

VERDICT: FAIL on the known R336b legs median only. All three dc16g visual criticals in the re-rendered shots are fixed, and there are no new criticals.

New minors from this round:
- S04 mail case vanishes f329 to f330.
- S13 skin B/R 0.815.
- S02 bin reads as a closed drum.
- S11 lilac rim count up.
