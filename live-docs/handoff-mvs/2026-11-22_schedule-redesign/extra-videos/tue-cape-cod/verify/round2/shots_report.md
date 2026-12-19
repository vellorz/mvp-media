# Cape Cod round 2: shot-by-shot rules (slice 2 of 5)

- **Verifier:** independent, slice 2 (shots). Round-1 verdicts were not copied; everything below was re-measured.
- **Video:** /root/cc/out/cc_r2_2k.mp4
  - ffprobe: 1440x2560, h264 High, yuv420p, 30/1, 1817 frames, 60.567 s; AAC LC 48 kHz, 2 ch.

**Method.**
- I looked at all 303 f6 samples as 31 labelled 10-frame montages.
- I took 40 full 2K frames for close checks.
- I re-ran the 8 probes on the frozen blend (read-only).
- I made per-frame dumps from the blend:
  - camera, every frame;
  - prop-to-material distances for the quill, shovel and hammer;
  - anchor, cable and root positions;
  - walk cards;
  - face and talk cards on every frame 0-1816.
- I ran metrics.py and dissolve_curve.py, and a near-black scan of every f6 sample.

**Housekeeping.**
- Scratch work is in /tmp/claude-verify-shots-r2/.
- Probe copies were patched only for output paths. occprobe and armprobe also got the CHR_ child re-enable from pcrender.py.
- capboxes regenerated from cc_r2_2k.mp4.post.json are byte-identical to /root/cc/bridge/capboxes.json (162 boxes).
- The blend's sha256 is 929bca37... before and after.
- No Rick frames were opened or copied.
- Word times are the word-file start + 0.1 s, in frames.

## Probe re-runs (frozen blend /home/user/mvp-media/render-test/cc1/cc.blend)

| probe | my output | note |
|---|---|---|
| armprobe | `ARMPROBE 0 samples 0 pairs` | 0. By eye, the S18 raised arm runs along the right edge of the head ring and touches the hat brim (2K f1716). |
| occprobe MIN=0.08 | `OCC S09 S09_look 766-772 n4 max 0.24 [S09_carry_d_neutral]` | 1 run (round 1: 2; the S10 1107 run is gone with the whip). **Misses S13:** at 2K f1344 the red-cap sailor's face is about half covered by the front pilgrim's head, and at f1390 the back pilgrim's mouth is covered by the red cap. |
| capprobe | `CAPHIT S01 S01_tourB f 98-104 n 4 "second stop."`; `CAPPROBE 1` | **Not fixed.** At 2K f102 the caption crosses the tourist's eyes. |
| check_scene | `FLOATING static R_sign`; `FLOATING S09 766/889/1012 D_sign`; `CHECK_FLOAT FAIL 4`; `CHECK_WALKCLIP PASS 0` | **New in round 2** (round 1: 0). After the yaw fix the boards no longer touch their posts: from the bounding boxes, R_sign (yaw -30) sits about 0.15 m off the R_post face, and D_sign (yaw -29) about 0.09 m off D_signpost. Not visibly detached at 2K f114 or f930-1002, because the board is in front of the post. |
| camcheck_cc | `MOVING_SHARE 98.5`, `PITCH_UP_FAILS []`, `JOIN_306_DOUBLE_PUSH []` | Max pitch up is 7.0 deg (S04). S10 ang_max is now 0.30 deg (round 1: 61.8). |
| camstill | `moving 98.2 %`, `still runs >30f []`, `runs >8f []` | agrees with the builder |
| footprobe | `FOOTPROBE 143 of 1595` (143 hits in 1595 samples) | Hits by shot: S13 69, S02 37, S08 16, S05 12, S04 6, S07 3. **S13: S13_r1 is sunk -0.35 m and r2 -0.25 m into shal_hull at every sample 1322-1410, worse than round 1's -0.2.** S05_pil/pilB +1.5 m over MF_deck/MF_fore, but on screen they stand on the deck with a shadow (f456-474), so this is likely the probe skipping the deck plane. S02 and S08 hits are +0.1 m. |
| headprobe | median/max per shot: S01 23/34, S03 27/30, S05 11/28, S06 31/34, S07 21/22, S08 35/37, S09 29/36, S10 12/20, S11 31/32, S13 10/10, S15 38/39, S16 27/28, S17 27/32, S18 30/40 | S15 38 % (round 1: 53) is still over 36. S03 is now 27 % (round 1: 37). |

## Per-shot table (every 6th frame looked at; frame numbers are video frames)

| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-127 | The "1620" marker is cropped by the frame bottom at f24-36 (sign half in). The tourist enters at the right edge, cut by it, at f96. **The caption "second stop." crosses the tourist's eyes, f98-104** (capprobe; 2K f102). The CAPE COD / PLYMOUTH sign comes in cropped by the right edge at f102-108 and is fully in by f114. The board floats about 0.15 m off its post (check_scene), not visible on screen. Camera peak 8.6 % W/f at f98. A darker sky-dome band is visible across the top, f60-127. Fixed since round 1: no post over the "1". |
| S02 120-214 | A darker sky-dome band with a curved edge across the top, f126-204 (the "sky dome cap" claim is not borne out by eye). No foreground layer for 95 f (rule 311). Footprobe: sailors +0.1 m (far). |
| S03 207-278 | The left pilgrim's head is cut by the left frame edge for the whole shot (f216-270). The map label "CAPE COD" is cropped at the right edge (f216-270). Heads 27 % W. |
| S04 271-392 | Fast pan, peak 12.1 % W/f at f344: the ship leaves frame during "shoved it back" (f342-392). Hill cards show hard vertical ends at f336 and f354. Flat white shards float on the water at f348-384. No foreground layer for 122 f (rule 311). |
| S05 385-510 | Fixed since round 1: the anchor now hangs on a cable (S05_acable z 4.0-8.0 m, moving with the anchor). By eye at f6 scale, the anchor arms overlap the bowsprit beam at f390-414. Reframe peak 9.7 % W/f at f450. The green pilgrim's face is cut by the right edge at f480-486. **S05_pil glides 0.77 m in 12 f (488-500) and rises 0.19 m, with one body card (S05_pil_body) and no leg cycle.** At f489-492 the brown pilgrim (pilB) is hidden behind the green pilgrim's body and arm. Footprobe +1.5 m (see probes). |
| S06 502-583 | **The quill never touches the page.** The quill mesh is 0.57-0.62 m from I_compact0 on every frame 514-583; the hand stays right of the paper at shoulder height (2K f520, f560). The second pilgrim is cut by the left edge, f510-576. |
| S07 576-662 | The second pilgrim is cut by the left edge, f588-600. No foreground until the grass at f648 (rule 311). The walk is fine (section A). |
| S08 654-765 | Fixed since round 1: the red-cap speaker (S08_sailA) is fully in frame, and his mouth cycles talkA/B/C every 1-4 f from 701 to 765 ("pick" is at 701.4). The background pilgrim is cut by the left edge, f732-762. |
| S09 766-1012 | occprobe: a face is 24 % covered at 766-772. **A big brown-hat face sweeps across the bottom right, cut by the frame, f786-792** (2K f792; a foreground face sweeping across). **The shovel is never in the sand:** its lowest point is 0.32-0.40 m above the sand on every frame 766-820 (2K f816, shovel horizontal at hip height). The Corn Hill sign is fixed and readable (f930-1002), but it enters cropped by the right edge at f912-924. D_sign floats about 0.09 m off its post (check_scene). Faces cut by the frame edges: f840-852 (pilgrim at left, figure at right) and f954-1008 (pilgrim at left, Nauset figure at right). No near foreground object in 247 f other than that face (rule 311). |
| S10 1005-1140 | Fixed since round 1: the whip is gone. Camera peak 2.0 % W/f; no frame-difference spike in the shot. None seen otherwise. |
| S11 1141-1252 | **A dark triangular notch in the smoke puff sits over the hat, f1218-1224** (2K f1224; a small black box). The puff covers the hat crown, f1212-1224. |
| S12 1244-1330 | The "FIRST ENCOUNTER BEACH" sign is cropped by the left edge at f1248-1260, then fully in (sign half in within a shot). Posts are clear of the lettering. |
| S13 1322-1412 | **Faces covered by other heads and hats, f1338-1410:** at 2K f1344 the middle sailor's face is about 50 % behind the front pilgrim's head; at f1390 the back pilgrim's mouth is behind the red cap. The occprobe misses it. **Feet sunk 0.25-0.35 m into the hull** at every sample 1322-1410 (footprobe). No near foreground layer (rule 311). |
| S14 1413-1443 | Fixed since round 1: the posts are clear of the "1620" lettering (f1416-1434) and the black block is gone (2K f1416: 2.0 % near-black, no band). Crash push 1413-1429: peak at 1423, lands at 1429 on "rock" (1428.6), x1.61. |
| S15 1436-1516 | Fixed since round 1: the face is in frame. The hat touches the top edge, f1482-1506. The journal lettering is cropped by the left edge during the truck, f1470-1506. Head 38 % W (over 36). |
| S16 1509-1574 | **The tool never touches the wharf.** The S16_w0 tool is 0.97-1.09 m from every R_pile, R_plank and R_deckw mesh on every frame, and 0.34-0.62 m above the sand. Arm keys go -120, -48, -92 deg on a 4 f cycle. The face is cut by the left edge, f1554-1566. |
| S17 1567-1712 | Fixed since round 1: no "1620" plate, and the elder now points right, at the stone (f1620-1704). **The elder's head is half out of the left frame edge, f1631-1647** (head-centre screen x 0.003-0.05; 2K f1638), during "pointed at a big gray stone". The point takes about 14 f (ap1 -22 -> -94 deg, 1611-1625). Lips: talk cards 1687-1712 on "That's the one" (1686.6). |
| S18 1702-1758 | The raised arm runs along the right of the head ring and touches the hat brim, f1710-1758 (2K f1716). **The "1620" plate is cropped by the frame bottom with its lettering cut, f1746-1758** (2K f1752). |
| S19 1759-1816 | The "PRINTS & POSTERS" sign is cropped at both side edges, f1782 (2K). A near-black band under the lintel at f1800-1816: rows 306-381 (2.9 % of the height), RGB about (30,11,0), 3.2 % of the frame; at the edge of rule 317's 3 %. Ending hold at 1816. |

## Item table

| ID | PASS/FAIL | evidence |
|---|---|---|
| C4 [C] | **FAIL [C]** | Faces covered: S13 1338-1410 (2K f1344, f1390; occprobe misses it); S09 766-772 24 % (occprobe); S01 98-104 caption over the face (capprobe); S05 489-492 pilB behind pil. Faces cut by the frame: S17 elder half out 1631-1647; S03 left pilgrim 216-270; S16 1554-1566; S09 840-852 and 954-1008. Talk/face cards: exactly one card per head on every frame dumped. |
| C5 | PASS | S08 sailA: deadpan > grit > deadpan > talk; S08_pil: worry > blink > shock > worry; S11 changes about every 6-18 f (montage f1146-1242). There are 15 face cards per character (blink, deadpan, excited, grin, grit, happy, neutral, proud, shock, sneaky, talkA-D, worry). |
| C6 | PASS | All talk cards on frames 0-1816 (blend scan): only S08_sailA 701-765 (sailors' line from "pick" 701.4 through "beach." 756.6) and S17_elder 1687-1712 ("That's" 1686.6). Mouth shape changes every 1-4 f. No narrator lip-sync. |
| C8 | **FAIL** | S05_pil glides 0.77 m in 12 f (488-500) and hops 0.19 m with one body card. A brown-hat walker sweeps past the lens at f786-792. Real walks: S07_p0 cards every 4 f, step 8 f. |
| K1 [C] | PASS | Camera dump: longest still run (< 0.05 % W/f) is 7 f (S05); the lowest 30 f window mean is 0.10 % W/f (S05). |
| K2 | PASS | metrics.py frame-difference median 11.9 (>= 4.5). |
| K3 | PASS | 18 joins / 60.57 s = 2.97 per 10 s. |
| K4 [C] | PASS | Revised rule 290: 4 hard cuts (766, 1141, 1413, 1759), free. 14 dissolves: post_cc overlap 8-11 f; dissolve_curve visible 6-10 f, fit err 0.02-0.21. |
| K5 [C] | PASS | Visible lengths 7,6,6,6,7,6,10,6,8,7,6,6,8,9 f (mids 124 ... 1707), 8 of 14 at 6 f; smoothstep in post_cc.py. |
| K6 | PASS (borderline) | By eye at the dissolve frames, 7 of 14 = 50 % are bridged: 124 post->mast, 506 head->head, 1009 post->grass tuft (both at 0.5 W), 1326 sign post->mast, 1440 1620 plate->journal page, 1513 head->head (offset about 0.13 W), 1707 head->head. Offsets not measured to +-5 %; the clone rule asks about 40 %. |
| K7 | PASS (guidance) | 17 of 18 joins on a phrase onset or the pause before one (e.g. 124/You 123.6, 766/On 765.6, 1413/And 1414.8, 1513/A 1513.8, 1759/but 1759.8). Miss: 211, mid-phrase ("the" 206.4 / "Hudson" 210.0). |
| K8 | **FAIL** | Of 22 eased stops (camera dump), 2 land within 3 f of a noun: 755 "beach" (-1.6) and 1429 "rock" (+0.4). Misses: 112 (You -11.6), 207 the, 273 but, 359 the, 458 and, 578 Then, 655 while, 820 the, 966 it's, 1132 met, 1244 hurt (+6.8), 1313 Encounter (+3.2), 1405 Plymouth (+7.0), 1511 A, 1568 a, 1638 a, 1691 that's, 1695 the, 1751 rock (+6.8), 1793 first. The S14 crash push lands on "rock" (rule 225 passes) but takes 16 f at x1.61, against "about 9 f" and rule 183's x1.8 or more. |
| K9 | PASS | S10 whip removed (peak 2.0 % W/f). metrics.py shows no frame-difference spike over 3x the local median except the 4 hard cuts. No slide wipe, zoom-blur or flash. Note: S04 pan peaks at 12.1 % W/f (f344), S05 at 9.7 (f450) and S01 at 8.6 (f98), over Rick's pan p90 of 2.8 and push p90 of 8.2 (guidance). |
| F1 [C] | PASS | 1440x2560, 30/1, h264 High, AAC LC 48 kHz stereo. |
| F2 | PASS | 60.567 s. |
| F3 | PASS | No black frames (minimum mean luma 0.359 at f511); the only frozen frame is the final 1816; no pop spikes outside the hard cuts. |
| R04 [C] | PASS | Motion median 11.9. |
| R05 [C] | PASS | Longest still 7 f; moving 98.2-98.5 %. |
| R08 [C] | PASS | Held shots change faces (C5 evidence; S10 neutral -> frown 1098-1110). |
| R12 [C] | PASS | Smoothstep, 6-10 f visible; not a fixed 5 f linear ramp. |
| R13 [C] | PASS (borderline) | 7 of 14 bridged (K6). |
| 306 [C] | **FAIL [C]** (on the rule text) | camcheck (0.004 m/f) and the 0.4 %/f joincheck threshold report none. Joincheck frame difference shows no spike at any dissolve. But by forward scale rate (% of subject distance per frame), both sides of these joins move toward the camera: S14 tail +1.10 into S15 head +0.22; S07 +0.46 into S08 +0.17. The rule text says at least one side holds or moves away. |
| 310 | PASS | Max pitch up 7.0 deg (S04); no shot over 12. |
| 311 | **FAIL** | No near foreground object crossing the frame edge in S02 (95 f), S04 (122 f), S09 (247 f; only a face sweeps through, which is excluded) or S13 (91 f); S07 has one only from f648. |
| 318 [C] | PASS | No 30 f window under 0.05 % W/f (minimum 0.10); camstill reports no run over 8 f. |
| Camera v1.7 | PASS | Moving 98.2 % (camstill) / 98.5 % (camcheck), >= 85; longest still 7 f, <= 30; dissolves 6-10 f visible, within 5-12. |
| Owner must-have 1 (scene time) [C] | PASS | Shot lengths from the join points: under 2 s 21.1 % (S14 0.90, S18 1.72, S16 1.93, S19 1.93); over 4 s 21.1 % (S01 4.13, S09 8.10, S10 4.40, S17 4.55); median 2.88 s; moving 98.2 %; still <= 7 f; dissolves 6-10 f. |
| Motion cheat sheet (v1.5 A) | **FAIL** | See section A. |

## A. Motion cheat sheet (RENDER_SPEC_v1.5 section A, travel +-3 f; keys from the frozen blend)

| action | measured | table | result |
|---|---|---|---|
| anchor drop S05 | S05_anchor z 3.40 -> -1.20, 421 -> 433 = 12 f; spacing grows (0.03, 0.48, 1.05, 1.63 m per 3 f), so ease-in; cable attached | drop 13.5, ease-in | PASS |
| signing S06 | Quill hidden 502-511; stroke wiggle ap1 -62 <-> -48 deg, 6-12 f per half-stroke (517-547); quill 0.57-0.62 m from the page throughout | lift 6 (3-9) | **FAIL** (no contact; strokes out of window) |
| dig S09 | ap1 -60/-20 deg strokes 800 -> 804 -> 808 -> 812 (4 f each); raise 814 -> 820 (-33 -> -136 deg, 6 f); blade 0.32-0.40 m above the sand | pull 9 (6-12) | **FAIL** (4 f strokes, no contact) |
| point S17 | ap1 -22 -> -94 deg, 1611 -> 1625, about 14 f; points at the stone (fixed); head half out of frame 1631-1647 | point 5 (2-8) | **FAIL** (14 f) |
| walk S07 | S07_p0 body cards swap every 4 f (body/w1/w2), step 8 f; root linear 0.093 m/f; scale 1.0 on every frame (no squash and stretch) | step 7.5 [uncertain], linear, no squash and stretch | PASS |
| glide S05 | S05_pil 0.77 m in 12 f, one body card | moving root gets a leg cycle | **FAIL** |
| push-ins and pull-outs | Push-ins: S02 95, S03 72, S06 82, S07 87, S08 112, S09 opening push. Pull-outs: S12 87, S13 91, S18 57. Crash S14 16 f (1413-1429). | push 23-142, pull 25-120, crash 8-13 (+3) | PASS (crash at the +3 edge) |

## Round-1 FAILs: fixed in round 2?

| round-1 FAIL | round 2 |
|---|---|
| C4 [C] | **Not fixed.** The S10 1107 cover is gone, but S13 1338-1410 heads cover faces, S09 766-772 remains, the S01 caption over the face remains, and S17 1631-1647 is half out of frame. |
| C6 | **Fixed** (S08 talk cards 701-765). |
| C8 | **Not fixed** (S05 glide 488-500). |
| K6 | **Fixed, borderline** (7 of 14). |
| K8 | **Not fixed** (2 of 22). |
| K9 [C] | **Fixed** (S10 whip removed). |
| F3 | **Fixed** (no pop frames). |
| R13 [C] | **Fixed, borderline.** |
| 306 [C] | **Not fixed** on the rule text (S14->S15, S07->S08); the probe passes. |
| 311 | **Not fixed** (S02, S04, S09, S13; S16 is fixed with S16_fgpost). |
| Owner must-have 1 [C] | **Fixed** (S01 extended; 21.1 % over 4 s). |
| Motion cheat sheet | **Not fixed** (quill, shovel, point, glide). |

Per-shot items from round 1:
- **Fixed:** S01 post over the "1"; S05 anchor rope; S08 speaker in frame and lips; S09 Corn Hill readable; S10 whip; S14 posts and black block; S15 face; S17 plate and posts, pointing direction.
- **Not fixed:**
  - S06 quill, S09 shovel and S16 hammer still never touch their material.
  - The S11 puff notch is still there.
  - S12, S18 and S19 signs are still cropped by the frame edges.
  - The S09 foreground face sweep is still there.
  - S04 hill card ends and water shards are still there.
  - The sky band is still there (S02).
  - The S13 hull sink is worse (-0.35 m).

## Other defects noticed (in my slice)

1. check_scene now fails: R_sign and D_sign boards sit 0.09-0.15 m off their posts after the yaw fix (round 1 was 0). Not visible on screen.
2. Signs half in frame within a shot: S01 f24-36 and f102-108, S09 f912-924, S12 f1248-1260, S18 f1746-1758 (lettering cut), S19 f1782.
3. A small black box: S11 puff notch, f1218-1224.
4. S19 near-black lintel band f1800-1816: 3.2 % of the frame, at the edge of rule 317.
5. Rules 323-325 do not exist in RULES_CONSOLIDATED.md (the list ends at 322).

## Count

| | |
|---|---|
| Rows scored | 28 |
| PASS | 22 (K6 and R13 borderline) |
| FAIL | 6: C4, C8, K8, 306, 311, motion cheat sheet (the last includes the quill, shovel and hammer never touching their material) |
| of which [C] | 2: C4, 306 |
