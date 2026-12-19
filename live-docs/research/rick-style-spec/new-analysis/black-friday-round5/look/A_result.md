# BF round 5 look measurement, measurer A

Video /root/work/vid/BF_round5_2k.mp4 (1440x2560, 30 fps, 1752 frames). All work at 1080x1920 (ffmpeg scale=1080:1920:flags=area). Definitions: /root/work/v5/DEFS.md, applied with its tolerances unchanged. Every value below comes from scripts run or crops opened in this session. Nothing was read from /root/work/v5/B/.

## Summary

- **S1**: median Lap var **17.93**, non-blank median **17.93** (19 of 19 patches are >= 5), share >= 100 **0.158** (3 of 19). n = 19 patches over 10 frames. f85 has only one eligible patch.
- **S2**: **6 / 10** frames have at least one line; median width **7.87 px**, n = 11 lines out of 19 edges.
- **B1** (n = 10): torso/H range 0.633 to 0.89, median **0.819**; legs/H range 0.541 to 1.008, median **0.74**. Widest point: hem 8, mid 2.
- **B2**: median min elbow **180.0 deg**. Every arm is drawn as one straight segment, so no elbow bend is seen. Median torso lean **0.5 deg**.

## S1: set-surface detail

Script: /root/work/v5/A/s1.py, output /root/work/v5/A/s1.json.

Method:
- 100x100 candidate patches on a 25 px grid.
- Rejected if they overlap the caption band (y 1190 to 1459), a hand-drawn exclusion box (characters, held props, the f1700 poster), or are sky. Sky means more than 50 % of pixels with B > R+20, B >= G and gray > 150.
- Also rejected if the Gaussian-blurred (sigma 1.5) gray gradient magnitude exceeds 20 levels/px anywhere in the patch. The gradient is np.gradient central differences on the full blurred frame.
- Picks use `np.random.default_rng(20261119)`: one permutation per frame, in frame order. The first two candidates at least 250 px apart (patch-corner distance) are taken.
- Value = `cv2.Laplacian(gray8_patch, cv2.CV_64F, ksize=1).var()`.

Overlay review: every pick was checked on the overlays and on 4x crops. Dropped and replaced:
- f85 P1 (25,1650): it lay on a parked car's underside.
- f85 P2 (50,975): it lay on cloud/sky. The white cloud does not pass the blue-dominant sky test.
- f972 (175,450) and then f972 (150,425): roof cornice with sky in the patch corner.
- f972 (975,1700): on the rear of the pink car.

The fixes are pick-time non-set boxes (NONSET in s1.py): f85 (0,0,420,1100) and (0,1470,420,1780); f972 (0,1280,1080,1820) and (0,0,330,520). The candidate list and the RNG stream are unchanged, so the other frames keep their draws. After the f85 fix, only one candidate cluster is left in f85: all remaining candidates are within 250 px of (25,1800). f85 therefore contributes one patch, and n = 19.

Kept but noted:
- f972 (975,1025): brick wall crossed by a hanging string-light wire and bulb, which is set dressing [uncertain whether a 'surface'].
- f1650 (0,1525): blurred foreground coloured pillar at the left edge, which is set [uncertain].
- f1166 (900,600): a framed wall picture's frame corner, which is set dressing.

| frame | x | y | lap_var |
|---|---|---|---|
| 85 | 25 | 1800 | 39.44 |
| 360 | 775 | 1075 | 9.38 |
| 360 | 950 | 1650 | 78.16 |
| 586 | 50 | 1525 | 48.25 |
| 586 | 450 | 25 | 6.55 |
| 712 | 700 | 1700 | 14.9 |
| 712 | 25 | 1750 | 136.36 |
| 972 | 375 | 600 | 17.93 |
| 972 | 975 | 1025 | 53.58 |
| 1088 | 900 | 1600 | 15.87 |
| 1088 | 225 | 1725 | 15.4 |
| 1166 | 900 | 600 | 33.57 |
| 1166 | 625 | 175 | 15.62 |
| 1420 | 850 | 1750 | 6.25 |
| 1420 | 875 | 125 | 9.38 |
| 1650 | 0 | 1525 | 11.38 |
| 1650 | 200 | 350 | 35.38 |
| 1700 | 75 | 1525 | 129.69 |
| 1700 | 475 | 1575 | 103.97 |

Candidates per frame: {'85': 34, '360': 1201, '586': 1049, '712': 1129, '972': 73, '1088': 1171, '1166': 1659, '1420': 1382, '1650': 605, '1700': 969}

Overlays: /root/work/v5/A/overlays/s1_f<frame>.jpg (red = exclusion boxes, orange = caption band, cyan = review non-set boxes, green dots = candidate centres, magenta = picked patches). Sheets: overlays/s1_sheet_a.jpg, s1_sheet_b.jpg. Patch crops: /root/work/v5/A/s1_crops/f<frame>_P<k>.png. Review images: overlays/chk85.jpg, chk972.jpg, chk1650.jpg, chk_pass2.jpg, chk_pass3.jpg, chk_pass4.jpg. Reference (DEFS): BF round 3 median 11.05 (non-blank 23.3), Rick 74.6 (non-blank 114.6).

## S2: set-edge ink

Script: /root/work/v5/A/s2.py, output /root/work/v5/A/s2.json.

Method:
- Each edge is a segment placed by eye on gridded zoom crops (/root/work/v5/A/s2/z1.jpg to z4.jpg).
- 15 perpendicular scans at t = 0.1 to 0.9 along the segment, +-30 px (+-25 or +-20 where noted), sampled every 0.25 px with bilinear interpolation on the 8-bit gray. The profile is the per-offset median of the 15 scans.
- The minimum is searched within +-12 px of the segment. Side levels = the profile maximum on each side. Depth = min(sides) - minimum, and line = depth >= 25.
- Width = distance between the crossings at minimum + depth/2.

Placement fixes after viewing the profile plots:
- f586 baseboard: the first segment lay inside the 58 px tall baseboard. It was moved to the baseboard top edge.
- f586 chalkboard: the first segment was on the inner red groove, a painted stripe. It was moved to the outer frame edge.
- f712: the first 'frame left vertical' was the dark wall gap between the calendar and the picture frame, not a single edge, and the 'bottom edge' lay on the painted sill inside the picture. Both were replaced by one edge, the frame's right outer edge. No second clean straight set edge was found in f712.

| frame | edge | depth | line | width px |
|---|---|---|---|---|
| 85 | roof cornice of right building (vs sky) | 0.0 | no | - |
| 85 | kerb, right side of street | 20.4 | no | - |
| 360 | storefront window frame, left vertical | 68.3 | yes | 11.87 |
| 360 | window sill / pavement edge | 65.6 | yes | 7.56 |
| 586 | wall / baseboard top edge | 47.2 | yes | 9.54 |
| 586 | chalkboard frame bottom outer edge (vs wall) | 57.0 | yes | 5.12 |
| 712 | wall picture frame, right outer edge (vs wall) | 0.8 | no | - |
| 972 | roof cornice right side (vs sky) | 0.0 | no | - |
| 972 | roof cornice left side (vs sky) | 17.8 | no | - |
| 1088 | red kiosk left vertical edge (vs blue box) | 5.0 | no | - |
| 1088 | blue box left vertical edge | 2.0 | no | - |
| 1166 | wall molding horizontal line | 53.0 | yes | 8.44 |
| 1166 | wall picture frame, left vertical | 73.9 | yes | 6.75 |
| 1420 | wall picture frame, left vertical | 46.6 | yes | 7.42 |
| 1420 | wall panel molding vertical | 38.2 | yes | 10.99 |
| 1650 | shop shelf underside | 52.9 | yes | 17.62 |
| 1650 | storefront panel vertical line | 144.9 | yes | 7.61 |
| 1700 | pillar edge vertical line | 115.7 | yes | 7.87 |
| 1700 | kiosk base top edge | 15.8 | no | - |

Frames with a line: 360, 586, 1166, 1420, 1650, 1700. Frames without one: 85, 712, 972, 1088. In those frames, edges are colour or tone steps, and the rooftop cornices are a brown band that is lighter than the brick below.

[uncertain] f1650 shelf underside, 17.6 px: this dark band is the shaded underside face of the shelf, not a drawn line, but it meets the DEFS rule. Without it the median width is 7.74 px (computed, n = 10).

Profile plots (crop with scans + median profile + half-depth level): /root/work/v5/A/s2/edge_f<frame>_<k>.png. Sheets: s2/edges_sheet0.jpg to edges_sheet3.jpg (pass 1, before the fixes), s2/edges_fix.jpg (fixed edges). Gridded frame views: s2/grid_*.jpg.

## B1 / B2: bodies and limbs

Frames used:
- From the fixed set: f85, f586, f972, f1088, f1650. These are the ones with a full standing body.
- Added: f300 (t 10.0 s), f510 (17.0 s) and f810 (27.0 s), extracted with ffmpeg -ss f/30. -ss was checked against select=eq(n,85) on f85: mean abs diff 0.0.
- Each frame was viewed: all are clean, with no dissolve ghosting, and none is next to the listed hard cuts.
- f420 (army fan) was considered and rejected because the feet are cut off by the frame bottom.

This gives 10 character instances, 9 distinct designs. The traffic cop appears 3 times, and the f300 and f1650 red-hat women are the same design.

Readings:
- 1.2x crops of each character box with a 50 px grid in 1080x1920 frame coordinates (labels every 100). Small characters are enlarged 1.2 to 2x.
- H = outer width of the head circle incl. outline. The hat brim and hair outside the circle are not included.
- Torso = chin line to garment hem. Legs = hem to shoe top, using the mean of both shoes when they differ.
- Widest: the torso is split into thirds (top / mid / hem).
- Lean = angle of the line from torso centre at the chin to torso centre at the hem.
- Elbow: every arm is drawn as one straight segment (two arms were zoom-checked: b_crops/f810_shopkeeper_rightarm_zoom.png, f586_cop_leftarm_zoom.png), so min elbow = 180.

Reading error:
- About +-5 px per coordinate at 1x and +-3 px at 1.5 to 2x.
- That gives roughly +-0.02 to 0.03 on ratios for the large characters (H about 380 to 490) and +-0.05 to 0.07 for the small ones (H about 145 to 200).
- Elbow +-5 deg, lean +-1 deg.

| frame | character | H px | torso px | legs px | torso/H | legs/H | widest | min elbow | lean deg |
|---|---|---|---|---|---|---|---|---|---|
| 85 | traffic cop (blue uniform) | 384 | 335 | 370 | 0.872 | 0.964 | mid | 180 | 0.9 |
| 586 | traffic cop (station) | 490 | 310 | 265.0 | 0.633 | 0.541 | hem | 180 | 0.0 |
| 972 | traffic cop (street) | 374 | 333 | 377 | 0.89 | 1.008 | mid | 180 | 0.5 |
| 1088 | newsboy (orange coat) | 182.0 | 137 | 100.0 | 0.753 | 0.549 | hem | 180 | 0.5 |
| 1650 | woman in red hat, teal coat | 196 | 149 | 151 | 0.76 | 0.77 | hem | 180 | 0.5 |
| 1650 | boy in red coat, yellow cap | 144.5 | 119 | 92.5 | 0.824 | 0.64 | hem | 180 | 0.5 |
| 300 | shopper woman (red hat, teal coat) | 412 | 335 | 330 | 0.813 | 0.801 | hem | 180 | 0.3 |
| 510 | grandma (purple coat) | 250 | 210 | 187 | 0.84 | 0.748 | hem | 180 | 0.0 |
| 510 | man in orange jacket, brown hat | 164.5 | 136.1 | 120.5 | 0.827 | 0.733 | hem | 180 | 0.5 |
| 810 | shopkeeper (brown suit, bow tie) | 384 | 290 | 253 | 0.755 | 0.659 | hem | 180 | 0.0 |

Medians: torso/H 0.819, legs/H 0.74, min elbow 180.0, lean 0.5.

Notes [uncertain]:
- f586 cop is a low, close camera shot. Perspective probably shortens the torso and legs relative to the big head (0.633 / 0.541, the lowest values). Its legs are splayed, with shoe tops at 1781 / 1841.
- f586 widest third is hem vs mid [uncertain], because the arms overlap the torso outline.
- f300 head right edge is 17 px from the frame edge.
- f1088 newsboy shoe tops are 1248 / 1228.

Crops: /root/work/v5/A/b_crops/*.png. Frames: /root/work/v5/A/frames/f<frame>.png. Contact sheet: /root/work/v5/A/contact.jpg. Extra-frame check: /root/work/v5/A/b_extra.jpg. rea-video strips: /root/work/v5/A/strip_all_1.jpg to strip_all_8.jpg (0 to 47 s every 1 s). Assembly: /root/work/v5/A/assemble.py.

## Errors and limits

- rea-video tiles caps at 48 tiles (`--max`), so the strips cover 0 to 47 s only. That was enough to find the B frames.
- The S1 exclusion boxes, S2 segments and B coordinates are hand-placed from images, which is a judgement step. Reviewed overlays are saved for each.
- S2 placement of the f85 kerb was approximate: the profile shows a tone step (depth 20), not a band.
