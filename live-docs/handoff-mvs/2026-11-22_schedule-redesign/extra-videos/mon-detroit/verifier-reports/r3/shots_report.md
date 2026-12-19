# Detroit round 3: shot-by-shot verifier (slice 2 of 6)
Video: /root/det/out/det_r3_2k.mp4. sha256 f4d263cf...898a2e matches COMMON. ffprobe: h264 1440x2560, 30/1, 1652 frames, AAC 48 kHz, 55.07 s.

## Method
- I viewed all 276 six-frame samples on the 18 r3 contact sheets.
- I checked S01 (f0-104), S20 (f1518-1594), S04 (f309-365) and S08 (f523-601) at every 2nd frame at 2K. I checked suspect spots frame by frame at 2K, using ffmpeg select between(n). I verified the indexing against f6r3/f_0720.png: mean abs diff 1.27, against 30.8 for f_0726.
- Whole-video scans:
  - frame difference at 90x160 grey, every frame;
  - phase-correlation pan speed at 180x320;
  - rick-spec/metrics.py;
  - rick-spec/dissolve_curve.py.
- Blender probes ran read-only on /root/det/frozen_r3/det_r3.blend, which was never saved. occprobe ran from a scratch copy of the script that writes its json to my scratchpad, so /root/det/bridge/occprobe.json was not touched.
- I also wrote read-only scratch probes:
  - facecount: visible `_d_` face cards per head, every frame, plus a back-facing test on 39 card props;
  - camkeys: camera and target key frames;
  - events: object key events per shot;
  - S03 money-arm visibility and S11 face-card state.

**Shot table discrepancy:** the shot table in COMMON.md (S02 105-173, ..., S21 1580-1647) is the round-2 table. The video's hard cuts sit exactly at the frozen_r3/shots.json ranges: 105, 181, 309, 366, 431, 476, 603, 664, 787, 1040, 1082, 1140, 1302 and 1318. Each cut shows as one diff spike of 36-83, with neighbours of 0.0-2.2, except f309, where the next frames climb 7.7-15.2 because S04 opens on a move. The dissolves overlap at 523-528, 990-998, 1169-1175, 1455-1465, 1518-1528 and 1585-1595. All frame numbers below use shots.json: S01 0-104, S02 105-180, S03 181-308, S04 309-365, S05 366-430, S06 431-475, S07 476-528, S08 523-602, S09 603-663, S10 664-786, S11 787-998, S12 990-1039, S13 1040-1081, S14 1082-1139, S15 1140-1175, S16 1169-1301, S17 1302-1317, S18 1318-1465, S19 1455-1528, S20 1518-1595, S21 1585-1651.

## Probe re-runs (output)
- armprobe.py: `ARMPROBE 0 samples 0 pairs`.
- occprobe.py (MIN=0.08). Rule 276 [C] asks for an empty report; it is not empty. Visually, every face is clear in the every-2nd-frame 2K checks of S01, S08 and S20. The hits look like the arm cards' transparent quads, but the probe is still not at 0, and the builder's note omits S08.
  - S01_gma 0-104, max 0.12 (mom arm and body)
  - S01_kid 0-104, max 0.64 (dad arm-1)
  - S01_mom 2-104, max 0.32 (dad remote arm and body)
  - S08_kid 523-601, max 0.28 (S08_dad_arm-1): new, and not mentioned by the builder
  - S10_bear 692-714, max 1.0 (odoor_ink): the declared occlusion behind the door
  - S20_gma 0.12, S20_kid 0.8 (dad drumstick arm and body), S20_mom 0.36
- check_scene.py: `static 427 dynamic 1155 / CHECK_FLOAT PASS 0 / CHECK_WALKCLIP PASS 0`.
- camstill.py: `moving 93.7 %, still runs >30f: []`. Runs over 8 f: (78-89 S01), (594-602 S08), (788-797 S11).
- camrules.py:
  - All 20 joins `ok`, `JOINCHECK 0 PASS`. S20>S21: end-push 0.989, start-push 1.513.
  - `LOWCAM S16`: max pitch up 29.1 deg at f1217. This is the accepted exception. Every other shot is at 8.0 deg or less.
- facecount (my probe, every frame, every head in frame):
  - Every head has exactly 1 visible face card, except S11.
  - In S11, S11_op has 5 cards and S11_rich has 11 cards, all visible and with no animation at all (no hide_render keys, same location, f787-998). The render shows one card, apparently by draw order.
  - The S08 grandpa double cards from round 2 are gone.
- Back-facing test on 39 card props (calendars, papers, banners, map, poster, scoreboard, ON AIR, gate sign, pictures): only `map_fr` (the map's frame box, f834-998) flags. The map face itself is readable in every sample.
- Event counter (key events per shot, upper bound): 34.8/s overall; the lowest are S06 at 4.0/s and S11 at 7.6/s.

## Round-2 FAILs re-checked
| round-2 FAIL | now | new evidence |
|---|---|---|
| C4 (S08 grandpa 2 cards f555, f564, f569) | FIXED | facecount: S08 has 1 card every frame; 2K grandpa crops f523-602 show 1 face. New risk in S11: 5 and 11 unkeyed stacked cards (see C5/R08). |
| C6 lips miss "Football on a" and "eat" | FIXED | The quote runs 526.2-598.2 (words +0.1 s). Mouth shapes change from f527 (open) through f597, and are closed from f598 (2K crops f523-540 and f586-602 every frame). |
| G6 lettering | PARTLY FIXED | Fixed: S06 side papers are inside the frame; S09 calendar is fully out; S03 seller is in frame. Still: S02 ON AIR is cut by the foreground pillar f105-125 ("ON", "ON A"), whole from f129. LIONS enters cropped by the frame edge during the pan f336-338. S16 scoreboard leaves cut f1248. S11 calendar is cut while leaving f822-834. |
| Work touches material | NOT FIXED | See the 316/work row. Calendar circle pops on camera at f727>728. Painter's S pops in 1 frame (f353>354), hand not at the letter. No cash is ever visible in S03. Operator's face never changes in S11. |
| G5 main characters in frame | NOT FIXED | S18: Richards' head is cut by the right edge from f1422 (about 15 %) to about half at f1446-1452 (one eye at the edge), during "they never stopped". S10: the Bears player is half out at f726. S11: Richards' face is half out at f834-840. S12: the third character is cut at the left edge for the whole shot. |
| G3 lamp-shade sweep (S10) | NOT FIXED (known) | An out-of-focus green shade fills the lower frame f716-740. New: an out-of-focus pillar sweeps across S02 f105-130 and hides ON AIR. |
| G2 occprobe not empty / arm beside door | NOT FIXED | occprobe has 7 entries (above). The Bears player's arm shows past the closed door's edge f708-712, before the door opens at f712-716 (2K crops). |
| K7 | NOT FIXED | 11 of 20 |
| K8 | NOT FIXED | 14 of 39 interior keys on a noun |
| K9 S16 whip | NOT FIXED (known) | Diff 15-30 over f1225-1271 (video median 2.78). Pan 23.9 % W/f at f1268; 7.7-19.3 % over f1266-1271. |
| 306 second clause | NOT FIXED | S21 first frame after the dissolve: 13.79 against a shot median of 1.28 (10.8x). S08: 3.6x. |
| 312 | NOT FIXED | Longest shot is S11 at 6.92 s |
| F3 prop pops | NOT FIXED | Circle f727>728; S of LIONS f353>354; a collapsed SOLD OUT strip overlaps the TICKETS lettering f1050-1051. |
| Named actions | NOT FIXED | Door 4 f; SOLD OUT 6 f (below) |
| Retime motion | PARTLY FIXED | S18 arm now holds 6-14 f between 2 f snaps (f1338-1400; round 2: 2-4 f). Door and blind are too fast; S16 whip. |
| Must-have 3 | NOT FIXED (known, rig unchanged) | Measurements below |

## Per-shot table
| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-104 | Every 2nd frame at 2K: no arm or hand crosses any face. The remote arm pumps low with small 2-4 f steps (f20-58), which reads as cheering, not jitter. occprobe hits kid 0.64 and mom 0.32, but the faces are visibly clear. Still run f78-89 (12 f, allowed). |
| S02 105-180 | An out-of-focus foreground pillar sweeps across the right third f105-130 and cuts ON AIR to "ON" / "ON A" (f105-125); the sign is whole from f129. The mic face is a blank white card (f108-180; reads as a mic, not counted as a back). |
| S03 181-308 | Seller in frame: fixed. Cash: S03_rich_arm1_arm_money is visible f181-308 in the blend, but that arm hangs behind the desk (2K f270). The raised hand is an empty mitten dot f258-276 (2K crops). No cash is ever on screen for "$8,000"; the "radio man holds the cash up" change is not visible. |
| S04 309-365 | The S of LIONS appears complete in 1 frame (f353 "LION" > f354 "LIONS"). The painter's raised hand stays under the sign's lower border about 60-80 px right of the S (2K f350-357); no brush is visible. LIONS enters cropped during the pan (f336-338). Fast opening truck: pan 7.0 % W/f at f332. No arm over a face (every 2nd frame). |
| S05 366-430 | none seen. The crowd bobs; occprobe is clean. |
| S06 431-475 | The side papers' headlines are partly hidden behind the held paper ("IRS WIN PENNANT", f432-474). This is occlusion by a prop, not the frame edge (minor). |
| S07 476-528 | none seen (player stands; camera pulls back) |
| S08 523-602 | Lip-sync now covers the quote (f527-597). One face card per frame. occprobe S08_kid 0.28 (dad's arm card), but the kid's face is visibly clear at every 2nd frame. Arms of the diners cross over the lamp and candle area (f531-561), not over any face. |
| S09 603-663 | Calendar out: fixed. The crash push (keys 624.6 to 640.0) lands 6.4 f after "radio" and 8.6 f before "guy" (not on a noun). A huge blurred mic head grows in the lower foreground (f636-660); it reads as a foreground prop. |
| S10 664-786 | The Bears player's arm pokes past the closed door edge f708-712, then the door slides open in 4 f (f712-716). He holds a T-pose with straight horizontal arms (f714-726), half out of frame at f726. The lamp shade sweeps the lower frame (f716-740). The calendar is in frame un-circled f714-727 and the red circle pops on in 1 frame at f727>728 (red pixels 29,005 > 36,795; 2K crops). The circle was meant to happen off camera, and lands about 31 f before "Thanksgiving" (759.0). A flat plum phone silhouette enters the right edge f730-736. |
| S11 787-998 | Faces frozen: the operator shows the identical "happy" face for f840-984 (18 2K samples) and Richards the identical face f787-835. The blend has all 5 / 11 face cards visible and unkeyed. The operator never talks into the headset; no mouth changes at all. Calendar cut at the left edge while leaving (f822-834). Richards half out of frame f834-840 during the pan. Richards now holds a phone receiver (2K f800): good. |
| S12 990-1039 | The third character is cut by the left edge for the whole shot. The two leads' arms cross each other (f999-1008), but no face is covered. |
| S13 1040-1081 | SOLD OUT rolls down f1050-1056 (6 f) with the clerk's raised hand at its lower corner f1054-1056; the "sold" camera key is 1054.2. A collapsed SOLD OUT strip overlaps the TICKETS lettering f1050-1051. The second character is cut at the left edge f1056-1081. |
| S14 1082-1139 | none seen |
| S15 1140-1175 | none seen |
| S16 1169-1301 | Whip: diff 15-30 over f1225-1271, pan up to 23.9 % W/f at f1268 (known). LOWCAM 29.1 deg (accepted). Score flips as a hard swap f1227>1228 on "19" (1228.8): good. A Bears player enters cropped at the bottom right (f1230-1236). The scoreboard leaves cut (f1248). |
| S17 1302-1317 | none seen |
| S18 1318-1465 | Richards points at the calendar only until about f1342; from f1344 the calendar is out of frame and he points at empty wallpaper for about 4 s. No calendar flip shows "the next Thanksgiving, and the next". His head drifts out of the right edge (about 15 % at f1422 to about half at f1446-1452, one eye at the edge). The arm swing is now 6-14 f holds with 2 f snaps (f1344, f1364, f1370, f1384). |
| S19 1455-1528 | Edge-cut extras at top left (f1494-1518) and right (f1464-1470). Not at dusk and no scoreboard (brief). |
| S20 1518-1595 | Every 2nd frame at 2K: no arm or hand crosses any face. The grandma's raised arm stays beside her head (f1526-1536). occprobe hits kid 0.8 and mom 0.36, but the faces are clear. |
| S21 1585-1651 | The push starts inside the dissolve (first frame after it 10.8x the shot median: rule 306 second clause). Family members are cut at both edges at f1596-1602 as the shot opens. The poster is whole with its border f1602-1650. The push lands on "turkey" (key 1607.8 against 1607.4). |

## Retime check
These land within 4 f of their word:
- SOLD OUT f1050-1056 ("sold" 1054.2)
- score swap f1228 ("19" 1228.8)
- S of LIONS f354 ("Lions." 350.4, +3.6)
- door f712-716 ("unbeaten" 707 / "Chicago" 721.8)
- lips on the quote
- S21 push ("turkey" 1607.4)

Misses:
- The calendar circle f728 lands about 31 f before "Thanksgiving" (759.0), on "Chicago".
- The S09 crash push lands between "radio" and "guy".

Too fast after the retime:
- door 4 f
- SOLD OUT blind 6 f
- S16 whip
- S04 opening pan peaking at 7.0 % W/f

No 1-frame pops at cuts: every hard cut is a single spike with clean neighbours (N-001).

## Named actions vs RENDER_SPEC_v1.5 section A (travel, +-3 f)
| action | frames | travel | spec | result |
|---|---|---|---|---|
| S13 clerk lifts his arm | f1044-1048 | 4 f | lift 6 (4.5-18) | PASS |
| S18 Richards re-points on "Thanksgiving" | f1342-1344 | 2 f | point 5 | PASS (edge of +-3) |
| S03 Richards drops his point to the seller | f279-282 | about 3 f | point 5 | PASS |
| S10 door slides open | f712-716 | 4 f | push 13.5 (slide asset 19.25) | FAIL (9.5 f short) |
| S13 SOLD OUT blind drops | f1050-1056 | 6 f | drop 13.5 (slide 19.25) | FAIL (7.5 f short) |
| S16 score swap | f1227>1228 | 1 f hard swap | asset rotate 9.5 | FAIL (snap, though it reads as a scoreboard flip) |

## Joins
Dissolves (dissolve_curve.py on the overlap midpoints; frames 0-based):

| join | overlap | visible | 10-90 % core | fit error |
|---|---|---|---|---|
| S07>S08 | 523-528 | 523-528 (6 f) | 4 | 0.02 |
| S11>S12 | 990-998 | 991-997 (7) | 7 | 0.05 |
| S15>S16 | 1169-1175 | 1170-1174 (5) | 5 | 0.06 |
| S18>S19 | 1455-1465 | 1456-1464 (9) | 7 | 0.08 |
| S19>S20 | 1518-1528 | 1519-1527 (9) | 7 | 0.03 |
| S20>S21 | 1585-1595 | 1587-1595 (9) | 8 | 0.14 |

K7: 11 of 20 joins within 3 f of a phrase onset (+0.1 s).
- OK: S05, S06, S07, S08 (dissolve midpoint 525.5 against "Football" 526.2), S09, S11, S13, S14, S15 ("with" 1139.4), S17, S18.
- Misses:
  - S02 105 (-18.6 to "In")
  - S03 181 (mid-phrase)
  - S04 309 (+7.8 to "moved")
  - S10 664 (-14.0 to "He")
  - S12 990 (mid-phrase)
  - S16 1169 (-19.6)
  - S19 1455 (-5.4 to "So")
  - S20 1518 (mid-phrase)
  - S21 1585 (mid-phrase, "plans" 1591)

K8: 39 interior camera keys (all Bezier). 14 land within 2 f of a noun, name or number:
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

The others land on function words, verbs, pauses or misses: 137.4, 235.9, 331.4 "and", 344.4 "the", 393.8 "was", 453.1, 507.4, 557.0, 624.6 "the", 640.0, 696.5, 737.0, 755.0, 836.7 "and", 857.0 "on", 937.3 "to", 1054.2 "sold", 1205.8 "lost", 1218.4, 1244.7, 1271.7 "their", 1373.2 "next", 1441.0 "stopped", 1493.1 "very", 1629.9.

The climax crash push lands on "turkey" (diff 16 at f1600-1606).

## Body proportions (must-have 3): method
2K frames; H = head width, measured outer ink to outer ink at the widest row of the head disc. Hats and helmets are excluded; the head top is taken as head bottom minus H (round disc). Measurements:
- torso: head-disc bottom outer ink to body-bean bottom outer ink;
- legs: body bottom to the lowest leg-ink pixel above the cast shadow;
- total: head top to soles.

| body | head width H | torso | legs | total |
|---|---|---|---|---|
| S07 player, f480 (camera 1.3 m, pitch +8 deg) | about 185 px (fill 163 + ink about 2x11) | 250 to 440 = 190 px, 1.03 H | 440 to 689 = 249 px, 1.35 H | 624 px, 3.37 H |
| S19 Richards, f1506 (camera 2.7 m, pitch -4 deg) | 376 px (ink 132 to 508) | about 0.83 H | about 1.27 H | about 3.10 H |

Richards' body bottom is at about y 668 in the crop, but the caption "first" covers the hip, so his torso is ±15 px.

Spec (v1.7 must-have): torso 1.00, legs 1.25-1.28, total 3.2-3.35. Neither body is in range on all three. The player's legs are stretched by the low camera, but stay under rule 310's 1.40.

Other must-have 3 checks:
- Ink: outline pixels RGB (51,27,47) and (47,31,57); plum, not black.
- Outline on Richards f1506 at row 147: shaded side about 21 px, lit side about 12 px (1440 wide). That is about 16 / 9 px at 1080 wide, ratio 1.75.
- Mitten dot about 44 px = 11.7 % H; no fingers.
- Raised arms are curved noodles (f1506, f1047); the S10 T-pose arms are straight sticks.

## Item table
| ID | result | evidence |
|---|---|---|
| C4 | PASS | Exactly one face visible per head on every 2K check. facecount gives exactly 1 card per head every frame outside S11. In S11 all 5 / 11 cards are visible and unkeyed, but the render shows one face (18 operator crops f840-984 and 9 Richards crops f787-835). Round-2 S08 doubles fixed. |
| C5 | FAIL (minor) | More than 10 expressions seen (smile, laugh, o-shock, wink, sweat, tongue-out, squint, deadpan, grimace, closed-eye laugh, wide-eye). The cadence fails in S11: the operator holds one face for f840-984 (4.8 s, no deadpan), and Richards f787-835. |
| C6 | PASS | The quote (Football 526.2 to eat. end 598.2) is lip-synced f527-597, closed f598 (2K crops every frame). Narration lip-sync is allowed by revised rule 185. |
| C8 | PASS | check_scene WALKCLIP 0, FLOAT 0. No person pops in or out at any cut (single diff spikes). The door reveals the Bears player (f712-716). No gliding seen. |
| K1 | PASS | camstill moving 93.7 %; longest still run 12 f (f78-89). metrics diff<0.5: 1.5 % of frames, no run of 6 f or more. |
| K2 | PASS | metrics.py diff median 5.08 |
| K3 | PASS | 20 joins in 55.07 s = 3.63 per 10 s |
| K4 | PASS | 6 dissolves of 5-9 f visible (overlaps 6-11 f), smoothstep-like fits (err 0.02-0.14). 14 hard cuts (free under rule 290 revised). No overlap at hard cuts. |
| K5 | PASS | Visible 6, 7, 5, 9, 9, 9 f |
| K6 | PASS (clone rule 137 wins over the scorecard's ">= 50 %") | Bridged: S15>S16 turkey to scoreboard same spot (f1170), S19>S20 Richards head to dad head (f1522), S20>S21 wall pictures to poster (f1590). That is 3 of 6 = 50 %. |
| K7 | FAIL (minor) | 11 of 20 (list above) |
| K8 | FAIL (minor) | 14 of 39 keys on nouns (36 %). Rule 315 needs 12 of 14 (86 %). The climax push on "turkey" is good; the S09 crash push lands between words. |
| K9 | FAIL (minor; known) | S16 whip f1225-1271: diff up to 30.2, pan 23.9 % W/f at f1268 |
| F1 | PASS | h264 1440x2560, 30 fps, AAC 48 kHz |
| F2 | PASS | 55.07 s |
| F3 | FAIL (minor) | No black or frozen frames (no black box in 276 samples; diff scan). Prop pops: calendar circle in 1 frame on camera (f727>728); S of LIONS in 1 frame (f353>354); SOLD OUT strip over TICKETS (f1050-1051). |
| N-001 | PASS | All 14 hard cuts are one diff spike with clean neighbours (for example 104>105 62.4, neighbours 0.5 / 0.3) |
| R04 | PASS | motion median 5.08 (Dresden 2.45-3.34) |
| R05 | PASS | Still frames 1.5 %; longest still run 12 f |
| R08 | FAIL (CRITICAL, [C] tag) | S11, the longest held shot (6.92 s), has static faces: the operator's face is identical f840-984 and Richards' face f787-835. The blend has no face keys in S11. Other held shots change faces (S01, S08, S12, S16 bench). |
| R12 | PASS | 6 dissolves 5-9 f, smoothstep-like, varied |
| R13 | PASS | 3 of 6 bridged |
| 306 [C] | FAIL (minor) | Main clause PASS (JOINCHECK 0). Second clause FAIL: first frame after the S21 dissolve is 10.8x the shot median (push already running, start-push 1.513), and S08 is 3.6x. |
| 312 | FAIL (minor) | Longest shot S11 6.92 s (join midpoints); no 8-12 s packed take |
| 313 | PASS | Key events 34.8/s overall (upper bound); every shot at or over 4.0/s |
| 316 [C] | PASS | The back-facing probe flags only map_fr (frame box; map readable). No blank back seen in 276 samples. |
| 318 [C] | PASS | No still run over 12 f; the ending keeps moving (diff 0.4-1.3 per frame f1625-1650) |
| G1 floats / detached limbs / mittens / hair / hat gap | PASS | check_scene FLOAT 0. No detached arm, leg or mitten, floating hair or hat gap seen in the samples or the 2K crops (f270, f480, f800, f1047, f1506). The S10 phone silhouette at the right edge f730-736 is noted below. |
| G2 nothing through anything / occprobe 0 | FAIL (minor) | occprobe has 7 entries (rule 276 [C] wants none); faces are visibly clear. The Bears player's arm shows past the closed door edge f708-712. |
| G3 camera grazes / foreground sweep | FAIL (minor) | S10 lamp shade sweeps the lower frame f716-740. S02 foreground pillar sweeps f105-130 over ON AIR. |
| G5 faces covered / main characters in frame | FAIL (CRITICAL) | No hand or arm crosses any face: S01, S04, S08 and S20 every 2nd frame at 2K, S12 every 3rd. Main characters leave frame: S18 Richards' head cut about 15 % at f1422 to about half at f1446-1452 while he speaks; the change log says S18 keeps him in frame. Also S10 Bears player half out f726, S11 Richards half out f834-840, S12 third character cut for the whole shot. |
| G6 lettering whole / pole on lettering / signs in or out | FAIL (minor) | S02 ON AIR cut by the foreground pillar f105-125. LIONS enters cropped f336-338. S11 calendar leaves cut f822-834. S16 scoreboard leaves cut f1248. TICKETS overlapped f1050-1051. Fixed since round 2: S06 papers, S09 calendar, S03 seller. |
| Work touches material / facts as props | FAIL (CRITICAL) | Calendar: in frame un-circled f714-727, the circle pops at f728 with no pen; the "circled while off camera" change is not true. Painter: S appears in 1 frame (f354), hand under the border 60-80 px from it, no brush. Cash: never visible; the money arm is behind the desk (2K f270), the raised hand is empty (f258-276), and the $8,000 fact has no prop. Operator: face and mouth never change f840-984, so she does not talk into the headset. Map lamps do light (f864+), and SOLD OUT is pulled by the clerk's hand (f1054-1056): those PASS. |
| Named actions (5+) | FAIL (minor) | 3 of 6 within +-3 f (table above): door 4 f, blind 6 f and score snap 1 f are too short |
| Retime motion | FAIL (minor) | Calendar circle 31 f early; door, blind and whip too fast; S09 push between words. S18 pumping improved (6-14 f holds). |
| Must-have 1 scene time | PASS | VO 186 tokens / 54.18 s = 3.43 w/s. Shots under 2 s 38 %, over 4 s 24 %, median 2.10 s (join midpoints). Camera moving 93.7 %, longest still 12 f. Dissolves 5-9 f visible (6-11 overlap). |
| Must-have 2 music | PASS (borderline gap; audio verifier owns this) | ebur128: I -14.0 LUFS, LRA 2.2. Bed stem x -12.47 dB, 3 s windows (channels averaged): std 2.94 dB; last 9 s +5.1 dB over the first 9 s. VO-bed gap: 14.8 integrated (mixlog) and 14.3 on my 3 s means against vo_st.wav (indicative, 0.1 under 14.4). No ducking (no bed dip in the change log). |
| Must-have 3 sets and bodies | FAIL (CRITICAL; known, rig unchanged) | Player f480: torso 1.03, legs 1.35, total 3.37 H. Richards f1506: torso about 0.83, legs about 1.27, total about 3.10 H. Ink plum (51,27,47); outline about 2x thicker on the shaded side (ratio 1.75); mittens 11.7 % H; no fingers. Mostly curved noodle arms, but S10 T-pose sticks. |

## Other defects noticed
- S11: the blend has all 5 operator and 11 Richards face cards visible and unkeyed (stacked coplanar cards; rule 228 flicker risk). The face animation for S11 appears to have been lost, probably in the warp_det re-keying.
- S18: Richards points at empty wallpaper from f1344; the calendar is out of frame and never flips for "the next Thanksgiving, and the next".
- S10 f730-736: a flat plum telephone silhouette slides in at the right edge with no fill. It reads as a dark blob.
- S02: the wall clock has no hands, and the mic is a blank white card (f108-180).
- S21 f1596-1602: family members are cut at both frame edges as the payoff shot opens.
- S19: not at dusk, no final scoreboard (brief).
- COMMON.md shot table is stale (round-2 ranges); shots.json matches the video.

**Count: 38 rows. PASS 22, FAIL 16 (CRITICAL 4: R08, G5, work touches material / facts as props, must-have 3; minor 12: C5, K7, K8, K9, F3, 306, 312, G2, G3, G6, named actions, retime motion).**
