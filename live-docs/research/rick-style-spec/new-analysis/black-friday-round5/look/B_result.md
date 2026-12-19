# BF round 5: look measurement, measurer B

Video: /root/work/vid/BF_round5_2k.mp4. All coordinates are at 1080x1920 (ffmpeg scale=1080:1920:flags=area). Definitions: /root/work/v5/DEFS.md, followed as written. I did not read /root/work/v5/A/.

## Frame selection (S1/S2)

`python3 -c "import random;print(sorted(random.Random(5519).sample(range(20,1730),14)))"` gave [130, 142, 422, 462, 704, 893, 1031, 1067, 1300, 1547, 1548, 1560, 1575, 1709].

I viewed all 14 in /root/work/v5/B/contact14.jpg. Excluded: **1031** (full-screen newspaper insert, no set), **1300** (full-screen ledger insert), **1560** (inside the 1557-1566 dissolve; a ghosted double image is visible). Kept the first 10 clean frames: **130, 142, 422, 462, 704, 893, 1067, 1547, 1548, 1575**. 1709 was the 11th and was not used. f422 lies 5 frames before the 427-433 dissolve and looked clean at full size. f1547 and f1548 are adjacent and look nearly identical; I kept both because the rule says to.

## S1: set surface detail

**median = 17.85**, **non-blank median (Lap var >= 5, n=18) = 18.25**, **share >= 100 = 0.1** (2 of 20), n = 20 patches.

| frame | x | y | lap_var | patches dropped before this pick (not set surface) |
|---|---|---|---|---|
| 130 | 0 | 575 | 65.64 | [[200, 400], [675, 400], [300, 450], [350, 400], [275, 425], [100, 25]] |
| 130 | 775 | 1775 | 18.66 | [[200, 400], [675, 400], [300, 450], [350, 400], [275, 425], [100, 25]] |
| 142 | 650 | 675 | 316.36 |  |
| 142 | 925 | 1475 | 15.02 |  |
| 422 | 675 | 650 | 17.09 |  |
| 422 | 150 | 400 | 12.15 |  |
| 462 | 875 | 1725 | 18.49 |  |
| 462 | 925 | 525 | 758.56 |  |
| 704 | 775 | 1675 | 2.37 |  |
| 704 | 875 | 25 | 3.4 |  |
| 893 | 350 | 1700 | 16.7 | [[725, 325]] |
| 893 | 150 | 175 | 80.95 | [[725, 325]] |
| 1067 | 650 | 1625 | 9.76 |  |
| 1067 | 950 | 1625 | 13.8 |  |
| 1547 | 25 | 575 | 18.54 | [[975, 75], [575, 325], [300, 325], [725, 150], [850, 650], [650, 200], [625, 0], [825, 250], [425, 325], [600, 200]] |
| 1547 | 25 | 975 | 18.02 | [[975, 75], [575, 325], [300, 325], [725, 150], [850, 650], [650, 200], [625, 0], [825, 250], [425, 325], [600, 200]] |
| 1548 | 75 | 775 | 27.31 | [[325, 50]] |
| 1548 | 125 | 300 | 14.5 | [[325, 50]] |
| 1575 | 875 | 275 | 22.84 |  |
| 1575 | 825 | 1725 | 17.68 |  |

Method (script /root/work/v5/B/s1s2.py, config /root/work/v5/B/s1s2_config.json): gray is the 8-bit BGR2GRAY of the 1080x1920 frame. Candidates are 100x100 patches on a 25 px grid, never overlapping the caption band y 1190-1459 (62-76 % of H) or a manual exclusion box. The boxes cover characters, held props (newspaper, BIG FRIDAY sign), posters/framed pictures/notices, and large vehicles. Sky test: drop a patch when mean B - max(mean G, mean R) > 15 and mean gray > 150. Edge test: Gaussian blur sigma 1.5 (float), gradient magnitude via np.gradient (levels/px); reject the patch if its max is > 20. Picking: one random.Random(777) shuffles each frame's candidate list (frames in ascending order). Walk the shuffled list and accept a patch if its top-left is >= 250 px from the patches already accepted, stopping at 2. Value = variance of cv2.Laplacian(gray, CV_64F, ksize=1) over the patch.

Visual check: I opened every picked patch in context (overlays/review_s1_patches.jpg). The sky test misses white clouds and the pink/lavender dusk sky, so these picks were not set surfaces: f130 x6 (cloud/sky), f893 x1 (cloud), f1547 x10 (pink sky, or straddling sky), f1548 x1 (sky). Each one was dropped and replaced by the next candidate in the same shuffled order, so the RNG stream and the other frames did not change. All 20 final patches are set surfaces: building facades, sidewalk tiles, road, desk, wall, the traffic-cop podium, and blurred background buildings. Two final patches include a soft, defocused object boundary that passed the gradient test: f893 (350,1700), at the edge of the blurred foreground mailbox, and f1548 (125,300), at a blurred building edge. I kept both.

## S2: set-edge ink

**frames with a line: 4 / 10** ([462, 704, 893, 1575]), **median width = 3.64 px** (over the 4 line edges: 2.33, 2.85, 4.43, 8.72).

| frame | edge | what | left | right | min | depth | line | FWHM px | depth if sides are 6-14 px (sensitivity only) |
|---|---|---|---|---|---|---|---|---|---|
| 130 | E1 | right building roof edge vs sky | 60.6 | 203.3 | 107.6 | -47.0 | no | - | -10.1 |
| 130 | E2 | left building roof edge vs sky | 229.0 | 62.0 | 81.0 | -19.0 | no | - | -19.0 |
| 142 | E1 | kerb / road edge | 154.8 | 96.2 | 92.4 | 3.8 | no | - | 4.7 |
| 142 | E2 | shopfront base / sidewalk (re-placed after first run was off the edge) | 90.5 | 187.9 | 76.6 | 13.9 | no | - | 17.1 |
| 422 | E1 | awning lower edge | 122.8 | 47.9 | 48.0 | -0.1 | no | - | -0.3 |
| 422 | E2 | orange door-frame left edge | 124.6 | 142.0 | 125.4 | -0.8 | no | - | -1.2 |
| 462 | E1 | kerb / road edge | 207.7 | 93.8 | 91.6 | 2.2 | no | - | 1.9 |
| 462 | E2 | shop base / sidewalk | 100.6 | 200.3 | 61.2 | 39.3 | yes | 2.85 | 39.8 |
| 704 | E1 | desk top front edge | 52.0 | 44.1 | 16.7 | 27.4 | yes | 8.72 | 17.6 |
| 704 | E2 | wall picture frame right edge | 53.1 | 111.8 | 56.5 | -3.5 | no | - | -2.9 |
| 893 | E1 | red shop panel left edge | 64.5 | 135.2 | 17.8 | 46.7 | yes | 4.43 | 46.8 |
| 893 | E2 | kerb / road edge (re-placed three times: earlier placements were off the edge) | 65.0 | 124.5 | 62.1 | 3.0 | no | - | 3.1 |
| 1067 | E1 | newsstand blue box left edge | 65.0 | 139.0 | 62.6 | 2.4 | no | - | 2.4 |
| 1067 | E2 | newsstand red box left edge | 60.0 | 31.2 | 32.5 | -1.3 | no | - | 1.5 |
| 1547 | E1 | left building edge vs sky | 117.0 | 60.3 | 69.3 | -9.0 | no | - | -8.4 |
| 1547 | E2 | background building top edge | 203.0 | 128.2 | 128.0 | 0.1 | no | - | -0.0 |
| 1548 | E1 | left building edge vs sky | 118.0 | 60.5 | 69.0 | -8.5 | no | - | -6.6 |
| 1548 | E2 | background building top edge | 203.0 | 128.0 | 128.9 | -0.9 | no | - | -0.9 |
| 1575 | E1 | door frame left edge | 25.0 | 77.0 | 46.9 | -21.9 | no | - | 30.1 |
| 1575 | E2 | door frame top edge | 98.1 | 77.0 | 48.0 | 29.0 | yes | 2.33 | 30.0 |

Method: I placed each edge by hand from 2x gridded crops (edgecrops/). The script then snaps it: for 15 perpendicular scans spread evenly over 20-80 % of the segment (±25 px, sampled every 0.25 px with bilinear interpolation), it finds the position of max |d profile| within ±12 px, fits a straight line through those positions (outliers > 4 px from the median removed), and rescans centred on the fitted line. The profile is the median of the 15 rescans. The minimum is taken within ±8 px of the centre. Sides = median of the profile at 12-25 px on each side. depth = min(side levels) - minimum; a line exists if depth >= 25. Width = full width at half depth, where half depth = minimum + depth/2 relative to the darker side, interpolated. Review image with crops and profiles: overlays/review_s2_edges.jpg.

Notes and errors: three placements missed the edge on the first try (f142 E2 shop base, f893 E2 kerb twice), so their profiles came out flat. I re-placed them from new crops before the final run; the config 'what' field says so. Most set edges in this video are colour steps (sky/roof, kerb/road, blue/red box) with no dark band; outlined ink appears on flat-painted shopfront details (f893 red panel, f462 shop base, f1575 door frame). **[uncertain]** f704 E1, desk top edge: the 8.7 px 'line' is probably a shaded bevel on the 3D desk rather than an ink outline (depth 27.4, just over the 25 threshold; 17.6 with the 6-14 px sides). **[uncertain]** f1575 E1, door frame left edge: a dark ink line is clearly visible, but a second dark line about 19 px away falls inside the 12-25 px side window, so the rule gives 'no line' (depth -21.9). With 6-14 px sides it would count (depth 30.1), which would make 5/10 frames. Width error is about ±0.5 px for crisp lines; blurred background edges (f1547/1548) read as 'no line'.

## B1: bodies

| frame | character | H px | head x (L,R) | chin y | hem y | shoe-top y | torso/H | legs/H | widest | ± ratio error |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 | cop (traffic cop, main) | 372 | [318, 690] | 1104 | 1429 | 1779 | 0.874 | 0.941 | mid | 0.036 |
| 1605 | red-hat woman shopper | 160 | [672, 832] | 1168 | 1287 | 1416 | 0.744 | 0.806 | hem | 0.077 |
| 1605 | blue-jacket woman | 115 | [479, 594] | 1055 | 1143 | 1235 | 0.765 | 0.8 | hem | 0.109 |
| 510 | purple granny | 260 | [154, 414] | 1107 | 1315 | 1504 | 0.8 | 0.727 | hem | 0.049 |
| 510 | orange-jacket man with brown hat | 167 | [502, 669] | 1035 | 1167 | 1292 | 0.79 | 0.749 | hem | 0.076 |
| 780 | store owner (bald, bow tie) | 364 | [148, 512] | 1222 | 1488 | 1730 | 0.731 | 0.665 | hem | 0.034 |
| 1110 | newsboy | 244 | [358, 602] | 1071 | 1268 | 1421 | 0.807 | 0.627 | hem | 0.052 |
| 1575 | red-jacket yellow-cap boy | 338 | [729, 1067] | 1121 | 1371 | 1571 | 0.74 | 0.592 | hem | 0.036 |

n = 8 characters in 6 frames (at most 2 per frame). torso/H range 0.731-0.874, **median 0.778**. legs/H range 0.592-0.941, **median 0.738**.

Method: frames were extracted with ffmpeg `-ss f/30` input seek (I checked frame accuracy: f1575 via seek is pixel-identical to f1575 via select, mean abs diff 0.0). I made 1.2x crops with a 50 px grid labelled in 1080-W coordinates (bcrops/) and read coordinates by eye. H = outer head width including the outline, taken at the widest point of the head circle (hat brims and hair tufts not counted). Chin = bottom of the head outline. Hem = bottom outline of the garment. Shoe top = top of the shoe. Reading error is about ±5 px per coordinate; the ratio error in the table is a rough propagation. Widest = which third of the torso (top/mid/hem) is visibly widest, read from bcrops/torso_levels_a.jpg and _b.jpg with guide lines at 15/50/90 %. An automatic row scan was tried and thrown away because buttons, belts and seams break it. **[uncertain]** 'widest' for the blue-jacket woman, the orange-jacket man and the newsboy: the lower-mid and hem widths are close. Rejected candidate: red-hat woman in f300, whose head touches the right frame edge. I re-measured her in f1605.

## B2: limbs

| frame | character | min elbow deg | torso lean deg |
|---|---|---|---|
| 30 | cop (traffic cop, main) | 180 | 0 |
| 1605 | red-hat woman shopper | 180 | 0 |
| 1605 | blue-jacket woman | 180 | 0 |
| 510 | purple granny | 180 | 0 |
| 510 | orange-jacket man with brown hat | 180 | 0 |
| 780 | store owner (bald, bow tie) | 180 | 0 |
| 1110 | newsboy | 180 | 0 |
| 1575 | red-jacket yellow-cap boy | 180 | 0 |

**median min elbow = 180 deg, median lean = 0 deg.** All 8 characters have straight tube arms with no visible elbow bend, including the cop's raised and outstretched arms in f30 and the store owner's angled arms in f780. Torsos are upright, with the chin centre over the hem centre. Read visually; error is about ±5 deg for the elbow and about ±3 deg for lean. **[uncertain]** These are single frames; other poses in the video may bend.

## Files

- /root/work/v5/B/result.json
- /root/work/v5/B/s1s2.py
- /root/work/v5/B/s1s2_config.json
- /root/work/v5/B/s1s2_raw.json (includes per-edge median profiles at 1 px steps)
- /root/work/v5/B/review.py
- /root/work/v5/B/edgecrop.py
- /root/work/v5/B/bcrop.py
- /root/work/v5/B/torso_levels.py
- /root/work/v5/B/assemble.py
- /root/work/v5/B/contact14.jpg (14 sampled frames)
- /root/work/v5/B/strip_full_1s_1..8.jpg, strip_tail_1s_1..2.jpg (rea-video tiles context strips)
- /root/work/v5/B/frames/f*.png (S frames)
- /root/work/v5/B/bframes/f*.png (B frames)
- /root/work/v5/B/overlays/overlay_f{130,142,422,462,704,893,1067,1547,1548,1575}.jpg (all candidate centres green, exclusion boxes red, picked patches cyan, edges yellow, scans magenta)
- /root/work/v5/B/overlays/overlays_contact.jpg
- /root/work/v5/B/overlays/review_s1_patches.jpg
- /root/work/v5/B/overlays/review_s2_edges.jpg
- /root/work/v5/B/overlays/s1_patch_f*_P*.png
- /root/work/v5/B/overlays/order_head_f130.jpg, order_head_f1547.jpg (shuffled-order candidates used for replacement)
- /root/work/v5/B/edgecrops/ec*.jpg
- /root/work/v5/B/bcrops/{cop_f30,redhat_f300(rejected),redhat_bluejacket_f1605,granny_orange_f510,owner_f780,newsboy_f1110,redjacket_f1575}.jpg
- /root/work/v5/B/bcrops/torso_levels_a.jpg, torso_levels_b.jpg
