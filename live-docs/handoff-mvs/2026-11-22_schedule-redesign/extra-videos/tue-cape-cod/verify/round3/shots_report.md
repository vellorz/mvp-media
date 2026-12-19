# Cape Cod round 3: shot-by-shot rules (slice 2 of 5)

- **Verifier:** independent, slice 2 (shots). The round-2 verdicts were not copied; everything below was re-measured on round 3.
- **Video:** /root/cc/out/cc_r3_2k.mp4
  - ffprobe: 1440x2560, h264 High, yuv420p, 30/1, 1817 frames, 60.567 s; AAC LC 48 kHz, 2 ch.
- **Frozen blend:** /home/user/mvp-media/render-test/cc1/cc.blend, sha256 178332ce... before and after. It was opened read-only and never saved.

**Method**
- I looked at all 303 f6 samples as 31 labelled 10-frame montages.
- I took 47 full 2K frames for close checks and crops.
- I re-ran the 8 probes on the frozen blend.
- I made my own per-frame blend dumps for frames 0-1816:
  - camera position, axis, lens and target distance;
  - for every character in every shot: head position on screen, head width, visible face cards, body card, root position and scale;
  - prop-to-material distances: quill to page, shovel to sand, S16 tools to the wharf piles, planks and deck;
  - the anchor and the S17 arm angles;
  - camera keyframes;
  - foreground-object screen boxes;
  - an anchor-to-bowsprit overlap test.
- I also ran metrics.py and dissolve_curve.py, and scanned every f6 sample for near-black pixels (luma under 0.07), plus every frame from 1784 to the end at 2K.
- Word times are the word-file start plus 0.1 s, in frames.

**Housekeeping**
- Scratch work is in /tmp/claude-verify-shots-r3/. Probe copies were patched only for output paths.
- occprobe and armprobe also got the re-enable of CHR_ child collections, as in pcrender.py.
- capboxes regenerated from cc_r3_2k.mp4.post.json give 162 boxes. They differ in content from /root/cc/bridge/capboxes.json, which is likely still the round-2 file; I used my regenerated boxes.
- No Rick frames were opened.
- Rules 323-325 are not in RULES_CONSOLIDATED.md on this checkout; they exist only in guide v1.8 section bd, as script-gate rules outside this slice. Rules 326-328: info only, see the end.

## Probe re-runs (frozen blend)

| probe | my output | note |
|---|---|---|
| armprobe | `ARMPROBE 0 samples 0 pairs` | 0 hits. By eye, the S18 raised arm runs along the right of the head ring and its hand sits at the hat brim, f1710-1758 (2K f1716, f1752). It does not cross the face features. |
| occprobe MIN=0.08 | `OCC S01 S01_tourB 112 - 126 n 8 max 0.32 ['R_sign']` | **New run.** The round-2 S09 766-772 run is gone.<br>**The probe misses:**<br>- S13: heads cover faces on every frame. My head-disc overlap: S13_r0 is 44 % covered by S13_r2, 1322-1412; S13_r2 is 33 % covered by S13_r1, 1322-1403. 2K f1344 and f1390.<br>- S05: S05_pilB is behind S05_pil, up to 100 % covered, 466-492 (2K f466, f480). |
| capprobe | `CAPHIT S01 S01_tourB f 98-100 n 2 "second stop."`<br>`CAPHIT S09 S09_look f 928-934 n 4 "it back"`<br>`CAPPROBE 2` | S01: improved, but not 0. At 2K f99 the caption runs at the tourist's chin and chest, no longer over the eyes.<br>S09: new; it is the foreground face sweep (2K f931). |
| check_scene | `FLOATING static R_sign`<br>`FLOATING S09 766/889/1012 D_sign`<br>`WALK_CLIP S17 1605 S17_elder R_sea`<br>`CHECK_FLOAT FAIL 4`<br>`CHECK_WALKCLIP FAIL 1` | The float failures are as in round 2: the boards sit off their posts, which is not visible on screen. The walk-clip failure is new: the elder's body card against the sea mesh at f1605 (not visible on screen). |
| camcheck_cc | `MOVING_SHARE 98.5`, `PITCH_UP_FAILS []`, `JOIN_306_DOUBLE_PUSH []` | Max pitch up is 7.0 deg (S04). |
| camstill | `moving 98.3 %`, `still runs >30f []`, `runs >8f []` | |
| footprobe | `FOOTPROBE 146 of 1589` | Hits by shot: S13 69, S02 37, S08 18, S05 12, S04 6, S07 3, S09 1.<br>**S13 crew feet are sunk into shal_hull at every sample 1322-1410:** r1 -0.30 m, r2 -0.20 m, r0 -0.05 m. On screen the front man's legs run down over the hull side (2K f1344).<br>S05_pil/pilB +1.5 m (probe skips the deck). S05_pil is +0.23 m and +0.13 m at 493/497 (the hop). S02/S08 hits are +0.1 m. |
| headprobe | median/max % W:<br>S01 19/34, S03 24/26, S05 11/28, S06 31/34, S07 21/22, S08 33/37, **S09 29/89**, S10 12/20, S11 31/32, S13 10/11, **S15 36/39**, S16 27/28, S17 28/32, S18 30/40 | S09 max 89 % is the S09_look face passing the lens (923-958). |

## Per-shot table (every 6th frame looked at; video frame numbers)

| shot | defects (frame numbers) or "none seen" |
|---|---|
| S01 0-127 | - The "1620" plate is cut by the frame bottom with its lettering cut, f24-36 (sign half in within the shot).<br>- The caption "second stop." touches the tourist's chin and chest, f98-100 (capprobe; 2K f99).<br>- The tourist enters cut by the right edge, f96. The tourist is 32 % covered by the R_sign board, f112-126 (occprobe), and is cut by the left edge at f120.<br>- The CAPE COD / PLYMOUTH sign enters cropped by the right edge, f102-108, and is fully in at f114.<br>- Camera peak 9.5 % W/f at f98. |
| S02 120-214 | - A darker sky-dome band with a curved edge across the top, f126-204. The "sky cap camera-only" fix is not borne out by eye.<br>- The ship's stern leaves the left edge, f156-204.<br>- No foreground object (rule 311; fg check: none in 95 f). |
| S03 207-278 | - The left pilgrim's head is cut by the left edge for the whole shot, up to 69 % out (f227-278; 2K f250).<br>- The master's mitten never touches the chart: his arm runs off the right frame edge at shoulder height (2K f216, f250).<br>- Mustache: see the rule 326 info row. |
| S04 271-392 | - The ship leaves the frame, f336-392 (fast pan, peak 12.4 % W/f at f344).<br>- Flat white shards float on the water, f348-384 (2K f348, f366).<br>- A hill card ends hard at f336/f354.<br>- No foreground object, 122 f (rule 311). |
| S05 385-510 | - Anchor drop 420-432 with the cable attached (fixed). The anchor sits 1.37 m from the bowsprit, so the screen overlap at f390-414 is not an intersection.<br>- The splash puff has a straight vertical edge along the cable, f432-438.<br>- **S05_pilB is hidden behind S05_pil, 466-492 (up to 100 %).** At f480, pilB's arm reads as an extra arm on pil's shoulder (2K f480).<br>- **S05_pil glides 0.86 m, 458-470, on one body card.** It then "hops" back 0.79 m and 0.19 m up, 489-499, with no leg cycle.<br>- S05_pil's head is cut by the right edge, f480-488 (2K f486).<br>- No foreground object until the deck corner at f444 (rule 311). |
| S06 502-583 | - **The quill never touches the page:** 0.57-0.62 m from I_compact0 on every frame 512-583. The hand stays right of the barrel at shoulder height (2K f530).<br>- Background pilgrims are cut by the edges: x0 at 502-554, x1 at 577-583. |
| S07 576-662 | - The spyglass pilgrim (p0) is cut by the left edge, f584-609, up to 98 %.<br>- The walk is fine: cards every 4 f, scale 1.0, root 0.104 m/f linear.<br>- Foreground grass only at f648-662. |
| S08 654-765 | - The talk cards cycle on the quoted line, 701-765.<br>- The background pilgrim is cut by the left edge, f728-765.<br>- Foreground beam and rail present.<br>- None seen otherwise. |
| S09 766-1012 | - **The shovel is never in the sand:** its lowest point is 0.32-0.42 m above D_dunes on every frame 766-818 (2K f798, f816).<br>- The dig strokes are 4 f (800-812).<br>- **A big mustached face (S09_look) sweeps past the lens across the bottom right, cut by the frame, f923-958** (head up to 89 % W; 2K f930/f931; capprobe 928-934). The "cC moved off the lens path" claim is not borne out: the sweep moved from 786-792 to 923-958.<br>- The Corn Hill sign enters cropped by the right edge, f912-918.<br>- Faces cut by the frame:<br>  - S09_carry: 800-813 and 836-855;<br>  - **S09_dig (the digger): 841-858, 97 % out** (2K f846);<br>  - S09_wamp (Wampanoag man): 933-1012, up to 97 % (2K f960).<br>- Its own foreground objects are visible on only about 9 f. |
| S10 1005-1140 | - Thin straight dark lines cross the sky, f1020-1140 (2K f1110). They also appear in S11 (2K f1224).<br>- Grass foreground present.<br>- None seen otherwise. |
| S11 1141-1252 | - **A dark triangular notch, about 50x55 px, inside the smoke puff above the hat, f1218-1224** (2K f1224; a small black box, not fixed).<br>- The puff outlines intersect each other.<br>- The arrows stick in the barricade face (2K f1190), not floating. |
| S12 1244-1330 | - The "FIRST ENCOUNTER BEACH" board is cut by the left edge, f1248-1254. At f1260 the lettering is whole and the posts are clear of it. |
| S13 1322-1412 | - **Heads cover faces on every frame:**<br>  - r0's face 44 % behind r2;<br>  - r2's face 33 % behind r1;<br>  - 2K f1344 and f1390: the back pilgrim's face is behind the red cap; the red cap's face is partly behind the front pilgrim.<br>  - The "crew staggered" claim is not borne out.<br>- **Feet sunk 0.05-0.30 m into the hull** (footprobe).<br>- No foreground object (rule 311). |
| S14 1413-1443 | - Crash push 1413-1428, x1.59, peak forward rate 1423. It lands on "rock" (1428.6) at f1428 (rule 225 passes), but takes 15 f at x1.59 against about 9 f and rule 183's x1.8.<br>- Posts clear of the "1620" lettering. |
| S15 1436-1516 | - The journal lettering is cut by the left edge, f1470-1506 (2K f1476).<br>- Head 36 % W (max 39).<br>- The S14-to-S15 rate is unchanged from round 2 (see rule 306).<br>- Desk edge in the foreground (no dedicated foreground object). |
| S16 1509-1574 | - **The tools never touch the wharf:** w0 0.98-1.10 m and w1 0.34-0.57 m from the nearest pile, plank or deck mesh, and 0.32-0.62 m above the sand on every frame (2K f1530, f1560).<br>- w0's face is cut by the left edge, f1529-1574 (up to 37 %).<br>- The foreground post sweeps in from the right, f1554-1566. |
| S17 1567-1712 | - Fixed: the elder's head stays in frame after 1571, and he points at the stone (2K f1638).<br>- The point is 15-17 f (ap1 -2 -> -95, 1607-1624), eased in and out.<br>- The stone leaves the right edge, f1680-1704.<br>- Hard-edged rectangular shadow patches under the feet, f1608-1698 (2K f1690).<br>- Talk cards 1687-1712; they run 5 f past "one." (ends 1707). |
| S18 1702-1758 | - The raised arm runs along the right of the head ring, hand at the hat brim, f1710-1758 (2K f1716).<br>- **The "1620" carving enters from the frame bottom, f1746-1758, with the digits cut by the bottom edge** (2K f1752). The "carving framed" claim is only partly met. |
| S19 1759-1816 | - The "PRINTS & POSTERS" sign is cropped at both edges, f1782 (2K).<br>- **Near-black band under the lintel:** rows 248-432, RGB about (33,16,3), mean luma 0.076. Pixels under luma 0.07 cover 2.90 % at f1804, 3.38 % at f1808, 3.26 % at f1812 and 3.35 % at f1816. On f1808 the band alone is 3.14 % of the frame, so it is over rule 317's 3 % on f1806-1816.<br>- Ending hold at 1816. |

## Item table

| ID | PASS/FAIL | evidence |
|---|---|---|
| C4 [C] | **FAIL [C]** | Exactly one face card per head on every in-frame frame (dump: 0 exceptions). But faces are covered or cut:<br>- S13 1322-1412 (44 %/33 %, occprobe misses it);<br>- S05 pilB 466-492 (up to 100 %);<br>- S01 tourist under R_sign 112-126 (32 %) and caption 98-100;<br>- S09 S09_look lens sweep 923-958;<br>- cut by frame edges: S03 pilgrim 227-278 (69 %), S09 digger 841-858 (97 %), S09 Wampanoag man 933-1012 (97 %), S16 w0 1529-1574 (37 %), S05 pil 480-488. |
| C5 | PASS | Face changes per character: median gap 18 f, max 46 f (0.6 s and 1.5 s), within 0.3-2 s. 15 face card types (11 expressions + talkA-D). |
| C6 | PASS | Talk cards on 0-1816: only S08_sailA 701-765 ("pick" 701.4 to "beach." ending 765.6) and S17_elder 1687-1712 ("That's" 1686.6; "one." ends 1707, 5 f of trailing mouth). Shapes change every 1-6 f. Revised rule 185 retires the "only quoted lines" clause, and the clone rule wins over the scorecard, but this passes either way. |
| C8 | **FAIL** | S05_pil glides 0.86 m in 12 f (458-470) and moves back 0.79 m in 10 f (489-499), on one body card with no leg cycle. The S09_look face sweeps past the lens at 923-958. Real walks (S07, S09, S17) swap cards every 3-5 f. |
| K1 [C] | PASS | Longest still run (under 0.05 % W/f, my dump): 7 f (S05 504-510). camstill reports no run over 8 f. |
| K2 | PASS | metrics.py frame-difference median 12.73 (>= 4.5). |
| K3 | PASS | 18 joins / 60.57 s = 2.97 per 10 s. |
| K4 [C] | PASS | Revised rule 290 makes hard cuts free; there are 4 (766, 1141, 1413, 1759), the only frame-difference spikes (86.4, 47.1, 64.7, 67.1). 14 dissolves: post_cc overlaps 8-11 f; dissolve_curve visible 6-10 f, fit error 0.03-0.21. |
| K5 [C] | PASS | Visible lengths at mids 124, 211, 275, 389, 507, 580, 659, 1009, 1249, 1327, 1440, 1513, 1571, 1708: 7, 6, 6, 7, 7, 6, 9, 6, 8, 7, 6, 6, 8, 10 f. Smoothstep in post_cc.py. |
| K6 | PASS (borderline) | By eye at the 14 mid frames, 7 are clear bridges:<br>- 124 post -> mast;<br>- 506 head -> head;<br>- 580 head -> head;<br>- 1009 post -> grass tuft;<br>- 1326 sign post -> mast;<br>- 1440 1620 plate -> journal page;<br>- 1707 head -> head.<br>Plus 1513 partial (head offset about 0.15 W): 7-8 of 14 = 50-57 %. The clone rule asks about 40 % (the scorecard's 50 % is retired). Offsets not measured to +-5 %. |
| K7 | PASS (guidance) | 17 of 18 joins on a phrase onset or the pause before one (124 You 123.6; 506 the 508.2; 580 Then 584.4; 658 while 658.2; 766 On 765.6; 1413 And 1414.8; 1513 A 1513.8; 1759 but 1759.8...). Miss: 211, mid-phrase ("the" 206.4, "Hudson" 210.0). |
| K8 | **FAIL** | About 26 eased stops (camera keys where speed falls under 45 % of the preceding peak). 2 land within 3 f of a noun: 510 "men" (-0.6) and 1428 "rock" (-0.6). Misses include: 127 You, 214 Hudson (+4), 278 but, 366 of, 392 So, 432 right, 458 and, 583 Then, 662 the, 765 On, 972 still, 1012 Down, 1140 met, 1252 and, 1330 Only, 1412 And, 1443 The, 1516 A, 1574 a, 1686 that's, 1712 So, 1758 but, 1793 first. The crash push lands on "rock" but is 15 f at x1.59 (asks about 9 f and x1.8 or more); its peak (1423) is 5.6 f before the word. |
| K9 | PASS | No frame-difference spike over 3x the local median except the 4 hard cuts; no whip, wipe, zoom-blur or flash. Note: S04 pan peaks at 12.4 % W/f (f344), S05 at 9.6 (f450) and S01 at 9.5 (f98), above Rick's pan p90 of 2.8 (guidance). |
| F1 [C] | PASS | 1440x2560, 30/1, h264 High, yuv420p, AAC LC 48 kHz stereo. |
| F2 | PASS | 60.567 s. |
| F3 | PASS | No black frames (minimum mean luma 0.336 at f218). The only frozen frame is 1816 (ending hold). No pop spikes outside the hard cuts. |
| R04 [C] | PASS | Motion median 12.73. |
| R05 [C] | PASS | Longest still 7 f; moving 97.0 % (my dump), 98.3 % (camstill), 98.5 % (camcheck). |
| R08 [C] | PASS | Held shots change faces (C5; e.g. S10 neutral -> worry, S08 deadpan -> grit -> talk). |
| R12 [C] | PASS | Smoothstep, 6-10 f visible, varied; not a fixed 5 f linear ramp. |
| R13 [C] | PASS (borderline) | 7-8 of 14 bridged (K6). |
| 306 [C] | **FAIL [C]** (on the rule text) | camcheck (0.004 m/f) and the 0.4 %/f joincheck threshold flag none; no frame-difference spike at any dissolve. But my forward rate (% of subject distance per frame, last 20 f / first 20 f) shows both sides moving toward the camera:<br>- **S14 -> S15: +1.10 / +0.24** (round 2 +1.10 / +0.22; the claim "S15 has no push-in after it" is not borne out);<br>- **S07 -> S08: +0.46 / +0.16** (round 2 +0.46 / +0.17; the "reworked" claim is not borne out);<br>- S10 -> S11: +0.43 / +0.22 (hard cut).<br>The rule text says at least one side holds or moves away. |
| 310 | PASS | Max pitch up 7.0 deg (S04); no shot over 12. |
| 311 | **FAIL** | Shots over 60 f with no near foreground object (fg box check plus eye): S02 (95 f), S04 (122 f), S13 (91 f). S05 has only the deck corner, from 444. S09 has its foreground objects on screen for about 9 f; the other near object is the S09_look face, which is excluded. |
| 318 [C] | PASS | Lowest 30 f window mean is 0.077 % W/f (S05), at or above 0.05; camstill reports no still run. |
| Camera v1.7 | PASS | Moving 97.0-98.5 % (>= 85); longest still 7 f (<= 30); dissolves 6-10 f visible (5-12). |
| Owner must-have 1 (scene time) [C] | PASS | Shot lengths from join points: under 2 s 21.1 % (S14 0.88, S18 1.73, S16 1.93, S19 1.93); over 4 s 21.1 % (S01 4.12, S09 8.08, S10 4.42, S17 4.55); median 2.90 s; moving >= 97 %; still <= 7 f; dissolves 6-10 f. |
| Motion cheat sheet (v1.5 A) | **FAIL** | See section A: signing, dig and point fail; S05 glide; S16 tools never touch the wharf. |
| No black box (rule 317 [C]) | **FAIL [C]** (marginal) | S19 lintel band: near-black 3.26-3.38 % of the frame on f1806-1816 (band alone 3.14 % at f1808; over 3 %). The S11 puff notch is a black triangle of about 50x55 px at f1218-1224. |

## A. Motion cheat sheet (RENDER_SPEC_v1.5 section A, travel +-3 f; keys and positions from the frozen blend)

| action | measured | table | result |
|---|---|---|---|
| anchor drop S05 | S05_anchor z 3.40 -> -1.20, 420 -> 432 = 12 f. Spacing grows (0.03, 0.10, 0.16, 0.22 ... 0.73 m/f), so ease-in. Cable (S05_acable) parented. | drop 13.5, ease-in | PASS |
| signing S06 | Quill hidden 502-511. Half-strokes 512 -> 520 -> 528 -> 536 -> 546 (8-10 f, ap1 -55/-62/-50/-60/-48). Quill 0.57-0.62 m from the page on every frame. | lift 6 (3-9) | **FAIL** (no contact; 10 f half-stroke out of window) |
| dig S09 | ap1 -60/-20 strokes at 800, 804, 808, 812 (4 f each); raise 812 -> 822 (10 f). Shovel tip 0.32-0.42 m above the sand. | pull 9 (6-12) | **FAIL** (4 f strokes, no contact) |
| point S17 | ap1 -2 -> -95 deg, 1607 -> 1624, 90 % at 1622: about 15-17 f, eased in and out. Points at the stone. | point 5 (2-8), ease-out | **FAIL** (inside Rick's 3-24 range, but outside the median +-3) |
| walk step S07 | p1 body cards swap every 4 f (step about 8 f); root 0.104 m/f linear; scale 1.0 on every frame (no squash and stretch). S17 elder: 5 f swaps. | step 7.5 [uncertain], linear, no squash and stretch | PASS |
| glide S05 | S05_pil 0.86 m in 12 f (458-470) and 0.79 m in 10 f (489-499), one body card | a moving root gets a leg cycle | **FAIL** |
| work contact S16 | Tools 0.34-1.10 m from the wharf meshes, 0.32-0.62 m above the sand, on 5 f swings | prop touches its material | **FAIL** |
| push-ins / pull-outs | Push-ins: S02 95, S03 72, S05 126, S06 82, S07 87, S10 136, S19 34 (1759-1793).<br>Pull-outs: S12 87, S13 91, S18 57.<br>Crash push S14: 15 f (1413-1428), x1.59. | push 23-142, pull 25-120, crash 8-13 (+3) | PASS (crash at the +3 edge; size under x1.8) |

## Round-2 FAILs: fixed in round 3?

| round-2 FAIL | round 3 |
|---|---|
| C4 [C] | **Not fixed.** Gone: the S09 766-772 cover and the S17 elder half out of frame. Remaining: the S13 heads (still 33-44 %). New: S05 pilB 466-492, S01 tourist behind R_sign 112-126, S09_look sweep 923-958. Still there: the edge cuts in S03, S09 and S16. |
| C8 | **Not fixed** (S05 glide 458-470; the "hop" 489-499 is still card-less). |
| K8 | **Not fixed** (2 of about 26). |
| 306 [C] | **Not fixed** on the rule text: S14 -> S15 and S07 -> S08 rates are unchanged from round 2. The probe passes. |
| 311 | **Not fixed** (S02, S04, S13; S09 only briefly). |
| Motion cheat sheet | **Not fixed** (quill, shovel, point, glide; S16 tools). |

Per-shot items from round 2:
- **Fixed:** the S17 elder head out of frame; the S09 786-792 sweep (it moved to 923-958); the S01 caption over the eyes (now at the chin, 2 frames).
- **Not fixed:**
  - the S06 quill, S09 shovel and S16 tools;
  - the S11 puff notch;
  - the S13 heads and hull sink (still -0.30 m);
  - the S02 sky band;
  - the S04 shards and hill card ends;
  - signs cropped in S01, S09, S12, S18 and S19;
  - the S19 near-black lintel band (now over 3 %).

## Other defects noticed (in my slice)

1. check_scene: R_sign and D_sign float off their posts (4) and there is a new walk-clip, S17_elder against R_sea at 1605. Neither is visible on screen.
2. Signs half in frame within a shot:
   - S01 1620 plate, f24-36;
   - S01 sign, f102-108;
   - S09 Corn Hill sign, f912-918;
   - S12 board, f1248-1254;
   - S18 "1620", f1746-1758 (digits cut);
   - S19 shop sign, f1782.
3. Thin dark lines across the S10/S11 sky, f1020-1252.
4. Hard-edged rectangular shadow patches under the S17 elder, f1608-1698.
5. S03: the master's "mitten runs the course" arm never reaches the chart.
6. /root/cc/bridge/capboxes.json differs from the boxes regenerated from the round-3 post record (likely stale).
7. Info only, never scored (rules 326-328 came after this render):
   - Rule 326: medium and large mustaches on the S03 master, S11 pilgrims, S09_look, S15 writer and S06 signer. A dark long-hair mass behind the Nauset men's heads (S10, 2K f1110); these are men, so the woman's-hair clause does not apply.
   - Rule 327: the "1620" plate appears in S01, S14 and S18; no year marker for "121 years later" in S16.

## Count

| | |
|---|---|
| Rows scored | 29 |
| PASS | 22 (K6 and R13 borderline) |
| FAIL | 7: C4, C8, K8, 306, 311, motion cheat sheet, rule 317 / black box |
| of which [C] | 3: C4, 306, 317 |
