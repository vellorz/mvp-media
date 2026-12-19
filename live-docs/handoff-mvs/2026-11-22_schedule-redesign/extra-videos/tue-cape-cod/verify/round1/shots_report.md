# Cape Cod round 1: shot-by-shot rules (slice 2 of 5)

- **Verifier:** independent, slice 2 (shots).
- **Video:** /root/cc/out/cc_r1_2k.mp4
  - ffprobe: 1440x2560, H.264 High, yuv420p, 30 fps, 1817 frames, 60.567 s; AAC LC 48 kHz stereo.

**Method.** I looked at all 303 f6 samples as 31 labelled 10-frame montages, then took full 2K frames at 60 frame numbers for close checks. Per-frame camera data came from the frozen blend (read-only). These rule checks ran:

- the probes re-run;
- metrics.py, transitions.py and dissolve_curve.py;
- a camera dump;
- a keyframe dump of the named actions.

**Housekeeping.**
- The blend's sha256 was unchanged after every Blender run.
- Scratch work is in /tmp/claude-verify-shots/. occprobe and camcheck were copied there with their output paths redirected; nothing in /root/cc/src or /root/cc/bridge was written.
- No Rick frames were opened or copied.
- Word times below are word-file start + 0.1 s, in frames.

## Probe re-runs (frozen blend /home/user/mvp-media/render-test/cc1/cc.blend)

| probe | my output | builder claim | note |
|---|---|---|---|
| armprobe | `ARMPROBE 0 samples 0 pairs` | 0 | agrees. But the probe does not catch arm-over-head-ring on raised arms in S01/S18 (see table) |
| capprobe | `CAPHIT S01 S01_tourB f 108 n 1 "second stop."`; `CAPPROBE 1` | 1 frame, S01 f108 | agrees. Caption boxes regenerated from the current post.json are identical to bridge/capboxes.json (162 boxes) |
| occprobe MIN=0.08 | `OCC S09 S09_look 766-772 n4 max 0.24`; `OCC S10 S10_n2 1107 n1 max 0.68 [S10_n1_arm1_arm_bow, S10_n1_body]` | same 2 runs | agrees. 1107 is a 68 % face cover inside the S10 whip |
| check_scene | `CHECK_FLOAT PASS 0`, `CHECK_WALKCLIP PASS 0` | 0 / 0 | the probe passes, but by eye the S05 anchor hangs in the air with no rope 385-420, and a crate floats in mid-air at f426 (probe misses both) |
| camcheck_cc | `MOVING_SHARE 98.4`, `PITCH_UP_FAILS []`, `JOIN_306_DOUBLE_PUSH []`; S10 `ang_max 61.83` deg | 98.4 %, no double push, pitch ok | agrees. S10 ang_max 61.8 deg is the in-shot whip at 1103-1108 |
| camstill | `moving 97.7 %`, `still runs >30f []`, `runs >8f []` | 98.2 %, no run over 8 f | small disagreement (97.7 vs 98.2); passes either way |
| footprobe | `FOOTPROBE 142 of 1591` | not reported | 69 hits: S13 r0/r1/r2 sunk -0.2 m into shal_hull at every sample 1362-1410. 11 hits: S05 pil/pilB +1.5 m over the first hit surface. 38 hits: S02 sailors +0.1 m over deck. 17 hits: S08 |
| headprobe | S01 med 21 %, S03 37 % (max 45), S05 21, S06 31, S07 21, S08 28, S09 29, S10 9 (max 49), S11 31, S15 53 % (max 56), S16 28, S17 27, S18 30 | "medium-shot heads 21-30 % W" | the claim is wrong for S03 (37 %) and S15 (53 %) |

## Per-shot table (every 6th frame looked at; frame numbers are video frames)

| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-123 | **The wooden post covers the "1" of the "1620" marker:** f0, f6, f12, f18 (2K crop, f0/f12). The marker lettering is then cropped by the frame bottom at f24-30 (sign half in). A large foreground face (S01_tourB, red hat) sweeps in from the bottom-left, cut by the frame edge, at f104-123; capprobe: touches the "second stop." box at f108. The camera swings at 12.1 % W/f around f101-105 (well over Rick's push and pan peaks). The tourist's raised arm runs over the right edge of his head ring and hat brim at f60-90. |
| S02 116-214 | The sky dome edge shows as a darker band with a wavy edge across the top of frame, f126-204. No foreground layer (99 f; rule 311). Footprobe: sailors 0.1 m above deck (far, not visible). |
| S03 207-278 | Both pilgrims' heads are cut by the left and right frame edges for the whole shot (f216-270); main characters are not fully in frame. The map label "HUDSON RIVER" is cropped at the right edge throughout. Head 37 % W (headprobe). |
| S04 271-392 | Sky dome edge band at the top, f282-330. Fast pan (15.2 % W/f peak, about f342) takes the ship out of frame while the VO says "shoved it back" (ship absent f342-392). Backdrop hill cards show hard vertical cut ends at f336 and f348. Flat white shards float on the water, f348-384. No foreground layer (rule 311). |
| S05 385-510 | **The anchor hangs in the air with no rope or chain**, f385-420 (keys: z held at 3.4 until 420), then drops. The anchor flukes pass through the bowsprit beam at f400-420. A wooden crate sweeps up from the bottom and hangs in mid-air at f420-426 (foreground card sweeping across). A cut-like reframe from hull to deck at 436-446 (18.4 % W/f; transitions.py flags a 20 f blend at 440). **The green pilgrim glides about 0.82 m between 488 and 492 with no leg cycle** (S05_pil has one body card; keys y 10.62 -> 9.8 in 4 f). His face is cut by the right frame edge at f480-488. |
| S06 502-583 | **The quill never touches the page.** The quill hand stays at shoulder height, to the right of the paper, for the whole shot (f510-576; 2K f520, f560); signing arm keys only rotate -20 -> -62 deg. The second pilgrim's face is cut by the left edge, f510-546. |
| S07 576-662 | A second pilgrim is cut by the left edge, f588-612. The shadow card shows a hard straight edge, f606-624. No foreground layer until the grass at f648 (rule 311). The walk itself is fine (see section A). |
| S08 654-765 | The red-cap sailor on the right is cut by the frame edge and the mast for the whole shot (f660-762); the main speaker is not in frame. **No lip movement on the sailors' quoted line** (701-757): a 3 f strip shows only two held cards, a mustache-over-mouth card and a tongue-out card held 714-738. The speaker wears a pilgrim hat. |
| S09 766-1012 | occprobe: face covered 24 % at 766-772. A big brown-hat face sweeps across the bottom-right foreground, cut by the frame, at f786-792. **The shovel blade is never in the sand:** it sits at hip height, horizontal (2K f800, f812); arm keys only swing -16/-60/-20 deg. The dig spot is a flat brown mat card lying on the sand. **"Corn Hill" sign board is edge-on to the camera** f918-1008: lettering never readable (2K f940 sliver; f980 a line), so the fact is not shown as a prop. Faces cut by frame edges: f840-852 green pilgrim at left; f942-1002 orange figure at right and pilgrim at left. |
| S10 1005-1140 | **In-shot whip/zoom jump at 1103-1108.** The camera turns 61.8 deg; peak image speed is 207 % W/f. Frame differences are 28-48 against a local median of 8, and the background changes from tree line to beach and ship. occprobe: the n2 face is 68 % covered at 1107. The Nauset man goes from distant to filling the frame to medium within 6 f. |
| S11 1141-1252 | The smoke puff sits on the hat with a dark triangular notch, f1218-1224. |
| S12 1244-1330 | The "FIRST ENCOUNTER BEACH" sign is cropped by the left frame edge, then fully in: f1248-1260 (sign half in within a shot). Posts stand in front of the board edges but clear the lettering (2K f1272). |
| S13 1322-1412 | Footprobe: all 3 pilgrims' feet sunk 0.2 m into the shallop hull, 1362-1410. No foreground layer (rule 311). The 3 pilgrims stand in a row facing the camera (P3 is a different slice). |
| S14 1413-1443 | **Two posts cut through the "1620" lettering** at f1416, f1424 and f1432 (2K): one covers the "1", the other the "0". A near-black flat block, median RGB (30,9,0), sweeps in at the bottom-right at f1416-1422 (foreground card plus black box). The crash push peaks at 1420 ("famous" 1421.4) and lands at 1425, 3.6 f before "rock" (1428.6). |
| S15 1436-1516 | The pilgrim's face is cut by the top frame edge for the whole insert (f1446-1506). A barrel lid sweeps across from the right over the journal page and covers its lettering, f1464-1512 (foreground card sweeping across). Head 53 % W. |
| S16 1509-1574 | **The hammer never touches the wharf.** The pilgrim stands on sand, well apart from the wharf, and the hammer swings in the air (S16_w0 arm keys -120 <-> -40 deg every 5 f; 2K f1520-1566). The wharf posts are flat untextured near-black-brown cards, median RGB (51,14,0). The face is cut by the left edge at f1518-1524. No foreground layer (rule 311). |
| S17 1567-1712 | **Posts stand in front of the "1620" plate and cut its lettering**, f1578-1662 (2K f1620, f1632, f1644, f1656). The plate is cropped by the right edge at f1578-1596 and f1662-1668. **The elder is out of frame f1628-1661** during "pointed at a big gray stone": the point (arm keys 30 -> 95 deg, 1612-1624) happens off screen. **When he comes back (f1674-1702) he points left, away from the stone, which is on the right.** Lips on "That's the one" do move (1690 smile, 1692-1694 'o', 1696 open, 1698-1702 small; then into the dissolve). |
| S18 1702-1758 | The raised arm runs along the right edge of the head ring and hat, f1716-1758. The "1620" plate is cropped by the frame bottom, f1746-1758 (sign half in). |
| S19 1759-1816 | The "PRINTS & POSTERS" sign is cropped at both side edges at f1782 during the push. The caption "first." sits just under the poster frame, f1794-1812 (T7 is another slice). Otherwise none seen. |

## Item table

| ID | PASS/FAIL | evidence |
|---|---|---|
| C4 [C] | **FAIL [C]** | occprobe MIN 0.08: S10_n2 face 68 % covered at 1107; S09 766-772 24 %. capprobe: S01 f108 face touches a caption box. Faces cut by the frame for whole shots: S03 (both), S08 (red-cap sailor), S15 (top edge). No double faces seen outside dissolves. |
| C5 | PASS (guidance) | 11 face cards on S07_p0 alone (blink, deadpan, excited, grin, grit, happy, neutral, proud, shock, sneaky, worry); visible changes e.g. S09 804/816/828, S11 1158/1164/1176/1224/1242. Longest hold seen: about 36 f (S07 588-624); deadpan holds up to 191 f are allowed (rule 185 revised). |
| C6 | **FAIL** | S08 sailors' line 701-757: no mouth-shape change, only 2 held cards (mustache card, then tongue-out 714-738 held). S17 "That's the one" 1687-1710: mouth changes every 2 f (pass). Narrator not lip-synced (none seen). Note: clone rule 185 retired "only on quoted lines"; the clone rule wins over the scorecard text, but S08 fails either way. |
| C8 | **FAIL** | S05_pil moves about 0.82 m in 4 f (488-492) with one body card (glide/pop). S01_tourB pops into the foreground at f104. Walks that do step: S07_p0 card cycle 4 f per pose, step 8 f; S17_elder step 10 f; S09_carry step 8 f, then 6 f. |
| K1 [C] | PASS | Camera-dump image speed: longest run under 0.05 % W/f is 7 f (1136-1142); no 30 f window under 0.05 (rule 318). |
| K2 | PASS | metrics.py frame-difference median 7.62 (>= 4.5). |
| K3 | PASS | 18 joins / 60.57 s = 2.97 per 10 s. |
| K4 [C] | PASS | Under revised rule 290 (hard cuts free): 4 hard cuts (766, 1141, 1413, 1759); 14 dissolves, overlap 8-11 f, visible 6-10 f (dissolve_curve). The S10 in-shot jump is scored under K9. |
| K5 [C] | PASS | dissolve_curve visible lengths 6,6,6,6,7,6,8,6,7,7,6,6,7,10 f (fit err 0.03-0.20); post_cc overlaps 8,8,8,8,9,8,9,8,9,9,8,8,8,11; smoothstep weights in post_cc.py. Varied, but 9 of 14 sit at 6 f. |
| K6 | **FAIL** | By eye at the dissolve frames, bridges at 119 (post -> mast), 506 (head -> head), 1008 (post -> standing figure), 1440 (stone plate -> journal page), 1707 (head -> head): 5 of 14 = 36 %. Under the scorecard's 50 % and under the clone rule's ~40 %. Offsets not measured to +-5 %. |
| K7 | PASS (guidance) | 17 of 18 joins sit on a phrase onset or in the pause before one: 116 / You 123.6; 271-278 / but 278.4; 385 / So 401.4; 502-510 / the men 508.2; 576-583 / Then 584.4; 654 / while 658.2; cut 766 / On 765.6; 1005 / Down 1015.2; cut 1141 / met 1140.6; 1244-1252 / and 1253.4; 1322 / Only 1333.2; cut 1413 / And 1414.8; 1436-1443 / The 1443.6; 1509 / A 1513.8; 1567 / a 1575; 1702 / So 1716.6; cut 1759 / but 1759.8. Miss: 207-214 lands mid-phrase ("the Hudson", 206.4/210.0). |
| K8 | **FAIL** | Eased landings from the camera dump vs word onsets: 3 of 24 on a noun within 3 f (S02 210 Hudson, S08 758 beach, S09 828 Wampanoag). Misses: 72 "the", 276 "but", 358 "the", 432 "right", 580 "Then", 657 "while", 971 "still", 1071 "had", 1208 "back", 1320 (+10 from Encounter), 1404 (+6 from Plymouth), 1513 "A", 1571 "a", 1640 "a", 1685 "that's", 1712 "So", 1753 (+8.8 from rock), 1794 "first". S14 crash push: 1413-1425 (12 f, about x1.8), peak 1420 on "famous", landing 1425, 3.6 f before "rock" 1428.6 (rule 225 window +-2). |
| K9 | **FAIL [C]** (unpostable: visible whip/pop) | S10 1103-1108: whip/zoom jump, 61.8 deg turn, peak 207 % W/f, frame differences 28-48 vs median 8. Also over Rick's peak speeds (push-in p90 8.2, pan p90 2.8 % W/f): S05 about 440 at 18.4, S04 about 343 at 15.2, S01 about 101 at 12.1 % W/f. No slide wipes, zoom-blur or flash seen. |
| F1 [C] | PASS | ffprobe: 1440x2560, 30/1, h264 High, AAC LC 48000 Hz stereo. |
| F2 | PASS | 60.567 s (target 55-65). |
| F3 | **FAIL** | No black frames (min mean luma 0.307 at f439); the only frozen frame is the final 1816 (end hold). Pop frames at 1104-1108 (S10 whip); glide pop at 488-492 (S05). |
| R04 [C] | PASS | Motion median 7.62 (not the 2.45-3.34 of Dresden/Salzburg). |
| R05 [C] | PASS | Longest still run 7 f; still frames 1.5 % (moving 98.5 %). |
| R08 [C] | PASS | Held shots change faces: S10 n2 neutral -> angry (1098 -> 1104); S13 small faces change 1338/1344/1356. S11 changes about every 6-18 f. |
| R12 [C] | PASS | Not a fixed 5 f linear ramp: smoothstep, 6-10 f visible (8-11 f overlap). |
| R13 [C] | **FAIL [C]** | Same evidence as K6: about 5 of 14 dissolves bridged (36 %). Strict reading: few bridge objects. |
| 306 [C] | **FAIL [C]** | The builder's probe threshold (0.004 m/f, 8 f) reports none; my scale-rate measure (forward % of subject distance per frame) puts no join with both sides over the rule-306 probe's 0.4 %/f, so this FAIL rests on the rule text. Last 20 f of S14 +0.40 %/f into first 20 f of S15 +0.37 %/f: crash push, 8 f dissolve, push-in. Both sides also push at S16->S17 (+0.17 / +0.66) and S07->S08 (+0.46 / +0.13). The rule text says at least one side holds or moves the other way. |
| 310 | PASS | camcheck pitch_max_up <= 8.0 deg in every shot (S02 8.0, S04 7.0); no fails. |
| 311 | **FAIL** | No near foreground object crossing the frame edge in S02 (99 f), S04 (122 f), S07 (87 f; grass only from f648), S09 (247 f), S13 (91 f) or S16 (66 f). |
| 318 [C] | PASS | No 30 f window with mean image speed under 0.05 % W/f (camera dump); camstill: no run over 8 f. |
| Camera v1.7 | PASS | Moving 98.5 % (camcheck 98.4, camstill 97.7) >= 85 %; longest still 7 f <= 30; dissolves 6-10 f visible (8-11 overlap), inside 5-12. |
| Owner must-have 1 (scene time) [C] | **FAIL [C]** | Shot lengths from the join points: 19 shots, under 2 s 21.1 % (ok, 10-53), over 4 s 15.8 % (S09 8.1, S10 4.4, S17 4.53 s; S01 exactly 4.0) against 20-47 % needed. Median 2.90 s (ok); camera moving 98.5 % (ok); still <= 7 f (ok); dissolves 6-10 f (ok). |
| Motion cheat sheet (v1.5 A) | **FAIL** | See section A. |

## A. Motion cheat sheet check (RENDER_SPEC_v1.5 section A, travel +-3 f)

| action | measured (keys from frozen blend) | table | result |
|---|---|---|---|
| anchor drop S05 | S05_anchor z 3.4 -> -1.2, 420 -> 432 = 12 f, ease-in (spacing grows 0.03 -> 0.73 m/f), splash at 432 | drop 13.5 ease-in | PASS on timing. Defect: the anchor hangs in the air with no rope 385-420 |
| signing S06 | S06_sign_ap1 -20 -> -55 deg, 502 -> 512 = 10 f; then a 4-stroke wiggle 8-10 f each to 546; quill never on the page | lift 6 (+-3 -> 3-9) | **FAIL** (10 f; no contact) |
| dig S09 | S09_dig_ap1 strokes 800 -> 804 -> 808 -> 812, 4 f each; raise 812 -> 822 = 10 f; blade never in the sand | pull 9 (6-12) / lift 6 (3-9) | **FAIL** (4 f strokes, 10 f raise, no contact) |
| point S17 | S17_elder_ap-1 30 -> 95 deg, 1612 -> 1624 = 12 f, ends on "pointed" 1623.6 but off screen; points away from the stone | point 5 (2-8) | **FAIL** (12 f, off screen, wrong direction) |
| walk step S07 | body cards swap every 4 f, step 8 f; root linear (S07_p0 x +0.093 m/f); no scale keys (no squash and stretch) | step every 7.5 f [uncertain], linear, no squash and stretch | PASS |
| walk S17 / S09 | elder step 10 f; carry step 8 f then 6 f; no squash and stretch | 7.5 +-3 | PASS |
| glide S05 | S05_pil root 0.82 m in 4 f (488-492), one body card | a moving root gets a leg cycle (rule 102) | **FAIL** |
| push-ins | S02 98 f, S03 72, S06 82, S07 87, S08 112, S11 112, S15 81, S16 66, S19 about 35 (1759-1794); pull-outs S12 87, S18 57; crash S14 12 f | push-in 23-142, pull-out 25-120, crash 8-13 | PASS |

## Other defects noticed (in my slice)

1. Sky dome edge visible at the top of frame: S02 f126-204, S04 f282-330.
2. Backdrop card ends visible: S04 f336, f348.
3. Lettering cut by poles: S01 f0-18, S14 f1416-1432, S17 f1578-1656.
4. Signs half in frame within a shot: S01 f24-30, S12 f1248-1260, S17 f1578-1596 and f1662-1668, S18 f1746-1758, S19 f1782.
5. Foreground cards sweeping across the frame:
   - S01 face, f104-123;
   - S05 crate, f420-426;
   - S09 face, f786-792;
   - S14 near-black block, f1416-1422;
   - S15 barrel lid, f1464-1512.
6. Facts not readable as props: S09 "Corn Hill" sign edge-on, f918-1008.
7. Work not touching its material: S06 quill, S09 shovel, S16 hammer.
8. Footprobe hits not in the builder's table: 142 of 1591, including S13 feet sunk 0.2 m into the hull.
9. Headprobe claim wrong: S03 37 % and S15 53 % medium-shot heads (claimed 21-30 %).
10. Every shot starts and ends its camera move at rest (speed about 0 at both ends of every shot). Joins are rest-to-rest rather than "camera moving through the dissolve" (Rick 118 of 122). This is guidance, noted.
11. Rules 323-325: not present in RULES_CONSOLIDATED.md (the round-9 list ends at 322).

## Count

| | |
|---|---|
| Rows scored | 28 (25 listed items, plus camera v1.7, the owner scene-time must-have and the motion cheat sheet) |
| PASS | 16 |
| FAIL | 12 |
| of which [C] | 5: C4, R13, 306, owner must-have 1, K9 (unpostable whip/pop at 1103-1108) |
