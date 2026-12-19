# Cape Cod round 6: shot-by-shot rules (slice 2 of 5)

- **Verifier:** independent, slice 2 (shots). Everything was re-measured on round 6. Round-5 verdicts were not copied.
- **Video:** /root/cc/out/cc_r6_2k.mp4, sha256 88669ec8...
  - ffprobe: h264 High, yuv420p, 1440x2560, 30/1, 1817 frames, 60.567 s; AAC LC 48 kHz, 2 ch.
- **Frozen blends:** both were opened read-only (blender -b) and never saved. The sha256 is the same before and after:
  - /root/cc/pkg/cc6b/cc.blend (5634b3e6...): used for S05, S08, S09, S10 and S17.
  - /root/cc/out/cc5.blend (87640cb4...): used for the other 14 shots.
- **Scratch:** /tmp/claude-verify-shots-r6/
  - The probe copies there are patched only for output paths.
  - armprobe, occprobe and dump also re-enable the CHR_ child collections, as cloudrender_cc.py does.
  - camstill writes its per-frame values to json, so the two blends can be combined shot by shot.
  - capboxes were regenerated from cc_r6_2k.mp4.post.json (162 boxes).
- **Rulebook:** RULES_CONSOLIDATED_idjjf0.md (through 367a).
- **Master guide:** the guide on disk now has sha256 96e9ec66... and runs to addendum v1.27. COMMON quotes 37670bcf..., so the file has changed since then. I used the camera and editing sections b, x.1, x.2, af, ag and ay and the v1.7 addendum.

**Method**
- I looked at all 303 every-6th-frame samples as 31 labelled montages, built from the video itself (not from the builder's f6 folder).
- I looked at about 70 full 2K frames, 2K crops and dissolve-midpoint sheets.
- I made my own per-frame dumps from the blends: camera, cards, faces, props and edge or head-cover geometry (dump_cc5.jsonl and dump_cc6b.jsonl).
- I made a rig dump for the cc6b shots (rig6.jsonl) with the real roots, legs cards, lean and head-pivot keys, arm keys and a ground ray-cast.
- I ran metrics.py, dissolve_curve.py, a near-black scan and fg.py (a foreground ray grid).
- Word times are the word-file start plus 0.1 s, in frames.
- No Rick frames were opened.

## Probe re-runs

Each shot was probed on the blend it came from.

| probe | cc6b (S05, S08, S09, S10, S17) | cc5 (other 14 shots) | note |
|---|---|---|---|
| armprobe | `ARMPROBE 0 samples 0 pairs` | `ARMPROBE 0 samples 0 pairs` | |
| occprobe MIN=0.08 | no OCC lines, `OCCPROBE_DONE` | no OCC lines | **0 in total.** The round-5 S05 f421 hit is gone. |
| headover_cc.py | `HEADOVER_TOTAL 0` | `HEADOVER_TOTAL 0` | |
| capprobe | `CAPPROBE 0` | `CAPPROBE 0` | |
| check_scene | `FLOATING static R_sign`<br>`FLOATING S09 766/889/1012 D_sign`<br>`CHECK_FLOAT FAIL 4`<br>`CHECK_WALKCLIP PASS 0` | `FLOATING static R_sign`<br>`CHECK_FLOAT FAIL 1`<br>`WALKCLIP PASS 0` | The sign boards sit off their posts in the blend. I cannot see it on screen (S09 f930-1002 at 2K). |
| camcheck_cc | `MOVING_SHARE 98.5`<br>`PITCH_UP_FAILS []`<br>`JOIN_306_DOUBLE_PUSH []` | the same | Max pitch up is 7.0 deg (S04). The cameras differ between the blends only in S09 (237 frames). |
| camstill | `moving 98.1 %`, no runs over 30 f, no runs over 8 f | the same | It has single-frame artefacts at f747 (677) and f1200 (581): the quaternion wraps. The frame difference shows nothing there, so they are a probe fault (rule 301) and I removed them from my own analysis. |
| footprobe | `FOOTPROBE 680 of 1549`. **Invalid on cc6b:** it takes the `_lean` pivots (+0.557 m) as roots because the head pivot was reparented. I replaced it with my own root ray-cast (below). | `FOOTPROBE 182 of 1549`, see below | |
| headprobe | S05 10/22, S08 29/33, S09 21/36, S10 14/28, S17 26/36 % W | S01 20/38, S03 28/31, S06 30/34, S07 21/22, S11 35/35, S13 11/12, S15 34/35, S16 19/19, S18 30/40 | median/max |
| lib.rigcheck (SHOTS=S05,S08,S09,S10,S17) | SHOT S05 0, S08 0, S09 0, S10 0, S17 0; `RIGCHECK_FAULTS 0` | not applicable | Rule 354b is clean on the re-rendered shots. |

**Feet, from footprobe on cc5 plus my own cc6b root ray-cast:**
- S13 r1 sits -0.25 m and r0 -0.10 m in shal_hull on all 23 samples. At 2K f1344 the front rower's legs hang down the hull side.
- S07_p0 sinks -0.05 to -0.126 m into D_dunes, 576-644.
- cc6b, new: S09_carry's root is 0.036-0.042 m under D_dunes from 915 to 1012 (a small sink).
- These are probe artefacts:
  - S05 +1.50 m and S08 +0.10 m: the ray starts inside ship geometry, and rigcheck FOOT, measured in the deck frame, gives 0;
  - S17_elder +0.505 m over R_sea at f1603;
  - S03_pil -0.77 m: the table;
  - S02_master +2.3 m: the stern castle.

## Per-shot table (every 6th frame looked at; video frame numbers)

| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-127 | - The "1620" plate is cut by the frame bottom with its digits cut, f24-36.<br>- The pilgrim's head is cut by the left edge, 92-95 (dump).<br>- The CAPE COD / PLYMOUTH sign enters cropped by the right edge with its lettering cut, f102-108. It is fully in at f114.<br>- The camera crosses the depth of the off-screen S01_tourA card at 42-43 (card depth +0.01 to -0.04 m). The 2K strip 38-44 shows nothing intruding. |
| S02 120-214 | - No near foreground object for 95 f (fg grid: S_sea only).<br>- The ship's stern leaves the left edge, 156-204.<br>- Faces are 2 % W. |
| S03 207-278 | - The hands do not touch the chart.<br>- Rule 367: both shadow blobs and their midpoint are hidden by I_ctable_ink on all 12 sampled frames (my ray cast). The blobs are coplanar (z 0.004 m both), and both have visible_shadow True. That is a rig fault, hidden here. |
| S04 271-392 | - White foam shards float on the water, 312-390.<br>- The ship leaves the frame, 336-342. The pan peaks at 12.2 % W/f at f344.<br>- No foreground object. |
| S05 385-510 (cc6b) | - **The head cover is fixed:** no face behind a nearer head, 462-510. headover 0, occprobe 0, dump 0 overlaps; 2K f462-504 show only S05_pil.<br>- **But S05_pilB leaves through the right edge with his head cut,** 431-434 and 454-465 (up to 100 %; 2K f455, f460). After that he is off-screen while the camera follows pil.<br>- S05_pil's head is cut by the frame top, 429-430 and 436.<br>- **S05_pil glides 0.32 m (458-470) and 0.25 m (490-500) with 0 legs-card swaps.**<br>- The anchor drop is good (see section A).<br>- A rigging line ends exactly at the pilgrim's hat, 462-504 (tangent, minor).<br>- The foreground is only the deck corner, from about f444. |
| S06 502-583 | - **The quill never touches the page:** 0.306-0.374 m from the nearest mesh (I_barrel), 512-583 (2K f530: the hand is held out right of the barrel).<br>- The background extras are cut by the edges: x0 502-555, x1 502-518 and 570-583. |
| S07 576-662 | - p0's head is cut by the left edge, 621-630 and 654-659.<br>- **p0 sinks 0.05-0.13 m into the dunes,** 576-644.<br>- The walk is fine. |
| S08 654-765 (cc6b) | - **The round-5 cover is fixed:** pil and sailA are both fully visible, 654-711 (2K f660-708; headover 0).<br>- **[New] The sailors' quoted line has no mouth movement.** S08_sailA (the visible sailor) shows `deadpan` from 704 to 765 and sailB `annoyed@F` / `laugh@F`. There are no talk cards during "Pick a spot soon or you're living on the beach." (701.4-765.6). In round 5 sailA had talk cards 701-765.<br>- The foreground beam sweeps in from the left, 660-720, and crosses the sailor's torso up to the chin at 714-744. It is not over a face.<br>- The sailor has a full beard (rule 326, info). |
| S09 766-1012 (cc6b) | - **The shovel is never in the sand:** prop pixels are 0.312-0.608 m from D_dunes, 766-821 (2K f800-812: the stick is at the hip).<br>- Faces are cut by the frame: look 805-816, dig 838-856 (100 %), carry 894-906 (83 %).<br>- **Hand-back fixed:** from 933 to 1012 both carry (x 0.10-0.51) and wamp (x 0.69-0.98) are fully in frame (2K f950-1000). wamp walks in through the right edge, 926-932 (77 % out at f930).<br>- There is still a 36 f push-in at 935-970, but it keeps both in frame.<br>- The Corn Hill sign enters cropped by the right edge, 912-918.<br>- carry's root sinks 0.04 m, 915-1012.<br>- There is no foreground after the opening. |
| S10 1005-1140 (cc6b) | - **The right Nauset man S10_n0 is in frame at f1050 (x 0.82-0.97), then leaves through the right edge with his head cut,** 1053-1061 (up to 100 %; 2K f1056, f1060). He is gone by f1062.<br>- n2's left-edge cut from round 5 (1079-1091) is gone.<br>- Faint straight lines cross the sky, 1044-1110.<br>- The close-up face reads skeptical/worried (f1104-1134).<br>- No feathers, no headdress.<br>- No near foreground. |
| S11 1141-1252 | - Puff outlines overlap, 1212-1224.<br>- The canoe foreground is present; the arrows are in-world. |
| S12 1244-1330 | - The board lettering is cut by the left edge, 1248-1254. |
| S13 1322-1412 | - **The feet are sunk 0.10-0.25 m into the hull** (f1344).<br>- No foreground (sea only). |
| S14 1413-1443 | - Crash push: x1.55 at 1429 and x1.63 by 1440. The peak is about 1423 and it lands at 1429 ("rock?" 1428.6). |
| S15 1436-1516 | - The journal lettering is cut by the left edge, 1470-1506.<br>- The quill is within 3 cm of the desk on 22 frames, not on the page. |
| S16 1509-1574 | - **w0's tool never touches the wharf** (0.464-0.878 m, nearest R_beach). w1 touches R_deckw (≤ 3 cm) on 31 of 66 frames.<br>- The foreground post sweeps in from the right, 1548-1566, beside w1's face, not over it. |
| S17 1567-1712 (cc6b) | - Head cover: none on screen.<br>  - The dump shows the off-screen S17_t2 card nearer than the elder at 1676-1677, but t2 is 97 % out of frame. The camera crosses t2's card depth at 1677-1678.<br>  - 2K f1674-1678 show nothing.<br>- Talk cards run 1687-1712 on "That's the one." (1686.6-1707.0, plus 5 f inside the dissolve).<br>- The point is good (see A).<br>- **The cap is odd:** a tilted brim slab sticks out past the head, with a skin-coloured strip between the brim and the head band, which reads as a hat gap (2K crops f1620, f1695). |
| S18 1702-1758 | - **The "1620" carving enters from the frame bottom with its digits cut,** 1746-1758. |
| S19 1759-1816 | - "PRINTS & POSTERS" is cropped at both edges, f1782.<br>- The ending hold is only 5 f (1812-1816; guide 23-86 f, guidance). |

Whole video:
- Near-black: the maximum is 0.50 % of the frame (f184). No frame is over 1 %, and there is no black box.
- I saw no floating object on screen, no prop through a body, no detached limb or mitten, no floating hair and no pole across sign lettering.

## Item table

| ID | PASS/FAIL | evidence |
|---|---|---|
| C4 [C] | **FAIL [C]** | One face card per head on every frame (0 exceptions in both dumps), and the head-behind-head covers are fixed (headover 0, occprobe 0). Heads are still cut by the frame edge:<br>- S01 pil 92-95;<br>- S05 pil 429-430/436, pilB 431-434 and 454-465 (100 %);<br>- S07 p0 621-630 and 654-659;<br>- S09 look 805-816, dig 838-856, carry 894-906, wamp 930-931;<br>- **S10 n0 1053-1061 (100 %);**<br>- S06 extras. |
| C5 | PASS | 26 distinct expressions. The median gap between face changes is 21 f, the max 46 f. |
| C6 | **FAIL** | - S17 elder: talk 1687-1712 on "That's the one." The narrator is never lip-synced.<br>- **S08: no talk cards on the sailors' line, 701-765** (sailA `deadpan` 704-765).<br>Note: rule 185 retired the "only on quoted lines" clause, but the brief asks for lips on both quoted lines, and S08 has none. |
| C8 | **FAIL** | S05_pil glides 0.32 m (458-470) and 0.25 m (490-500) with 0 legs swaps.<br>The other movers swap cards: S07 every 4.0 f; S09 carry 9 swaps in 33 f, dig 7 in 29 f, wamp 5 in 13 f; S17 elder 9 in 44 f. |
| K1 [C] | PASS | Longest still run 5 f (1812-1816). Mid-video: 4 f (S05 498-501, S15 1437-1440). |
| K2 | PASS | metrics.py diff median 11.30. |
| K3 | PASS | 18 joins / 60.57 s = 2.97 per 10 s. |
| K4 [C] | PASS | Revised rule 290: hard cuts are free. The 4 hard cuts (766, 1141, 1413, 1759) are the only abrupt spikes (80.2 / 48.9 / 63.0 / 65.2). There are 14 smoothstep dissolves (post_cc.py), overlaps 8-11 f, mids 123.5, 210.5, 274.5, 388.5, 506, 579.5, 658, 1008.5, 1248, 1326, 1439.5, 1512.5, 1570.5, 1707. |
| K5 [C] | PASS | dissolve_curve.py visible lengths: 7, 6, 7, 7, 7, 6, 9, 6, 8, 7, 6, 7, 7, 10 f. Fit error 0.02-0.17. |
| K6 | PASS | Midpoint sheet: 7 of 14 are bridges:<br>- 124 sign post -> mast;<br>- 580 head -> head;<br>- 658 head -> head;<br>- 1326 post -> mast;<br>- 1440 plate -> page;<br>- 1513 head -> head;<br>- 1571 head -> head.<br>That is 50 %. The clone rule asks for about 40 %, and it wins over the scorecard's 50 %. |
| K7 | PASS (guidance) | 17 of 18 joins start on a phrase onset or in the pause before one (766 "On", 1141 "met" after a 7 f pause, 1413 "And", 1759 "but"). Miss: 207 ("the Hudson"). |
| K8 | **FAIL** | 11 eased stops. Only 2 land within 3 f of a noun: 758 "beach." (+1.4) and 1429 "rock?" (+0.4).<br>Others: 112, 207 "the", 359 "the", 458 "and", 654 "while", 844 (-3.2 to "people"), 1509 "it.", 1689 "that's", 1793 "first.".<br>The S14 crash push runs 1413-1429 (16 f) and reaches only x1.55 (x1.63 by 1440); rule 183 asks for x1.8 or more. |
| K9 | PASS | No whip, wipe, zoom-blur or flash. The in-shot diff ramps (439-441 at 36, 1779-1783 at 36) are smooth camera ramps. Pan peak 12.2 % W/f (f344). |
| F1 [C] | PASS | 1440x2560, 30/1, H.264 High, yuv420p, AAC 48 kHz stereo. |
| F2 | PASS | 60.567 s. |
| F3 | PASS | No black frames (min luma 0.352, f511). The only frozen frame is 1816. No pop spikes. |
| R04 [C] | PASS | Motion median 11.30. |
| R05 [C] | PASS | Longest still 5 f. Moving 98.1 % (camstill, blends combined per shot). |
| R08 [C] | PASS | Held shots change faces: S17 elder 12, S09 carry 11, look 10, dig 9, S08 sailB 6. |
| R12 [C] | PASS | Smoothstep, 6-10 f, varied. |
| R13 [C] | PASS | 7 bridges (see K6). |
| 306 [C] | **FAIL [C] (borderline)** | The camcheck probe gives []. My forward rate (% of subject distance per frame, last 20 f / first 20 f), against the rule's probe bar of 0.4 %/f in the same direction:<br>- **S12->S13 (dissolve 1326): -0.49 / -0.64, a double pull-out.** Rule text: "or both zoom the same way".<br>- Every other join has one side under 0.4 or the two sides opposite (S07->S08 +0.46/-0.10, S14->S15 +1.07/-0.05, S10->S11 +0.26/+0.22).<br>Both are unchanged cc5 clips; round 5 did not flag this pair. |
| 310 | PASS | Max pitch up 7.0 deg. |
| 311 | **FAIL** | No near foreground object (fg grid plus frames) in:<br>- S02 (sea only);<br>- S04;<br>- S09 after about 790;<br>- S10 (ground and grass only);<br>- S13 (sea only).<br>S05 has only the deck corner from about f444. |
| 318 [C] | PASS | Lowest 30 f window mean is 0.144 % W/f (from 482, S05), ≥ 0.05. |
| 268 [C] | PASS | armprobe 0 on both blends. No hand over a face seen. |
| 276 [C] | PASS | occprobe MIN 0.08 gives 0 hits on both blends. headover_cc 0. My dump shows 0 on-screen head covers. |
| 288 [C] | PASS | CAPPROBE 0 on both blends. |
| Feet on ground | **FAIL** | - S13 r0/r1 -0.10/-0.25 m in the hull (all samples).<br>- S07_p0 -0.05 to -0.13 m, 576-644.<br>- S09 carry -0.04 m, 915-1012.<br>rigcheck FOOT is 0 on the cc6b shots. |
| Work touches material | **FAIL** | - S06 quill 0.31-0.37 m off the page.<br>- S09 shovel 0.31-0.61 m off the sand.<br>- S16 w0 0.46-0.88 m off.<br>- Only S16 w1 touches (31 f). |
| Signs fully in/out | **FAIL** | - S01 plate 24-36 and sign 102-108;<br>- S09 Corn Hill 912-918;<br>- S12 1248-1254;<br>- S15 journal 1470-1506;<br>- S18 carving 1746-1758;<br>- S19 header 1782. |
| 317 [C] / black box | PASS | Max near-black 0.50 % (f184). 0 frames over 1 %. |
| Camera v1.7 | PASS | Moving 98.1 % (≥ 85). Longest still 5 f (≤ 30). Dissolves 6-10 f (5-12). |
| Owner must-have 1 (scene time) [C] | PASS | - Under 2 s: 21.1 % (S14 0.88, S18 1.73, S16 1.93, S19 1.93).<br>- Over 4 s: 21.1 % (S01 4.12, S09 8.08, S10 4.42, S17 4.55).<br>- Median 2.90 s.<br>- Moving 98.1 %, still ≤ 5 f, dissolves 6-10 f. |
| Motion cheat sheet (v1.5 A) | **FAIL** | See section A: signing, dig, point, the S05 glide, S16 w0 and the crash size fail. |
| 354b (cc6b shots) | PASS | lib.rigcheck 0 faults per shot (S05, S08, S09, S10, S17). |
| 356-364 combos (cc6b shots) | **FAIL (guidance)** | 24 lean events.<br>- **356** (head and torso within 1 f): 6 misses, S17_t2 1626 (+12), 1654 (-10), 1636 (+2), and S17_t0 1629 (-2), 1631 (-4), 1633 (+4).<br>- **357** (arm within 3 f): misses on the S17_t0 bob, 1631-1637 (-5 to -11).<br>- **358** (legs planted): PASS. No legs-card change inside any combo.<br>- **359** (leans 10-30 deg): only 2 of 24 reach 10 deg (S08_sailB 727 at 10, S17_t2 1626 at 12). The rest are 2-8 deg. The t0 6 deg flips every 2 f may be the allowed laugh bob.<br>- Lean travel 1-3 f, within 359's 2-3 f. |
| 367 (shadows) | PASS (nothing visible) | - S03: both blobs and the gap between them are hidden by I_ctable_ink on all 12 sampled frames.<br>- Rule 367a rig fault: blob z 0.004/0.004 m, coplanar; reported, hidden.<br>- In the cc6b shots, no two roots come closer than 0.97 m (S08 pil/sailA at f765). |
| R6: head covers S05 462-510, S08 654-711, S17 | PASS | headover 0, occprobe 0, dump 0. 2K frames 462-504, 660-708 and 1674-1705 are clean. |
| R6: S09 hand-back 930-1012 (C4) | PASS (from 933) | Both in frame 933-1012. wamp's entrance through the edge cuts his head 77 % at 930-931 (counted under C4). |
| R6: S10 right Nauset man near f1050 | **FAIL** | In frame at 1050, but his head is cut by the right edge 1053-1061 (up to 100 %), and he is gone by 1062 (2K f1056, f1060). |

Info only:
- **Rule 326:** the S08 sailor has a full beard.
- **Rule 327:** "121 years later" is a caption only.
- **Rule 354b(c), not scored on cc5:** the S03 shadow cards have visible_shadow True.

## A. Motion cheat sheet (RENDER_SPEC_v1.5 section A, +-3 f)

| action | measured | table | result |
|---|---|---|---|
| anchor drop S05 | z 3.40 -> -1.20 over 420 -> 432 = 12 f, ease-in (0.03 -> 0.73 m/f). It lands on "anchor" (421.2). | drop 13.5 ease-in | PASS |
| signing S06 | - Arm -20 -> -62 over 502-520 (18 f).<br>- Strokes to 536.<br>- Frozen at -48 from 546 to 583.<br>- The quill is never within 0.30 m of the page. | lift 6 | **FAIL** |
| dig S09 | The shovel is 0.31-0.61 m off the sand on every frame, 766-821. | pull 9, contact | **FAIL** |
| point S17 | Arm -2 -> -48 over 1607-1621 (14 f, eased), then the point_out card snaps 1623-1624, on "pointed" (1623.6). Total 16 f. | point 5 (+-3) | **FAIL** (inside Rick's 3-24 range) |
| walk step S07 | Legs swap every 4.0 f (step about 8 f), 0.104 m/f, scale 1.0, so no squash and stretch. The S17 elder swaps about every 5 f, scale 1.0. | step 7.5 [uncertain] | PASS |
| glide S05 | 0.32 m in 12 f and 0.25 m in 10 f, 0 swaps | leg cycle on a moving root | **FAIL** |
| S16 work | Swings 40 -> 120 deg in 5 f. w1 touches on 31 f; w0 never does. | contact | **FAIL** (1 of 2) |
| push-ins / crash | - Push-ins: S01 78, S02 69, S03 64, S04 57, S05 105, S06 63, S07 82, S09 117/36, S10 129, S11 61, S17 45/69, S19 50 f.<br>- Pull-outs: S08 97, S12 83, S13 88, S15 38, S18 54, S04 47 f.<br>- Crash push S14: 16 f, x1.55. | push 23-142, pull 25-120, crash 8-13 (+3), x1.8 or more | Push-ins and pull-outs PASS. Crash **FAIL** (size). |

## Round-5 FAILs: fixed in round 6?

| round-5 FAIL | round 6 |
|---|---|
| C4 [C] | **Partly fixed.**<br>Fixed:<br>- S05 pilB behind pil;<br>- S08 pil behind the sailor;<br>- S09 wamp head-out 936-1012 (both in frame from 933);<br>- S10 n2 left cut.<br>Not fixed: edge cuts in S01, S05 (now pilB exits with a cut, 454-465), S07, S09 (look, dig, carry) and S10 n0 (1053-1061). |
| C8 | **Not fixed** (the S05 glide is the same 0.32/0.25 m). |
| K8 | **Not fixed** (2 of 11; crash x1.55). |
| 311 | **Not fixed** (S02, S04, S09, S10, S13). |
| 276 [C] | **Fixed** (occprobe 0; headover 0). |
| Feet | **Not fixed** (S13, S07). New small sink: S09 carry -0.04 m. |
| Work touches material | **Not fixed** (S06, S09, S16 w0). |
| Signs fully in/out | **Not fixed.** |
| Motion cheat sheet | **Not fixed** (quill, shovel, point, glide, S16 w0, crash size). |

New in round 6:
- C6 regression: the S08 sailors no longer move their lips on their quoted line.
- 306 S12->S13 double pull-out, newly flagged on an unchanged clip.
- The S17 cap shows a gap or odd brim.
- The 356-364 combo misses.

## Count

41 rows scored, plus 3 info rows: **29 PASS, 12 FAIL.**

FAILs:
- C4 [C];
- C6;
- C8;
- K8;
- 306 [C];
- 311;
- feet;
- work touches material;
- signs fully in/out;
- motion cheat sheet;
- 356-364;
- R6 S10 right Nauset man.

Critical:
- **C4** (heads cut by the frame edge: S05 pilB 454-465, S10 n0 1053-1061, S09 dig 838-856 and others);
- **306** (S12->S13 double pull-out, -0.49/-0.64 %/f; borderline).
