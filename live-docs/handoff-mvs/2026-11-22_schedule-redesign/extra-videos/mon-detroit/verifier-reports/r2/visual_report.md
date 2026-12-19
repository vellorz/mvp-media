# Detroit round 2: visual style vs Rick (slice 1 of 6)

Video: /root/det/out/det_r2_2k.mp4 (sha256 20a24705795c42bd..., confirmed). 1440x2560, 1647 frames. Verifier: independent, visual slice.

## What I looked at
- **Spec.** Master guide (sha256 37670bcf, confirmed): the top blocks, c, e, m.1-m.6, x.3, x.8 and the v1.7 addendum. RULES_CONSOLIDATED character spec §3 and rules 306-322. SCORECARD_ITEMS.md.
- **Rick frames, viewed in place and copied nowhere.** Only **2** video folders exist under frames/ (10_GM9UKnZ6JFw, 14_VS1Z_Q-Klt8). For the third source I used new-analysis/priority-ab_sheets.
  - #10: sheets f361-384 and f1081-1104 (48 frames).
  - #14: sheets f169-192 and f721-744 (48 frames).
  - priority-ab: B1 (#24 f585) and A6 (#22 f20, #23 f1250).
  - These sheets differ from the ones the round-1 verifier used.
- **Our frames.**
  - All 18 r2sheet contact sheets: 275 samples, every 6th frame, all 21 shots.
  - 41 full-2K frames for measurement: 30 50 90 135 150 230 270 320 345 390 440 460 490 550 580 620 650 700 714 760 800 880 930 1000 1020 1050 1100 1150 1200 1236 1280 1300 1340 1400 1430 1470 1500 1530 1560 1600 1640.
  - 63 more 2K frames, at the quarter points of every shot, for the ink sampler.
  - Frame numbering was checked against f6r2: mean absolute difference 0.5 on the matching frame, against 14-22 on the neighbours.
- **Tools I ran myself.**
  - rick-spec/metrics.py on all 1647 frames.
  - render/qa/edge.py on 24 evenly spread f6r2 stills.
  - My own scripts (in my scratchpad only): head-fill detector, outline profiles, an ink sampler on the darkest pixel within 8 px outside the convex hull of each head fill, a near-black scan, and body measurements on gridded 2K crops.

## Round-1 FAILs re-checked

| Round-1 FAIL | Now | New evidence |
|---|---|---|
| P3 / R21 frontal rows (CRITICAL) | **NOT FIXED** (partly better) | S01 f50/f90 and S20 f1530/f1560: mom and dad still stand side by side, square to camera, on a frontal eye-level set. Their head widths are equal within 1.5 % W (15.6 vs 17.2 % at f50; 15.2 vs 16.7 % at f1560), so the claimed depth stagger does not read. S08 f550: frontal table with three diners facing camera; the left diner is now in the foreground, but it is still a stage shot. Improved: S04 f345 (players at different heights and depths on the truck) and S16 f1280 (#22 in front, #7 behind the bench). |
| Rule 308 ink (CRITICAL) | **FIXED** | Darkest pixel just outside every head hull, 3 frames per shot: the core ink is (57,32,49) sat 0.42-0.45 in every shot with heads. S17 (old fault, magenta): mode (57,33,51) at 95.7 %, 0 % magenta-like pixels. S18 f1340: mode (57,33,51) at 72 %. S04: in-range core median (58,32,49). See the 308 row for the samples that read as OUT and why. |
| Rule 317 near-black band (CRITICAL) | **FIXED** | On all 275 f6r2 samples, Rec.709 luma < 0.07: maximum 2.90 % raw (f714), 1.96 % after a 5x5 opening that removes thin lines (f348). 0 frames over 3 %. |
| C2 outline (minor) | NOT FIXED | See C2: medium-shot thick side 29-30 px. |
| C3 / 309 head size (minor) | NOT FIXED | 5 of 11 medium shots in 28-36 %, the same as round 1. |
| L9 sets (minor) | NOT FIXED | S07 f475-523 and S16 f1248-1260 are still empty fields. S14 shows "26,000" as about 30 sparse figures (f1080-1134). |
| R07 (minor) | NOT FIXED | 6 of 11 medium-shot heads under 28 %. |
| Rule 310 legs (minor) | NOT FIXED (known) | 4 of 10 bodies have legs over 1.40 H (f490, f714, f1236 x2). |
| Rule 311 foreground (minor) | NOT FIXED | 6 shots over 60 f have no foreground: S01, S05, S08, S18, S19, S20. |
| Must-have (3) sets and bodies (CRITICAL) | NOT FIXED | Medians: legs 1.35 H, total 3.45 H. |
| Other r1 defects | Mixed | S17/S18 magenta mottling: FIXED (f1300 and f1340 crops show an even plum line). S12 ear cards with no outline: NOT FIXED (f1000 crop). S10 #3 jersey pixel-blocky: NOT FIXED (f714 crop, block artefacts around the "3"). S18 radio man cut by the right edge: NOT FIXED (f1392-1446, under half the head in frame). S14 dull: NOT FIXED (p98 < 0.84 on f1103-1127). |

## Scorecard

| ID | Result | Evidence |
|---|---|---|
| C1 [C] | PASS | Flat round near-white head cards with a drawn plum outline in every shot. 2K crops viewed: f230, f620, f1000, f1050, f1300, f1340, f1470, f1500. No shaded figurine heads. Caveat: S12 f1000, the old man's ear cards have no outline. |
| C2 | FAIL (minor) | Outline thickness in px, thick side / thin side, with % of H. **Medium shots:** S02 f150 30 / 16 (6.3 % / 3.4 % H). S09 f620 29 / 16 (6.4 / 3.5 %). S11 f800 18 / 9 (6.3 / 3.1 %). S19 f1500 23 / 13 (6.7 / 3.8 %). S03 f230 14 / 8 (6.1 / 3.5 %). **Close-ups:** S09 f650 44 / 24; S17 f1300 47 / 26. **Against the specs:** as % of H this matches Rick's x.3 values (lit 3.1-3.7 %, shaded 6.1 %), with a 1.8-2.0x ratio. In absolute px, the medium-shot thick side of 29-30 px is above the scorecard's 8-13 px and above the clone's 13-16 @1080 (17-21 @1440, ±4). The thick side is screen-left on 9 of 9 heads whatever the light: in S03 f230 the lamp is frame-left and the fill is brighter on the left (luma 231 vs 195), yet the line is thicker on the left (14 vs 8 px). That is the opposite of Rick's "thin toward the light". |
| C3 [G] | FAIL (minor, guidance) | Medium-shot head fill width in % W. **Inside 28-36 %:** S02 33.0 (f150); S06 about 35, clipped at the left edge (f462); S09 31.4 (f620); S12 28.9-35.0 (old man, f1000/f1032); S18 31.5-31.9 (f1314/f1340). **Outside:** S03 16.0 (f230); S10 25.0 (f672); S11 20.0-21.1 (f800/f880); S13 18.6-20.8 (f1050/f1062); S16 17.3-22.0 (f1280); S19 16.0-23.8 (f1470/f1500). That is 5 of 11 in range. **Other shot sizes:** S01/S20 two-shot 14.5-19.6 %; close-ups S09 46.1 % and S17 48.9 %. Scorecard C3 says 30-39 %; clone rule 309 says 28-36 %, and the clone rule wins. |
| C7 | PASS | Our own cast: 2026 family, boater-hat radio man, newsboy, operator, ticket man, diners, helmeted players. None matches a Rick design (compare the #14 f169-192 emperor and guards, #24 f585 tow driver). |
| L1 | PASS | metrics.py luma mean 0.445; per frame 0.318-0.590. By shot: S03 0.376 to S21 0.573 (S21 is just over 0.56). |
| L2 | PASS | Saturation mean 0.512. By shot: S21 0.377 to S12 0.606. |
| L3 | PASS | p2: 0 frames under 0.05; minimum 0.055 (S04). |
| L4 | PASS (note) | p98 mean 0.901. 129 of 1647 frames are under 0.84 (minimum 0.686). By shot: S03 mean 0.842, with 56 frames under (174-185, 199-209, 226-258); S14 1103-1127; S19/S20 dissolves 1452-1469 and 1514-1519. |
| L5 [C] | PASS | edge.py over 24 stills: mean 32.8 % (needs 28 % or more). Lowest: f930 21.7, f1428 22.4, f858 23.3. |
| L6 | PASS | metrics.py edge mean 0.328, inside 0.20-0.35. By shot: S06 0.166 is low; S14 0.511, S07 0.474, S19 0.467 and S16 0.450 are high. |
| L7 | PASS | The palette flips across joins: cream/blue living room (S01) -> orange studio (S02) -> green office (S03) -> saturated red street (S04/S05) -> green news wall (S06) -> brown 1934 dining room (S08) -> stadium day (S14/S16) -> warm payoff (S21). |
| L8 | PASS | Motivated lamp key with bloom: S10 f684-714 green lamp, S08 f557 candle bloom. Contact shadows: f714, f930, f1050. Interior vignette: S03 f270 corners. Foreground blur: S10 f726 lamp, S08 f557 left diner. |
| L9 | FAIL (minor) | Sparse sets. S07 f475-523: one player on an empty field before bare stands. S16 f1248-1260: an empty field and goal post. S14 f1080-1134: "26,000 people" shown as about 30 figures on bare benches. Six shots have no foreground layer (see 311). Rick #14 f721 has a dense hall; #10 f361 has a foreground post, fence, graves and house. |
| P2 | PASS | 4 or more dynamic angle types. Low look-up: S16 f1176-1218 scoreboard. High: S19 f1458 stairs. Prop macro: S10 calendar f738-780, S15 turkey f1140-1164. Through-object: S10 f726 past a blurred lamp. |
| P3 [C] | FAIL (CRITICAL) | S01 f0-104 and S20 f1524-1590: mom and dad side by side, square to camera, frontal eye-level, heads equal size (f50 15.6 / 17.2 % W). S08 f522-595: a frontal table stage with diners facing camera (f550). S04 and S16 are now staggered (improved). Rick #14 f169-192 layers figures in depth, with guards overlapping the emperor. |
| P4 | PASS | 12 sets: living room, studio, office, street/truck, ball-park street, news wall, field, dining room, switchboard room, ticket booth, stands, stairs. Hero-prop close-ups: newspaper S06, calendar S10, turkey S15, scoreboard S16, calendars S18, poster S21. |
| P5 | PASS | Facts shown as in-world props: calendar "29 Thanksgiving" (f744), "TIGERS WIN PENNANT" (f444), map (f846-954), "SOLD OUT" (f1056), scoreboard 16-19 (f1224), GAME DAY / NO GAME calendars (f1344-1434). No arrows, date cards or overlays. |
| R06 [C] | PASS | See C1. |
| R07 [C] | FAIL (minor) | 6 of 11 medium shots have heads under 28 % W (S03, S10, S11, S13, S16, S19). Scored minor because the underlying fields are guidance and guide m.4 says 15-30 % W is normal in Rick's newest medium shots. |
| R19 [C] | PASS | p2 minimum 0.055; p98 mean 0.901. |
| R20 [C] | PASS | Edge 0.328 (metrics.py) and 32.8 % (edge.py). |
| R21 [C] | FAIL (CRITICAL) | Same evidence as P3: S01, S20, S08. |
| R22 [C] | PASS | Motivated lights, bloom, DOF and vignette (L8). S04 and S07 day shots are flat-lit but not a repeat of the old fault. |
| Rule 308 [C] ink | PASS (notes) | **Method:** darkest pixel within 8 px outside each head's convex hull, 3 frames per shot (63 frames). Range RGB (40-75, 20-55, 40-65), sat ≤ 0.5. **In range** (core median / sat / share of edge points in range): S01 (57,31,47) 0.45 75 %; S02 (58,33,49) 0.45 69 %; S03 (58,32,49) 0.45 82 %; S09 (57,33,49) 0.42 78 %; S12 (58,33,49) 0.43 68 %; S17 (57,32,49) 0.42 88 %; S19 (57,32,49) 0.44 95 %; S20 (58,32,47) 0.45 78 %; S16 (58,32,41) 0.45. **Read as OUT, checked by eye at 2K:** each was hair, helmet or blur, not the ink. S05 (64,30,41) sat 0.53: red-hair women (f395 crop). S07 (40,18,17): brown helmet and ear flaps (f490). S10 (111,71,44): helmet, while the line pixels read (57,33,49) (f721 column scan). S13 (55,31,31): brown ear cards. S14: crowd heads about 3 % W have no measurable outline. S08 (110,65,68): the left foreground diner is DOF-blurred, and the sharp middle head reads (48-55,32-34,47-49) (f557 row scan). S01/S20 rings catch mom's brown hair (62,18,17), while the line itself reads (57,33,49) (f50 column scans). **Not detected by the hull method, mode checked instead:** S06 f460 (57,33,51) 52 %; S11 f880 (57,33,51) 49 %; S18 f1340 (57,33,51) 72 %. **Residual artefacts (minor):** speckled, ragged red-plum fringe on helmet lines in S10 (f721); broken, mottled outline on the blurred S08 foreground diner (f557). |
| Rule 309 [G] | FAIL (minor) | See C3: 5 of 11. |
| Rule 310 [G] | FAIL (minor) | Torso / legs / total in head-fill widths H, 10 bodies on 9 frames. See the full list below the table. 4 of 10 have legs over 1.40 H (all helmeted players or a door camera). 3 of 10 have a total over 3.5 H. Medians: torso 1.08, legs 1.35, total 3.45. |
| Rule 311 [G] | FAIL (minor) | Shots over 60 f with no near object crossing a frame edge: S01 (105 f, the coffee table does not reach an edge, f90); S05 (66 f, characters only, f390); S08 (77 f, a character only, f550); S18 (146 f, the radio man is nearest, f1340-1430); S19 (74 f, f1470/f1500); S20 (80 f, f1560). Have one: S02 (stand, f108), S03 (desk crossing the right edge, f270), S09 (desk and mic), S10 (lamp, f726), S11 (desk, f786-834), S16 (bench and bins), S21 (turkey table). S04 (60 f) and S14 (58 f) are exempt. |
| Rule 317 [C] | PASS | Maximum 1.96 % with thin lines removed; 2.90 % raw (f714). 0 of 275 samples over 3 %. |

**Rule 310 body list** (torso / legs / total, in H):
- f390 S05: 0.98 / 1.31 / 3.36
- f490 S07: 1.16 / **1.42-1.50** / **3.70**
- f714 S10: 1.12 / **1.43** / 3.45
- f930 S11: 1.05 / 1.29 / 3.44
- f1020 S12 boy: 0.99 / 1.28 / 3.15
- f1050 S13: 1.10 / 1.37 / 3.47
- f1236 S16, left player: 0.96 / **1.48** / **3.57**
- f1236 S16, right player: 1.19 / **1.46** / **3.66**
- f1470 S19: 1.06 / 1.32 / 3.27
- f1500 S19: 1.24 / 1.11 / 3.29

### Owner must-haves (measured in my slice)

| Must-have | Result | Evidence |
|---|---|---|
| (3) Sets and bodies | FAIL (CRITICAL) | **Torso:** median 1.08 H (target about 1.00; range 0.96-1.24). **Legs:** median 1.35 (target 1.25-1.28; range 1.11-1.50). **Total:** median 3.45 (target 3.2-3.35; range 3.15-3.70). **Hands:** mittens, no fingers, PASS on every visible hand (f930, f1020, f1050, f1500). **Arms:** raised arms curve (f930, f1500); held-out arms are straight sticks (f714, f1236, f1340), not Rick's noodles. **Ink:** dull plum (57,32,49), PASS. **Outline:** about 2x thicker on one side, but always screen-left rather than away from the light (S03 f230 counter-example). |
| (1) Scene time | not my slice (shot table only) | 21 shots, median 2.20 s, 33 % under 2 s, 24 % over 4 s (all in range). Dissolves 5, 9, 7, 11, 12 and 11 f (all inside 5-12; the round-1 13 f dissolve is gone). Camera motion is left to the shots verifier. |
| (2) Music | not my slice | Left to the audio verifier. |

### Content checks from the brief

| Check | Result | Evidence |
|---|---|---|
| Generic 1930s people | PASS | Boaters, bow ties, newsboy cap, plain suits, period crowd (f150, f395, f440, f1020, f1050). |
| Leather-helmet players | PASS (note) | Segmented leather helmets with ear flaps on every player (f490, f714, f1236, f1280). Note: S04 helmets read bright orange (f320 crop) where S07/S16 read brown leather. That is a minor continuity issue. |
| No team logos | PASS | Jerseys carry only numbers 7, 22 and 3. "LIONS" (f342-360), "BALL PARK" and "TICKETS" are plain lettering, not marks. The Bears player is black with orange stripes and no logo (f714, f1236). |
| No modern uniforms | PASS | Plain 1930s jerseys and leather helmets. Only the 2026 family is modern. |
| No likeness of a real person | PASS | All generic cards. Richards is a generic boater-hat radio man (f150, f1300). |

## Other defects (frame numbers)
1. **S18 f1392-1446.** The radio man is cut by the right frame edge, with under half his head in frame (NOT FIXED from round 1).
2. **S10 f714.** Pixel-block artefacts in the black #3 jersey around the number (NOT FIXED).
3. **S12 f1000-1032.** The old man's white ear cards have no outline (NOT FIXED).
4. **S10 f721.** A speckled red fringe on the helmet ink line.
5. **S08 f557.** The left foreground diner's outline is broken and mottled.
6. **S01 f0-104 and S20 f1536-1584.** The third family member (yellow) shows only as a sliver at the left frame edge for the whole shot.
7. **S14 f1080-1134.** "26,000 people" is shown as about 30 figures, and crowd heads about 3 % W have no ink outline.
8. **S03 f174-258.** p98 under 0.84 on 56 frames, so the office reads dull.
9. **S10 f744-762.** The red circle appears on the calendar with no pen at it; a pen rod shows only at the bottom-left at f738 (known issue).
10. **S04 f303-362.** The truck cab is a plain untextured red block with blocky wheels next to painted facades. This is a minor style mismatch.

## Closeness to Rick: about 72 % (round 1: about 68 %)
The ink is now the right dull plum everywhere and the black band is gone. Staging is partly fixed (S04, S16).

Three biggest remaining gaps (ours vs Rick):
1. **Staging.** Ours: S01 f0-104 and S20 f1524-1590 put two family members side by side on a frontal sofa stage, and S08 f522-595 is a frontal dinner table. Rick: #14 f169-192 layers the emperor and guards at different depths with overlaps; #14 f721-722 runs the banquet table on a diagonal with figures in depth.
2. **Set density and foreground.** Ours: S07 f475-523 is a lone player on an empty field; S14 f1080-1134 shows a "26,000" crowd of about 30 figures; S18 f1314-1446 and S19 f1449-1522 have no foreground object. Rick: #10 f361-384 frames the shot with a foreground bell post, then fence, graves and house in layers; #14 f721-744 is a dense throne hall.
3. **Bodies and outline logic.** Ours: legs 1.42-1.50 H under low or door cameras (f490, f714, f1236), held-out stick arms (f714, f1340), and the outline thick side fixed to screen-left (S03 f230). Rick: #23 f1250 (A6) and #24 f585 (B1) have round bean torsos on noodle legs with bent arms, and per guide x.3 the line thickens away from the light.

## Result table and count

| ID | Result |
|---|---|
| C1 | PASS |
| C2 | FAIL (minor) |
| C3 | FAIL (minor) |
| C7 | PASS |
| L1 | PASS |
| L2 | PASS |
| L3 | PASS |
| L4 | PASS |
| L5 | PASS |
| L6 | PASS |
| L7 | PASS |
| L8 | PASS |
| L9 | FAIL (minor) |
| P2 | PASS |
| P3 | FAIL (CRITICAL) |
| P4 | PASS |
| P5 | PASS |
| R06 | PASS |
| R07 | FAIL (minor) |
| R19 | PASS |
| R20 | PASS |
| R21 | FAIL (CRITICAL) |
| R22 | PASS |
| 308 | PASS |
| 309 | FAIL (minor) |
| 310 | FAIL (minor) |
| 311 | FAIL (minor) |
| 317 | PASS |
| Must-have (3) | FAIL (CRITICAL) |
| Content x5 | PASS |

**Count: 24 PASS, 3 FAIL (CRITICAL), 7 FAIL (minor).**
- Scorecard and rule rows: 19 PASS, 2 CRITICAL, 7 minor.
- Must-have (3): 1 CRITICAL.
- Content: 5 PASS.
