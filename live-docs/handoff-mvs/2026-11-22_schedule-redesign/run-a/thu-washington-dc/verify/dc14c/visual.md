# dc14c VISUAL verifier report (Rick-style look on rendered frames)

Video: /root/dc/out/dc14c/dc14c_2k.mp4 (1440x2560). All numbers are from my own measurements on the graded 2K frames (cv2 decode of the mp4) or from frames I looked at. Unit for bodies = head WIDTH (H). Outline widths are scaled to 1080-wide. Builder probes were not used as evidence.

Spec read: COMMON.md and its addendum; RULES_CONSOLIDATED f8f2f8a (308, 329-336a, 341, 345, 346, 350, 353/353a, 354/354a/354b, 355); master guide top blocks and addenda v1.7-v1.24. The guide on disk is now **v1.24** (sha256 95963aba...), not the v1.22 that COMMON.md names. v1.23/v1.24 add only rig integrity (354b) and motion items, and I applied them. Rick comparison: video #10 frame 606, viewed only.

Method:
- All 348 f6c frames viewed as 15 contact sheets.
- 31 frames extracted at 2K and inspected as crops: 102 198 234 270 312 324 348 444 546 588 594 690 726 846 1044 1110 1140 1254 1374 1520 1560 1584 1674 1776 1806 1860 1896-1980/12 1920 1956 2000.
- Ink, two probes:
  - (a) Head ring: dark pixels (max<110) in the 0.75-1.15 r ring of every facebox, every 3rd frame, darkest 50 % kept.
  - (b) Line pixels: blackhat 31 px >60 and luma <90. "all" = the whole frame; "char" = faceboxes widened 0.6 w to each side and extended 3.3 w down. Every 12th frame. Dissolve overlaps were skipped.
- Skin, two probes:
  - (a) Median of the central 30 % patch of the facebox (lum >140), every 3rd frame.
  - (b) Pixels with r<0.7 of the box, S<0.4 and V>0.6, every 6th frame.
  - The two agree within 0.01.

## Ink per shot (graded frames)

| Shot | head-ring median RGB | B/R | char-line median RGB | B/R | violet % (hue 250-290, S>0.3) | near-black % (max<30) | sat median |
|---|---|---|---|---|---|---|---|
| S01 | 44,20,46 | 1.05 | 45,22,41 | 0.91 | 0.2 | 10.4 | 0.58 |
| S02 | 42,19,43 | 1.02 | 47,21,36 | 0.77 | 0.1 | 5.6 | 0.59 |
| S03 | 38,20,39 | 1.03 | 38,20,41 | 1.08 | 0.0 | 6.3 | 0.58 |
| S04 | 39,20,40 | 1.03 | 41,21,41 | 1.00 | 0.1 | 4.5 | 0.59 |
| S05 | 42,20,44 | 1.05 | 42,21,47 | 1.12 | 0.1 | 4.6 | 0.59 |
| S06 | 44,18,41 | 0.93 | 38,17,33 | 0.87 | 0.0 | 15.9 | 0.60 |
| S07 | 48,19,45 | 0.94 | 45,22,44 | 0.98 | 0.3 | 5.5 | 0.58 |
| S08 | 44,18,47 | 1.07 | 42,20,46 | 1.10 | 0.2 | 7.6 | 0.60 |
| S09 | 52,23,49 | 0.94 | 54,26,43 | 0.80 | 0.6 | 3.8 | 0.62 |
| S10 | 44,19,46 | 1.05 | 47,22,38 | 0.81 | 0.2 | 9.1 | 0.60 |
| S11 | 42,19,39 | 0.93 | 44,21,36 | 0.82 | 0.0 | 7.8 | 0.58 |
| S12 | 37,21,44 | 1.19 | 36,22,42 | 1.17 | 2.7 | 9.7 | 0.51 |
| S13 | 38,22,47 | 1.24 | 45,25,43 | 0.96 | 0.9 | 15.0 | 0.52 |
| S14 (no cast) | - | - | all lines 47,25,38 | 0.81 | 0.1 | 7.0 | 0.46 |
| S15 (no cast) | - | - | all lines 37,20,48 (navy calendar ink) | 1.30 | 0.6 | 11.3 | 0.60 |
| S16 | 44,18,46 | 1.05 | (box polluted by brick) | - | 0.3 | 5.3 | 0.69 |
| S17 (no cast) | - | - | all lines 51,31,33 | 0.65 | 0.1 | 4.6 | 0.50 |
| S18 | 44,19,42 | 0.95 | 45,21,36 | 0.80 | 0.0 | 7.2 | 0.58 |
| S19 | 41,18,43 | 1.05 | 41,18,39 | 0.95 | 0.7 | 11.1 | 0.61 |
| S20 | 46,19,39 | 0.85 | 43,20,46 | 1.07 | 0.2 | 4.7 | 0.61 |
| S21 | 41,19,35 | 0.85 | 38,19,39 | 1.03 | 0.5 | 11.7 | 0.58 |

Reading:
- The line ink is a dark plum to maroon everywhere: B/R is 0.77-1.24 on character lines and the hue sits between magenta and red.
- It is not black: medians have max 36-54, and near-black pixels are 4-16 % of line cores.
- It is not violet: at most 2.7-3.0 % (S12), under 1 % elsewhere.
- Against the rule 308 box (R 40-75, G 20-55, B 40-65, S <= 0.5):
  - Saturation is 0.51-0.62 in every cast shot.
  - G is 17-19 in S06, S08, S16, S18 and S19.
  - The character-line B is under 40 in S02 (36), S06 (33), S10 (38), S11 (36) and S18 (36).
  - Rick's references are (72,53,61) and (46,28,54), with S 0.26 and 0.48.

## Skin per shot (graded; rule 355 window G/R 0.92 +-0.04, B/R 0.86 +-0.04)

| Shot | probe a G/R, B/R | probe b median RGB, G/R, B/R | Result |
|---|---|---|---|
| S01 | 0.913, 0.787 | 254,230,199 / 0.906, 0.783 | FAIL B/R -0.08 |
| S02 | 0.936, 0.882 | 0.935, 0.879 | pass |
| S03 | 0.960, 0.911 | 0.952, 0.902 | FAIL B/R +0.04-0.05 |
| S04 | 0.953, 0.901 | 0.956, 0.900 | at the limit (B/R +0.040) |
| S05 | 0.949, 0.901 | 0.940, 0.900 | at the limit |
| S06 | 0.945, 0.803 | 0.941, 0.798 | FAIL B/R -0.06 |
| S07 | 0.925, 0.787 | 0.925, 0.789 | FAIL B/R -0.07 |
| S08 | 0.925, 0.799 | 0.921, 0.799 | FAIL B/R -0.06 |
| S09 | 0.949, 0.816 | 0.945, 0.813 | FAIL B/R -0.05 |
| S10 | 0.925, 0.787 | 0.913, 0.780 | FAIL B/R -0.08 |
| S11 | 0.921, 0.865 | 0.920, 0.864 | pass |
| S12 | 0.942, 0.942 | 226,211,213 / 0.934, 0.942 | FAIL B/R +0.08 (grey-pink) |
| S13 | 0.924, 0.920 | 0.915, 0.915 | FAIL B/R +0.06 |
| S16 | 0.935, 0.702 | 254,241,180 / 0.949, 0.709 | FAIL B/R -0.15 (yellow faces, e.g. f1584) |
| S18 | 0.913, 0.846 | 0.909, 0.838 | pass |
| S19 | 0.936, 0.813 | 0.931, 0.798 | FAIL B/R -0.05/-0.06 |
| S20 | 0.912, 0.831 | 0.924, 0.843 | pass |
| S21 | 0.899, 0.822 | 0.897, 0.819 | pass |

- 10 shots fail clearly and S03 fails narrowly: 11 of 18 cast shots.
- G/R passes everywhere: 0.897-0.960.
- The failures split two ways:
  - Warm/peach: S01, S06-S10, S16, S19, with B/R 0.71-0.81.
  - Cool/grey: S12, S13, with B/R 0.92-0.94.
- Even against the per-light keys of 335/335a (warm B/R 0.83 +-0.03), S01, S07, S10 (0.78-0.79) and S16 (0.71) still fail.
- I have no raw clips, so the "moved <= 0.04 against raw" half of 355 is unchecked.

## Bodies on rendered frames (rule 336 addendum, unit = head width H)

| Frame | Character | head px | torso H | visible legs H | Per-character band (torso 0.72-1.05, legs 0.93-1.31) |
|---|---|---|---|---|---|
| 198 | S03 clerk | 352 | 0.95 | 1.20 | pass |
| 270 | S03 clerk | 370 | 0.99 | 1.12 | pass |
| 312 | S04 mail carrier | 371 | 0.97 | 1.05 | pass |
| 1584 | S16 soldier | 148 | 1.07 | 1.19 | torso 1.07 > 1.05 FAIL |
| 1776 | S19 front soldier | 390 | 0.91 | 1.14 | pass |
| 1860 | S19 front soldier (crane down) | 360 | 0.78 | 0.74 | legs FAIL |
| 1920 | S20 kid | 440 | 0.75 | 0.83 | legs FAIL |
| 546 | S06 woman (dress) | 420 | neck to hem 1.86 | exempt | pass (dress band 1.6-2.2); A-line widest at hem |
| 690 | S08 woman (dress) | 355 | neck to hem 1.92 | exempt | pass |

- Video medians over the 7 full-body readings: torso **0.95** (floor 0.90, pass) and legs **1.12** (floor 1.15, **FAIL**).
- n is small and the shortfall is 0.03. The two leg failures come from high and low cameras (S19 crane, S20 high three-quarter).
- All eight parts are present on every full-body figure I inspected: head, torso, 2 arms, 2 mitten hands, 2 legs and feet.
- Arms are curved noodles, for example f198, f270, f546 and f1806. Hands are fingerless dark round mittens, comparable to Rick #10 f606.

## Outline weight (head ring, horizontal scan, scaled to 1080 wide)

12 large heads (f198 234 312 444 546 594 690 1254 1674 1920 1956 2000):
- Thin side: 6.0-10.5 px, median 9.0. 10 of 12 are inside Rick's 7-10.
- Thick side: 15.0-20.2 px, median 17.2. 9 of 12 are over Rick's 13-16.
- Thick/thin ratio: 1.7-2.1, which matches "about twice".

## Table

| ID | PASS/FAIL | Evidence |
|---|---|---|
| R336 bodies on frames (addendum bands, medians) | FAIL (CRITICAL: owner must-have 3) | Leg median 1.12 H < 1.15 floor (n=7). Torso median 0.95 H passes. Per-character out of band: f1860 legs 0.74, f1920 legs 0.83, f1584 torso 1.07. |
| R329 all body parts present | PASS | 8 parts on every full-body figure inspected (f198 270 312 546 690 1584 1776 1860 1920). Seated cast hidden by desks by staging. |
| Body-part legibility vs set (329/317) | FAIL (CRITICAL) | S08 f690: the wainscot behind the arms is (39,22,48), the same as the ink (42,19,43). Both arms vanish and only a faint halo shows. 21.5 % of the frame is max<60, and 588 rows are over 60 % near-black. The same dark band sits behind arms in S01 and S13 (f1374). |
| R350 curved noodle arms, mitten hands, no fingers | PASS | Visible curve on every arm checked (f198 out-point, f546, f588, f1140, f1806). Round mitten hands, no fingers anywhere in 348 sheet frames. |
| Ink colour on graded frames (341/308; must-have: plum/maroon/navy, not black, NOT violet) | PASS for the must-have; FAIL (minor) for the 308 numeric box | Char-line medians (36-54, 17-26, 33-47), B/R 0.77-1.17, violet 0-3 %, near-black 4-16 %. Head-ring B/R 0.85-1.24. 308 box missed: S 0.51-0.62 > 0.50 in all cast shots; G 17-19 in S06/S08/S16/S18/S19; B 33-38 in S02/S06/S10/S11/S18. |
| Outline weight (thin to light, about 2x away) | FAIL (minor, guidance) | Ratio 1.7-2.1 passes. Thick side median 17.2 px at 1080 (9/12 over Rick's 13-16). Thin side median 9.0 (10/12 in 7-10). |
| Skin on screen (335/335a/355) | FAIL (CRITICAL, rule 355 blocks) | 11/18 cast shots outside B/R 0.86 +-0.04: S01 0.78, S03 0.90, S06 0.80, S07 0.79, S08 0.80, S09 0.81, S10 0.78, S12 0.94, S13 0.92, S16 0.71, S19 0.80. G/R 0.90-0.96 everywhere. Two probes agree within 0.01. |
| 354b cards whole, feet on ground, no see-through arm, no box shadow | FAIL (CRITICAL) | S16 f1560 and f1584: hard-edged dark rectangular shadow card under the soldier's feet (about 360x25 px), the exact 354b(c) fault. No sliced hands or see-through arm cards in f102 324 588 726 1044 1140. Feet touch the floor in f198 312 546 1776. |
| R332/333 library faces and variety | PASS (visual) | More than 20 distinct faces seen. Examples: smirk-lidded, worried, wink-grin, grimace+sweat, angry shout, crying-laugh, startled O-eyes, frown, deadpan. Woman at least 8 (f12, f60, f582, f648, f954, f966, f1314, f1368). Clerk at least 5. Hair, hats and facial hair are on the approved lists (fullbeard f1092, spiky f1920, goatee/king f1860). None banned. Library membership judged by eye only. |
| R353 head-angle changes within scenes | PASS (minor note) | S01 f0 front to f24 turned right to f48 left; S03 f186 to f216 to f240; S06 f504 3/4 to f582 front; S08 f672 to f744; S18 f1644 3/4 to f1680 front. S20 kid (3.1 s, f1890-1980) stays front-on on all sampled frames. |
| R354 arm-move variety | PASS | Toss (f102), point out (f198, f546), point up (f588), raise with prop (f324, f726, f1140), fling (f444), reach (f846, f1806), lift pen (f1674): at least 7 kinds. Five presidents repeat the same toss in S10/S11 as a running gag, one each. |
| R345 groups in depth | FAIL (CRITICAL) | S19 f1776-1884: the back soldier stands exactly behind the front soldier. His cap and head sit on top of the front soldier's cap like a totem (f1806, f1860), clearly visible. S04 f348: two heads 280 vs 270 px (1.04x, needs 1.5x). S09 f846: 1.22x. S06 f588-624: clerk's cap peeks out behind the woman's hat (tangent). Passing case: S20 front 465 vs 245 px (1.9x). |
| R346 hand contact with props | FAIL (minor) | S14 f1392-1438: the quill writes with no hand. S04 f336-348: "mail piling up" reads as a white snow mound plus puff. The carrier's leg stands in it and envelopes are barely visible. Pass cases: letter in hand f102 and f1140, paper in hand f690/f726, press paper f846, pen f1674. |
| Sets and lighting vs master guide | FAIL (minor) | Painted, patterned sets with a foreground layer in most shots (desk, basket, lamp, leaves). Faults: S01/S08/S13 near-black wainscot band (see the legibility row); S20 f1920/f1956 kid's face crossed by a hard grey shadow band (luma 251 to 230); heavy vignettes S06/S09/S12 (post vig 0.70/0.71/0.68, S12 mean 0.31). |
| OWNER MUST-HAVE 3: sets and bodies | FAIL (CRITICAL) | Leg median 1.12 H < 1.15. 354b box shadow in S16. Noodle arms, mittens, no fingers, and plum not-black not-violet ink all pass. Outline ratio passes; the thick side is about 1-2 px heavy. |
| OWNER MUST-HAVE 1: scene time | not measured (outside VISUAL slice) | Left to the timing verifier. |
| OWNER MUST-HAVE 2: music | not measured (outside VISUAL slice) | Left to the audio verifier. |

## Other defects (frame numbers)

- f1224 (S11): president's face sits under the caption "and went". The face is half covered.
- f1260-1266 (S12): the lamp stands in front of the clerk's face. At f1272-1308 the clerk is out of frame for the "pie" beat.
- f1164-1218 (S11): about 1.8 s with no character, the map-split insert. Acceptable, noted only.
- S06 f546 / S08 f690: dress bodies are A-line, widest at the hem. 336a asks the widest row in the middle third. Dress characters are not clearly exempt.
- f1584: the soldier holds an unidentified beige oval. The same prop appears in the carrier's hand at f312/f324 and does not read as a letter.
- The guide version on disk is v1.24 while COMMON.md cites v1.22.

**Count: 17 rows.**
- 5 PASS: R329, R350, faces, R353, R354.
- 1 split: ink. The must-have passes; the 308 numeric box fails (minor).
- 9 FAIL:
  - 6 CRITICAL: R336 bodies, body-part legibility, skin 355, 354b box shadow, R345 groups, must-have 3.
  - 3 minor: outline weight, R346, sets/lighting.
- 2 not measured: must-haves 1 and 2.
