# Detroit round 2: shot-by-shot verifier (slice 2 of 6)
Video: /root/det/out/det_r2_2k.mp4. sha256 starts 20a24705795c42bd950c (matches COMMON). ffprobe: h264 1440x2560, 30/1, 1647 frames, AAC 48 kHz, 54.90 s.

Method:
- Viewed all 275 six-frame samples on the 18 r2 contact sheets.
- Checked S01 (f0-f104), S04 (f304-f362) and S20 (f1520-f1590) at every 2nd frame at 2K.
- Checked every suspect spot frame by frame at 2K, using ffmpeg select. I verified the frame indexing against f6r2/f_1050.png (mean abs diff 0.32 against 5+ for the neighbouring frames).
- Ran a whole-video frame-difference scan (90x160 grey, every frame), phase-correlation pan speed (180x320), rick-spec/metrics.py and rick-spec/dissolve_curve.py.

Builder probes: I re-ran them read-only on /root/det/frozen_r2/det_r2.blend. The blend's sha256 starts ed2049a7f1138f73 before and after, so it is unchanged. occprobe ran from a scratch copy, so /root/det/bridge/occprobe.json was not written.

I also wrote three read-only scratch probes:
- facecount: visible face cards per head, every frame.
- camkeys: camera and target key frames.
- events: object key-frame events per shot.

## Probe re-runs (output)
- armprobe.py: `ARMPROBE 0 samples 0 pairs`. Weak evidence: it models straight 2-point arm cards. My every-2nd-frame checks of S01, S04 and S20 found no arm over a face.
- occprobe.py (MIN=0.08):
  - `OCC S05 S05_x2_kid34 423-423 n 1 max 0.08 [S05_x3_fanold_arm]`
  - `OCC S08 S08_dad 543-573 n 14 max 0.08 [S08_kid_d_happy]`
  - `OCC S10 S10_bear 684-712 n 15 max 1.0 [odoor_ink]`. This is the declared occlusion behind the door.
  - Rule 276 requires an empty report. Two hits sit at the limit. The S08 dad's face is cut by the left frame edge at f560, and no covering is visible in frame.
- check_scene.py: `static 441 dynamic 1156 / CHECK_FLOAT PASS 0 / CHECK_WALKCLIP PASS 0`.
- camstill.py:
  - `CAMSTILL moving 95.8 % still runs >30f (not ending): []`
  - runs >8 f: `(787, 795, 'S11')`
- camrules.py:
  - All 20 joins `ok`, `JOINCHECK 0 PASS`.
  - `LOWCAM S16`: max pitch up 29.1 deg at 1209 (scoreboard look-up). No other low camera.
- facecount (every frame, every head): `FACECOUNT 3`, `S08_gramps 2 cards` at f555, f564 and f569.
  - At 2K the grandpa's outline and eyes darken for 1 frame each time.
  - At f555 the face changes for that frame (round open lenses, flat mouth).
  - Round 1's zero-card frames (f0, f353, f468, f665-668) are gone.
- camkeys: 40 interior Bezier keys (list under K8).
- events: object key events, from S06 7.8/s up to S05 295/s; 41.7/s over the whole video. This is an upper bound because loops count as events.

## Round-1 FAILs re-checked
| round-1 FAIL | now | new evidence |
|---|---|---|
| C8 / F3 pop-ins (f0 family, f353 S04 cast, f468 newsboy, f665-669 Richards, f714 Bears player) | FIXED | Frame diff f0>1 is 0.17. Each cut is one spike, with normal frames before and after (for example 362>363 is 54.3; 361>362 is 1.6; 363>364 is 3.1). facecount finds no zero-card frames. The door slides open f706-f714 and reveals the Bears player; no pop. |
| N-001 stray frames at hard cuts | FIXED | The diff scan shows no non-cut spike next to any of the 14 hard cuts. |
| C6 lips on the quoted line | PARTLY FIXED (still FAIL minor) | Grandpa lip-syncs f538-f586: shapes change every 2 f from "holiday?" to "and". His mouth stays closed through "Football on a" (f521-f536) and "eat!" (f587-f593); see the grandpa crops every 2 f. |
| G6 lamp pole cuts LIONS | FIXED | The pole stays behind the players and clear of all lettering (f304-f326). LIONS is clean f344-f362. |
| G6 other lettering | NOT FIXED | S06 side newspapers are cut by both frame edges for the whole shot (f429-f474: "IS WIN PENNANT", "GERS WIN PENNANT"). S09 calendar "9" is cut at the left edge (f596-f618). New: S02 ON AIR sign is cut at the right frame edge for the whole shot ("ON" f108, "O" f138). |
| Work touches material: painter | PARTLY FIXED | The painter is on the ladder and his raised hand touches the banner's lower border (f346-f362). No brush is visible at 2K, and LIONS is fully lettered when it enters (f344). The painting is not shown. |
| Work: pen at the calendar circle | NOT FIXED (known) | The red circle appears complete in 1 frame at f755: red-pixel count 130,896 at f754, 147,697 at f755. No pen at f744-f760. A dark stick passes the right edge at f732-f736, far from the calendar. |
| Work: operator plugs | NOT FIXED | Plugs are held up in a V above the board's top rim and point into the map area (2K f882). They never touch a jack. |
| Work: S03 money | NOT FIXED | Richards' hand points mid-desk at shoulder height with no cash (f266-f272). The cash appears in the seller's own hand at f276, with no hand-to-hand pass (2K crops f266-f278). |
| G3 lamp-shade sweep S10 | NOT FIXED | A large out-of-focus green shade sweeps the lower frame f716-f730 (phase-corr spike at f732). |
| K7 phrase-onset joins | NOT FIXED | 11 of 20 (list under K7) |
| K8 nouns | NOT FIXED | 16 of 40 interior keys within 2 f of a noun |
| K9 S16 whip | NOT FIXED (known) | f1215-f1267: frame diff up to 31.0 against a video median of 3.03. Pan speed max 18.7 % W/f at f1263; 21 frames over Rick's p90 of 2.8 % W/f. |
| 306 second clause | NOT FIXED | S21 first frame after the dissolve has ratio 11.5x the shot median (14.52 / 1.26). S08 ratio is 2.4x. |
| 312 long take | NOT FIXED | Longest shot S11 is 6.88 s |
| Must-have 1 | FIXED | see table |
| Must-have 2 | FIXED (borderline gap) | bed std 2.86 (round 1: 1.63) |
| Must-have 3 | PARTLY FIXED | Ink is now plum, RGB (56,33,47), sat 0.41-0.45, at f110/f1302/f1350; there is no magenta at f1302 (round 1: 55,185 px). Leg length is unchanged (known). |
| Other round-1 notes | NOT FIXED | S03 seller's head is cut about 30 % by the left edge for the whole shot (f174-f302). S13 SOLD OUT is a 1-frame pop (now f1052). S18 arm pumping (below). S01 arm flapping (below). |

## Per-shot table (0-based video frames)
| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-104 | The fourth family member (yellow, left) is cut by the frame edge for the whole shot (f0-f104); the brief says a family of four. The dad's arms change pose every 2-4 f (every-2nd-frame strip f6-f60), with no holds near Rick's median of 26 f; it reads as flapping after the retime. No arm crosses a face in the every-2nd-frame check. No TV back in the foreground (brief). |
| S02 105-173 | The ON AIR sign is cut by the right frame edge for the whole shot (f108 "ON", f138 "O"). |
| S03 174-302 | The seller's head is cut about 30 % at the left edge (f174-f302). There is no hand-to-hand cash pass: Richards points empty-handed (f266-f272), and the cash appears in the seller's hand at f276. |
| S04 303-362 | The LIONS sign enters cropped ("LI" f338, "LIO" f340-f342, "LION" f344) during a fast pan: max 5.4 % W/f at f340, 6 frames over 2.8. The painter's hand touches the banner's lower border, but no brush is visible and the letters are already complete (f346-f362). Lamp pole: fixed. No arm over a face (every 2nd frame). |
| S05 363-428 | The crowd stands and bobs; nobody "pours into the gate" (f366-f426). occprobe: f423 kid at 0.08. |
| S06 429-474 | The side newspapers' headlines are cut by both frame edges for the whole shot (f432-f474). |
| S07 475-523 | none seen. The player stands while the camera pulls back (f476-f518). |
| S08 519-595 | Lips miss "Football on a" (f521-f536) and "eat!" (f587-f593). Grandpa has two face cards at f555, f564 and f569 (1-frame dark-outline flicker; at f555 the face changes for one frame). The left diner (dad) is cut by the left edge and has a grey-shaded head. occprobe: dad 0.08 at f543-f573. |
| S09 596-657 | The calendar is cut at the left edge (f596-f618), then leaves. The crash push (keys f617-f633, 16 f) lands between "radio" (626.4) and "guy" (641.4), not on a noun. |
| S10 658-785 | Richards is cut by the right edge, then leaves frame as the camera pans (f696-f704). The Bears player's arm shows beside the closed door edge before it opens (f700-f709), which reads as an arm through the door. The door opens in about 8 f (f706-f714). The lamp shade sweeps the lower frame (f716-f730). The red circle pops in 1 frame with no pen (f755). The player stands in a T-pose with straight horizontal arms (f712-f722). |
| S11 786-996 | Still run f787-f795 (9 f). The operator's plugs never reach the jacks (held above the rim, f846-f960; 2K f882). The calendar is cut at the left edge while leaving (f816-f828). Richards and the operator are each half out of frame during the pan (f834-f840). |
| S12 988-1036 | A third character is cut by the left edge for the whole shot. Arms cross each other between the two leads (f996-f1008), but no face is covered (every 2nd frame f996-f1036). |
| S13 1037-1079 | The SOLD OUT placard pops on in 1 frame at f1052, with the clerk's raised hand away from it (f1049-f1051). The timing is right ("sold" 1052.4), but there is no slap or contact. |
| S14 1080-1137 | none seen |
| S15 1138-1173 | none seen (turkey and steam only, 1.2 s) |
| S16 1167-1296 | Whip-speed tilt and truck f1215-f1267 (max 18.7 % W/f at f1263; diff up to 31). The scoreboard leaves cropped (f1236-f1242). LOWCAM: pitch 29.1 deg at f1209. A Bears player enters cropped at the bottom right while the camera is tilted (f1224-f1230). The score flip lands at f1219-f1224 (on "19" 1218.6). |
| S17 1297-1313 | none seen. Ink is plum, RGB (56,33,47), at f1302. |
| S18 1314-1459 | The pointing arm pumps: up f1338-f1340, down f1341-f1342, up f1346-f1350, down f1352-f1356, up f1360. These are 2-4 f swings at each page flip (round-1 double swing, worse). Richards drifts out of frame: his face is about 70 % out at f1424 and only the head edge shows at f1430-f1459, during "they never stopped". |
| S19 1449-1522 | The brief's "stadium at dusk ... under the final score" is not shown: daylight grade, no scoreboard in frame (f1458-f1512). Otherwise none seen. |
| S20 1511-1590 | The yellow family member is cut at the left edge (f1560-f1578). The dad's remote arm swings to a new pose every 2 f (f1562-f1570). The remote tip comes near the mom's head edge at f1566 but does not cover her face. No arm crosses a face (every 2nd frame f1520-f1590). |
| S21 1580-1647 | The push-in starts inside the dissolve: first-frame ratio 11.5x the shot median (rule 306, second clause). The camera keeps creeping to the end (diff 0.3-1.3 per frame after "around" f1612.8), so there is no ending hold; that is allowed. The poster is whole with its border at f1602-f1646. |

## Retime check (actions vs words)
These land on their words within 3 f:
- SOLD OUT at f1052 ("sold" 1052.4)
- score flip f1219-1224 ("19" 1218.6)
- door f706-714 ("unbeaten"/"Chicago" 704/719)
- circle f755 ("Thanksgiving" 755.4)
- cash in hand f276 ("8,000" 274)
- S21 camera key f1602.4 ("turkey" 1602.0)
- grandpa's mouth opens f538 ("holiday" 542, 4 f early)

Too fast or jerky after the retime:
- S01 arm flapping (2-4 f holds)
- S18 arm pumping (2 f drops)
- S20 remote arm (2 f poses)
- S16 whip
- S04 pan peak 5.4 % W/f

No 1-frame pops at cuts.

## Named actions vs RENDER_SPEC_v1.5 section A (travel, +-3 f)
| action | frames | travel | spec | result |
|---|---|---|---|---|
| S18 Richards points at the calendar | f1328-f1339 | 11 f (two-stage) | point 5 (3-24) | PASS (in range) |
| S09 Richards switches the point to the left | f612-f618 | about 6 f or less | point 5 | PASS |
| S03 seller lifts the cash arm | f274-f278 | about 4 f | lift 6 (4.5-18) | PASS |
| S13 clerk raises his arm | f1047-f1051 | about 4-5 f | lift 6 | PASS |
| S10 door slides open | f706-f714 | 8 f | push 13.5 (slide asset 19) | FAIL (5.5 f short) |
| S18 arm drops at each page flip | f1340-f1342 | 2 f | no matching action; 2 f swings read as jitter | FAIL |

## Joins
Dissolves (dissolve_curve.py, overlap from shots.json):

| join | overlap | visible fit | 10-90 % core | fit error |
|---|---|---|---|---|
| S07>S08 | 519-523 | 520-524 (5 f) | 3 f | 0.04 |
| S11>S12 | 988-996 | 990-996 (7) | 7 | 0.05 |
| S15>S16 | 1167-1173 | 1169-1173 (5) | 5 | 0.06 |
| S18>S19 | 1449-1459 | 1451-1458 (8) | 7 | 0.08 |
| S19>S20 | 1511-1522 | 1513-1522 (10) | 8 | 0.03 |
| S20>S21 | 1580-1590 | 1583-1591 (9) | 8 | 0.14 |

The other 14 joins are hard cuts with abutting ranges.

Phrase-onset joins (+0.1 s mix delay, within 3 f): 11 of 20. OK at S05, S06, S07, S08, S09, S11, S13, S14, S15 ("with" 1137.6), S17 and S18. Misses:

| join | frame | distance from the nearest phrase onset |
|---|---|---|
| S02 | 105 | -13.8 to "In" |
| S03 | 174 | mid-phrase ("George" 176.4 is not a phrase onset) |
| S04 | 303 | +7.2 to "moved" |
| S10 | 658 | -14.6 to "He" |
| S12 | 988 | mid-phrase |
| S16 | 1167 | -18.6 |
| S19 | 1449 | -4.8 to "So" |
| S20 | 1511 | -9.4 to "became" |
| S21 | 1580 | -5.8 to "plans" |

Camera interior keys (40, all Bezier): 16 land within 2 f of a noun, name or number:
- Thanksgiving 50.0
- stunt 87.6
- radio 154.4
- Detroit 316.9
- Lions 350.7
- town 410.8
- holiday 542.0
- champ 689.5
- Bears 734.3
- 94 892.6
- stations 914.2
- NFL 971.4
- people 1110.0
- years 1412.5
- game 1545.4
- turkey 1602.4

The other 24 land on function words or verbs, or in pauses:
- function words or verbs: "and" 330.3, "was" 388.4, "stay" 569.4, "the" 617.1, "for" 751.2, "and" 834.9, "on" 855.3, "sold" 1052.4, "their" 1267.6, "next" 1369.6, "stopped" 1437.4, "very" 1487.6
- pause or no word: 131.4, 1624.6
- misses of 2.5 f or more: 229.3, 270.7, 452.2, 507.4, 632.9, 716.3, 935.5, 1212.6, 1235.3, 1201.6

## Item table
| ID | result | evidence |
|---|---|---|
| C4 | FAIL (CRITICAL by [C] tag; low visibility) | facecount: S08_gramps has 2 face cards at f555, f564 and f569. At 2K: a 1-frame darker outline and eyes, and at f555 a different face for 1 frame. Every other head has exactly 1 card on every frame (1647 frames). |
| C5 | PASS | More than 10 distinct expressions seen: smile, laugh, o-shock, wink, smug, frown, tongue-out, sweat drop, squint, deadpan, grin, closed-eye laugh. Changes every 6-24 f in held shots (S01 f0-104, S08 f524-592, S09, S12 f996-1036, S16 bench). |
| C6 | FAIL (minor) | The quote runs f521-f593 (words file 17.28-19.66 s, +0.1 s). Grandpa's mouth moves f538-f586 only; it is closed on "Football on a" (f524-f536) and "eat!" (f588-f594). Revised rule 185 allows narration lip-sync, so only the quote coverage is scored. |
| C8 | PASS | No person pops in or out (diff scan; facecount has no zero frames). The Bears player is revealed by the door (f706-f714). Nobody's root moves without a leg cycle: S07 player stands while the camera pulls back (f476-f518); check_scene WALKCLIP 0. |
| K1 | PASS | camstill: 95.8 % moving; longest still run 9 f (f787-f795). metrics.py diff<0.5: no run of 10 f or more. |
| K2 | PASS | metrics.py diff median 5.27 (>= 4.5) |
| K3 | PASS | 20 joins in 54.9 s = 3.64 per 10 s |
| K4 | PASS | Dissolves 5-10 f visible (overlaps 5-12 f), smoothstep-like fits (err 0.03-0.14). Hard cuts are free (rule 290 revised). No overlap at hard cuts in shots.json and no stray frames in the diff scan. |
| K5 | PASS | Visible lengths 5, 7, 5, 8, 10, 9 f (overlaps 5, 9, 7, 11, 12, 11) |
| K6 | PASS (clone rule wins over scorecard 50 %) | Bridged: S11>S12 head to head (f990), S15>S16 turkey to scoreboard (f1170), S18>S19 calendar to Richards (f1452). That is 3 of 6 = 50 %, against Rick's 41 %; clone rule 137 says no rule above 50 %. |
| K7 | FAIL (minor) | 11 of 20 joins within 3 f of a phrase onset (list above) |
| K8 | FAIL (minor) | 16 of 40 eased keys within 2 f of a noun (40 %). Rule 315 needs 12 of 14 (86 %). The S09 crash push (617-633, 16 f) lands between words. |
| K9 | FAIL (minor; known, not changed) | S16 whip f1215-f1267: max 18.7 % W/f, 21 frames over 2.8 % W/f, diff up to 31.0. No slide wipes, zoom blur or flashes. |
| F1 | PASS | h264 1440x2560, 30 fps, AAC 48 kHz |
| F2 | PASS | 54.90 s (30-78; 0.1 s under the 55-65 target) |
| F3 | FAIL (minor) | No black or frozen frames (postprobe black max 1.92 %; diff scan). Prop pops remain: SOLD OUT complete in 1 frame (f1052), the calendar circle complete in 1 frame (f755), and the cash appearing in the seller's hand (f276). |
| N-001 | PASS | No overlapping frames at hard cuts. Each of the 14 cuts is a single diff spike with clean neighbours. |
| R04 | PASS | motion median 5.27 (Dresden 2.45-3.34) |
| R05 | PASS | No still run over 9 f (camstill); metrics diff<0.5 runs all under 10 f |
| R08 | PASS | Held shots change faces (S01 8+ swaps; S08 grandpa f538-f586; S12 f1010-f1016; S16 bench f1266-f1290) |
| R12 | PASS | 6 dissolves of 5-10 f, smoothstep-like; not one fixed 5 f linear ramp |
| R13 | PASS | 3 of 6 dissolves bridged |
| 306 [C] | FAIL (minor) | Main clause PASS: camrules JOINCHECK 0; S20>S21 end-push 0.979 / start-push 1.526. Second clause FAIL: first frame after the dissolve is 11.5x the S21 median and 2.4x the S08 median. These are continuous ramps, not a visible double zoom. |
| 312 | FAIL (minor) | Longest shot S11 is 6.88 s (by join midpoints); no 8-12 s take |
| 313 | PASS | Key events 41.7/s overall (upper bound); the lowest shot is S06 at 7.8/s. All shots have at least 1 event per 2 s. |
| 316 [C] | PASS | No card prop shows its back in 275 samples (calendars incl. S18 flips f1342-f1440, newspapers, SOLD OUT, map, poster) |
| 318 [C] | PASS | camstill: no still run over 30 f; longest 9 f. The ending keeps drifting (diff 0.3-1.3 per frame). |
| G1 floats | PASS | check_scene FLOAT 0 |
| G2 clips/covered faces | FAIL (minor) | occprobe (MIN 0.08) is not empty: S05 f423 at 0.08, S08 dad f543-f573 at 0.08 (rule 276 [C] wants nothing; at the limit, face at the frame edge). The Bears player's arm shows beside the closed door at f700-f709. WALKCLIP 0. |
| G3 camera grazes / foreground sweep | FAIL (minor) | S10 lamp shade sweeps the lower frame out of focus f716-f730 |
| G5 faces covered / main characters in frame | FAIL (minor) | No arm or hand over a face (S01, S04, S20 every 2nd frame; S12 every 2nd frame; armprobe 0). Main characters leave frame: Richards' face is out at f1424-f1459 (S18) and half out at f696-f704 (S10). The S03 seller is cut about 30 % (f174-f302), and the S01/S20 fourth family member is cut at the edge. |
| G6 lettering whole / signs in or out | FAIL (CRITICAL) | Cut by the frame edge for whole shots: S02 ON AIR (f108-f168), S06 side newspapers (f429-f474), S09 calendar "9" (f596-f618). S04 LIONS enters cropped (f338-f344) and S16 scoreboard leaves cropped (f1236-f1242). The lamp-pole fault is fixed. |
| Work touches material | FAIL (CRITICAL) | Operator plugs above the board rim, not in jacks (f846-f960, 2K f882). No pen at the calendar circle (f755). No hand-to-hand cash pass (f266-f276). SOLD OUT pops without the clerk's hand (f1052). Painter's hand touches the banner border, but no brush and no lettering in progress (f346-f362). |
| Named actions (5+) | FAIL (minor) | 4 of 6 within range. The door slide takes 8 f (spec 13.5 +-3). The S18 arm drops in 2 f at the flips. |
| Retime motion | FAIL (minor) | Event timing lands on words (list above). Jerky motion: S01 arms (2-4 f holds), S18 arm pumping, S20 remote arm (2 f), S16 whip, S04 pan peak 5.4 % W/f. |
| Must-have 1 scene time | PASS | VO 184 tokens / 54.0 s = 3.41 w/s (3.4-4.1, at the floor). Shots under 2 s: 33 %; over 4 s: 24 % (same on raw ranges). Median 2.08 s (raw 2.27). Camera moving 95.8 %, no still run over 9 f. Dissolves 5-10 f visible (5-12 overlap). |
| Must-have 2 music | PASS (borderline gap; audio verifier owns this) | ebur128 on the video: I -14.0 LUFS, LRA 2.4, peak -2.0 dBFS. Bed stem x -12.47 dB, 3 s windows (channels averaged): std 2.86 dB. Bed first 9 s -33.5 dB against last 9 s -28.8 dB (+4.7, louder into the payoff). VO-bed gap: 14.2 dB on my 3 s means (vo_st.wav, indicative, 0.2 under 14.4); mixlog integrated 14.8. No ducking (bed shape is not voice-keyed per bedshape notes). |
| Must-have 3 sets/bodies | FAIL (CRITICAL; legs are a known exception) | Richards f110 full body at 2K: head width 380 px, torso 390 px = 1.03 W (PASS). Legs 460 px = 1.21 W (range 1.25-1.28). Total 1186 px = 3.12 W (range 3.2-3.35); by head height (336 px), legs 1.37 and total 3.53. Ink: darkest 3 % of head pixels is median RGB (56,33,47), sat 0.41-0.45 at f110/f1302/f1350 (plum, PASS). Outline at f1302: 45 px shaded and 27 px lit at 1440 W (ratio 1.7, about twice, PASS). Mitten hand dots about 10.5 % of head width, no fingers (PASS). Many arms read as straight sticks rather than curved noodles (S01, S18, S10 T-pose). |

**Count: 38 rows. PASS 22, FAIL 16 (CRITICAL 4: C4, G6, work touches material, must-have 3; minor 12: C6, K7, K8, K9, F3, 306, 312, G2, G3, G5, named actions, retime motion).**

## Other defects noticed
- S10 f700-f709: the Bears player's arm is visible beside the closed door before it opens.
- S08 f555: grandpa's face swaps to a different face card for 1 frame (round open lenses, flat mouth).
- S19 is not at dusk and has no scoreboard ("under the final score" in the brief).
- S11: "favors on two phones" is not visible. Richards holds his hand to his hat (f786-f834); no phone.
- S05: the crowd does not move into the BALL PARK gate (f366-f426).
- Brief compliance: players wear leather helmets with numbers 22, 7 and 3, with no logos (f306, f714, f1266).
