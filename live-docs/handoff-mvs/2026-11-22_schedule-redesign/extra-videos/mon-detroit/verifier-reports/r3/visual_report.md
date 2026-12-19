# Detroit round 3: visual style vs Rick (slice 1 of 6)

Video: /root/det/out/det_r3_2k.mp4. sha256 f4d263cf...898a2e, confirmed. 1440x2560, 1652 frames. Verifier: independent, visual slice. Nothing was modified except this report. Scratch work is in my session scratchpad only, and no Rick frame was copied.

## What I looked at
- **Spec.** Master guide (sha256 37670bcf, confirmed): the top blocks, c, e, m.1-m.6, x.3, x.8, ah, am, and the v1.7 addendum. RULES_CONSOLIDATED: character spec §3 and rules 306-322. SCORECARD_ITEMS.md. Where they conflict, the clone rules win: C2 and C3 are scored against rule 309 and spec §3, and the scorecard's 30-39 % and 8-13 px are noted only.
- **Rick frames, viewed in place.** Only **2** video folders exist under frames/ (10_GM9UKnZ6JFw, 14_VS1Z_Q-Klt8).
  - #10: sheets f553-576 and f1441-1464 (48 frames).
  - #14: sheets f385-408 and f1561-1584 (48 frames).
  - These differ from the sheets round 2 used.
  - Third source: new-analysis/priority-ab_sheets A1, A3, A4, A5, A6, B2, B3, B4. Together they hold **10 distinct Rick frames**: #21 f260; #22 f20 and f1240; #23 f1120 and f1250; #24 f9, f585, f882 and f1095; #25 f225. That is under the 12 asked for, because no third frames folder exists.
- **Our frames.**
  - All 18 r3sheet contact sheets: 276 samples, every 6th frame, all 21 shots.
  - 46 frames at full 2K (1440x2560): 30 90 150 170 230 280 340 400 460 490 560 590 620 650 690 714 720 760 800 880 960 1010 1020 1030 1060 1110 1150 1240 1285 1310 1340 1395 1400 1410 1420 1430 1440 1446 1452 1480 1500 1510 1550 1575 1620 1645.
  - Frame numbering was checked against f6r3: mean absolute difference 1.0-1.5 on the matching frame, against 14.0 on the next sample.
- **Tools.**
  - rick-spec/metrics.py on all 1652 frames.
  - render/qa/edge.py on 24 evenly spread f6r3 stills.
  - My own scripts: head fill flood and row scan, a ray and row outline-thickness scan, an ink-ring mode sampler, a near-black scan, and body landmark column scans.
- **Shot table note (minor, tooling).**
  - Hard cuts detected in frame differences: 105, 181, 309, 366, 431, 476, 603, 664, 787, 1040, 1082, 1140, 1302 and 1318.
  - These match /root/det/frozen_r3/shots.json (S02 105-180, S03 181-308, ...). They do **not** match the table printed in COMMON.md (S02 105-173, S03 174-302, ...), which is off by up to 7 f.
  - I used shots.json.

## Round-2 FAILs re-checked

| Round-2 FAIL | Now | New evidence |
|---|---|---|
| P3 / R21 frontal rows (CRITICAL) | **NOT FIXED** (partly better) | **S08 is FIXED.** f528-600 is now a high diagonal over the table's end, with grandpa in the foreground and the diners in depth. **S01 f0-104 and S20 f1518-1595 still fail.** The camera is frontal and eye-level, square to the sofa wall. Kid, mom and grandma stand in one line facing the camera: f30 heads 13.1 / 15.3 / 15.1 % W, so mom and grandma are equal size. The dad (22.2 % W) now stands in front, so depth reads for him only. |
| C2 outline (minor) | NOT FIXED | Thick side is screen-left on 10 of 10 clean heads, whatever the light. See C2. |
| C3 / 309 / R07 head size (minor) | NOT FIXED | 4 of 11 medium shots are in 28-36 % W (round 2: 5 of 11). |
| L9 sets (minor) | NOT FIXED | S07 f476-528: one player on an empty field and one figure in empty stands. S14 f1082-1139: "26,000" shown as about 30 figures. S16 f1254-1266: empty field and goal post. S18 f1318-1465: bare green wall with one picture. |
| Rule 310 legs (minor) | NOT FIXED | 3 of 9 bodies have legs over 1.40 H; 4 of 9 have a total over 3.5 H (list below). |
| Rule 311 foreground (minor) | NOT FIXED | The same 6 shots have none: S01, S05, S08, S18, S19, S20. |
| Must-have (3) (CRITICAL) | NOT FIXED | Medians: torso 1.10, legs 1.36, total 3.48 H (target 1.00 / 1.25-1.28 / 3.2-3.35). |
| S18 radio man cut by the right edge | **Partly FIXED** | Visible head fill width against the full head of about 515 px: f1395 456, f1420 405, f1430 366, f1440 326, f1452 299. So 58-63 % of the head is in frame at f1440-1459 (round 2: under half). The eyes stay in frame, but the head is still visibly cut. |
| S10 #3 jersey pixel blocks | NOT FIXED | f720 2K crop: block artefacts around the "3". |
| S12 old man's ear cards without outline | NOT FIXED | f1030 crop: the right ear card has no ink edge. |
| S08 mottled foreground outline | NOT FIXED (changed) | f560 crop: the foreground grandpa's outline is grainy and speckled. Ring ink share is only 23 % (f590). |
| S01/S20 third family member a sliver | FIXED | f30 and f1550: the kid is whole in frame (head x 109-296). |
| S03 dull office (p98) | FIXED | S03 p98 mean 0.890; 0 frames under 0.84 (round 2: 56). |
| S10 circle with no pen | FIXED (as designed) | f732-786: the calendar is already circled on arrival; no pen is shown. |
| S14 crowd heads with no ink | NOT FIXED | f1110: heads 5.3 % W; outline ring in range on only 18 % of dark pixels. |
| S04 untextured truck cab | NOT FIXED | f340: a flat red block cab. |

## Scorecard

| ID | Result | Evidence |
|---|---|---|
| C1 [C] | PASS | Flat round near-white head cards (fill luma 229-248) with a drawn plum outline in every shot with people. 2K crops viewed: f150, f280, f340, f400, f490, f560, f620, f690, f1010, f1060, f1110, f1285, f1340, f1550. No shaded figurine heads. Caveat: S12 f1030 ear card has no outline. |
| C2 | FAIL (minor) | **Method:** inner fill edge found on rows through the head's widest band; the dark run is measured outward on each side (luma under 0.55 of fill), giving thick side / thin side in px @1440. **Medium shots:** S02 f170 31/14 (6.2 / 2.8 % H); S09 f620 26/12 (6.4 / 3.0 %); S10 f690 20/12; S11 f800 20/11; S12 f1010 22/11, f1030 33/12; S19 f1510 22/11; S06 f460 25/12. **Others:** S03 seller f280 15/8; S01 mom f30 18/12. **Close-ups:** S09 f650 74 (hair) / 23; S17 f1310 45/25. **Against the specs:** as % of H, thin 2.8-3.4 % and thick 5.5-8.4 % match x.3 (3.1-3.7 % / 6.1 %). In px the thick side is 20-33, above clone §3 (13-16 @1080 = 17-21 @1440, ±4) on S02 and S12 f1030, and above the scorecard's 8-13 px. **Light logic fails:** the thick side is screen-left on 10 of 10 heads. Fill brightness at the inner edge, left / right: f690 242/219, f280 228/178 and f230 234/195 are lit from the left, yet the line is thicker on the left (f690 20 vs 12 px; f280 15 vs 8). That is the opposite of "thin toward the light". It matches only when the light is from the right: f620, f1010, f1030, f30. |
| C3 [G] | FAIL (minor, guidance) | Medium-shot head fill width in % W (row scan, inner edges). **In 28-36 %:** S02 32.2 / 34.7 (f150 / f170); S03 seller 28.9 (f280); S09 28.1 (f620); S18 32.6 / 34.4 / 29.0 (f1340 / f1400 / f1430). **Out:** S06 25.5 (f460); S10 23.3 (f690); S11 20.1-20.3 (f800 / f880); S12 23.5 / 27.5 (f1010 / f1030); S13 18.4 (f1060); S16 17.4 (f1285); S19 17.2 / 24.9 (f1480 / f1510). That is **4 of 11** shots. **Other sizes:** S01/S20 group 13.1-22.2 %; S08 wide 10-11.5 %; close-ups S09 f650 46.0 and S17 f1310 47.6. Rule 309 (28-36 %) is guidance at a 75-98 % rate; guide m.4 notes Rick's newest medium shots often run 15-30 % W. |
| C7 | PASS | Own cast: 2026 family, boater radio man, cap seller, newsboy, headset operator, ticket man, diners, helmeted #7/#22/#3 players. None matches the Rick designs seen (#10 f571 porch trio, #10 f1441 grandma, #14 f405 emperor, #23 f1120 rich man, #24 f882 sheriff). |
| L1 | PASS | metrics.py luma mean 0.441, per frame 0.317-0.586. By shot: S18 0.349 to S21 0.568 (S21 is just over 0.56). |
| L2 | PASS | Saturation mean 0.511. By shot: S21 0.375 to S12 0.607. |
| L3 | PASS | p2 minimum 0.059; 0 frames under 0.05. |
| L4 | PASS (note) | p98 mean 0.901. 125 of 1652 frames are under 0.84 (minimum 0.608). By shot: **S18 mean 0.835**, with 71 frames under (f1395-1466); S14 mean 0.842 (24 frames, f1107-1130); S19 20 frames. |
| L5 [C] | PASS | edge.py over 24 stills: mean 30.7 % (needs 28 % or more). Lowest: f462 16.1, f1452 19.8, f726 22.2. |
| L6 | PASS | metrics.py edge mean 0.330, inside 0.20-0.35. By shot: S06 0.156 low; S14 0.511, S07 0.475, S19 0.467 and S16 0.451 high. |
| L7 | PASS | The palette flips across joins: cream/blue living room S01 -> orange studio S02 -> green office S03 -> saturated red street S04/S05 -> green news wall S06 -> green field S07 -> brown dining room S08 -> green office with lamp bloom S10 -> red booth S13 -> stadium S14/S16 -> warm payoff S21. |
| L8 | PASS | Motivated lamp key with bloom (S10 f684-726). ON AIR glow (S02 f126-180). Contact shadows (f960 operator, f1060, f1240). Vignette in S02/S03 (grade vig 0.61 / 0.73). Foreground DOF blur on the S10 lamp (f726-732). |
| L9 | FAIL (minor) | Sparse sets. S07 f476-528: lone player and one figure in empty stands. S14 f1082-1139: about 30 crowd figures for "26,000". S16 f1254-1266: empty field. S18 f1318-1465: bare wall. S19 f1455-1528: bare bleachers with two figures. Six shots over 60 f have no foreground (rule 311). Rick #10 f553-576 is a street of porches full of figures and lanterns; #14 f385-408 is a dense throne hall. |
| P2 | PASS | Low look-up: S16 f1176-1230 scoreboard. High diagonal: S08 f528-600. High over the bleachers: S19 f1464-1518. Prop macro: S10 calendar f738-786, S15 turkey f1140-1164. Through-object: S10 f726 past a blurred lamp. |
| P3 [C] | FAIL (CRITICAL) | S01 f0-104 and S20 f1518-1595: frontal eye-level sofa wall, with kid, mom and grandma in one row facing camera (f30: mom 15.3 and grandma 15.1 % W, side by side). The dad in front breaks it only partly. S08 is fixed. Rick reference: #10 f571-576 staggers three figures in depth on a diagonal porch, with a foreground lantern and shovel. |
| P4 | PASS | 12 sets: living room, studio, office, street/truck, ball-park street, news wall, field, dining room, switchboard office, ticket booth, stands, payoff wall. Hero-prop close-ups: newspaper S06, calendar S10, map S11, turkey S15, scoreboard S16, poster S21. |
| P5 | PASS | Facts as in-world props: "29 THANKSGIVING" calendar (f744-786), "TIGERS WIN PENNANT" paper (f432-474), map with pins (f846-990), "SOLD OUT" (f1056-1080), scoreboard 16-19 (f1230-1248). No overlays or arrows. |
| R06 [C] | PASS | See C1. |
| R07 [C] | FAIL (minor) | 7 of 11 medium shots have heads under 28 % W (S06, S10, S11, S12, S13, S16, S19). Scored minor because the underlying field is guidance. |
| R19 [C] | PASS | p2 minimum 0.059; p98 mean 0.901. |
| R20 [C] | PASS | Edge 0.330 (metrics.py) and 30.7 % (edge.py). |
| R21 [C] | FAIL (CRITICAL) | Same evidence as P3: S01 and S20. |
| R22 [C] | PASS | Motivated light, bloom, DOF and vignette (L8). |
| Rule 308 [C] ink | PASS (notes) | **Method:** flood-fill each head, take a ring 6 % of head width outside its convex hull, keep pixels with luma under 95, and find the modal colour (6-level bins). 1-3 heads per shot, 19 shots (S15 turkey and S21 poster have no head). **Result:** the modal colour is **(57,33,51), sat 0.42, in range in all 19 shots** (S14 (57,33,45)). **Share of dark ring pixels in range:** S02 92 %, S03 86, S06 88, S09 92, S10 91, S11 75, S12 85, S17 95, S18 94, S19 77, S20 77, S01 65, S16 63, S13 57, S05 53, S04 49, S07 37, S08 32, S14 18. **The low-share shots, checked at 2K (crops f490, f1285, f1060, f1110, f400, f1550, f340, f560):** the outline itself is plum. The off-range pixels are brown ear flaps and helmets (S04, S07, S16), brown hair or ear cards (S05 orange hair, S13, S01/S20 mom), a red scarf (S14), or the DOF-speckled foreground outline (S08). Round 2 judged the same way. **Residuals (minor):** the S08 f560 outline is speckled; S14 crowd heads (5 % W) have a pixelated outline. |
| Rule 309 [G] | FAIL (minor) | See C3: 4 of 11. |
| Rule 310 [G] | FAIL (minor) | 3 of 9 bodies have legs over 1.40 H (f490 1.52, f720 1.43, f1240 1.50). 4 of 9 have a total over 3.5 H (f30 3.77, f490 3.70, f720 3.56, f1240 3.70). Full list and method below. |
| Rule 311 [G] | FAIL (minor) | Shots over 60 f with no near object crossing a frame edge: S01 (105 f; coffee table clear of every edge, f30/f90); S05 (65 f, crowd only, f400); S08 (80 f; grandpa is nearest, f560); S18 (148 f; wall and radio man only, f1340-1452); S19 (74 f, f1480/f1510); S20 (78 f, f1550). Have one: S02 (pillar f108-138, mic stand), S03 (desk crossing the right edge), S09 (desk and mic), S10 (blurred lamp f726), S11 (desks f792-834 and f936-990), S16 (bench and bins), S21 (turkey table). |
| Rule 317 [C] | PASS | 276 f6r3 samples, Rec.709 luma < 0.07. With a 5x5 opening (thin lines removed): maximum 1.91 % (f1218), 0 frames over 3 %. Raw maximum 3.57 % (f1320; also f720, f1326 and f1332 just over 3 %): the radio man's ink and dark suit at 360 px, not a band. |

### Rule 310 / must-have (3) body measurements
**Method.** Measured on full 2K frames, in head widths. Both parts are automatic column scans, not eye readings, checked against tick-ruled crops.
- **H** is the head fill width: the widest extent of the flood-filled near-white head card, inner ink edge to inner ink edge.
- **Landmarks:**
  - Head top is the outer edge of the top outline. Under a hat or helmet it is the fill top + 8-10 px.
  - Chin is the outer (lower) edge of the under-chin ink, scanned straight down the head's centre column.
  - Crotch is the lower edge of the ink line closing the torso bean, including shorts or jacket, where the background first shows between the legs on the centre column.
  - Sole is the last ink pixel found by following each leg line down (plum-ink test, ±10 px tracking window).
- **Parts:** torso = chin to crotch; legs = crotch to sole (lower foot); total = head top to sole.
- **Error:** about ±5 px, which is ±0.02-0.04 H.

| Frame | Shot | Character | H px | torso | legs | total |
|---|---|---|---|---|---|---|
| f30 | S01 | dad | 291 | 1.18 | 1.40 | **3.77** |
| f490 | S07 | #7 player | 150 | 1.17 | **1.52** | **3.70** |
| f720 | S10 | #3 player in the door | 235 | 1.16 | **1.43** | **3.56** |
| f960 | S11 | operator | 168 | 1.10 | 1.36 | 3.40 |
| f1020 | S12 | boy | 348 | 1.09 | 1.30 | 3.34 |
| f1060 | S13 | ticket man | 280 | 1.09 | 1.36 | 3.48 |
| f1240 | S16 | #3 player | 122 | 1.15 | **1.50** | **3.70** |
| f1480 | S19 | radio man | 245 | 1.07 | 1.30 | 3.30 |
| f1510 | S19 | radio man | 355 | 1.04 | 1.25 | 3.21 |

**Medians:** torso 1.10, legs 1.36, total 3.48 H. Only the radio man at f1510 (1.04 / 1.25 / 3.21) and the boy (1.09 / 1.30 / 3.34) land in or near the target. Helmeted players are the long-legged ones. That is the same pattern round 2 found (legs 1.48 at f1236), so it is the player rig or its framing, not only a low camera. The S19 radio man reads 1.30 then 1.25 as the camera moves, so the measure is stable to about 0.05 H.

### Owner must-haves (measured in my slice)

| Must-have | Result | Evidence |
|---|---|---|
| (3) Sets and bodies | FAIL (CRITICAL) | **Torso:** median 1.10 H (target about 1.00; 1.04-1.18). **Legs:** median 1.36 (target 1.25-1.28; 1.25-1.52). **Total:** median 3.48 (target 3.2-3.35; 3.21-3.77). **Hands:** dark round mittens, no fingers, PASS (f490, f720, f960, f1020, f1060). **Arms:** hanging arms are slightly curved (f490, f960), but held-out arms are straight sticks (f720 T-pose, f1340-1452 pointing arm, f150), not noodles. **Ink:** dull plum (57,33,51), PASS. **Outline:** about 2x thicker on one side, but always screen-left, not away from the light (f690, f280). **Sets:** sparse (L9, 311). |
| (1) Scene time | not my slice (shot table only) | Shots from shots.json (confirmed by cut detection): median 2.17 s, 38 % under 2 s, 24 % over 4 s (all in range). Dissolve overlaps 6, 9, 7, 11, 11 and 11 f (all inside 5-12). Camera motion is left to the shots verifier. |
| (2) Music | not my slice | Left to the audio verifier. |

### Content checks from the brief

| Check | Result | Evidence |
|---|---|---|
| Generic 1930s people | PASS | Boaters, bow ties, flat caps, newsboy bag, vests, period diners (f150, f280, f460, f560, f1060). |
| Leather-helmet players | PASS (note) | Segmented helmets with ear flaps on every player (f490, f720, f1240, f1285). Note: S04 helmets read bright orange (f340), while S07/S10/S16 read brown leather. Minor continuity. |
| No team logos | PASS | Jerseys carry numbers only (7, 22, 3). "LIONS", "BALL PARK" and "TICKETS" are plain painted lettering. The #3 Bears jersey is black with orange stripes and no mark (f720). |
| No modern uniforms | PASS | Plain 1930s jerseys and leather helmets. Only the 2026 family (hoodie, cardigans) is modern, as intended. |
| No likeness of a real person | PASS | Generic card faces. Richards is the generic boater radio man (f150, f1340, f1510). |

## Other defects (frame numbers)
1. **S18 f1420-1459.** Radio man's head is cut by the right edge (58-63 % in frame at f1440-1452).
2. **S10 f714-720.** The #3 player enters with half his face hidden behind the door edge (f714). Jersey block artefacts at f720.
3. **S12 f1008-1038 and f1030.** A character is cut by the left frame edge (half a head). The old man's right ear card has no outline.
4. **S19 f1500-1518.** The second figure on the top-left bleacher touches the left frame edge (head at x 0-178).
5. **S08 f560.** Speckled, broken outline on the foreground grandpa.
6. **S14 f1082-1139.** Sparse crowd for "26,000"; crowd heads have pixelated outlines.
7. **S18 f1395-1466.** Dull (p98 under 0.84 on 71 frames), on a bare green wall.
8. **S04 f309-365.** Flat untextured red truck cab and orange helmets.
9. **Tooling.** The shot table printed in COMMON.md differs from frozen shots.json by up to 7 f; the cuts confirm shots.json.

## Closeness to Rick: about 73 % (round 2: about 72 %)
**Gained:** S08 staging (high diagonal), S03 brightness, the kid now in frame in S01/S20, and S18 less cut.
**Unchanged:** bodies, outline logic, set density and foreground.

Three biggest remaining gaps (ours vs Rick):
1. **Bodies and outline logic.**
   - Ours: legs 1.43-1.52 H and totals 3.56-3.70 H on every helmeted player (f490, f720, f1240), and stick arms held straight out (f720, f1340-1452). The outline's thick side is fixed screen-left even when the light is from the left (f690, f280).
   - Rick: #23 f1120 (B2) and #24 f882 (B3) show short round beans on legs of about 1.2 H with bent noodle arms. #10 f1441-1464 has the thick line on the side away from the window light.
2. **Set density and foreground.**
   - Ours: S07 f476-528 is a lone player on an empty field. S14 f1082-1139 has about 30 figures for 26,000. S18 f1318-1465 is a bare wall. S19 f1455-1528 is bare bleachers. Six shots have no foreground layer.
   - Rick: #10 f553-576 is a dense street of lit porches with figures. #14 f385-408 frames the throne hall with gold props in the foreground. #22 f20 (A1/A6) has painted masonry with real surface detail.
3. **Staging.**
   - Ours: S01 f0-104 and S20 f1518-1595 put kid, mom and grandma in one frontal row on a square-on sofa set.
   - Rick: #10 f571-576 staggers three figures in depth on a diagonal porch, with foreground props crossing the frame.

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
