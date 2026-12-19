# nb2 round 2, slice 2 of 5: SHOT-BY-SHOT RULES (independent verifier)

Video: /root/nb/out/nb_r2_2k.mp4 (h264 1440x2560, 30/1, yuv420p, 1906 f, 63.53 s, AAC 48 kHz 268 kb/s). Inputs read-only. Probes copied to /tmp/claude-verify-shots2/ (output paths redirected there; footprobe/headprobe patched to skip missing CHR_ collections and `_lean` pivots), run on /root/nb/pack/nb2.blend. Visual pass: all 318 f6 frames in per-shot sheets (/tmp/claude-verify-shots2/sheets/), plus 2K grabs of 20 frames and per-frame strips S01 f98-130, S13 f1377-1388, S18 f1830-1874. Own scan of all 1906 frames (720p copy): 90x160 diff, dark share, LK+RANSAC similarity tracker (moving = >= 0.05 % W/f).

## Per-shot table

| Shot | Defects (frame numbers) or "none seen" |
|---|---|
| S01 0-129 | **[C]** partyA's raised arm/mitten covers townB's (orange hat) mouth and chin f104-~112, then sits on her chin/neck to ~f122 (720p strip f104-128; occprobe townB f102 1.0 by S01_partyA_arm1_arm_pose_dip). Banner lettering "CHRISTKINDLESMARKT" cut by the left edge f96-129 (347). Blue man holds a small red mug-like object ~1.5 % H f30-129 (375: under 4 % H, reads at best as a cup). No FG in frame (fg objects project off-frame at f2/65/128) (311). |
| S02 130-192 | FG pencil only in the first frames (f132). Otherwise none seen. |
| S03 193-331 | Magnifier now held at the vitrine over the box f240-331, reads as a magnifier (FIXED). No lean-in. Left mitten touches the left edge f246-331 (minor). No FG (311). Tracker still 194-214 (21 f). |
| S04 332-504 | **[C]** Setup B 424-476 camera still 53 f (camstill and own tracker agree) (K1, R05, 318). Setup A: four-shot replaced by three in a frontal row, heads touching (other slice). Setup A/B: "400 JAHRE" banner cut by the left edge (A) and right edge (B, C) (347). Setup C 477-504: archivist's left arm/mitten at the left edge; face inside (2K f492). occprobe partyA 0.08 by the archivist's box arm 332-416 (at MIN, edge case). Archivist and partyA ink magenta-crimson, not plum (308, visual slice). Lipsync correct (C6). |
| S05 505-667 | none seen (FG pencil f505-~516). |
| S06 668-724 | none seen. |
| S07 725-814 | Green man still holds an unnameable red/white stick at his mitten f726-814 (375). Banner flat on the wall, no sag/cords visible (376 note). Striped man's arm cut by the right edge. No FG (311). camstill runs 726-755 (30 f), 787-814 (28 f). |
| S08 815-934 | **[A]** Tripod camera still never operated: photographer stands beside it, hands away (right arm points at the table f852-870), flashes f864/f876 fire with no hand on the camera (374). Photographer's body/arm cut by the left edge for the whole shot (face inside, 2K f858). Push-in no longer cuts faces (FIXED). Tripod leg drawn across the photographer's arm f858 (suspect 372, not measurable by contactcheck). No FG (311). |
| S09 935-1061 | "STADTARCHIV" sign hidden by the shelf and cut by the left edge the whole shot (reads "DTA", 2K f1000) (347). Archivist's left arm cut by the left edge f936-1061. Hand points at the red book stack, does not touch or open it (book opened only in the S11 macro). No FG (311). |
| S10 1062-1157 | FG snow card in frame only at the start (f1064, gone by f1110). Archivist dangles a small dark book (~3.5 % H) at her side, not read (375/374 minor). |
| S11 1158-1245 | none seen. The open page reads "St. Johannis Grab No. 54 ... getraut 1651" (S11 church-book beat PASS). |
| S12 1246-1333 | Box held f1248-1333, small (~3 % H), reads as a small box at 2K f1300. Dashed "unborn" figure appears at 1296 (intended). Vertical ground seam in the cobbles. No FG mid-shot (311). Tracker still 1247-1258. |
| S13 1334-1403 | Banner snap f1378: partyA head, torso lean and arm on the same frame; partyB arms+face at f1380 (356/357 PASS). Banner lettering cut at the left edge after the snap (in-shot event, accepted). No FG (311). |
| S14 1404-1519 | No FG (311). Tracker still 1405-1421 (17 f), 1509-1519. Otherwise none seen. |
| S15 1520-1587 | Cut at 1520 lands mid-phrase ("had to be / a seven": "be" ends 1520.4, "a" starts 1520.4) (K7). Otherwise none seen. |
| S16 1588-1675 | Gift box ~1.5 % H passed between hands (375, hard to name). Vertical ground seam at ~0.41 W (2K f1640). Tracker still 1589-1608 (20 f), 1624-1640 (17 f). No FG (311). |
| S17 1676-1799 | Crowd heads cut by the bottom edge 1698-1722 as the crane rises (builder: intended exit; accepted as an exit, but heads read as cut halves 1704-1716). Christkind face clear of the rail (FIXED). "350 JAHRE" banner cut by the left and right edges f1770-1799 (347). Flat dark plum rectangles on the door under the banner f1746-1799: 2K f1776 luma 0.136, std 0.004, sharp-edged (not near-black, but an unexplained flat box; round-1 suspect still present). Caption "the church" sits on the banner's small lettering f1776 (text slice). Pitch max 11.3 deg (FIXED). |
| S18 1800-1905 | **[C]** Candle holder does not leave frame as a whole: f1865 only a head sliver + arm + candles at the left edge; f1866-1867 arm and candle bundle alone at the bottom-left corner with no body (720p strip). Candles now read as a candle bundle with wicks (375 PASS). "KUNSTDRUCK" sign cut by the right edge/poster for the whole shot (347). Tracker still 1801-1820 (20 f). Poster lands whole with its border on "short" (push speed under 0.1 % W/f at f1878). No FG (311). |

## Item table

| ID | PASS/FAIL | Evidence |
|---|---|---|
| armprobe | FAIL | Re-run: "ARMPROBE 0 samples 0 pairs": it sampled nothing, so it is no evidence (rule 301). The same render shows a mitten over townB's mouth f104-112. |
| occprobe MIN 0.08 | FAIL **[C]** | S01 townB f102 1.0 (S01_partyA_arm1_arm_pose_dip; STEP 2 misses 104-112 which I saw by eye); S04 partyA 332-416 0.08 (box arm, at the limit). All other round-1 hits gone. |
| headover_nb | PASS | Re-run on nb2: HEADOVER_TOTAL 0 (all shots). |
| capprobe | FAIL **[C]** | CAPPROBE 3 (boxes rebuilt from post.json, 169 captions): S01 partyA f102-130 (n 12, "a 400th"/"birthday" on his chin), S07 partyB f781-793 (n 7, "wiggly"), S07 partyC f781. Rule 344 is [C]. |
| camcheck_nb | PASS | MOVING_SHARE 92.8, PITCH_UP_FAILS [] (max up S07 11.9, S17 11.3), JOIN_306_DOUBLE_PUSH []. Low shot: S15 72.1 %. |
| camstill | FAIL **[C]** | Moving 85.4 % (passes by 0.4). Still run over 30 f: 424-476 (53 f, S04 setup B). Runs over 8 f: S07 726-755, 787-814; S08 816-844, 918-934; S17 1790-1799; S18 1801-1810, 1893-1905 (end hold). |
| footprobe | PASS | Patched copy: FOOTPROBE 0 of 417. |
| headprobe | FAIL | Medians: S01 17, S04 31, S03 34, S07 28, S08 22, S09 25, S10 20, S12 24, S13 27, S14 26, S16 25, S17 14, S18 20 % W. Only S03, S04, S07 reach 28-36 % (309, guidance). |
| contactcheck_nb | PASS | RESULT PASS (0 faults, 527 set meshes, 26 characters). |
| lib.rigcheck (rigcheck_nb) | PASS (sampled) | Shots S01, S04, S08, S12, S16, S17, S18 on nb2, every 2nd frame: 0 faults each, RIGCHECK_FAULTS 0. S02, S03, S05-S07, S09-S11, S13-S15 NOT CHECKED (slow with snow). |
| Camera score (owner must-have 1, camera part) | FAIL **[C]** | camstill 85.4 % (pass), own tracker 79.0 % (fail; S04 41.3 %, S16 48.3 %, S18 62.9 %). Still run over 30 f: 424-476 (53 f) by both tools. |
| C4 | FAIL **[C]** | Face covered: S01 townB mouth/chin under partyA's mitten f104-112. One face per head otherwise in all sheets; no face cut by an edge except the intended S17 crowd exit. |
| C5 | PASS | >= 12 distinct faces on the sheets (smile, laugh, shock, skeptical, squint, worried, grit-teeth, sweat, wink, sleepy, startle, deadpan). Changes every 0.3-2 s in S03, S04, S07, S09, S10, S14. |
| C6 | PASS | scene_nb.py has one lipsync call: lipsync(p4, WORDS[49:55]) = "It says 1628! Print the banners!" (words 424.8-499.2 f, S04 B/C). No other talk mouths (tilt_talk/dip_talk combos carry no mouth events). Sheets show mouths moving only on S04 partyA f426-504. |
| C8 | PASS | No traveller. footprobe 0. |
| K1 | FAIL **[C]** | S04 still 424-476 = 1.77 s (> 1.5 s). |
| K2 | FAIL | metrics.py not available; my 90x160 diff median 1.96 (round 1 2.42 on the same scale), indicative only. |
| K3 | PASS | 19 joins in 63.5 s = 2.99 per 10 s. |
| K4 | PASS | Revised 290: hard cuts only. All 19 joins clean (diff 26.8-94.4 against local median 0.1-4.2), no partial blends. |
| K5 | PASS | n/a (no dissolves). |
| K6 | PASS | n/a under the clone revision. |
| K7 | FAIL | 18 of 19 cuts land 0.4-6.4 f before a phrase onset. Cut 1520 lands mid-phrase ("be" 1520.4 / "a" 1520.4). |
| K8 | FAIL | Landings OK: S18 push settles f1878 on "short" (1878.0); S17 crane settles ~1787 after "balcony" (1782, +5 f). No ~9 f crash push on the climax (payoff push is a ~30 f ease 1848-1880). |
| K9 | PASS | No whip, wipe, zoom-blur or flash in the scan. |
| F1 | PASS | h264 1440x2560, 30/1, yuv420p, AAC 48 kHz. |
| F2 | PASS | 63.53 s. |
| F3 | PASS | Max luma<0.07 share 0.33 % (f764); no frozen run over 2 f (near-identical singles at 726, 814, 816-817, 1405-1406, 1519, all at cuts); no pops seen (round-1 S12 box pop gone). |
| R04 | FAIL **[C]** | Static-camera repeat: S04 setup B 53 f still; S04 own-tracker moving 41.3 %. |
| R05 | FAIL **[C]** | Still run 53 f (camstill and tracker). |
| R08 | PASS | Faces change through held shots (S03, S04, S07, S09, S10, S14). |
| R12 | PASS | No dissolves. |
| R13 | PASS | n/a. |
| 306 | PASS | JOIN_306_DOUBLE_PUSH []; no diff spike beyond the cut frame at any join. |
| 310 (pitch <= 12 deg up) | PASS | Max pitch up S07 11.9, S17 11.3. |
| 311 | FAIL | Own projection of every <shot>_fg* mesh at start/mid/end: FG in frame mid-shot only in S11, S15 and S04 (to ~f418). None in frame in S01, S03, S07, S08, S09, S12 (start only), S13, S14, S16, S17, S18; S02/S05/S10 start only. |
| 318 | FAIL **[C]** | S04 424-476 still 53 f, not a declared hold. |
| 356 | PASS | S13 f1378 head, torso lean and arm on the same frame (strip 1377-1388). |
| 357 | PASS | partyB's reaction arm f1380 within 2 f of its face change. |
| 358 | PASS | Legs stay planted in the S13 snap; no plank tilt seen (round-1 S12 plank tilt gone). |
| 359 | PASS | S13 leans read about 15-20 deg. |
| 362-364 | PASS (sampled) | Combos from motion_combos.json (tilt_talk, dip_talk MEASURED, legs "still"); not every combo counted. |
| 367/367a/367c | NOT CHECKED (render pass) | rigcheck 0 faults (incl. SHADOW_CARD) in the 7 sampled shots; no doubled or flickering shadows seen on the sheets; the shadows-only pass was not rendered. |
| 268 hand never crosses a face | FAIL **[C]** | S01 f104-112 (see C4). S04 hand over partyB is gone. |
| 347 signs fully in or out | FAIL | S01 f96-129; S04 all setups; S09 whole shot; S17 f1770-1799; S18 whole shot. |
| 344/370b main characters in frame, no part alone at an edge | FAIL **[C]** | S18 arm + candles alone at the frame edge f1866-1867 (head sliver only at f1865). Smaller: S08 photographer's body, S09 archivist's arm cut by the left edge for whole shots. S08 face cut FIXED. |
| 372 | PASS | contactcheck 0. Suspect only: S08 tripod leg drawn across the photographer's arm f858. |
| 373 | PASS | No traveller, footprobe 0. |
| 374 | FAIL **[C]** | S03 magnifier FIXED (held over the box). S08 camera still never operated (flash with no hand on it, f864/876). Church book: S11 open readable page PASS; S09 book never touched. |
| 375 | FAIL | S07 red/white stick unnameable; S16 gift box ~1.5 % H; S01 red cup ~1.5 % H. Candles, magnifier, ledger page, box (S03/S04/S12) read. No brush or mug identified. |
| 376 | PASS | contactcheck 0 floating; S12/S16 signs hang from bars on posts (sheets). |
| 317/229 no black box | FAIL | Dark share passes (max 0.33 %). Flat dark rectangles S17 f1746-1799 (luma 0.136, std 0.004), unexplained. S18 black slab FIXED. |
| Floating/popping props, detached limbs, hair/hat gaps | PASS | None seen on the 318 sampled frames; the S12 box pop is gone. |

## Round 1 FAILs: before / after

| R1 item | before | after (round 2 evidence) | status |
|---|---|---|---|
| armprobe | 0 but misses pose arms | "0 samples 0 pairs", still blind; arm over face f104-112 | NOT FIXED |
| occprobe | 6 runs up to 1.0 | S01 townB f102 1.0; S04 partyA 0.08 | NOT FIXED (much reduced) |
| headover_nb | S17 crowd 0.68/1.0 | HEADOVER_TOTAL 0 | FIXED |
| capprobe | 12 hits | 3 hits (S01 102-130, S07 781-793) | NOT FIXED (reduced) |
| camcheck_nb | S17 pitch 13.5 | pitch fails [], moving 92.8 % | FIXED |
| camstill | 84.1 %, runs 50 f + 46 f | 85.4 %, run 53 f (424-476) | NOT FIXED |
| headprobe | most shots under 28 % | S01 17, S17 14, S18 20 ... | NOT FIXED (guidance) |
| Camera score | 84.1 %/76.5 %, 50 f run | 85.4 %/79.0 %, 53 f run | NOT FIXED |
| C4 | faces covered S01/S04, cut S08/S17 | S01 f104-112 covered; S04, S08, S17 cuts fixed | NOT FIXED (S01) |
| K1 | S04 1.67 s | S04 1.77 s | NOT FIXED |
| K2 | no metrics.py | still no metrics.py | NOT FIXED (not measurable) |
| K7 | cut 1520 mid-phrase | cut 1520 mid-phrase | NOT FIXED |
| K8 | no crash push | no crash push | NOT FIXED |
| F3 | S12 box pop f1299 | no pop | FIXED |
| R04 | S04 172 f static | S04 B 53 f still | NOT FIXED (reduced) |
| R05 | runs 50/46 f | run 53 f | NOT FIXED |
| 310 | 13.5 deg | 11.3 deg | FIXED |
| 311 | FG in 3 shots | FG in 3 shots | NOT FIXED |
| 318 | S04 drift 172 f | S04 B 53 f | NOT FIXED |
| 358 | S12 plank tilt | none seen | FIXED |
| 268 | S01, S04 | S01 f104-112 | NOT FIXED (S04 fixed) |
| 347 | S01, S09, S17, S18 | same four + S04 | NOT FIXED |
| 344/370b | S08, S17, S18 | S18 f1866-1867 only | NOT FIXED (S08, S17 fixed) |
| 374 | S03, S08, S09/S10 | S03 fixed, S11 page fixed, S08 not | NOT FIXED |
| 375 | 4 props | 3 props (S18 candles fixed) | NOT FIXED |
| 317/229 | S17 dark boxes | still there, unexplained | NOT FIXED |
| Popping props | S12 f1299 | none | FIXED |

Rule 365 note: the [C] items here that need a re-render are S01 (arm over face) and S04 setup B (still camera), each fixable by re-rendering that shot alone; S18 f1866-1867 is 2 frames and could be trimmed or re-rendered alone. None needs a full re-render.

**Count: 30 PASS, 21 FAIL (12 critical), 1 NOT CHECKED.**
