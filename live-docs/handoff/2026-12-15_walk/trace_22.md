# Trace 22 — RicksClips3000 walk, video 22_i4hYq1oSXTg (frames 146-176, plus front walk 103-141)

All coords in source pixels (1080x1920), 0-based decoded frame index, 30 fps. HW = head width (round white head diameter). MEASURED = read off pixels (auto-segmentation checked visually on contact sheets); INFERRED = derived/estimated.

## Findings first

- **HW_px**: 153 at f156 (MEASURED edge-to-edge 466->619); grows 0.98->1.06x over shot (camera dolly-in, MEASURED by template scale)
- **step_period_frames**: 16 (MEASURED: near-leg lift f158 -> far-leg lift f174; far-leg contact ~f149 -> near-leg contact ~f165)
- **cycle_frames**: 32 (INFERRED = 2 steps), 1.07 s
- **swing_frames**: ~7 (near leg off f158, down f164-165, MEASURED)
- **stance_frames**: ~25 (INFERRED: 32-7); double support ~9 frames per step (f149-157, MEASURED)
- **floor_speed_px_per_frame**: 8.3-11.6 screen-left at foot depth (MEASURED phase-correlation y1450-1650)
- **walker_speed_rel_ground**: ~8.8-9.4 px/frame = ~0.06 HW/frame = ~1.8 HW/s (MEASURED/derived)
- **step_length**: ~140 px = ~0.9 HW; stride ~280 px = ~1.8 HW (MEASURED from near-foot plant f157 x418 -> f167 x613 plus floor drift)
- **leg_visible_len**: hem->foot ~98 px vertical, ~116 px along line = 0.64-0.76 HW (MEASURED f156)
- **hip_spacing**: legs leave skirt hem 50-90 px apart = 0.35-0.6 HW (MEASURED)
- **head_bob**: peak-to-trough ~18-22 px = 0.12-0.14 HW, once per step; HIGH at/after passing-to-contact (f149, f162-165), LOW at max leg spread just before toe-off (f157, f173) (MEASURED face y, detrended)
- **torso**: rigid card, upright, tilt 0+/-2 deg, no lean/roll/sway; moves only with bob (MEASURED)
- **feet**: tiny forward-pointing stubs 15-37 px long (0.1-0.25 HW), always pointing direction of travel (MEASURED heel->toe x span)
- **foot_lift**: max ~15-25 px = 0.1-0.15 HW (MEASURED/INFERRED vs stance y)
- **knees**: stance legs straight (~165-178 deg); swing leg bends clearly at passing f160-163 (INFERRED ~100-130 deg from visual)
- **arms**: not visible on this bearer; in the front-walk shot the arm/hand is a fixed shape on the chest — no arm swing at all in video 22 (MEASURED visually)
- **facing**: head and body turned 3/4 toward travel direction (screen right) (MEASURED visually)
- **drawing**: legs redrawn every frame (on ones); head is the same drawing throughout (template match 0.95-0.97)

**Shot**: palanquin-bearer soldier (yellow tunic, helmet) walking screen-right in a 3/4 view while the camera trucks with him, so he stays near x≈560 on screen and the ground slides left ~8-11 px/frame. Dissolve in 142-146, out 175-180. Leg A = near leg (darker line, left/rear at start); leg B = far leg.

**Gait timeline (MEASURED)**: B contact ~f149 → double support f149-157 (both feet slide with the floor) → A toe-off f158 → A swing f158-164 (passes B ~f161-162, both legs merge in silhouette) → A contact f165 (settles by f167) → double support f167-173 → B toe-off f174.

**Bob phase**: body LOWEST at maximum leg spread just before toe-off (f157, f173); rises during swing; HIGH plateau from passing to contact (f161-165, and f149). Peak-to-trough ≈0.13 HW. So: it is a smooth "compass" bob (stiff legs), not a classic down-on-contact squash.

## Second walk: f103-141, front view toward camera

- **frames**: 103-141
- **subject**: lead soldier walking TOWARD camera (front view), camera dolly
- **step_period**: ~13-14 frames (MEASURED: double-support/leg swaps at ~f115 and ~f128-129)
- **leg_pattern**: one leg vertical & straight under body, other leg lifted with shin folded back so only a short stub + foot shows; no wide scissor
- **lateral_foot_spacing**: ~76 px at f115 = ~0.55 HW (HW ~140 INFERRED)
- **arms**: hand fixed on chest, no swing
- **head**: no side-to-side sway (face x drift <8 px over 38 frames)

**Rest of video**: All 2005 frames overviewed every 10 frames: no side-on across-frame walk in video 22. Other motion: f700-750 characters shuffle/reach (not a walk cycle), f1180-1210 army charge (legs hidden in grass).

## How ours (v8 S11 f690-713) differs

- Ours walks side-on with the body/face turned to camera; Rick turns head AND body 3/4 into the direction of travel.
- Ours: long legs swinging in a wide scissor (feet far apart, ~>1.5 HW per step on screen); Rick: short legs (visible ~0.65-0.75 HW), step ~0.9 HW, feet stay under the body.
- Ours swings arms; Rick has no arm swing (arms hidden or a fixed hand on chest).
- Ours shows little/no head bob; Rick bobs ~0.13 HW once per step, lowest at max leg spread.
- Ours walker travels across a static frame; Rick locks the walker near frame centre and slides the world (camera trucks), often with a slow dolly-in.
- Rick: long double support (~9 of 16 frames per step both feet planted), quick ~7-frame swing with a visible knee bend; tiny forward-pointing foot stubs; planted feet stick exactly to the ground (move with the floor each frame).
- Rick: 16 frames per step at 30 fps (slow, deliberate); legs on ones, head/torso a single rigid drawing that only translates.

## Per-frame table (side walk)

Foot = mean x / bottom y of the lowest 8 rows of that leg's line; hip = top of the leg line at the hem. Merged = legs overlap in silhouette (passing). Floor dx = ground motion per frame at foot depth.

| f | head ctr (est) | HW | hem y | A hip | A knee* | A foot | A state | B hip | B knee* | B foot | B state | floor dx |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 147 | 544,1218 | 150 | 1497 | 537,1505 | 518,1508 | 506,1618 | planted | 573,1531 | 572,1540 | 576,1582 | landing (B contact ~f149) | -10.0 |
| 148 | 544,1217 | 150 | 1497 | 538,1505 | 510,1508 | 496,1618 | planted | 585,1507 | 590,1576 | 605,1594 | landing (B contact ~f149) | -8.3 |
| 149 | 544,1216 | 150 | 1499 | 507,1507 | 476,1603 | 486,1619 | planted | 575,1507 | 588,1537 | 620,1599 | planted | -11.4 |
| 150 | 544,1218 | 150 | 1504 | 507,1512 | 498,1542 | 475,1619 | planted | 567,1512 | 574,1527 | 625,1600 | planted | -11.5 |
| 151 | 544,1223 | 150 | 1511 | 533,1519 | 507,1522 | 466,1619 | planted | 570,1519 | 577,1534 | 625,1604 | planted | -11.6 |
| 152 | 544,1224 | 150 | 1515 | 504,1523 | 488,1556 | 456,1619 | planted | 569,1523 | 606,1586 | 623,1605 | planted | -11.4 |
| 153 | 543,1225 | 150 | 1515 | 528,1523 | 497,1529 | 451,1622 | planted | 566,1523 | 603,1592 | 619,1608 | planted | -11.1 |
| 154 | 542,1231 | 153 | 1518 | 494,1526 | 424,1604 | 442,1623 | planted | 578,1526 | 590,1559 | 611,1612 | planted | -10.3 |
| 155 | 542,1236 | 153 | 1519 | 490,1527 | 418,1599 | 433,1624 | planted | 580,1527 | 589,1563 | 601,1616 | planted | -10.3 |
| 156 | 542,1239 | 153 | 1519 | 486,1527 | 410,1599 | 424,1625 | planted | 579,1527 | 582,1545 | 592,1619 | planted | -10.2 |
| 157 | 543,1240 | 153 | 1522 | 484,1530 | 408,1596 | 418,1626 | planted | 577,1530 | 579,1548 | 584,1621 | planted | -10.2 |
| 158 | 544,1238 | 153 | 1525 | 494,1533 | 417,1593 | 428,1622 | SWING (lifted) | 573,1533 | 574,1554 | 574,1623 | planted | -9.9 |
| 159 | 544,1236 | 156 | 1525 | 522,1533 | 434,1590 | 448,1615 | SWING (lifted) | 570,1533 | 569,1557 | 564,1624 | planted | -9.9 |
| 160 | 544,1234 | 156 | 1523 | 521,1531 | 524,1546 | 476,1608 | SWING (lifted) | 564,1531 | 562,1558 | 554,1626 | planted | -8.7 |
| 161 | 545,1231 | 156 | 1521 | merged | | blob foot 544,1628 | SWING (lifted) | merged | | | planted | -8.7 |
| 162 | 545,1229 | 156 | 1519 | merged | | blob foot 530,1634 | SWING (lifted) | merged | | | planted | -8.5 |
| 163 | 546,1228 | 156 | 1517 | 579,1525 | 564,1603 | 580,1626 | SWING (lifted) | 536,1525 | 543,1543 | 519,1636 | planted | -8.3 |
| 164 | 547,1227 | 156 | 1519 | 577,1527 | 588,1617 | 604,1635 | SWING (lifted) | 540,1527 | 504,1623 | 511,1638 | planted | -8.3 |
| 165 | 548,1227 | 156 | 1523 | 543,1531 | 564,1537 | 615,1637 | contact/settle | 535,1536 | 494,1623 | 505,1641 | planted | -8.4 |
| 166 | 550,1236 | 159 | 1535 | merged | | blob foot 514,1650 | contact/settle | merged | | | planted | -8.3 |
| 167 | 552,1241 | 159 | 1543 | 545,1551 | 573,1557 | 613,1642 | planted | 534,1556 | 520,1583 | 483,1640 | planted | -8.3 |
| 168 | 552,1243 | 159 | 1547 | 570,1555 | 594,1606 | 611,1645 | planted | 538,1555 | 510,1591 | 475,1644 | planted | -8.4 |
| 169 | 554,1242 | 159 | 1547 | 567,1555 | 568,1561 | 606,1649 | planted | 535,1555 | 502,1591 | 466,1644 | planted | -8.1 |
| 170 | 554,1246 | 162 | 1547 | merged | | blob foot 593,1655 | planted | merged | | | planted | -8.3 |
| 171 | 556,1252 | 162 | 1549 | 574,1557 | 582,1587 | 590,1660 | planted | 537,1557 | 515,1560 | 449,1648 | planted | -8.4 |
| 172 | 556,1254 | 162 | 1551 | 574,1559 | 580,1595 | 584,1666 | planted | 535,1559 | 429,1625 | 439,1652 | planted | -8.3 |
| 173 | 560,1256 | 162 | 1555 | 574,1563 | 578,1596 | 577,1671 | planted | 533,1563 | 426,1626 | 437,1653 | planted | -8.4 |
| 174 | 562,1254 | 162 | 1557 | 571,1565 | 572,1598 | 566,1677 | planted | 528,1565 | 436,1622 | 447,1647 | SWING (lifted) | -8.5 |
| 175 | 562,1252 | 162 | 1558 | 566,1566 | 551,1662 | 559,1680 | planted | 529,1566 | 458,1617 | 471,1640 | SWING (lifted) | -8.7 |
| 176 | 564,1250 | 162 | 1557 | merged | | blob foot 551,1683 | planted | merged | | | SWING (lifted) | -9.5 |

*knee = point of max deviation from hip→ankle line (auto). On straight legs it often lands on the ankle/foot hook, so treat knee values as INFERRED; legs are visually straight in stance.

Head centre = face-template position offset by the f156 calibration (head circle 466-619 x, bottom 1315). Arms: none visible on this walker. Torso tilt: 0±2° all frames.

## Files
- trace_22_side_f147-176.jpg — annotated (magenta head circle, yellow=leg A, green=leg B, red=knee, blue=foot, orange=hem)
- trace_22_front_f104-141.jpg — front walk, red=leg line mask, blue=foot, magenta=head marker
- trace_22_context.jpg — full frames 147/155/163/171
- trace_22.json — all numbers