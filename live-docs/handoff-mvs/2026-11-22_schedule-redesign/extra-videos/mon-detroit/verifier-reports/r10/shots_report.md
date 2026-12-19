# Detroit round 10: shot-by-shot verifier (slice 2 of 6)

Video: /root/det/out/det_r10_2k.mp4. sha256 4f0c4164...5dae matches COMMON. ffprobe: h264 1440x2560, 30/1, 1652 frames, AAC 48 kHz, 55.07 s.

Documents read:
- RULES_CONSOLIDATED.md at origin/claude/project-thread-idjjf0 (fetched): sha256 ae7c8414... (rules through 335a). This matches RESUME.md's last line.
- Master guide v1.18: sha256 cdd746f3... (matches).
- RENDER_SPEC_v1.5 section A and SCORECARD_ITEMS.md.

## Method
- I viewed all 276 six-frame samples on per-shot contact sheets.
- At 2K I checked every 2nd frame of:
  - S01 (f0-104), S04 (f310-364), S08 (f524-602) and S20 (f1518-1594), as head-row crops;
  - every frame of S04 f328-358, S10 f690-744, S13 f1044-1059, S16 f1222-1272 and S18 f1328-1347;
  - every 4th frame of S11 and S12.
- I verified the frame indexing against f6r10/f_0330.png: mean absolute difference 2.2, against 31.1 and 48.2 for f324 and f336.
- Whole-video scans:
  - frame difference at 90x160 grey, every frame;
  - phase-correlation pan at 180x320;
  - rick-spec/metrics.py;
  - rick-spec/dissolve_curve.py.
- Blender probes ran on a scratch copy of det_r10.blend, which was never saved. occprobe ran from a copy of the script that writes its json to my scratchpad, so /root/det/bridge/occprobe.json was not touched.
- I also wrote read-only scratch probes:
  - camera keys;
  - visible face cards per head, every frame of every shot;
  - key events per shot.
- shots.json matches the video. The hard cuts at 105, 181, 309, 366, 431, 476, 603, 664, 787, 1040, 1082, 1140, 1302 and 1318 are each a single difference spike of 33-85, with neighbours of 0.0-3.6.

## Probe re-runs (output)
- **armprobe.py:** `ARMPROBE 0 samples 0 pairs`.
- **check_scene.py:** `static 443 dynamic 2233 / CHECK_FLOAT PASS 0 / CHECK_WALKCLIP PASS 0`.
- **camstill.py:** `moving 94.0 %, still runs >30f (not ending): []`. Runs over 8 f: (1-12 S01), (594-602 S08), (788-797 S11).
- **camrules.py:**
  - `JOINCHECK 0 PASS`; all 20 joins are `ok`. S20>S21: end-push 0.989, start-push 1.513. S15>S16: end-push 1.245, start-push 1.011.
  - `LOWCAM 1`: S16 max pitch up 26.6 deg at f1217 (the accepted exception). Every other shot is at 6.2 deg or less.
- **occprobe.py (MIN=0.08):** 4 entries. Rule 276 [C] wants none.
  - `S08_kid 523-601 max 0.12 [S08_dad_arm-1_arm]`
  - `S08_dad 569-601 max 0.12 [dcg0]`: the candle. At 2K f592 the candle flame overlaps the dad's lower-left cheek.
  - `S10_bear 692-714 max 1.0 [odoor_ink]`: the declared occlusion behind the door.
  - `S11_rich 949-961 max 0.12 [ophone1_mo_ink]`: the mic head overlaps his chin at 2K f962.
- **Face cards (my probe, every frame, 89 heads):** every head shows exactly 1 face card on every frame, with 0 frames of 0 or 2+ cards.
  - 32 distinct face names across the video.
  - Longest hold on any head is 50 f (S10_bear "skeptical" f737-786, while he is off screen). Every other hold is 49 f or less.
  - S11_op makes 9 changes (7 faces) and S11_rich 37 changes (10 faces).
- **Camera keys:** 39 interior keys, all Bezier. They are identical to round 3: 49.4, 87.6, 137.4, ... 1607.8, 1629.9.
- **metrics.py:** diff median 5.17. Still frames (diff < 0.5) are 1.33 %, and the longest still run is 4 f.

## Round-3 FAILs re-checked
| round-3 FAIL | now | new evidence |
|---|---|---|
| R08 (S11 faces frozen, 5/11 stacked cards) | FIXED | Face probe: 1 card per frame. S11_op has 9 changes and S11_rich 37 (longest holds 35 f and 29 f). 2K f848-944: smile > o-mouth > smile > o > open. |
| C5 (S11 cadence) | FIXED | Max hold 50 f = 1.67 s (under 2 s); 32 distinct faces |
| G5 main characters in frame | PARTLY FIXED | **Fixed:** S18 Richards is whole in frame f1318-1458, and S12 has all three people inside the frame (2K f1002-1034). **Still:** S11 Richards' head is cut by the left edge f836-846 and again as he enters f956-962. S10 Richards is cut by the right edge f696-708 as the camera trucks to the door, and the Bears player is half out at the left edge f726-728. |
| Work touches material / facts as props | PARTLY FIXED | **Fixed:** the cash is now on screen as stacks on the desk, S03 f181-308. The S of LIONS is painted progressively f348-354 (it used to pop in 1 f). The operator's face now changes and her mitten touches the board (f856-930). **Still:** the painter's brush (red-tipped stick) hangs in his LOWERED hand. His raised hand is empty and sits 50-60 px below the paint front f348-353; it reaches the S's end only at f354 (2K crops). No pen or marker ever touches the calendar circle: it is pre-circled in S10 from f664, with no pen in frame. Richards never lifts or fans the cash; his raised hand is empty (2K f246, f270). |
| G2 occprobe not empty / arm beside door | NOT FIXED | occprobe has 4 entries (above). The Bears player's arm and mitten stick out past the closed door's edge f700-712, before the door opens at f711-716 (2K, every frame). |
| G3 S10 lamp shade, S02 pillar | NOT FIXED | An out-of-focus green lamp shade fills the lower third f726-740 (2K f730-732). The foreground pillar sweeps across S02 f105-130. |
| G6 lettering | NOT FIXED | S02 ON AIR is cut by the pillar f105-118 (2K: "ON AI", "ON AIR" cut) and is whole from f120. LIONS enters cropped f336-339. BALL PARK is cut by the top edge f366-378. S11 calendar leaves cut f820-832. S16 scoreboard leaves cut f1242-1250. TICKETS is overlapped by the rolling blind f1050-1052. |
| F3 prop pops | PARTLY FIXED | Fixed: the circle pop (pre-circled now) and the S of LIONS (progressive). Still: the SOLD OUT shutter strip overlaps the TICKETS lettering f1050-1052. |
| K7 | NOT FIXED | 12 of 20 (was 11) |
| K8 | NOT FIXED | 14 of 39 interior keys on a noun (keys unchanged) |
| K9 S16 whip | NOT FIXED (known) | Diff 15-31 over f1222-1270 (video median 3.05); pan 23.9 % W/f at f1268 and 13.5-14.0 at f1266 and f1270 |
| 306 second clause | NOT FIXED | First frame after the S20>S21 dissolve is 14.26 against a shot median of 1.35 (10.5x). S07>S08 is 3.5x. |
| 312 | NOT FIXED | Longest shot is still S11 at 6.92 s |
| Named actions | NOT FIXED | Door 5 f; SOLD OUT 6 f; score swap 1 f |
| Retime motion | NOT FIXED | Door, blind and whip are too fast. The S09 crash push lands between words. |
| Must-have 3 | NOT FIXED | See the item table |

## Per-shot table
| shot | defects with frame numbers, or "none seen" |
|---|---|
| S01 0-104 | **Faces:** every 2nd frame at 2K, no arm or hand crosses any face. Grandma's raised arm stays beside her head (f42-46, f62-76). **Deadpan beat:** for "lost" (102.6), the dad is deadpan only from f100 (tongue-out face f92-98), and the kid stays on an o-mouth "wow" f94-104 (minor). **Still run:** f1-12 (camstill, allowed). |
| S02 105-180 | **Foreground pillar:** it sweeps f105-130 and cuts ON AIR f105-118 (a pole cutting sign lettering). ON AIR lights at f124 (on "In", 123.6): good. |
| S03 181-308 | **Cash:** it is visible as desk stacks, but Richards' raised hand is empty (2K f246, f270) and he never fans the cash for "8,000" (277.4). **Calendar:** "29 THANKSGIVING" is already on the wall during the 1934 purchase (minor story order). |
| S04 309-365 | **Pan:** the truck-follow pan runs about one frame width in 10 f, f332-342 (diff 27-30; 7.8 % W/f at f340), which is fast. **LIONS** enters cropped f336-339. **Painter:** the brush is in his lowered hand and the raised hand is empty, below the paint front f348-353. The S grows on the word "Lions." (349.8): good. No arm over any face (every 2nd frame). |
| S05 366-430 | **BALL PARK sign:** cut by the top edge f366-378. **Crowd:** it bobs in place and nobody visibly walks into the gate. No glide seen. |
| S06 431-475 | none seen. The hand holds the paper's lower corner. |
| S07 476-528 | none seen |
| S08 523-602 | **Lip-sync:** grandpa's mouth changes f527-596 (35 face changes, holds of 6 f or less) and is closed from f598: good. **Candle:** its flame overlaps the dad's left cheek f556-600 (2K f592; occprobe dcg0 0.12). **Arms:** no arm crosses a face (every 2nd frame); the raised arm passes beside grandpa's head f540-546. |
| S09 603-663 | **Crash push:** keys 624.6 to 640.0. It lands 6.4 f after "radio" (633.6) and 8.6 f before "guy", not on a noun. **Foreground mic:** a large blurred mic grows in the lower foreground f636-660. |
| S10 664-786 | **Richards:** cut by the right edge f696-708, then out of frame. **Bears player, before the door opens:** his arm and mitten poke past the closed door f700-712. **Door:** it opens in 5 f (f711-716). **Bears player, after:** he holds a T-pose with straight stick arms f716-724 (not noodle arms), and is half out of frame f726-728. **Lamp shade:** it sweeps the lower third f726-740. **Purple shapes:** small ones at the lower left f734-736. **Calendar:** pre-circled from f664, so there is no pop now, but no pen either. |
| S11 787-998 | **Faces:** they now change (FIXED). **Calendar:** cut at the left edge while leaving, f820-832. **Richards:** his head is cut by the left edge f836-846, and the mic head overlaps his chin (2K f840). He enters cut again f956-962 with the mic head over his chin (2K f962, occprobe 0.12), and his face reads grey. **Map:** the lamps fill in progressively (f864-990). **Operator:** her mitten touches the board (f860-930), but no plug is held. |
| S12 990-1039 | All three people are in frame (FIXED). **Grandpa's arm:** it crosses in front of the kid's chest f1000-1036, not over a face. **Staging:** the family stands with their backs to the radio rather than leaning in (minor). |
| S13 1040-1081 | **Clerk:** he lifts his arm f1045-1048. **Blind:** it rolls f1050-1056 (6 f); the "sold" key is 1054.2. The blind's strip overlaps TICKETS f1050-1052. **Second character:** a bowler fan enters cut at the left edge at f1054 and stays half cut to f1081. |
| S14 1082-1139 | none seen |
| S15 1140-1175 | none seen. Steam event at f1159. |
| S16 1169-1301 | **Whip:** f1222-1270, pan up to 23.9 % W/f (known). **LOWCAM:** 26.6 deg (accepted). **Score:** a hard swap f1227>1228 for "19" (1228.8): good. **Edges:** a Bears player enters cropped at the bottom right f1228-1236, and the scoreboard leaves cut f1242-1250. **Empty field:** no character in frame f1250-1264. |
| S17 1302-1317 | none seen |
| S18 1318-1465 | **Calendar:** it is in frame for the whole shot and flips on the narration: 1935 at f1344 ("Thanksgiving" 1344.0), 1936 about f1353, 1937 about f1364, 1938 about f1374, NO GAME 1939 at f1389 ("except" 1389.0), 1940-1944 every about 6 f, 1945 at f1428 ("they" 1428.0), 2026 about f1441-1444 ("stopped" 1441.2). The wall is never bare. **Richards:** whole in frame (FIXED). **Arm:** it re-poses in quick steps: rise f1329-1336 (7 f), raise f1338-1343, drop f1344-1346 (2-3 f) (minor jerk). |
| S19 1455-1528 | **Edges:** extras are cut at the top left (f1488-1518) and the right edge (f1464-1476). **Brief:** no scoreboard and no dusk (shot list: "at dusk ... under the final score"). |
| S20 1518-1595 | Every 2nd frame at 2K: no arm or hand crosses any face. Grandma's arm is raised beside her head (f1536-1568). |
| S21 1585-1651 | **Push:** it is already running through the dissolve; the first frame after it is 10.5x the shot median (rule 306 second clause). **Edges:** the family is cut at both frame edges f1592-1600. **Poster:** whole from f1602. The push lands on "turkey" (key 1607.8 against 1607.4). |

## Retime check
These land within 4 f of their word:
- ON AIR f124 ("In" 123.6)
- S of LIONS f348-354 ("Lions." 349.8)
- door f711-716 ("unbeaten" 707.4)
- SOLD OUT f1050-1056 ("sold" 1054.2)
- score swap f1228 ("19" 1228.8)
- calendar flips f1344, f1389 and f1428 (on "Thanksgiving", "except" and "they", 0.0 f each)
- grandpa lips f527-597 (quote 526.2-598.2)
- S21 push ("turkey")

Misses:
- the S09 crash push between "radio" and "guy";
- NO GAME at f1389, which lands 19 f before "war" (1408.2) but on "except";
- S01 deadpan incomplete on "lost".

Too fast after the retime:
- door 5 f
- SOLD OUT 6 f
- S16 whip 23.9 % W/f
- S04 truck pan 7.8 % W/f (diff up to 30)
- S18 arm drop 2-3 f

N-001: every hard cut is one spike with clean neighbours (for example 104>105 63.3 with neighbours 0.5 / 0.3; 1317>1318 32.9 with 1.6 / 0.3). No 1-frame pop at any cut.

## Named actions vs RENDER_SPEC_v1.5 section A (travel, +-3 f)
| action | frames | travel | spec | result |
|---|---|---|---|---|
| S13 clerk lifts his arm | f1045-1048 | 3 f | lift 6 (4.5-18) | PASS (edge of +-3) |
| S18 Richards points at the calendar | f1329-1336 | 7 f | point 5 (3-24) | PASS |
| S10 door opens | f711-716 | 5 f | push 13.5 / slide asset 19 | FAIL (8.5 f short) |
| S13 SOLD OUT blind drops | f1050-1056 | 6 f | drop 13.5 / slide 19 | FAIL (7.5 f short) |
| S16 score swap | f1227>1228 | 1 f | asset rotate 9.5 | FAIL (snap) |
| S18 calendar page flips | f1344, f1389, f1428 | 1 f each | asset rotate 9.5 | FAIL (snap; reads as a page swap) |

## Joins
Dissolves, from dissolve_curve.py (labels converted to 0-based frames):

| join | overlap | visible | 10-90 % core | fit error |
|---|---|---|---|---|
| S07>S08 | 523-528 | 523-528 (6 f) | 4 | 0.02 |
| S11>S12 | 990-998 | 991-997 (7) | 7 | 0.04 |
| S15>S16 | 1169-1175 | 1169-1174 (6) | 5 | 0.06 |
| S18>S19 | 1455-1465 | 1456-1464 (9) | 7 | 0.07 |
| S19>S20 | 1518-1528 | 1519-1527 (9) | 7 | 0.03 |
| S20>S21 | 1585-1595 | 1586-1595 (10) | 8 | 0.11 |

K7: 12 of 20 joins within 3 f of a phrase onset (word times +0.1 s).
- OK: S05 0.0, S06 +0.2, S07 +2.0, S08 -0.7 ("Football"), S09 -0.6, S11 +0.4, S13 +0.2, S14 +1.4, S15 +0.6 ("with" after "holiday,"), S17 +0.6, S18 +1.0, S19 -0.4 ("So").
- Misses:
  - S02 (-18.6 to "In")
  - S03 (mid-phrase)
  - S04 (+7.8 to "moved")
  - S10 (-14.0 to "He")
  - S12 (mid-phrase, 994)
  - S16 (1172, -16.6 to "And")
  - S20 (1523, mid-phrase)
  - S21 (1590, mid-phrase)

K8: 39 interior camera keys. 14 land within 2 f of a noun, name or number:
- Thanksgiving 49.4
- stunt 87.6
- radio 160.4
- 8,000 277.4
- Detroit 318.2
- town 414.4
- Chicago 720.1
- 94 891.7
- stations 916.5
- NFL 973.2
- people 1112.4
- years 1416.2
- game 1552.5
- turkey 1607.8

Misses include:
- 331.4 "and"
- 344.4 "the"
- 393.8 "was"
- 624.6 "the"
- 640.0 (+6.4 to "radio")
- 737.0 (-2.8 to "Bears")
- 836.7 "and"
- 857.0 "on"
- 937.3 "to"
- 1054.2 "sold"
- 1205.8 "lost"
- 1244.7 (-2.7 to "16")
- 1271.7 "their"
- 1373.2 "next"
- 1441.0 "stopped"
- 1493.1 "very"

## Body measurement (must-have 3)
Frame: S18 Richards at 2K f1380 (camera pitch about -11 deg).
- Head disc width H = 507 px (outer ink 693 to 1200).
- Head bottom y 1514; jacket bottom y 1914; soles y 2400.
- Torso 400 px = 0.79 H. Legs 486 px = 0.96 H. Total (head top = bottom minus H) 1393 px = 2.75 H.
- Mitten dot about 45 px = 8.9 % H.
- Builder's castcheck on the sheet: torso 0.89, legs 1.12, total 3.00 H.
- Must-have v1.7: torso 1.00, legs 1.25-1.28, total 3.2-3.35. Clone rule 329 (a) allows legs 1.1-1.3 and total 2.9-3.35.
- Both sets of numbers miss the must-have. My on-screen numbers also miss rule 329 (a), partly because the camera looks down.
- Arms are curved noodles (S18, S12). The exception is the S10 Bears player's straight T-pose sticks (f716-724).

## Item table
| ID | PASS/FAIL (CRITICAL/minor) | evidence |
|---|---|---|
| C4 | PASS | Face probe: 89 heads, exactly 1 visible face card on every frame of their shot (0 bad frames). 2K head crops S01, S04, S08 and S20 (every 2nd frame) show one face per head. |
| C5 | PASS | 32 distinct faces. Longest hold 50 f = 1.67 s (S10_bear, off screen); featured holds are 6-39 f. S11 is fixed (op 9 changes, rich 37). |
| C6 | PASS | Quote "Football" 526.2 to "eat." end 598.2. Grandpa's mouth changes f527-596 (35 changes) and is closed f598-602. Narration lip-sync is allowed by revised rule 185. |
| C8 | PASS | WALKCLIP 0, FLOAT 0. No glide seen. The S05 crowd bobs in place. The door reveals the Bears player (the poking arm is counted under G2). |
| K1 | PASS | camstill moving 94.0 %, no still run over 30 f (longest 12 f, f1-12). metrics: still 1.33 %, longest still run 4 f. |
| K2 | PASS | metrics.py diff median 5.17 |
| K3 | PASS | 20 joins / 55.07 s = 3.63 per 10 s |
| K4 | PASS | 6 dissolves of 6-10 f visible, smoothstep-like fits (error 0.02-0.11). 14 hard cuts, free under revised rule 290. No overlap at hard cuts. |
| K5 | PASS | 6, 7, 6, 9, 9, 10 f |
| K6 | PASS (bare 50 %) | Bridged: S15>S16 turkey to scoreboard (f1170), S19>S20 Richards' head to grandma's head (f1524), S20>S21 wall pictures to poster (f1590). That is 3 of 6. |
| K7 | FAIL (minor) | 12 of 20 (list above) |
| K8 | FAIL (minor) | 14 of 39 (36 %). Rule 315 wants 12 of 14 (86 %). Camera keys are unchanged since round 3. |
| K9 | FAIL (minor; known) | S16 whip f1222-1270: diff up to 31, 23.9 % W/f at f1268 |
| F1 | PASS | h264 1440x2560, 30/1, AAC 48 kHz |
| F2 | PASS | 55.07 s |
| F3 | FAIL (minor) | No frozen frame (0 identical pairs). Dark share at most 2.2 %. Minimum mean luma 84.8/255 (f721). The SOLD OUT strip overlaps the TICKETS lettering f1050-1052. |
| N-001 | PASS | All 14 hard cuts are a single spike with neighbours of 3.6 or less |
| R04 | PASS | motion median 5.17 (Dresden 2.45-3.34) |
| R05 | PASS | still 1.33 %, longest run 4 f (metrics) / 12 f (camstill) |
| R08 | PASS (FIXED) | S11 faces now change (op: smile, o, smile, o, open, 2K f848-944). No head holds one face over 50 f. |
| R12 | PASS | 6 dissolves of 6-10 f, varied, smoothstep-like |
| R13 | PASS | 3 of 6 bridged |
| 306 [C] | FAIL (minor) | Main clause PASS (JOINCHECK 0). Second clause FAIL: the first frame after S20>S21 is 10.5x the shot median (start-push 1.513), and after S07>S08 3.5x. |
| 312 [G] | FAIL (minor) | Longest shot S11 6.92 s; no 8-12 s packed take |
| 313 [G] | PASS (upper bound) | Key-event groups per shot, own-cast objects: about 1,420 / 55 s. The lowest shots are S06 (5 in 1.5 s), S17 (4 in 0.53 s) and S15 (steam at f1159, 1 in 1.08 s); each is at least 1 per 2 s. |
| 316 [C] | PASS | No blank back seen in 276 samples or in the 2K strips. The S02 mic is a grey box with a white panel (a designed face, not a back). |
| 318 [C] | PASS | camstill: no still run over 30 f. The S21 ending keeps a slow move (diff 1.3-1.6). |
| G1 floats / detached limbs / mittens / hair / hat gap | PASS | FLOAT 0, armprobe 0. No detached arm, leg or mitten, no floating hair and no hat gap in 2K crops: S02 f110, S03 f270, S04 f351, S09 samples, S11 f812, S12 f1020, S18 f1380. |
| G2 nothing through anything / occprobe 0 | FAIL (minor) | occprobe: 4 entries (S08 kid 0.12, S08 dad candle 0.12, S10 door 1.0 declared, S11 Richards mic 0.12). The Bears player's arm pokes past the closed door f700-712. The candle flame overlaps the dad's cheek f556-600. The mic head overlaps Richards' chin f840 and f960-962. |
| G3 camera grazes / foreground sweep | FAIL (minor) | S10 lamp shade sweeps the lower third f726-740. S02 foreground pillar f105-130. |
| G5 faces covered / main characters in frame | FAIL (minor) | No hand or arm crosses a face: S01, S04, S08 and S20 every 2nd frame, S12 every 4th. S18 and S12 are fixed. Main characters cut by an edge during pans: S10 Richards f696-708, S10 Bears player f726-728, S11 Richards f836-846 and f956-962. |
| G6 lettering whole / pole on lettering / signs in or out | FAIL (minor) | The pillar cuts ON AIR f105-118. LIONS enters cropped f336-339. BALL PARK is cut by the top edge f366-378. S11 calendar leaves cut f820-832. S16 scoreboard leaves cut f1242-1250. TICKETS is overlapped f1050-1052. |
| Work touches material / facts as props | FAIL (CRITICAL) | Painter: the brush is in his lowered hand, and the raised empty mitten sits 50-60 px below the paint front f348-353. Calendar: no pen or marker ever touches the circle (pre-circled from f664). Cash: shown on the desk (PASS), but never lifted or fanned (empty hand f246-276). Operator: her mitten touches the board f856-930, but she holds no plug. Map lamps light (PASS). |
| Named actions (5+) | FAIL (minor) | 2 of 6 within +-3 f (table above): door 5 f, blind 6 f, score and calendar 1 f snaps |
| Retime motion | FAIL (minor) | S09 push between words. Door, blind, whip and S04 pan are too fast. S18 arm drops in 2-3 f. |
| Must-have 1 scene time | PASS | VO 186 tokens / 54.18 s = 3.43 w/s. Shots under 2 s 38 %, over 4 s 24 %, median 2.10 s (join midpoints). Camera moving 94.0 %, no still run over 30 f. Dissolves 6-10 f visible. |
| Must-have 2 music | PASS (audio verifier owns this) | ebur128 on mix.wav: I -14.0 LUFS. mixlog: bed_under_vo 14.8 dB (integrated). Bed stem on 3 s windows: std 2.32 dB (bottom of 2.3-4.0); last 9 s +3.6 dB over the first 9 s. No ducking in the log. |
| Must-have 3 sets and bodies | FAIL (CRITICAL) | S18 f1380: torso 0.79 H, legs 0.96 H, total 2.75 H, mitten 8.9 % H. Builder sheet: 0.89 / 1.12 / 3.00 H. Target 1.00 / 1.25-1.28 / 3.2-3.35. Noodle arms except the S10 T-pose sticks; no fingers. |

## Other defects noticed
- S10 f716-724: the Bears player stands in a rigid T-pose with straight stick arms (not noodle arms).
- S10 f734-736: small purple shapes at the lower-left edge.
- S03 and S10: the "29 THANKSGIVING" calendar is already circled before the booking (S03 f181-308).
- S11 f956-962: Richards enters greyed and dark-faced.
- S16 f1250-1264: an empty field with no character for about 0.5 s during the whip.
- S19: not at dusk, and no final scoreboard (shot list).
- S21 f1592-1600: family members cut at both edges as the payoff shot opens.
- S12: the family has their backs to the radio rather than leaning in.
- S01: the kid never goes deadpan on "lost".
- COMMON's mix gains (BED_GAIN -14.07) differ from audio/mixlog.txt (gain -12.47). This is for the audio verifier.

**Count: 38 rows. PASS 24, FAIL 14. CRITICAL 2 (work touches material / facts as props; must-have 3). Minor 12: K7, K8, K9, F3, 306, 312, G2, G3, G5, G6, named actions, retime motion. Must-have 1, must-have 2 and R08 PASS.**
