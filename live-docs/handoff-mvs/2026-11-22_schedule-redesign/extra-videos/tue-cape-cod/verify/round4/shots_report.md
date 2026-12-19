# Cape Cod round 4: shot-by-shot rules (slice 2 of 5)

- **Verifier:** independent, slice 2 (shots). Everything was re-measured on round 4. Round-3 verdicts were not copied.
- **Video:** /root/cc/out/cc_r4_2k.mp4
  - ffprobe: h264 High, yuv420p, 1440x2560, 30/1, 1817 frames, 60.567 s; AAC LC 48 kHz, 2 ch.
- **Frozen blend:** /root/cc/out/cc4b.blend, sha256 e3bd09e0a9623318... before and after. It was opened read-only and never saved.
- **Scratch:** /tmp/claude-verify-shots-r4/
  - Probe copies there are patched only for output paths.
  - armprobe and occprobe also re-enable the CHR_ child collections, as cloudrender_cc.py does.
  - capboxes were regenerated from cc_r4_2k.mp4.post.json (162 boxes).

**Method**
- I looked at all 303 every-6th-frame samples as 31 labelled montages, built from the video itself.
- I took 48 full 2K frames, plus 2K crops and two 12-frame strips (33-44 and 1668-1679).
- I made my own per-frame blend dump for frames 0-1816, written to dump.jsonl. It holds:
  - the camera;
  - every character's face cards, body cards, arm cards and arm angles, root and head-card screen box;
  - for each prop arm card, the distance from the prop pixels only (the plain arm texture is masked out) to its material meshes.
- I ran metrics.py and dissolve_curve.py. dissolve_curve labels frames from 1, so I subtracted 1.
- I ran a near-black scan and a frame-difference scan over all 1817 frames.
- Word times are the word-file start plus 0.1 s, in frames.
- No Rick frames were opened.
- The master guide on the mount is now v1.20. I used its v1.7 camera and editing sections, which are unchanged.

## Probe re-runs (frozen blend cc4b)

| probe | output | note |
|---|---|---|
| armprobe | `ARMHIT S16 f 1559 S16_w0_arm1_arm_shovel hand over S16_w2 OTHER d/r 0.92 frames~ 2`<br>`ARMPROBE 1 samples 1 pairs` | New: this is in the re-rendered S16. |
| occprobe MIN=0.08 | `OCC S16 S16_w1 1509 - 1541 n 10 max 0.24 ['S16_w0_arm1_arm_shovel']`<br>`OCC S16 S16_w2 1509 - 1571 n 28 max 1.0 ['S16_w0_d_neutral']` | **S16 only.** w2's face is behind w0's face card, up to 100 %.<br>My own disc overlap: up to 62 %, 1509-1536 (2K f1518 and f1524).<br>The S13 heads, the S05 pilB cover and the S01 tourist from round 3 are gone. |
| capprobe | `CAPPROBE 0` | Fixed: round 3 had 2 hits. |
| check_scene | `FLOATING static R_sign`<br>`FLOATING S09 766/889/1012 D_sign`<br>`CHECK_FLOAT FAIL 4`<br>`CHECK_WALKCLIP PASS 0` | The boards sit off their posts. This is not visible on screen. The round-3 walk-clip failure is fixed. |
| camcheck_cc | `MOVING_SHARE 98.5`<br>`PITCH_UP_FAILS []`<br>`JOIN_306_DOUBLE_PUSH []` | Max pitch up is 7.0 deg (S04). |
| camstill | `moving 98.2 %`<br>`still runs >30f []`<br>`runs >8f []` | |
| footprobe | `FOOTPROBE 147 of 1566` | **S13: r1 is -0.25 m and r0 is -0.10 m into shal_hull at every sample 1322-1410** (not fixed). On screen, the front man's legs run down over the hull side (2K f1344, f1390).<br>Other hits:<br>- S05 pil/pilB +1.5 m: the probe skips the deck.<br>- S05_pil +0.23 and +0.13 m at 493/497 (the hop).<br>- S02, S04, S08: +0.1 m on the ship deck.<br>- None-hits: S07 576/592/612 and S09 782. |
| headprobe | median/max % W:<br>S01 19/34, S03 28/31, S05 11/25, S06 30/34, S07 21/22, S08 34/39, S09 32/38, S10 13/28, S11 35/35, S13 11/12, S15 36/38, S16 19/19, S17 28/36, S18 30/40 | The S09 89 % lens sweep from round 3 is gone (max 38). |

## Per-shot table (every 6th frame looked at; video frame numbers)

| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-127 | - The "1620" plate is cut by the frame bottom with its digits cut, f24-36 (2K f30).<br>- The pilgrim's face is cut by the left edge, f90-92, up to 83 % out (2K f90). He is panned out by f96.<br>- The CAPE COD / PLYMOUTH sign enters cropped by the right edge, f102-108, with its lettering cut (2K f104). It is fully in at f114.<br>- The raised arm runs along the right of the head ring, f54-90, with the hand outside the disc (armprobe 0).<br>- The round-3 tourist and caption problems are gone (capprobe 0, occprobe 0).<br>- The camera passes within about 0.2 m of the off-screen S01_tourA card, f38-43. Nothing shows in the strip. |
| S02 120-214 | - No foreground object for 95 f (rule 311).<br>- The ship's stern leaves the left edge, f156-204.<br>- Faces are tiny (2 % W). |
| S03 207-278 | - The left pilgrim's head is cut by the left edge for the whole shot, 207-278, up to 100 % out (2K f220, f250).<br>- The master's arm runs off to the right behind his body and never touches the chart (2K f220, f250). |
| S04 271-392 | - Flat white shards float on the water, f300-384 (2K f348).<br>- The ship leaves the frame, f336-342; fast pan peaks at 12.4 % W/f at f344.<br>- No foreground object for 122 f (rule 311). |
| S05 385-510 | - Anchor drop 420-432: 12 f, ease-in, cable parented (2K f400).<br>- The splash puff has a straight vertical edge along the cable, f432-438 (2K f432).<br>- S05_pil's head is cut by the frame top or edge, 385-424 and 438-440 (2K f432).<br>- S05_pilB is cut by the right edge, 484-510, up to 47 % (2K f480).<br>- pil's hand rests on pilB's chest, f462-480 (2K f468).<br>- **S05_pil glides 0.50 m in 458-470 and 0.44 m in 488-500, on one body card with no swaps** (the 488-500 move also hops 0.08 m).<br>- No foreground object until the deck corner at about f444. |
| S06 502-583 | - **The quill never touches the page.** Prop pixels are 0.31-0.37 m from the nearest mesh (the barrel) on every frame 512-583; the hand is at shoulder height right of the barrel (2K f530).<br>- Background pilgrims are cut by the edges: x0 502-555, x1 502-518 and 570-583. |
| S07 576-662 | - p0 (spyglass) is cut by the left edge, 583-609 (only the arm shows, 2K f612).<br>- The walk is fine: 21 card swaps in 86 f, 0.104 m/f linear, scale 1.0.<br>- Foreground grass only at the end. |
| S08 654-765 | - Talk cards only 701-765, on the quoted line.<br>- The background pilgrim is cut by the left edge, 721-765, up to 93 % (2K f730).<br>- Foreground beam and rail present.<br>- None seen otherwise. |
| S09 766-1012 | - **The shovel is never in the sand:** prop pixels are 0.29-0.78 m from D_dunes/D_pit, 766-821 (2K f800, f810). Dig strokes are 4 f (800-808).<br>- Faces cut by the frame:<br>  - carry: 799-813, 837-863 and 945-1012;<br>  - dig (the digger): 837-854, up to 100 % (2K f846, f852);<br>  - look: 798-804;<br>  - **wamp (the Wampanoag man): 936-1012, head out while his body and arm stay in frame** (2K f966, f972).<br>- The Corn Hill sign enters cropped by the right edge, f912-918 (2K f916).<br>- The round-3 lens sweep (923-958) is gone. |
| S10 1005-1140 | - Thin straight dark lines cross the sky, 1020-1140 (2K f1110).<br>- Nauset men n0/n2 are cut by the edge briefly (1032-1037, 1055-1062).<br>- Grass foreground present. |
| S11 1141-1252 | - Puff outlines draw over each other (a ring inside the fill), 1212-1224 (2K f1224). The round-3 dark notch was not seen at 2K f1218 or f1224.<br>- Sky lines as in S10.<br>- The musket stock runs behind the body (2K f1160). |
| S12 1244-1330 | - The "FIRST ENCOUNTER BEACH" board is cut by the left edge, 1248-1254 (2K f1250). From 1260 the lettering is whole and the posts are clear of it. |
| S13 1322-1412 | - Round-3 head cover fixed: 2 crew, no head overlap (dump), occprobe 0.<br>- **Feet sunk 0.10-0.25 m into the hull** (footprobe); the front man's legs hang over the hull side (2K f1344, f1390).<br>- No foreground object for 91 f (rule 311). |
| S14 1413-1443 | - Crash push 1413-1428 at x1.55 (x1.64 by 1443), forward rate peaking at f1423 (4.3 %/f), 5.6 f before "rock" (1428.6).<br>- Posts are clear of the "1620" lettering. |
| S15 1436-1516 | - The journal lettering is cut by the left edge, 1470-1506 (2K f1476).<br>- The quill comes within 0.009 m of the desk only at 1436-1455.<br>- Head 36 % W. |
| S16 1509-1574 (re-rendered) | - **Framing goal met:** all three diggers stay in frame for the whole truck, 1509-1566 (2K f1518-1560; no edge cut in the dump).<br>- **New [C] defect: w2's face sits behind w0's head**, 1509-1536 (disc overlap up to 62 %; occprobe up to 100 %, run to 1571). At 2K f1518, w2's face shows only as a sliver beside w0's head; at f1524 and f1530 it is about half and a third covered.<br>- w1's face is crossed by w0's shovel arm, 1509-1541 (up to 24 %, occprobe).<br>- armprobe: w0's hand is over w2's face at f1559.<br>- Tools: w1 touches the wharf deck (0.000-0.03 m on 12 swing frames, 1515-1569). **w0 never does (0.49-0.89 m) and neither does w2 (0.35-0.52 m).**<br>- The foreground post sweeps in from the right edge, 1554-1566 (2K f1560). |
| S17 1567-1712 | - Elder walk: 9 card swaps in 45 f, then the point.<br>- The point runs -2 to -95 deg over 1607-1624 (17 f), eased, and lands on the stone (2K f1638).<br>- Talk cards 1687-1712; they run 5 f past "one." (ends 1707).<br>- The elder's flat cap has a pale strip between band and brim (2K f1590, f1690 crops). The band sits on the head, so there is no gap.<br>- The camera passes within about 0.2 m of the off-screen S17_t2 card, 1674-1677. Nothing shows in the strip. |
| S18 1702-1758 | - The raised arm runs along the right of the head, with the hand above the brim (2K f1716).<br>- **The "1620" carving enters from the frame bottom with its digits cut, f1746-1758** (2K f1752). |
| S19 1759-1816 | - "PRINTS & POSTERS" is cropped at both edges, f1782.<br>- The round-3 near-black lintel band is fixed: the max share under luma 0.07 is 0.50 % of the frame over the whole video.<br>- Ending hold at 1816. |

## Item table

| ID | PASS/FAIL | evidence |
|---|---|---|
| C4 [C] | **FAIL [C]** | One face card per in-frame head on every frame (dump: 0 exceptions). But faces are covered or cut:<br>- **S16 w2 behind w0, 1509-1536/1571 (up to 62 %/100 %), new in the S16 re-render;**<br>- S16 w1 behind the shovel arm, 1509-1541 (24 %).<br>Edge cuts:<br>- S01 pil 90-92 (83 %);<br>- S03 pil 207-278;<br>- S05 pil 385-424, pilB 484-510 (47 %);<br>- S07 p0 583-609;<br>- S08 bg 721-765;<br>- S09 carry, dig 837-854 and wamp 936-1012 (head out);<br>- S06 background extras. |
| C5 | PASS | Median gap between face changes 22 f, max 71 f (the S02 deadpan crew; deadpan may hold 83-191 f). 25 distinct faces. |
| C6 | PASS | Talk cards only on S08_sailA 701-765 ("pick" 701.4 to the end of "beach." 765.6) and S17_elder 1687-1712 ("That's" 1686.6 to "one." 1707.0, plus 5 f). The narrator is never lip-synced. |
| C8 | **FAIL** | S05_pil glides 0.50 m (458-470) and 0.44 m (488-500) on one body card with 0 swaps. All other movers swap cards every 4-5 f (S07, S09 dig/carry/wamp, S17). |
| K1 [C] | PASS | Longest still run (under 0.05 % W/f) 6 f (S05 505); camstill reports none over 8 f. |
| K2 | PASS | metrics.py diff median 11.58 (>= 4.5). |
| K3 | PASS | 18 joins / 60.57 s = 2.97 per 10 s. |
| K4 [C] | PASS | Rule 290 revised: 4 hard cuts (766, 1141, 1413, 1759) are the only frame-difference spikes (79.8 / 48.2 / 63.3 / 65.6). 14 smoothstep dissolves in post_cc.py with overlaps of 8-11 f. |
| K5 [C] | PASS | dissolve_curve visible lengths at mids 124, 211, 275, 389, 506, 580, 658, 1009, 1248, 1326, 1440, 1513, 1571, 1707: 7, 6, 6, 7, 7, 6, 9, 6, 8, 7, 6, 7, 8, 9 f. Fit error 0.02-0.18. |
| K6 | PASS (borderline) | By eye at the mids, 6 are bridges: 124 post -> mast, 658 head -> head, 1008 post -> grass, 1326 sign post -> mast, 1440 plate -> page, 1707 head -> head. 580 and 1513 are partial. That gives 43-57 %; the clone rule asks about 40 %. |
| K7 | PASS (guidance) | 16 of 18 joins sit on a phrase onset or the pause before one. Misses: 211 (mid "the Hudson") and 1141 (mid "met them"). |
| K8 | **FAIL** | 7 eased stops detected from the camera speed; 2 are within 3 f of a noun (489 "sand", 1698 "one."). The S14 crash push lands at 1428 on "rock" (1428.6), but peaks 5.6 f early and reaches only x1.55 (rule 183 asks for x1.8 or more). |
| K9 | PASS | No whip, wipe, zoom-blur or flash; no spikes outside the cuts. Pan peaks S04 12.4, S05 9.6 and S01 9.5 % W/f are above Rick's pan p90 of 2.8 (guidance note). |
| F1 [C] | PASS | 1440x2560, 30/1, H.264 High, yuv420p, AAC 48 kHz stereo. |
| F2 | PASS | 60.567 s. |
| F3 | PASS | No black frames (min mean luma 0.350 at f1508). The only frozen frame is 1816 (the hold). No pop spikes. |
| R04 [C] | PASS | Motion median 11.58. |
| R05 [C] | PASS | Longest still 6 f; moving 98.6 % (dump), 98.2 % (camstill), 98.5 % (camcheck). |
| R08 [C] | PASS | Held shots change faces (e.g. S08_sailA 26 changes, S17_elder 10). |
| R12 [C] | PASS | Smoothstep, 6-9 f, varied. |
| R13 [C] | PASS (borderline) | See K6. |
| 306 [C] | **FAIL [C]** (rule text) | The probes flag none (camcheck 0.004 m/f; 0.4 %/f scale threshold). My forward rate, as % of subject distance per frame (last 20 f / first 20 f), has both sides moving toward the subject at:<br>- **S07 -> S08 +0.46 / +0.15;**<br>- **S14 -> S15 +1.10 / +0.20;**<br>- S10 -> S11 +0.26 / +0.22 (hard cut).<br>These are unchanged from round 3. |
| 310 | PASS | Max pitch up 7.0 deg. |
| 311 | **FAIL** | No near foreground object in S02 (95 f), S04 (122 f) or S13 (91 f). S05 has only the deck corner from about f444. |
| 318 [C] | PASS | Lowest 30 f window 0.087 % W/f (S05), which is >= 0.05. |
| 268 [C] hands not over faces | **FAIL [C]** (marginal) | armprobe: S16 w0's hand is over w2's face at f1559, d/r 0.92, about 2 f. |
| 276 [C] occprobe 0 | **FAIL [C]** | occprobe has 2 runs, both in S16 (see C4). |
| 288 [C] caption vs face | PASS | CAPPROBE 0. |
| Feet on ground (footprobe) | **FAIL** | S13 crew sunk 0.10-0.25 m into the hull on every frame. |
| 317 [C] / black box | PASS | Max near-black 0.50 % (f184). No frame over 1 %. The round-3 S19 band (3.4 %) is fixed. No black box seen. |
| Camera v1.7 | PASS | Moving 98.2-98.6 % (>= 85); longest still 6 f (<= 30); dissolves 6-9 f visible (5-12). |
| Owner must-have 1 (scene time) [C] | PASS | Shot lengths from join points:<br>- under 2 s: 21.1 % (S14 0.88, S18 1.73, S16 1.93, S19 1.93);<br>- over 4 s: 21.1 % (S01 4.12, S09 8.08, S10 4.42, S17 4.55);<br>- median 2.90 s;<br>- moving >= 98 %, still <= 6 f, dissolves 6-9 f. |
| Motion cheat sheet (v1.5 A) | **FAIL** | See section A below: signing, dig, point and the S05 glide fail; S16 w0 and w2 tools never touch. |

Info only (rules after the render):
- **Rule 326:** a full beard on the S08 sailor (fullbeard is approved under rule 333c), and goatees and mustaches elsewhere.
- **Rule 327:** "121 years later" is shown only as a caption; there is no in-world year marker in S16.

## A. Motion cheat sheet (RENDER_SPEC_v1.5 section A, +-3 f)

| action | measured | table | result |
|---|---|---|---|
| anchor drop S05 | z 3.40 -> -1.20 over 420 -> 432 = 12 f. Spacing grows (0.03 ... 0.73 m/f), so ease-in. The cable is parented to the anchor. | drop 13.5, ease-in | PASS |
| signing S06 | Arm -20 -> -62 over 502-519 (17 f), then half-strokes 519 -> 528 -> 536 -> 546 (8-10 f). The quill is never closer than 0.31 m to any mesh. | lift 6 | **FAIL** (no contact; 17 f lift) |
| dig S09 | Raise 790 -> 800 (10 f); strokes -60 / -20 every 4 f (800, 804, 808). The shovel is 0.29 m or more off the sand. | pull 9 (+-3) | **FAIL** |
| point S17 | -2 -> -95 deg over 1607 -> 1624 (17 f; 90 % at 1621), eased, aimed at the stone. | point 5 (+-3) | **FAIL** (inside Rick's 3-24 range) |
| walk step S07 | Card swap every 4.1 f (step about 8 f), 0.104 m/f linear, scale 1.0 (no squash and stretch). S17 elder swaps every 5 f. | step 7.5 [uncertain], no squash and stretch | PASS |
| glide S05 | 0.50 m in 13 f and 0.44 m in 13 f with 0 card swaps | a moving root gets a leg cycle | **FAIL** |
| S16 work | Swings 5 f (-120 -> -40). w1 is in contact on 12 frames; w0 and w2 never are. | the prop touches its material | **FAIL** (2 of 3) |
| push-ins / crash | Push-ins: S02 95, S03 72, S07 87, S10 136, S19 about 34 f.<br>Pull-outs: S12 87, S13 91, S18 57.<br>Crash push S14: 15 f to the word, x1.55. | push 23-142, crash 8-13 (+3) | PASS (crash at the +3 edge; size under x1.8) |

## Round-3 FAILs: fixed in round 4?

| round-3 FAIL | round 4 |
|---|---|
| C4 [C] | **Not fixed.**<br>Fixed: the S13 heads, S05 pilB cover, S01 tourist (sign and caption) and S09 lens sweep.<br>**New regression in the S16 re-render: w2 behind w0, 1509-1536.**<br>Edge cuts remain in S01, S03, S05, S09 (dig and wamp) and S07/S08. |
| C8 | **Not fixed** (S05 glide). |
| K8 | **Not fixed** (2 of 7; crash push x1.55). |
| 306 [C] | **Not fixed** on the rule text (same rates). The probe passes. |
| 311 | **Not fixed** (S02, S04, S13). |
| Motion cheat sheet | **Not fixed** (quill, shovel, point, glide). In S16, w1 now touches; w0 and w2 do not. |
| 317 [C] black band | **Fixed** (0.50 % max). |

Other round-3 items:
- **Fixed:** capprobe (now 0), check_scene walk-clip, S11 notch (not seen), S09 lens sweep.
- **Not fixed:** S13 hull sink, S04 shards, the S10/S11 sky lines, and cropped signs in S01, S09, S12, S18 and S19.

## Count

33 rows: **24 PASS, 9 FAIL**: C4, C8, K8, 306, 311, 268, 276, feet, motion cheat sheet.

Of the FAILs, 4 are [C]:
- C4 (S16 1509-1536/1571, plus edge cuts);
- 306;
- 268 (S16 f1559);
- 276 (S16 occprobe).
