# nb1 round 1 — slice 2 of 5: SHOT-BY-SHOT RULES (independent verifier)

Video: /root/nb/out/nb_r1_2k.mp4 (1440x2560, 30 fps, 1906 f, 63.53 s). Inputs read-only. Probes copied to /tmp/claude-verify-shots/ (outputs redirected there), run on /root/nb/pack/nb.blend (all shots except S04/S07) and /root/nb/pack/nb1b.blend (S04/S07). Visual pass: every 6th frame (318 frames, per-shot sheets) plus 2K grabs of 42 frames and per-frame strips (f98-109, f1296-1301, f1374-1385). Own image tracker (LK + RANSAC similarity, 720p copy, threshold 0.05 % W/f) and per-frame QA scan (90x160 diff, luma<0.07 share) on all 1906 frames.

## Per-shot table

| Shot | Defects (frame numbers) or "none seen" |
|---|---|
| S01 0-129 | **[C]** party man's raised arm/mitten crosses the woman's (townB) face f102-130 (2K f114, f120 checked; occprobe 1.0 cover). Banner lettering "CHRISTKINDLESMARKT" touches/cut at the left frame edge f108-129 (rule 347). Blue man holds an unnameable small red object (~1.6 % H) f0-129 (375). No foreground layer in frame (S01_fgcrate projects x -14.9..-1.1, off-frame) (311). Captions touch faces f52-130 (capprobe). |
| S02 130-192 | Foreground pencil off-frame (311). Otherwise none seen. |
| S03 193-331 | **[C/A]** Script: "archivist leans in with a magnifier": no magnifier anywhere, no lean (374/375). Archivist face 20 % covered by vitrine edge ink f261-331 (occprobe). No FG in frame (S03_fgsl*/fgstool all x<0) (311). Tracker still runs 194-217 (24 f), 314-331. |
| S04 332-504 | **[C]** Camera effectively static: camstill still runs 333-382 (50 f) and 459-504 (46 f); tracker 333-423 (91 f) and 425-504 (80 f), ECC drift 0.022 % W/f (318, K1, R05). **[C]** partyB face covered 1.0 by partyA's point_out arm f424-504; partyC covered 0.36 by archivist arm/head f332-504 (occprobe). Archivist's arm/head touch the left frame edge f444-468. Four heads in one frontal eye-level row, touching (291/345, other slice). Lipsync correct (see C6). |
| S05 505-667 | none seen (FG pencil visible only f505-516). |
| S06 668-724 | none seen (58 f, exempt from 311). |
| S07 725-814 | Green man holds an unnameable red/white stick at his mitten f726-814 (375). Banner flat on the wall: the scripted "sagging string" is not shown, no cords visible (376 note). Striped man's right arm cut by right edge f726-814. Captions touch faces f781-793. No FG (S07_fgbook* x>1) (311). Tracker still 726-737, 804-814; camstill 726-755 (30 f), 787-814. |
| S08 815-934 | **[C]** Push-in cuts both main characters by the frame edges f900-934 (photographer's face half out at left, archivist's face half out at right; 2K f924). **[A]** Tripod camera is never operated: photographer stands in front of it facing the lens, flashes at f864/f876 fire with no hand on the camera (374). Photographer's limbs drawn magenta, not plum ink (f816-934). No FG in frame (311). camstill 816-845 (30 f). |
| S09 935-1061 | "STADTARCHIV" sign lettering hidden by the shelf top and cut by the left edge f1008-1061 (347). Church book held at arm's length, cut by the left frame edge f1044-1061; never opened (374). No FG (311). |
| S10 1062-1157 | Foreground snow card sweeps out at the bottom-right f1062-1074. Church book dangles at the left frame edge f1134-1157, not read (script: "archivist reads") (374). |
| S11 1158-1245 | none seen (page macro, FG pencil in frame). |
| S12 1246-1333 | Held box pops out of existence at f1299 when the arm rises (visible f1296-1298, gone f1299; F3/floating-prop). Whole dress drawing tilts with the hem swinging f1299-1314 (358 plank lean). Vertical seam in the cobble ground at about 0.33 W f1248-1333. Susanna cut by the left edge f1320-1333. No FG (311). |
| S13 1334-1403 | Banner snap 1378-1390 coordinated (head, torso, arms all on f1378). Captions touch faces f1348-1390. No FG (S13_fgbook* x<0) (311). |
| S14 1404-1519 | No FG (311). Tracker still 1405-1421 (17 f), 1507-1519. Otherwise none seen. |
| S15 1520-1587 | Cut at 1520 lands mid-phrase ("had to be / a seven") (K7). Otherwise none seen. |
| S16 1588-1675 | Gift box ~2-3 % H, hard to name, passes between hands (375). Ground seam as S12. Captions touch both faces f1648-1676. No FG (311). |
| S17 1676-1799 | Crowd heads cut by the right and bottom frame edges f1704-1722 (bowler man's head half out; head tops alone at the bottom edge f1722). Head-behind-head crowd0/crowd3 f1676-1710 (max 0.68), crowd2/crowd4 f1676-1712 (max 1.0). Christkind face 0.48 covered by balcony rail ink f1676-1750. Camera pitch up to 13.5 deg (310). 350 JAHRE banner cut by the bottom and left edges f1776-1799 (347). Flat dark rectangles around the captions "opens", "it", "again" f1746-1764 (2K f1752 crop: sharp-edged dark plum box behind "it", luma about 0.09; not explained by the door outline). Treat as a suspected black box until the builder explains it. T1 exception (caption off its line, f1746-1762): agree with the intent, because the banner stays readable. But the moved captions sit on these dark boxes. |
| S18 1800-1905 | **[C]** Candle hand left alone at the frame edge: the party man exits left f1854-1866 and at f1866 only the noodle arm, mitten and candles sit in the bottom-left corner with no body (2K crop checked). Candles are flat coloured sticks with no flames, hard to name. "KUNSTDRUCK" sign cut by the right edge and the poster frame for the whole shot (347). No FG (S18_fgcrate off-frame) (311). The poster lands whole with its border on "short" f1878. |

## Item table

| ID | PASS/FAIL | Evidence |
|---|---|---|
| armprobe | FAIL **[C]** | Re-run: ARMPROBE 0 on both blends, yet the same frames show the S01 arm over a face (f102-130) and occprobe hits pose-arm cards (arm_pose_dip, point_out_m). The probe misses pose cards, so it is not trusted (rules 268, 301). |
| occprobe MIN 0.08 | FAIL **[C]** | S01 townB 102-130 max 1.0; townA 102 0.2; S03 arch 261-331 0.2; S04 partyC 332-504 0.36; S04 partyB 424-504 1.0; S17 christkind 1676-1750 0.48 (rule 276 needs 0). |
| headover_nb | FAIL | 37 samples: S17 crowd0 behind crowd3 1676-1710 (0.68), crowd2 behind crowd4 1676-1712 (1.0). |
| capprobe | FAIL **[C]** | CAPPROBE 12 (S01 partyA 52-130, townB 72-130; S07 781-793; S13 1348-1390; S16 giver and recip 1648-1676; S17 crowd 1700-1712). Boxes rebuilt from post.json (169 captions). |
| camcheck_nb | FAIL | Moving 91.7 %, no double push (306 OK). PITCH_UP_FAILS S17 13.5 deg. S04 77.5 %, S15 72.1 %. |
| camstill | FAIL **[C]** | Moving 84.1 % (<85). Still runs over 30 f: 333-382 (50 f), 459-504 (46 f), both S04. Runs over 8 f: S07 726-755, 787-814; S08 816-845; S13 1335-1343; S16 1589-1598; S18 1801-1810, 1893-1905 (end hold). |
| footprobe | PASS | The original crashes on the missing CHR_S06 and flags the `_lean` pivots (0.557 m). Patched copy: FOOTPROBE 0 of 829 (nb) and 0 of 829 (nb1b). |
| headprobe | FAIL | Medium heads under 28-36 % W: S01 17/22, S04 22/23, S09 20/23, S12 19/23, S13 24, S16 20, S18 20/28; only S03 29, S07 28, S14 26-29 reach it (309, guidance). |
| contactcheck_nb | PASS | RESULT PASS (0 faults, 526 set meshes, 27 characters), both blends. |
| lib.rigcheck (rigcheck_nb) | PASS | Sampled because snow makes it slow: S01, S08, S12, S16, S18 (nb) and S04, S07 (nb1b), every 2nd frame. 0 faults each, RIGCHECK_FAULTS 0. S02, S03, S05, S06, S09-S11, S13-S15, S17 not re-run. |
| Camera score (owner must-have 1, camera part) | FAIL **[C]** | Moving share: camstill 84.1 %, my tracker 76.5 % (S04 0.6 %, S03 60.1 %, S18 62.9 %). Still runs over 30 f: S04 (above). |
| C4 | FAIL **[C]** | Faces covered to 1.0 (S01 f102-130, S04 f424-504). Faces cut by the frame edge S08 f900-934, S17 f1704-1722. |
| C5 | PASS | At least 12 distinct faces seen on the sheets (neutral, laugh, shock, skeptical, worried, nervous-teeth, grin, sleepy, startle, panic, smile, sweat). Longest same-face hold seen about 48 f (S14 f1440-1488). |
| C6 | PASS | The only talk mouths are S04_partyA, shown f425-499 (27 keys, both blends); the quote runs "It" 424.8 to "banners!" 499.2 f. Note: clone rule 185 retired "lips only on quoted lines"; scored on the brief's wording. |
| C8 | PASS | No character travels. footprobe 0; rigcheck SLIDE 0 in the sampled shots. |
| K1 | FAIL **[C]** | S04 still 333-382 = 1.67 s (>1.5 s); tracker 3.0 s. |
| K2 | FAIL | metrics.py is not available. My 90x160 mean-diff median is 2.42 (different scale, so indicative only), and S04 camera speed is 0.022 % W/f by ECC. |
| K3 | PASS | 17 joins in 63.5 s = 2.68 per 10 s. |
| K4 | PASS | Revised 290: hard cuts are free. All 17 joins are clean hard cuts (diff 26.9-92.1), no partial blends. Note: 2 near-identical frames follow 5 cuts (194-195, 333-334, 816-817, 1335-1336, 1405-1406). |
| K5 | PASS | n/a: no dissolves. |
| K6 | PASS | n/a under the clone revision (bridges are a preference). Note: guide l.7 suggests keeping dissolves for the time jumps (1246, 1588); both are plain cuts. |
| K7 | FAIL | 16 of 17 cuts sit 1-6 f before a phrase onset. Cut 1520 lands mid-phrase before "a" (1520.4 f) of "had to be a seven". |
| K8 | FAIL | Landings: S17 crane settles about f1796 after "balcony" (1782); S18 push settles f1878 on "short" (1878.0). But no ~9 f crash push on the climax (the payoff is a 32 f ease, 1848-1880). Other stops not individually measured. |
| K9 | PASS | No whip, wipe, zoom-blur or flash. The only non-cut diff spikes are S13 1378-1390 (banner snap) and 1491 (eureka arm). |
| F1 | PASS | h264 1440x2560, 30/1, yuv420p, AAC 48 kHz stereo. Note: AAC 267 kb/s against S4's 320k. |
| F2 | PASS | 63.53 s. |
| F3 | FAIL | No black frames (max luma<0.07 share 1.67 % at f927) and no frozen run over 2 f. But there is a pop: the S12 box vanishes at f1299. |
| R04 | FAIL **[C]** | Static-camera repeat: S04 172 f under the tracker threshold (median 0.033 % W/f). |
| R05 | FAIL **[C]** | Still runs 50 f and 46 f (camstill), 91 f and 80 f (tracker). |
| R08 | PASS | Faces change through the held shots (S03, S04, S07, S09, S10, S14 sheets). |
| R12 | PASS | No uniform 5 f dissolves (no dissolves). |
| R13 | PASS | n/a (clone rule: no bridge minimum). |
| 306 | PASS | JOIN_306_DOUBLE_PUSH []. No diff spike over 3x the local median at any join beyond the cut frame itself. |
| 310 | FAIL | S17 pitch up to 13.5 deg (>12) in a shot with full-body crowd at its start. The frame of the maximum was not resolved. |
| 311 | FAIL | At mid-shot, FG is in frame only in S04, S11, S15 (S05 and S10 only at the start). Off-frame in S01, S02, S03, S07, S08, S09, S12, S13, S14, S16, S17, S18 (projected bboxes). |
| 318 | FAIL **[C]** | S04 drift 0.022 % W/f (<0.05) over 172 f, not a declared hold. |
| 356 | PASS | Same-frame head and torso: S13 f1378, S12 f1299, S01 f104 (per-frame strips). |
| 357 | PASS | Arm starts on the same frame as the head in all three. |
| 358 | FAIL | S12 f1299-1314: the whole dress drawing tilts as a plank, with the hem swinging. |
| 359 | PASS | Leans read about 12-15 deg (S13 f1378-1385, S12 f1299). |
| 367/367a/367c | PASS | 0 of 415 character meshes cast lamp shadows; 27 blobs, none casting. rigcheck SHADOW_OVERLAP 0 in the sampled shots. No doubled shadows seen. The shadows-only render pass was not run. |
| 268 hand never crosses a face | FAIL **[C]** | S01 f102-130 (2K f114, f120); S04 point arm over partyB f424-504. |
| 347 signs fully in or out | FAIL | S01 f108-129; S09 f1008-1061; S17 f1776-1799; S18 whole shot. |
| 344/370b main characters in frame, no part alone at an edge | FAIL **[C]** | S08 f900-934; S17 f1704-1722; S18 candle hand alone at f1866 (must leave as a whole); S09/S10 book at the edge. |
| 372 | PASS | contactcheck 0. No solid intersections seen on the sheets or the 2K grabs. |
| 373 | PASS | No traveller; no root drift (footprobe 0). |
| 374 | FAIL **[C]** | S03 has no magnifier. The S08 camera is never operated. The S09/S10 church book is never opened or read. |
| 375 | FAIL **[C]** | Unnameable held props: S01 red object, S07 red/white stick, S16 tiny box, S18 flameless candle sticks. No mug, brush or ledger identifiable. |
| 376 | PASS | contactcheck 0 floating supports. Stalls, light strings and the S12/S16 sign bars all meet supports. Note: banners show no cords (S07's "sagging string" is absent). |
| 317/229 no black box | FAIL | Black-share metric passes (max 1.67 %). Suspected flat dark boxes behind the captions S17 f1746-1764 need an explanation. |
| No floating or popping props | FAIL | S12 box pops at f1299. |

**Count: 24 PASS, 27 FAIL (14 critical).**

## Other defects (not scored above)
- S08 photographer's arms and legs are magenta, not dull plum ink (rule 308), f816-934.
- S12/S16 cobble ground has a visible vertical seam, f1248-1675.
- S04 four characters stand in one frontal eye-level row with heads touching (291/345).
- Probe hygiene: footprobe and headprobe crash on the missing CHR_S06, and footprobe counts the combo `_lean` pivots as feet (all flagged at 0.557 m). armprobe misses pose arm cards.
