# nb3 round 3: SHOT RULES + ON-SCREEN TEXT (round 2 failures only), independent verifier

Video /root/nb/out/nb_r3_2k.mp4 (1906 f). Probes copied to /tmp/claude-verify-shotstext3/ (output paths redirected; capprobe given a SHOTS/STEP filter), run one Blender at a time on /root/nb/pack/nb3.blend: capprobe (boxes rebuilt from nb_r3_2k.mp4.post.json, STEP 1, the 8 re-rendered shots), occprobe (S01 S04 S07 S08 S17 S18, STEP 2, MIN 0.08), camstill, camcheck_nb, armprobe. Eye checks on 75 full 2K frames (with the caption box drawn at y 1734-1852) plus 83 f6 samples over the 8 changed shots. Own image tracker (LK + RANSAC similarity, 540x960) on S04 420-480 and S07 724-816. Own caption-geometry pass over all 1906 frames at full resolution (white fill next to black outline).
Post record captions are identical to round 2 (169 cards, font_px 102; post_nb.py capdy() returns 0, so captions never move).

## Round 2 FAILs: before | after | status

| Item | Before (round 2) | After (round 3 evidence) | Status |
|---|---|---|---|
| Caption on face S01 f102-130 (capprobe, T7) | "a 400th"/"birthday" on partyA's chin | capprobe: no S01 hit. 2K f95-128: partyA's chin ends above the caption box top (y 1734) in every frame; captions sit on his chest | FIXED |
| Caption on face S07 f781-793 (capprobe) | "wiggly" on partyB/partyC | capprobe still prints S07 partyB 769-811 (n 43) and partyC 783-794 (n 12). In 2K f769/775/781/789/793/800/806/811 both head discs end at or just above the caption box top, and no glyph touches a face; glyphs sit on the shirts. The hit comes from the probe's disc (0.39 x card width) overlapping the 18 px box margin | FIXED by eye. Probe still flags it (margin only, tight) |
| Caption on story text S05 note f505-667 | "the bottom,", "under", "a", "note from" on "1 6 [blot] 8" | 2K f510/522/528/540/552/580/620/660 and f6 516-660: the digits stay above the box; at f510 the "1" ends at the box top, to the right of "But on" | FIXED |
| Caption on story text S11 page f1158-1245 | "they only" on "geb. Kraus"; "long" on "1651" | 2K f1160/1170/1180/1194/1210/1230/1245: every text line is above the box; "getraut 1651" clear | FIXED |
| Caption on story text S17 banner f1740-1799 | captions on "CHRISTKINDLESMARKT 1678 - 2028" f1768-1799 | 2K f1740/1760/1770/1776/1788/1799: the banner's bottom fringe ends above the box top in every frame; "350 JAHRE" and "1678 - 2028" whole and clear | FIXED |
| S01 cheer mitten over townB face (occprobe, C4, 268) | mitten over mouth/chin f104-112 | 2K f99/101/102/103/104/108/112: townB stands clear, right of partyA's raised arm, face fully visible. occprobe still prints townB f102 1.0 (and townA 0.4) by S01_partyA_arm1_arm_pose_dip, a single sample that the frame does not show (the ray hits the arm card's empty area) | FIXED by eye (probe false positive) |
| S04 setup B camera still 423-476 (camstill, K1, R04, R05, 318) | still 53 f | camstill: no S04 run. Own tracker: 60/60 frames moving 420-480, 0.18-0.25 % W/f in 424-432 | FIXED |
| S08 hand on the tripod camera at the flashes f855-880 (374) | flash with no hand on the camera | 2K f858/864/872/876 (crops): the photographer's camera-side mitten hangs at hip height beside the tripod leg. The camera body is at head height, half hidden behind his head. The flash star fires at f864 and f876 with no hand on the camera | **NOT FIXED [C]** (fix by re-rendering S08 alone) |
| S18 candles/arm alone at the edge (344/370b) | arm + candles alone f1866-1867 | Candles leave with the exit-side hand before the body (gone by f1860). Strip f1866-1874: the head and torso exit together up to f1872. f1873 shows the arm plus a thin head-outline sliver; f1874 shows only an arm arc at the bottom-left corner; f1875 is clean | MOSTLY FIXED. Still FAIL, minor: 1 arm-only frame (f1874), which a 1-frame trim or an S18 re-render can fix |
| S18 ink colour (not red) | red ink from the warm stall fill (region hue 348 deg) | Same region f1840: hue 334 deg. Outline crop f1868: median RGB (121,33,75), hue 330 deg (crimson-magenta). Other shots: S07 f793 (55,25,51) 314 deg, S01 f125 312 deg | FIXED (not red). Note: still brighter and more magenta than the plum of the other shots |
| armprobe | 0 samples, blind | "ARMPROBE 0 samples 0 pairs" again: still no evidence | NOT FIXED (probe; eye checks above stand in for it) |
| camstill / camera score | 85.4 %, run 53 f | camstill moving 88.0 %. New run >30 f: S07 726-757 (32 f, S07 re-rendered tighter); runs >8 f at S07 785-814, S08 816-844, 918-934, S17 1790-1799, S18 1801-1810, 1893-1905. camcheck MOVING_SHARE 93.6, PITCH_UP_FAILS [], JOIN_306 []. My own tracker on S07 shows the image moving from f733 (0.05-0.16 % W/f, a slow push-in that camstill does not count). Only 726-732 (7 f) is below 0.05 | FIXED for S04. S07 726-757 is a camstill FAIL (rule: no still run over 1 s); the image tracker says only 7 f are still. Judged minor, not [C] |
| T7 (text slice) [C] | S05, S11, S17 story text covered | see the four rows above; faces clear in S01, S04 B/C, S07, S08, S17, S18; poster clear (2K f1878-1905: the poster's bottom border ends at the box top, and "short." sits on the easel ledge) | FIXED |
| Dwell mean (v1.7) | 0.3572 s | 0.3572 s (captions unchanged) | NOT FIXED (guidance) |
| Spelling vs script (212) | "box", "laughed.", "1678!" | same cards | NOT FIXED (minor) |
| Safe areas | S05 digits 74-81 % H; S11 header 3-10 % H | S05: digits now end at about 67-68 % H (2K f510-540), out of the bottom 20 %. S11: "St. Johannis / Grab No." header at about 1-8 % H and cut by the top edge, 2K f1180, f6 1188 | S05 FIXED; S11 NOT FIXED |
| In-world text whole (197) | "Grab No. 54" never whole; KUNSTDRUCK cut | S11: "Grab N"/"Grab No." cut by the right edge at f1160-1180 and by the top edge at f1188, so "Grab No. 54" is still never whole. S18: "KUNSTDRU" cut by the right edge f1800-1860, "KUNST" behind the poster f1866+ | NOT FIXED |
| 347 signs cut by edges | S01, S04, S09, S17, S18 | S01 "CHRISTKINDLESMARKT" still cut at the left f95-128; S04 banner cut A/B/C; S17 banner cloth runs past both edges but its lettering is whole f1760-1799; S18 as above | NOT FIXED (S17 lettering now whole) |

## T1-T7 on the whole video (own measurement)

| ID | Result | Evidence |
|---|---|---|
| T1 baseline 71.7 +-0.5 % H | PASS | 1811 caption frames detected (exactly the record's 1811, 0 detections outside it). Over the 1237 cards without descenders: median baseline 1836 px = 71.72 % H, 1237/1237 inside 71.2-72.2 %, 0 outliers. No caption move at S17 |
| T2 cap height 70-84 px | PASS | Digit cards "1678!/1628!/1628." fill height median 73 px; font_px 102 unchanged |
| T3 centred | PASS | Median centre 50.03 % W. Only 4 off-centre detections (f109-121), all snow/mitten pixels caught by the detector; 2K f108/f112/f116/f120 show the card centred |
| T4 <= 3 words, median <= 50 % W | PASS (note) | 126 one-word and 43 two-word cards; median 20.3 % W. Max "when Nuremberg's" f1705-1721 74.2 % W (unchanged defect) |
| T5 lag <= +2 f, on screen >= 79 % | PASS | Onset minus word: min -3.0 f, max 0.0 f, 0 late; on screen 95.0 %; 0.797 cards per word |
| T6 font/fill/outline/shadow | PASS | post_nb.py unchanged: Montserrat Black, white fill, 7 px stroke, +4/+5 shadow. 2K crops f781/f1776/f1878 crisp |
| T7 [C] no face/poster/story text covered | PASS | Rows above. Remaining near-misses: S07 head discs end within about 0-10 px of the box top (f781-793, margin only); S18 f1812-1850 "the party's/still/on./just" sit beside partyA's head, not on it |

## New in round 3 (re-rendered shots)
- **S17 f1676-1750: the Christkind's lower face sits behind the balcony's top rail.** occprobe 0.4 by M_rail_ink over 38 samples; 2K f1680/1700/1720 show the rail across her chin and lower head disc, with eyes and mouth visible (at f1720 the mouth is just above the rail). Round 2 had no occprobe hit here. Clear from f1745. FAIL (C4 partial). Not marked [C]: she is a small figure, her features read, and the beat lands after f1745 when she is clear. The run lead should still see it.
- S07 camstill run 726-757 (32 f): see the camstill row.
- S08: the photographer's arm crosses in front of the tripod leg (f858-876), and the tripod camera is half hidden behind his head.
- S17 f1776-1799: the flat dark plum rectangles on the door under the banner are still there (round 2 suspect, outside the round 3 fix list).
- S17 f1716-1722: crowd heads cut by the bottom edge as the crane rises (intended exit, unchanged).

## Result table

| ID | Result |
|---|---|
| Captions over faces S01 | FIXED / PASS |
| Captions over faces S07 | FIXED / PASS (capprobe margin hit remains) |
| Captions over story text S05 | FIXED / PASS |
| Captions over story text S11 | FIXED / PASS |
| Captions over story text S17 | FIXED / PASS |
| S01 mitten vs townB | FIXED / PASS (occprobe false positive f102) |
| S04 setup B camera | FIXED / PASS |
| S08 hand on camera at flashes (374) | **NOT FIXED - FAIL [C]** |
| S18 candles/arm alone at edge (344/370b) | FAIL (minor, 1 arm-only frame f1874) |
| S18 ink not red | FIXED / PASS |
| armprobe | FAIL (0 samples, no evidence) |
| capprobe | FAIL (probe: 2 S07 margin hits; eye PASS) |
| occprobe | FAIL (S17 Christkind chin behind the rail 0.4, new; S01 f102 false positive) |
| camstill | FAIL (S07 726-757 32 f; moving 88.0 %) |
| camcheck_nb | PASS (93.6 %, pitch OK, no double push) |
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS (note: 74.2 % W card) |
| T5 | PASS |
| T6 | PASS |
| T7 | PASS (FIXED) |
| Dwell mean | FAIL (0.3572 s, guidance) |
| Spelling (212) | FAIL (minor) |
| Safe areas | FAIL (S11 header in the top 12 %) |
| In-world text whole (197/347) | FAIL |

Count: 26 rows, 16 PASS/FIXED, 10 FAIL; 1 critical [C] (S08 flash with no hand on the camera, shot-level: re-render S08 alone, rule 365e). 0 render-level criticals.
