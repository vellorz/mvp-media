# Detroit round 10: visual style vs Rick (slice 1 of 6)

**Video.** /root/det/out/det_r10_2k.mp4. sha256 4f0c4164...f355dae, confirmed. 1440x2560, 30 fps, 1652 frames.

**Verifier.** Independent, visual slice. I created no files except this report. Scratch work stayed in my session scratchpad, and no Rick frame was copied anywhere.

## What I read and looked at

**Spec**
- Master guide: sha256 cdd746f3, which matches the last line of RESUME.md (v1.18). Sections read: the top blocks, c, e, m.1-m.6, x.3, x.8, ah, and the v1.7 and v1.8 addenda (be.1-be.10).
- RULES_CONSOLIDATED.md from origin/claude/project-thread-idjjf0: sha256 ae7c8414 (confirmed). Rules read: 306-311, 317, 326-335a.

**Rick frames, viewed in place only**
- Only two frames folders exist (10_GM9UKnZ6JFw and 14_VS1Z_Q-Klt8). The third source is expression-library/.
- #10: sheets f601-624 (porch trio with shovel and lantern) and f769-792 (seated man, certificate); 48 frames.
- #14: sheets f793-816 (emperor on throne, castle gate) and f1081-1104 (night jar, robed man); 48 frames.
- Expression library:
  - round2/sc_0.jpg: 80 Rick head and body crops from videos #01-#04.
  - round3/benchmark_r3.jpg: about 40 Rick crops of hats, hair and beards.

**Our frames**
- All 276 f6r10 samples (every 6th frame, all 21 shots), viewed as 6 contact sheets.
- 38 frames at full 2K, extracted with select=eq(n,F): 30 90 150 170 250 290 340 400 460 490 510 560 590 620 650 690 720 760 800 870 960 1010 1030 1060 1074 1110 1150 1240 1285 1310 1340 1400 1440 1480 1510 1550 1620 1645.
- Frame numbering was checked: 2K f30 against f6r10 f_0030 gives mean absolute difference 0.52, against 13.4 for f_0036.

**Tools**
- rick-spec/metrics.py on all 1652 frames.
- frozen edge.py on 26 evenly spread f6r10 stills.
- My own scripts:
  - Head-fill flood plus row scan for fill width and the outline run on each side.
  - Ink samplers: ring mode at luma < 55, darkest 2 %, and the per-ray darkest core.
  - Black-share scan.
  - Ruled crops with lines every 0.25 H from the chin, for the body measurements.
- Faceboxes.json was used only to locate heads. Every number below is my own measurement.

## Round-3 FAILs re-checked

| Round-3 FAIL | Now | New evidence |
|---|---|---|
| P3 / R21 frontal rows (CRITICAL) | **NOT FIXED** | S01 f0-104 and S20 f1518-1595 use the same square-on sofa wall at eye level. Mom and grandma stand side by side facing the camera: f30 heads 12.4 and 13.8 % W, tops at y 1097 and 1169. The kid is front left (14.2 %) and the dad front right (20.4 %). The 2K crop of f30 shows four flat cards in a fan, with no diagonal depth. |
| C2 outline logic (minor) | **NOT FIXED** | The thick side is screen-left on 14 of 14 medium heads. 4 of them are lit from the left (f690, f1400, f1440, f250), so the line is thick toward the light. See C2. |
| C3 / 309 / R07 head size (minor) | **NOT FIXED** | 4 of 11 medium shots are in 28-36 % W (the same as round 3). |
| L9 sparse sets (minor) | **PARTLY FIXED** | Better: S14 now has a painted crowd texture plus about 25 figures (f1086-1134), and S18 has a year calendar that changes on screen (f1320-1452). Unchanged: S07 f476-528 is still one player on an empty field with one figure in the stands; S16 f1254-1266 is an empty field; S19 f1464-1518 is bare bleachers with two figures. |
| Rule 310 legs (minor) | **NOT FIXED** (improved) | 2 of 11 bodies are over 1.40 H (round 3: 3 of 9): S07 #7 1.55 and S13 ticket man 1.42. |
| Rule 311 foreground (minor) | **NOT FIXED** | The same 6 shots have no near layer: S01, S05, S08, S18, S19, S20. |
| Must-have (3) bodies (CRITICAL) | **NOT FIXED** (changed) | Torso is now on target (median 0.93). Legs now run short: median 1.05 against 1.25-1.28. Total is median 3.08 against 3.2-3.35. Arms are still mostly straight sticks. See the body table. |
| S18 radio man cut by the right edge | **FIXED** | Head boxes stay inside the frame: right edge x 1240 at f1395, 1352 at f1440, 1386 at f1458 (frame width 1440). |
| S10 #3 jersey pixel blocks | **NOT FIXED** | f720 2K crop: stair-stepped, blocky edge on the jersey's top left and shoulder. |
| S12 ear cards without outline | **NOT FIXED** | f1010 and f1030: grandpa's white ear cards have no ink edge. The right-side outline run measures 1 px against 8-10 on the other heads. The same is seen on the S08 grandpa (f560 crop). |
| S08 mottled foreground outline | **NOT FIXED** | f560 crop: the grandpa's outline is speckled with light flecks. |
| S14 crowd heads with no ink | **FIXED** (visual) | f1110 crop: the crowd heads (3-5 % W) carry a thin plum outline. |
| S04 untextured truck cab | **NOT FIXED** | f312-365: still a flat red block cab. |

## Scorecard

| ID | Result | Evidence |
|---|---|---|
| C1 [C] | PASS (note) | Flat round warm-skin head cards with a drawn plum outline in every shot with people. 2K crops viewed: f30, f150, f290, f400, f460, f490, f560, f690, f720, f1010, f1060, f1110, f1240, f1400, f1510. No shaded figurine heads. **Note (rule 335 probe):** the fill R channel reads 253-255 on most heads (f170 (253,225,196); f1400 (253,235,196); f30 (251,236,213)), which is over the "no channel mean over 252" cap. G/R is 0.89-0.94 and B/R 0.77-0.85; a mom/grandma head at f30 reads (253,206,173), G/R 0.81. |
| C2 | FAIL (minor) | **Method:** thick / thin px @1440 on the widest rows of each head. **Medium heads:** f150 28/14, f170 31/16, f620 38/14, f690 22/12, f800 20/10, f870 34/12, f1010 20/8 and 17/9, f1030 20/10, f1340 29/15, f1400 32/18, f1440 35/21, f1510 48/25 (hair in the thick run); CU f1310 45/26. The ratio is about 2x and the thin side is 3.7 % H (f1400 18/489), which matches x.3. **Light logic fails:** the thick side is always screen-left. Lit from the left yet thick on the left: f690 (fill near the left/right edge 237/214) 22 vs 12; f1400 (236/222) 32 vs 18; f1440 (236/203) 35 vs 21; f250 seller (225/185) 15 vs 9. It is correct only where the light comes from the right: f620, f1010, f1030. |
| C3 [G] | FAIL (minor, guidance) | Medium-shot head fill width in % W. **In 28-36 %:** S02 31.8 / 34.4 (f150 / f170); S03 29.7 (f290); S06 31.5 (f460); S18 29.9 / 34.0 (f1340 / f1400), with f1440 at 37.6, just over. **Out:** S09 27.8 (f620); S10 23.1 (f690); S11 20.0 / 21.0 (f800 / f870); S12 18.8-25.0 (f1010) and 21.0-27.5 (f1030); S13 17.6 (f1060); S16 22.0 / 17.2 (f1285); S19 24.5 / 17.1 (f1510 / f1480). That is **4 of 11**. **Other sizes:** wides S05 4-7 %, S14 3-5 %, S07 10.4 %; CU S09 f650 45.2 and S17 f1310 46.7. Guide m.4 says 15-30 % is normal in Rick's newest medium shots, so this is guidance only. |
| C7 | PASS | Own cast, built from library items: bowler and pencil Richards, flat-cap and walrus seller, chevron dad, curl grandma, helmeted #7 / #22 / #3 players, operator, ticket man. None copies a Rick design seen: #10 f601 mustached porch man and girl with lantern, #10 f769 bespectacled man, #14 f793 emperor. |
| L1 | PASS | Luma mean 0.448, per frame 0.325-0.586. By shot: S03 0.388 to S21 0.568 (S21 is just over 0.56; day scenes may go to 0.65 per m.4). |
| L2 | PASS | Saturation mean 0.506. By shot: S21 0.370 to S12 0.589. |
| L3 | PASS | p2 minimum 0.055; 0 frames under 0.05. |
| L4 | PASS (note) | p98 mean 0.899. 123 frames under 0.84: S14 58 (shot mean 0.832), S19 38 (0.825), S10 11. |
| L5 [C] | PASS | edge.py over 26 stills: mean 32.9 % (needs 28 % or more). Lowest: f726 23.2, f330 24.3, f1452 24.5. |
| L6 | PASS (borderline) | metrics.py edge mean 0.347, inside 0.20-0.35 (round 3: 0.330). High: S14 0.523, S07 0.491. |
| L7 | PASS | The palette flips across joins: cream/blue living room S01 -> orange studio S02 -> green office S03 -> red brick street S04/S05 -> green news wall S06 -> green field S07 -> brown dining room S08 -> green office with lamp S09-S11 -> red booth S13 -> stadium S14/S16 -> warm payoff S21. |
| L8 | PASS | Lamp bloom S10 f684-726; ON AIR glow S02 f126-180; contact shadows f490, f720, f960, f1060; vignette S02/S03; blurred foreground lamp S10 f726-738. |
| L9 | FAIL (minor) | Partly fixed (see above). Still sparse: S07 f476-528, S16 f1254-1266, S19 f1464-1518, and six shots with no foreground. Rick #10 f601-624 is a porch packed with lanterns, rail, lit houses and props crossing the frame; #14 f793-816 is a dense throne hall. |
| P2 | PASS | Low look-up: S16 scoreboard f1176-1230. High diagonal: S08 f528-600. High over the bleachers: S19 f1464-1518. Prop macro: calendar f738-786, turkey f1140-1164. Through-object: S10 f726-738 past a blurred lamp. |
| P3 [C] | FAIL (CRITICAL) | S01 f0-104 and S20 f1518-1595: frontal, eye-level, square-on sofa wall, with mom and grandma side by side facing the camera (f30, f1550) and the kid and dad flanking them. Rick #10 f601-624 staggers three figures in depth on a diagonal porch, with a shovel and lantern in the foreground. |
| P4 | PASS | About 13 sets: living room, studio, office, street, ball-park street, news wall, field, dining room, switchboard office, radio room, ticket booth, stands, payoff wall. Hero props: newspaper, calendar, map, turkey, scoreboard, poster. |
| P5 | PASS | Facts are shown as in-world props: "NOVEMBER 1934 / 29 THANKSGIVING" calendar (f738-786); "TIGERS WIN PENNANT" paper (f432-474); map with pins (f846-990); "SOLD OUT" (f1056-1080); scoreboard 16-19 (f1230-1248); year cards "THANKSGIVING 1935-2026 / GAME DAY / NO GAME" (f1320-1452). No overlays. |
| R06 [C] | PASS | See C1. |
| R07 [C] | FAIL (minor) | 7 of 11 medium shots are under 28 % W. Scored minor because the underlying field is guidance. |
| R19 [C] | PASS | p2 minimum 0.055; p98 mean 0.899. |
| R20 [C] | PASS | Edge 0.347 (metrics.py) and 32.9 % (edge.py). |
| R21 [C] | FAIL (CRITICAL) | Same evidence as P3. |
| R22 [C] | PASS | See L8. |
| Rule 308 [C] ink | **FAIL (CRITICAL by the letter of a [C] rule; the line body itself passes)** | See the rule 308 detail below. |
| Rule 309 [G] | FAIL (minor) | 4 of 11 (see C3). |
| Rule 310 [G] | FAIL (minor) | Legs over 1.40 H: S07 #7 1.55 (f490) and S13 ticket man 1.42 (f1060). Total over 3.5 H: the same two, 3.65 and 3.57. The other 9 bodies pass. See the body table. |
| Rule 311 [G] | FAIL (minor) | Shots over 60 f with no near object crossing a frame edge: S01 (105 f; the table is mid-depth, the lamp sits at sofa depth); S05 (65 f, crowd only); S08 (80 f; grandpa is nearest); S18 (148 f; wall, calendar and Richards only); S19 (74 f); S20 (78 f). S03 is borderline: the desk crosses the right edge but sits behind the seller. **Have one:** S02 (pillar f108-120), S09 (desk and mic), S10 (lamp f726-738), S11 (desks), S16 (bench and bins f1266-1296), S21 (turkey table). |
| Rule 317 [C] | PASS | 276 f6r10 samples, Rec.709 luma < 0.07. After a 5x5 opening: maximum 1.82 % (f1218), 0 frames over 3 %. Raw maximum 3.97 % (f1416; also f720, f1392-1422 and f1596 over 3 %): the radio man's navy suit and ink lines, not a band. |

### Rule 308 detail (ink colour)

**What passes.** In every shot where a head is large enough to sample, the line core itself is plum. Direct samples:
- S01 dad's chin column at f30: (58,32,49), and a row through his left side: (58,32,49).
- S06 f460: (57,33,49).
- S07 #7 chin: (57,33,51).

**The rule's own probe fails.** Rule 308's probe is a per-shot ink sampler taking the darkest 2 % of head-ring pixels.
- **Medium shots pass.** The ring mode at luma < 55 is (57-61, 32-34, 48-50), sat 0.42, with 59-97 % of dark ring pixels in range: S02, S03, S09, S10, S11, S12, S17, S18 and S19.
- **Shots that fail:**
  - S01: mode (65,24,24), darkest 2 % (51,12,7), 19 % in range.
  - S20: (65,24,25), 22 %.
  - S05: (101,27,17), 11 %.
  - S07: (33,13,13), darkest 2 % (24,2,4) near-black, 13-24 %.
  - S14: (59,26,19), 9 %.
  - S16 f1240: (65,29,26), 11 %.
  - The per-ray darkest core also reads maroon in S06 (62,23,22) and S13 (64,22,19).

**Cause.** A 1-3 px dark-red fringe where the line meets red, brown or green backgrounds: (75,16,9), (53,13,6) and (40,23,24) at f30. This fringe is also visible as an orange-red inner fringe at f690 and f1400. On small heads (S05, S07, S14, S16) the line is so thin that the fringe dominates. At f490 the line between the #7's ear flap and head is 4 px of (24,8,4)-(35,17,14), near black.

**Regression.** By the same mode method round 3 had all 19 shots in range, so this is a regression.

**Severity.** A phone viewer will mostly read the lines as plum, but the [C] rule's probe fails in 6-8 of 19 shots with heads.

### Rule 310 / must-have (3) body measurements

**Method.** Each character was measured on a full 2K frame, on a ruled crop with lines every 0.25 H from the head-fill bottom; the crops were read by eye.
- **H** is the head fill width (row scan).
- **Torso** = outer chin ink (about +0.05 H) to the torso or hem bottom line.
- **Legs** = hem to sole.
- **Total** = sole to head top, taken as fill bottom - 1.0 H - outline.
- **Error:** about ±0.05 H.

| Frame | Shot | Character | H px | torso | legs | total |
|---|---|---|---|---|---|---|
| f290 | S03 | seller | 428 | 0.87 | 1.10 | 3.07 |
| f490 | S07 | #7 player | 150 | 1.00 | **1.55** | **3.65** |
| f720 | S10 | #3 player | 235 | 0.97 | 1.28 | 3.35 |
| f960 | S11 | operator | 169 | 0.95 | 1.05 | 3.10 |
| f1010 | S12 | 1934 dad | 289 | 0.93 | 1.05 | 3.08 |
| f1010 | S12 | boy | 270 | 0.93 | 1.04 | 3.07 |
| f1010 | S12 | grandpa | 360* | 0.93 | 0.90 | 2.93 |
| f1060 | S13 | ticket man | 253 | 1.05 | **1.42** | **3.57** |
| f1240 | S16 | #3 player | 121 | 0.95 | 1.32 | 3.37 |
| f1510 | S19 | Richards | 353 | 0.93 | 1.02 | 3.05 |
| f1550 | S20 | modern dad | 311 | 0.78 | 0.89 | 2.80 |

\* The grandpa's H may be inflated by the white ear cards, which have no ink edge and merge with the fill.

**Excluded:** f150 Richards (feet cut by the frame bottom) and f560 grandpa (head mask merges with the beard).

**Medians:** torso **0.93**, legs **1.05**, total **3.08** H. The builder's castcheck reports 0.89 / 1.12 / 3.00, which is consistent.

**Against the targets:**
- **Rule 329** (torso about 1.0, legs 1.1-1.3, total 2.9-3.35): torso PASS, legs slightly short, total PASS.
- **Owner must-have (3), v1.7 numbers** (legs 1.25-1.28, total 3.2-3.35): legs and total are both under, and only the helmeted players (1.28-1.55) reach the leg range.

### Owner must-haves

| Must-have | Result | Evidence |
|---|---|---|
| (3) Sets and bodies | **FAIL (CRITICAL)** | **Torso:** median 0.93 H (target about 1.00): PASS. **Legs:** median 1.05 (target 1.25-1.28; range 0.89-1.55): FAIL. **Total:** median 3.08 (target 3.2-3.35; range 2.80-3.65): FAIL. **Arms:** mostly straight sticks, FAIL. Straight: f150 both arms, f720 T-pose, f960 both arms out, f1340-1452 pointing arm, f1010 boy's raised arm and grandpa's reach, f30 mom's raised arm, f1060 hanging. Bent only at f460 (newsboy's raised elbow), f490, f1010 dad and f1510, with a slight curve. Rick: 85 of 113 arms are curved noodles (x.3); #10 f769-792 arms bend round the paper. **Hands:** dark round mittens, no fingers, PASS (f490, f720, f960, f1060, f1510). **Ink:** dark plum line body, but a maroon/near-black fringe fails the rule 308 probe in 6-8 shots. **Outline:** about 2x thick on one side, but always screen-left, not away from the light (C2), FAIL. **Sets:** L9 and 311 fail. |
| (1) Scene time | not my slice (shot table only) | From shots.json: median 2.27 s, 38 % under 2 s, 24 % over 4 s (all in range). Dissolve overlaps 6, 9, 7, 11, 11 and 11 f (all inside 5-12). Camera motion is left to the shots verifier. |
| (2) Music | not my slice | Left to the audio verifier. |

### Content checks from the brief

| Check | Result | Evidence |
|---|---|---|
| Generic 1930s people | PASS | Bowlers, flat caps, bow ties, vests, newsboy bag, cardigans (f150, f290, f400, f460, f1010, f1060). |
| Leather-helmet players | PASS | Segmented brown leather helmets with ear flaps (f490, f720, f1240, f1285). The S05 crowd wear flat caps and bowlers (f400), not helmets. |
| No team logos | PASS | Jerseys carry numbers only (7, 22, 3). "LIONS", "BALL PARK" (with a plain ball icon), "TICKETS" and "SOLD OUT" are plain painted lettering. |
| No modern uniforms | PASS | Plain striped jerseys and leather helmets. Only the 2026 family (hoodie) is modern, as intended. |
| No likeness of a real person | PASS | Generic card faces; Richards is the generic bowler-and-pencil-mustache card (f150, f650, f1310). |
| Rule 326 (no big beard, no hair slab) | PASS | f30: dad has a chevron mustache only; mom has short dark hair (no slab); grandma has white curls. |

## Other defects (frame numbers)
1. **Posterised eyes and jagged, red-fringed outlines on Richards.** f690 and f1400 2K crops: the eyes show blocky colour steps, and the ink edge carries an orange-red inner fringe with stair-stepping. The same blocking appears on the #3 jersey at f720.
2. **S12 f1008-1038 and S08 f528-600.** Grandpa's white ear cards have no outline. The S08 outline is speckled (f560).
3. **S13 f1056-1080.** The bowler-hat fan is cut by the left frame edge: head box x -281..182 at f1062, about half visible.
4. **S19 f1488-1518.** The second figure on the top-left bleacher touches the left frame edge (head box x -69..180 at f1512).
5. **S04 f312-365.** Flat untextured red truck cab.
6. **Richards' pencil mustache** renders as two tan dashes that can read as a second brow (f690, f1400). Rick's pencil mustache is dark ink.
7. **Skin.** Head-fill R channel 253-255 on most heads, over rule 335's 252 cap; mom/grandma at f30 reads pink (G/R 0.81).

## Closeness to Rick: about 76 % (round 3: about 73 %)
**Gained:**
- Warm skin and larger library faces (f620, f1310).
- Tilted 3D hats and Rick-matched facial hair (f290, f1010).
- Capsule torsos and filled tube legs.
- A denser S14 crowd.
- S18 year cards and the S18 framing.

**Lost:**
- The ink fringe (rule 308 probe).
- Legs now under the must-have range.

Three biggest remaining gaps (ours vs Rick):
1. **Staging and set density.**
   - Ours: S01 f0-104 and S20 f1518-1595 stage a square-on sofa row. S07 f476-528 is a lone player on an empty field, S16 f1254-1266 an empty field, S19 f1464-1518 bare bleachers. Six shots have no foreground layer.
   - Rick: #10 f601-624 stages three figures in depth on a diagonal porch, with lanterns and a shovel crossing the frame. #14 f793-816 is a dense throne hall, and its gate exterior is full of stalls and banners.
2. **Poses and limbs.**
   - Ours: straight stick arms and T-poses (f150, f720, f960, f1340-1452). Legs vary by character from 0.89 H (f1550 dad) to 1.55 H (f490 #7).
   - Rick: #10 f769-792 has bent noodle arms holding the paper and bent knees on the seated man. In #10 f601-624 the hand goes to the chin, with even long legs on every figure.
3. **Line and render finish, and outline logic.**
   - Ours: red-orange fringes, posterised eyes and jagged ink at 2K (f690, f1400, f720); a speckled outline (f560); the thick side fixed screen-left even when lit from the left (f690, f1440).
   - Rick: #14 f793-816 shows the emperor with a clean, smooth, even plum-brown line. #10 f769-792 has the heavier line on the side away from the lantern light.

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
| 308 | FAIL (CRITICAL, probe-level) |
| 309 | FAIL (minor) |
| 310 | FAIL (minor) |
| 311 | FAIL (minor) |
| 317 | PASS |
| Must-have (3) | FAIL (CRITICAL) |
| Content x6 | PASS |

**Count: 25 PASS, 4 FAIL (CRITICAL), 7 FAIL (minor).**
- Scorecard and rule rows: 19 PASS, 3 CRITICAL (P3, R21, 308), 7 minor.
- Must-have (3): 1 CRITICAL.
- Content: 6 PASS.
