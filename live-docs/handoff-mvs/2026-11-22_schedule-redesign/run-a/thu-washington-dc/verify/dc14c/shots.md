# dc14c verification: SHOTS and CAMERA

Verifier: independent, shots and camera slice. Video: /root/dc/out/dc14c/dc14c_2k.mp4 (1440x2560, 2087 frames). Shot table: /root/dc/frozen_dc14c/shots.json. Rulebook f8f2f8a (302-306, 309, 312, 315, 318, 327, 345, 347). Master guide read at its current file (sha256 starts 95963aba; COMMON names v1.22 42d722aa, so the file has changed since; I used the current text, "latest wins").

## Method (my own measurements)
- **Camera motion:** I decoded every frame of the 2K file as full-resolution greyscale (2086 frame pairs). For each pair I tracked up to 1500 corners with LK optical flow, kept only points that passed a forward-backward check (under 0.3 px), and fitted a RANSAC similarity transform (inlier threshold 1 px).
  - Image-plane speed = centre translation (% of width) + |scale-1| x 50 + rotation at the half-diagonal, in % W per frame.
  - "Moving" means at least 0.05 % W per frame, the tracker threshold in rule 318 (0.72 px at 2K). The 4 hard-cut frames count as changes.
  - Only 3 pairs had no fit and 5 had fewer than 30 inliers.
- **Joins:** frame difference on 90x160 greyscale (the joincheck of rule 306) over +-12 f of every join. Scale rate is the median over the first and last 20 f of each shot.
- **Dissolves:** for every overlap I fitted the blend weight by least squares between the frame before the dissolve and the frame after it.
- **Framing:**
  - Contact sheets of every 12th frame (f6c), plus 2K extracts of frames 366, 372, 378, 450, 612, 828, 1164, 1224, 1340, 1500, 1680, 1848, 1998, 2004, 2010 and 20.
  - Head widths were read with a 5 %-W ruler drawn over the 2K frames.
  - The builder's facebox14.json was used only to list candidate frames. Its boxes read 3-5 points of W wider than the heads I measured, so I did not take head sizes from it.
- **Year markers:** every frame from 1438 to 1489, cropped on the calendar. Labels are within +-1 f.
- **Word times:** audio/vo_final.words.json plus 0.1 s mix delay, at 30 fps.

## Shot lengths (cut to cut, a dissolve counts at its midpoint)
S01 2.25, S02 3.07, S03 4.67, S04 3.72, S05 2.88, S06 4.28, S07 1.45, S08 4.53, S09 2.80, S10 2.87, S11 8.73, S12 2.47, S13 2.65, S14 1.60, S15 1.62, S16 3.60, S17 1.53, S18 2.93, S19 5.33, S20 2.93, S21 3.65 s.

| Measure | Result |
|---|---|
| Number of shots | 21 |
| Shots under 2 s | 4/21 = 19.0 % (S07, S14, S15, S17) |
| Shots over 4 s | 5/21 = 23.8 % (S03, S06, S08, S11, S19) |
| Median shot length | 2.93 s |
| Median using whole shot ranges | 3.17 s (same shares as above) |
| Long take | S11, 269 f = 8.97 s (8.73 s cut to cut) |

## Joins
- **Pattern:** 16 dissolves and 4 hard cuts. The difference probe confirms the 4 hard cuts at 411, 626, 1391 and 1439 (frame difference 62.6, 64.4, 61.0 and 61.4 against a local median of 1-3). There are no other cuts. The video uses the "mostly dissolves" grammar (guide line 517).
- **Dissolve length:** every dissolve is a 7 f overlap.
- **Dissolve curve:** the fitted weights are 0.04 .16 .32 .50 .68 .84 .96, which is a smoothstep. That gives 7 f between 3 % and 97 % weight, using the guide's definition.
- **Exceptions to the clean curve:**
  - S11/S12 starts at 0.23 because of the whip pan into it.
  - S20/S21 runs slightly late (0.03 .12 .25 .40 .58 .74 .87) because S21 is already moving fast.
- **Dissolve starts (rule 296):** 12 of 16 dissolve midpoints fall 0-8 f before a sentence start: 159.5 "You see"@163, 299.5 "So her"@308, 497.5, 669.5, 805.5, 975.5, 1311.5, 1487.5, 1641.5, 1729.5, 1889.5 and 1977.5.

## Camera
**Whole video**
- Moving on 96.8 % of frames (2020 of 2087).
- How this depends on the threshold:

| Threshold (% W per frame) | Frames moving |
|---|---|
| 0.03 | 98.7 % |
| 0.05 | 96.8 % |
| 0.08 | 91.9 % |
| 0.10 | 87.7 % |

- Still runs: none longer than 15 f, and none longer than 30 f.
- Rule 318: no 30 f window has a median speed under 0.05 % W per frame.

**Per shot**

| Shot | Moving | Scale change, first 20 f / last 20 f (%/f) |
|---|---|---|
| S01 | 97 % | +0.25 / +0.27 |
| S02 | 100 % | +0.09 / -0.02 |
| S03 | 99 % | +0.04 / +0.01 |
| S04 | 97 % | -0.23 / +0.01 |
| S05 | 85 % | +0.08 / +0.08 |
| S06 | 95 % | +0.05 / -0.02 |
| S07 | 91 % | +0.20 / +0.20 |
| S08 | 96 % | -0.02 / -0.10 |
| S09 | 96 % | +0.03 / -0.00 |
| S10 | 96 % | +0.13 / +0.18 |
| S11 | 97 % | +0.01 / +0.78 |
| S12 | 99 % | +0.11 / +0.08 |
| S13 | 96 % | +0.17 / +0.21 |
| S14 | 94 % | +0.24 / -0.20 |
| S15 | 92 % | +0.34 / +0.40 |
| S16 | 91 % | -0.12 / -0.12 |
| S17 | 94 % | +0.38 / +0.51 |
| S18 | 96 % | +0.07 / -0.02 |
| S19 | 97 % | +0.02 / -0.07 |
| S20 | 99 % | +0.00 / -0.02 |
| S21 | 95 % | +0.02 / +0.12 |

- S11 ends on a whip pan of up to 8.5 % W per frame (1215-1236). The window flare on "war" lands inside it.
- S12 opens from 0.16 % W per frame and eases up to 0.42, so it starts from rest.

**Double push across a join (rule 306 probe: both sides over 0.4 %/f in the same direction):** none of the 20 joins is over the probe threshold. Under the strict wording ("never both move toward the camera"), S13→S14 (hard cut at 1391) is a push-in on both sides, +0.21 and +0.24 %/f.

**First frame after a dissolve (rule 306):** the frame-difference ratio is 0.46-1.65 against the 2x limit, so every dissolve passes. S21 is the exception to "starts from rest and eases in": its speed jumps from 0.06 to 1.03 % W per frame at 1979 and reaches 1.46 at 1982, with no ease-in.

**Ending:**
- The S21 truck runs about 1979-2078, roughly 100 f against the 11-70 f guidance for a truck (rule 303).
- At "writing" (2054) the camera is still moving at 0.48 % W per frame. It is under 0.10 only from 2074, and under 0.05 only from 2082.
- The measured end hold is about 5 f, against the planned 32 f and Rick's 23-86 f.
- The poster is whole in frame from about 2052 (f6c 2052, 2064, 2076).

## Framing
- **Head size, rule 309 [G], measured with the ruler on 2K frames:**

| Frame | Shot | Character | Head width |
|---|---|---|---|
| 450 | S05 | clerk | about 25 % W |
| 1680 | S18 | president | about 27 % W |
| 1340 | S13 | editor | about 23 % W |
| 20 | S01 | editor | about 23 % W |

  None of these reaches 28-36 % W. S20 (kid in front) and S19 (front soldier) are the nearest to the band.
- **Faces cut by the frame edge (candidates from the boxes, checked on the frames):**
  - Planned walk-ins and exits: S04 mailman walks in 304-309, S06 printer walks in 551-561, S11 presidents walk in and out (1047-1053, 1082-1087, 1114-1120, 1159-1166, 1217-1230), S12 clerk rushes out 1267-1274.
  - Not walks, the camera leaves a standing character:
    - S04 clerk at the right edge, 315-341 (27 f; f6c 330, 342).
    - S04 mailman at the left edge, 361-378 (18 f; 2K 366, 372, 378: half face, then gone).
    - S19 back soldier at the right edge, 1839-1853 (15 f).
    - S21 boy at the left edge as the camera trucks past, 2003-2011 (2K 2004, 2010).
- **Face overlaps:**
  - S06 612-624: the printer's face is half hidden behind the editor's head.
  - S09 816-828: the editor's face is partly hidden behind the printer's head.
  - S19 1836-1848: the back soldier's face sits just above the front soldier's cap.
- **Groups, rule 345:**
  - Depth staging passes. S19 front to back head ratio is 31.0 / 14.6-17.6 (box) = 1.8-2.1x. S20 is 32.1 / 16.8-17.2 = 1.9x.
  - The camera height changes between the two group shots: S19 is near eye level, S20 is a high three-quarter view.
  - The two-character shots are staged flat. S04 heads are 22.7 / 22.2 = 1.02x (frame 330). S09 heads are 21.1 / 25.9 = 1.23x (frames 830 and 860).
- **Signs and lettering cut by the frame edge (rule 347):**
  - THANKSGIVING DAYS board at 168-180 and 360-410.
  - "U.S. M..." sign through S04/S05, 378-500.
  - Map at 672-708.
  - GIVE THANKS banner through all of S19, 1740-1884.
  - S18 desk calendar at the right edge, 1644-1660.

## Faces on the story beats
| Beat | Frame | Result |
|---|---|---|
| Opening | 3 | Editor face, 25 % box |
| "You see" | 163 | Clerk face |
| Doubter line | 422-482 | Clerk close-up face |
| Escalation 1 "So year after year" | 812-853 | Printer and editor faces |
| Escalation 2 "Then a new president" | 980-1016 | President face |
| "Not her" | 1372 | Editor face |
| **Turn "Then, that fall"** | **1492-1584** | **Only the far mailman, head 5-12 % W (box) on an empty street; the editor is not seen** |
| Reveal "he said yes" | 1670-1682 | President face, about 27 % W |
| Mechanism "a land at war" | 1732-1880 | Soldiers' faces |
| Payoff "writing" | 2054 | Poster, no face needed |

## Year markers (rule 327)
- **S15 calendar (frames read within +-1 f):** 1846 from the cut at 1439, then 1850 at about 1446, 1854 at about 1452, 1858 at about 1458, 1861 at about 1463, and 1863 at about 1469. It holds 1863 until the dissolve out at 1484-1490, so the wall is never bare. The narration under it is "For"@1438, "17"@1440, "years"@1463.
- **No year is spoken anywhere in the VO,** so there is no spoken year for a card to match. The run of years shows the 17 years on screen.
- **S18 desk calendar:** SEPT 28 (1644-1692), 30 (about 1704), OCT 3 (about 1716), under "less than a week" (1693-1718).
- "Year after year" (833-853, S09 print room) has no in-world marker. It names no year, so I report it only.

## Verdict table
| ID | PASS/FAIL (CRITICAL/minor) | evidence |
|---|---|---|
| MH1-shots under 2 s (10-53 %) | PASS | 4/21 = 19.0 % (S07 1.45, S14 1.60, S15 1.62, S17 1.53 s) |
| MH1-shots over 4 s (20-47 %) | PASS | 5/21 = 23.8 % (S03 4.67, S06 4.28, S08 4.53, S11 8.73, S19 5.33 s) |
| MH1-median (1.93-3.97 s) | PASS | 2.93 s cut to cut (3.17 s using whole ranges) |
| MH1-dissolves 5-12 f, smoothstep | PASS | 16 of 16 are 7 f (weights .04 .16 .32 .50 .68 .84 .96) |
| MH1-camera moving >= 85 % | PASS | 96.8 % at 0.05 % W/f (87.7 % even at 0.10); lowest shot is S05 at 85 % |
| MH1-no still run over 1 s (302/318) | PASS | longest still run under 16 f; no 30 f window with median under 0.05 % W/f |
| Cut/dissolve pattern | PASS | 16 dissolves and 4 cuts (411, 626, 1391, 1439 confirmed, frame difference about 61-64); no stray cuts; one grammar |
| 296 dissolves on sentence starts [G] | PASS | 12 of 16 midpoints 0-8 f before a sentence onset |
| 297 payoff dissolves about 12 f [G] | FAIL minor | last-sentence dissolves 1889 and 1977 are 7 f |
| 312 packed long take | PASS | S11 269 f = 8.97 s, presidents in and out, map tear, window pan |
| 306 double push (probe 0.4 %/f) | PASS | no join has both sides over 0.4 %/f |
| 306 strict wording (both sides toward camera) | FAIL minor | S13 tail +0.21 and S14 head +0.24 %/f across the hard cut at 1391 (under the probe threshold) |
| 306 shot after a dissolve starts from rest | FAIL minor | S21 jumps to 1.03 % W/f at 1979 and 1.46 at 1982, no ease-in (frame-difference ratio 1.65 < 2 passes) |
| 303 move durations [G] | FAIL minor | S21 truck about 100 f (1979-2078) against 11-70 f |
| 315 stop lands on the noun / end hold | FAIL minor | at "writing" (2054) speed is 0.48 % W/f; under 0.10 from 2074; end hold about 5 f against the planned 32 f (Rick 23-86 f) |
| 309 medium-shot heads 28-36 % W [G] | FAIL minor | 2K ruler: S05 f450 about 25 %, S18 f1680 about 27 %, S13 f1340 about 23 %, S01 f20 about 23 % |
| Faces cut by the frame edge (except planned walks) | FAIL minor | camera crops standing characters: S04 clerk 315-341, S04 mailman 361-378, S19 back soldier 1839-1853, S21 boy 2003-2011 |
| 345 groups in depth | PASS (with a minor note) | S19 1.8-2.1x, S20 1.9x, camera height changes; but the two-shots are flat: S04 1.02x (f330), S09 1.23x (f830/860) |
| Face occlusion in two-shots | FAIL minor | S06 612-624 printer's face behind the editor's head; S09 816-828 editor's face behind the printer's head |
| 347 signs fully in or out | FAIL minor | THANKSGIVING DAYS 168-180 and 360-410; U.S. MAIL 378-500; map 672-708; GIVE THANKS 1740-1884; desk calendar 1644-1660 |
| Faces on the story beats | FAIL minor | all beats show a face except the turn "Then, that fall" (1492-1584): only a far mailman, head 5-12 % W |
| 327 year markers follow the narration | PASS | S15 1846→1850→1854→1858→1861→1863 at about 1439/1446/1452/1458/1463/1469 under "For 17 years" (1438-1475), held to 1490; S18 Sept 28→30→Oct 3 by "a week" 1718; no year spoken |
| Poster whole at the payoff | PASS | whole from about 2052 to 2086 (f6c 2052, 2064, 2076) |

## Other defects (not scored above)
- **S17 1599-1609:** the letter drop is animated on twos. The frame difference alternates 23.1/3.3/35.8/3.5/25.9/3.2/18.1/3.2, so the motion steps.
- **S11 1230:** a single-frame spike (frame difference 45.3 against neighbours of 27-32) inside the whip pan. It is short and hidden by the pan.
- **S11 1092-1116:** one president has a large brown beard. That is rule 326 territory and outside my slice; the cast verifier should check it against the 326a list.
- **Planned shot-list moves the camera did not do:** S19 "pull out and rise" measures a scale change of +0.02 to -0.07 %/f, which is nearly flat. S21's plan of "push" plays as a fast truck.

**Count: 23 rows, 12 PASS and 11 FAIL, all 11 minor and none CRITICAL.** All six owner must-have rows in this slice (shot shares, median, dissolves, camera moving, still runs) pass.
