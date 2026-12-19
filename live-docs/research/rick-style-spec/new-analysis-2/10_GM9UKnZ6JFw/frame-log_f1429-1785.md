# Frame log v3: #10 10_GM9UKnZ6JFw "What the Grave Bell Really Meant" (13,909,050 views), frames 1429-1785

- Video: 1080x1920, 30 fps, 1785 frames; range f1429-f1785 (t 47.60-59.47 s), the last frame of the video. Frame n = (n-1)/30 s.
- **All 357 of 357 frames viewed.** Every frame was seen on a contact sheet, and these were also opened per frame: frames 1436-1471 (CU face strip), 1472-1548 (face crops), 1616-1785 (face crops), 1672-1751 (body strips at 0.31-0.33 scale), 1678-1688 (paper fall with a y grid), 1660-1667, 1693-1700, 1730-1737 and 1765-1772 (blink crops), 1476-1490 (rock strip), and 1600/1610/1620 (parallax grid).
- Sheets opened, in order: sheet_f1393-1416 (context before), f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1785. There is no sheet after the range because it ends at the video's last frame.
- Full-res measurement frames (1080 px): f1431, f1455, f1490, f1500, f1502, f1550, f1560, f1576, f1600, f1640, f1660, f1680, f1720, f1770 (outline, head and body scans, hex samples, grade, Laplacian). Window-template track f1475-1536; head-centroid track f1475-1536; handle track f1696-1751; bird track f1622-1645; bell-blob size f1588-1785.
- Tools: python cv2/numpy (frame difference, dissolve blend fit with the 3-97 % rule, caption-band change detector, scanlines, connected components, template matching), camA.csv as a hint, and the narration words.tsv. No rea-video tiles were needed: the per-frame 1080 crops covered all fast motion. Scratch files are only under /root/work/zoom/10_f1429_*.
- I did not read the older frame log or breakdown.json. VIDEO.md / video/timeline.md were read for this range (see the comparison below).

## Shot table (a shot runs from the first blended frame of its incoming join to the frame before the first blended frame of the outgoing join)

| shot | frames | dur | content | in | out |
|---|---|---|---|---|---|
| S0 | (starts before range, ~1384 per auto) to 1434; 6 f in range | n/a | Widow in rocking chair, night interior, medium-wide (head ~224 px = 21 % W) | n/a (before range) | J1 |
| S1 | 1435-1467 | 33 f / 1.10 s (clean 1444-1467) | CU of widow's face, night (head fill ~648 px = 60 % W) | J1 dissolve | J2 |
| S2 | 1468-1536 | 69 f / 2.30 s (clean 1475-1536) | MS, widow rocking in chair (head ~285 px = 26 % W) | J2 dissolve | J3 |
| S3 | 1537-1576 | 40 f / 1.33 s (clean 1546-1576) | High-angle wide of the room, widow asleep; night→dawn relight 1556-1576 | J3 dissolve | J4 |
| S4 | 1577-1785 | 209 f / 6.97 s (clean 1587-1785) | Exterior grave bell at dawn, then a pull-out reveals the widow at the grave with shovel and IOUs, she buries them, final smug smile. One take, ends the video | J4 match dissolve | end of video |

Joins (blend fit = least-squares weight w of the incoming frame between the clean end frames; blended = 0.03 ≤ w ≤ 0.97):

| join | first blend f | last blend f | len | type | bridge | auto csv |
|---|---|---|---|---|---|---|
| J1 | 1435 (w .06) | 1443 (w .96) | 9 | dissolve during motion | same character, wide→CU head (not position-matched) | 1432/10: **confirmed** (start +3 f) |
| J2 | 1468 (w .05) | 1474 (w .94) | 7 | dissolve | head→head (CU head 540,1080 → MS head 604,736; same x ±6 % W, scale ÷2.3) | **missed by auto: added** |
| J3 | 1537 (w .06) | 1545 (w .93) | 9 | dissolve during motion | none (MS head → small wide head at a different spot) | 1537/10: **confirmed** |
| J4 | 1577 (w .05) | 1586 (w .96) | 10 | match dissolve | head→bell: yellow-lit head at ~(520,920) → bell at ~(560,860), within 5 % W | 1578/12: **confirmed** (start -1) |
| - | 1556-1576 | | (21) | in-shot relight (not a join) | | 1560/8: **rejected**. The blend fit does not converge (residual rises to 24) and the camera keeps one continuous push (camA 1546-1576 smooth). This is a grade ramp. |

Dissolve lengths 7, 9, 9, 10 f; median 9. Every join is a dissolve. There is no hard cut in the range.
Joins on words: J4 first blend 1577 = "when" 1577 (0 f). J2 1468 is +2 f after "fast," 1466. J1 1435 is 7 f before "listening" 1442. J3 1537 is +5 f after "minutes" 1532.

Comparison with /root/work/out/10_GM9UKnZ6JFw/video/timeline.md: it lists #07 46.4-47.8 s, #08 47.8-49.0, #09 49.0-51.3, #10 51.3-52.6, #11 52.6-59.5. That puts boundaries at f1435, f1471, f1540, f1579, each inside my dissolves J1 to J4, so I **agree** with all four. It also does not cut at the 1560 relight, which I agree with. It gives no frame-level dissolve lengths; it says "dissolve 0.2-1.0 s".

---

## S0 (f1429-1434 in range; tail of a shot that starts before the range)
0. TIMING: last frame 1434; out = J1 (1435-1443, 9 f). The shot start is outside the range [uncertain; auto csv says the dissolve in begins at 1384].
1. CAMERA: one row, 1429-1434 drift (camA speed 0.16→0.11 %W/f, scale 1.005 total). It is the visible tail of a slow move that began before the range [uncertain type]. Hold frames 0, moving frames 6. Parallax n/a. Eye-level-high, wide-ish lens feel; FG is blurred.
2. CHARACTER: widow, first seen here (sheet below).
3. ACTIONS: hold 1429-1434 (+ before the range, ~1410 onward per sheet f1411-1434). Nothing on the body changes.
4. FACE: neutral half-lid, held.
5. ASSETS: a pale diagonal light shaft crosses the room (volumetric band, from sheet f1393-1434), static here.
6. STYLE: night interior. Luma 0.23, p2 0.08, p98 0.78, sat 0.63 (f1431). Palette: wall #433187, floor #39339f, dress #431c53, head #c1b3fe, window #9da5fa. The FG/MG/BG wall is soft: Laplacian 0-13 on wall patches against 196 on the sharp table edge. True 3D room.
7. CAPTIONS: "all night" 1423-1440 (VO "all" 1423, offset 0).
8. SOUND: none new.
9. CHANGES: camera only (ongoing).

## S1 (1435-1467; CU face)
0. TIMING: 1435-1467, 33 f (1.10 s); in J1 (dissolve 9 f), out J2 (dissolve 7 f, 1468-1474).
1. CAMERA: push-in 1435-1474 (visible through both dissolves). Measured 1444-1467 on clean frames: scale ×1.138 in 24 f (0.54 %/f), pan 2.4 % W. The ease template fit is **linear** (rms .086; steps at 10/50/90 %: 0.34, 0.31, 0.19 %W/f). The face is held near centre; the BG window drifts. Hold 0, moving 33. Parallax n/a (no pan ≥8 f). Lens feel: tele CU. Heavy DOF: BG wall Laplacian 1-2, against 789 on the face edge.
2. CHARACTER: same as widow (CU measures below).
3. ACTIONS: hold 1444-1467 (24 f), head static. Only the light band moves across the face.
4. FACE: neutral half-lid "listening" face held 1442-1467 (26 f), no swap. The mouth is a small closed dash. Eye direction does not change measurably [uncertain].
5. ASSETS: a light shaft band sweeps down across the face, 1440-1458, about 13 px/f at 1080 (read from the 0.3-scale crop strip), linear [uncertain]. It is a flat, soft, semi-transparent white band, about 50 px tall.
6. STYLE: luma 0.30, p2 0.07, p98 0.84, sat 0.58 (f1455). Head fill night-tinted #e1b1e5; outline #24102c, 13-15 px (left side, rows 1150/1200) = 2.2 % of H≈648. Cool key from the window behind (BG upper), warm pink bounce on the lower face. Window in BG with curtains and fairy lights; outside, a lamp post and a pine.
7. CAPTIONS: "listening" 1441-1451 (VO 1442, -1); "to it" 1452-1459 (VO "to" 1451, +1); "ring" 1460-1466 (VO 1459, +1). Hard swaps.
8. SOUND: none [picture only].
9. CHANGES: camera 1 (push), FX 1 (beam), text 3.

## S2 (1468-1536; MS rocking)
0. TIMING: 1468-1536, 69 f (2.30 s); in J2, out J3 (1537-1545, 9 f).
1. CAMERA: **camA disagrees with the eye here.** camA reports a pendulum roll of ±3.6 to 8° per half-swing (1472-1534). A window-template track (1475-1536, match 0.95-1.00) shows the BG window does NOT rotate or move in x (x 700→696). The tracker locked onto the rocking character, who fills the frame. The real camera move is a slow tilt: the window moves up 160→115 px in 62 f (0.73 px/f = 0.068 %W/f, steady), i.e. tilt-down/crane, **linear**, 4.2 % W total, 1475-1536. Hold 0, moving 69 (just over the 0.05 threshold) [uncertain because the speed is close to the threshold]. Parallax n/a. DOF: the wall is soft (Laplacian 1-17), the chair and dress are sharp (932).
2. CHARACTER: same as widow.
3. ACTIONS (head-centroid track, px at 1080; H≈285):
   - Rock cycle 1 "fast": forward 1478-1482 (cx 608→522, 86 px = 0.30 H, steps 13/20/22/20/11 = ease-in-out), back 1483-1488 (525→615, ease-in-out). One full rock = 11 f; there is no hold at the front extreme. Tween: chair and body rotate as one rigid unit about the rockers. camA's (character-locked) rotation per half-swing is -7.5° then +8.0°, so the rock angle is about 8°. Then hold 1489-1492 (4 f).
   - Rock cycle 2 "slow": forward 1493-1510 (611→559, 52 px = 0.18 H, 18 f, near-linear 2-4 px/f), back 1511-1519 (559→605, 9 f, steps 3,3,5,7,9,8,7,2,1 = ease-in-out). Rotation about 3.6° / 2.8°. Hold 1519-1523 (5 f).
   - Rock 3 "once every few minutes": forward 1524-1536, continuing into J3 (605→565), slow.
   - **The rock rhythm follows the narration**: "ring fast," (1459-1466) → 11-f rock; "then slow," (1484-1489) → 27-f rock; "once every few minutes" → one slow lean as she dozes off.
   - Arms and hands are still (hands in lap); the dress does not deform.
4. FACE: neutral half-lid 1468-1476; **blink 1477-1478** (2 f closed, no half frame seen); open 1479-1492; **blink 1493-1494** (2 f); open half-lid 1495-1508; eyes close (drowsy, single lid lines) 1509-1514; **one-eye-open** 1515-1523 (screen-right eye open); eyes closed 1524-1530; **asleep "= =" double lids** 1531-1548 →. That is 8 face events in 69 f.
5. ASSETS: none moving besides the chair (part of the character action). Rocking chair is a rigid 3D prop with an outline.
6. STYLE: luma 0.25, p2 0.07, p98 0.77, sat 0.62 (f1502). Palette #433187 wall, #39339f floor, #1e0a2d rug, #431c53 dress, #c1b3fe head. Braided round rug in blue/purple/red rings; side table with a teapot and a candle. Stove glow (warm orange) on the floor at left, cool window light at right: a complementary split.
7. CAPTIONS: "fast" 1467-1484 (VO "fast," 1466, +1); "then" 1485-1489 (1484, +1); "slow" 1490-1505 (1489, +1); "then" 1506-1511 (1505, +1); "once" 1512-1520 (1511, +1); "every" 1521-1526 (1519, +2); "few" 1527-1532 (1526, +1); "minutes" 1533-1547 (1532, +1).
8. SOUND [picture only]: rocking-chair creak at each rock extreme f1482, f1488, f1510, f1519.
9. CHANGES: camera 1, character pose 6 (1478, 1483, 1489 hold, 1493, 1511, 1519 hold, 1524), face 8, text 8.

## S3 (1537-1576; high wide, dawn relight)
0. TIMING: 1537-1576, 40 f (1.33 s); in J3 (9 f), out J4 (1577-1586, 10 f, head→bell match).
1. CAMERA: slow push-in 1546-1576 (clean frames; also moving inside J3), scale ×1.073 in 31 f, template fit **linear** (rms .038; steps 0.14/0.12/0.10 %W/f), tilt 0.8 % W. High camera, about 45° down onto the floor; wide lens feel (floor boards converge). Hold 0, moving 40. Parallax n/a. Whole room in focus apart from a soft near floor.
2. CHARACTER: same as widow (small, head ≈142-158 px = 13-15 % W).
3. ACTIONS: hold 1546-1576 (31 f), asleep, body static.
4. FACE: asleep "= =" held 1531-1576 (the eyelids get the yellow dawn tint from 1563).
5. ASSETS / FX: **in-shot relight night→dawn**: mean luma 0.223→0.417, R-B -47→+69. Visible 1556-1576 (21 f), 3-97 % of the change 1558-1575 = **18 f**, S-curve (largest steps 1563-1569) = ease-in-out. It starts on "sunrise" (VO 1556, 0 f). Floor goes #311e4c→#b9542a; wall #341e66→#cb8e9e; window goes from a bright blue glow to a dim warm one.
6. STYLE: luma 0.24 (f1560) → 0.42 (f1576), p98 0.75→0.81, sat 0.60→0.56. Props: stove with glowing firebox, stovepipe, window with fairy lights, picture frames, door with a lit glass panel, shovel leaning by the door, side table, rug. Wooden floor boards with painted grain.
7. CAPTIONS: "until" 1548-1556 (VO 1547, +1); "sunrise" 1557-1577 (1556, +1).
8. SOUND [picture only]: ambience change night→morning 1556-1576.
9. CHANGES: camera 1, FX 1 (relight), text 2. Longest run with only the caption and camera changing: 1546-1555 (10 f).

## S4 (1577-1785; exterior one-take, end of video)
0. TIMING: 1577-1785, 209 f (6.97 s); in J4 (match dissolve 10 f, bridge head→bell); out = end of video. Last VO word "hers." 1768; the video ends 17 f (0.57 s) after it.
1. CAMERA. Strictly by definitions §5 the frames 1587-1707 form one run (the single still frame 1642 is bridged), so they would be one "compound" move. By eye it is distinct beats:
   - A 1589-1641 (53 f): **pull-out + truck right** (the bell moves left, the widow enters from screen right at f1616). camA scale 0.48, pan 29 % W. Template **ease-in-out** (rms .096; 1599-1641 alone .036); steps 0.39 / 1.13 / 0.60 %W/f; speed peak 1620-1624, on "You see," (1617/1619). Near objects shrink faster than camA's global scale: bell width 250 px (f1588) → 90 px (f1620), ×0.36 in 32 f, while the fence shrinks about ×0.5. This is a dolly with parallax, not a zoom.
   - 1642: 1 still frame (0.037).
   - B 1643-1707 (65 f): **push-in + tilt-down** toward the widow and the mound. Scale ×1.61; the horizon and bell move up (bell y about 960 → 681). Starts exactly on "the" (ground) at 1643 (0 f). Speed rises 0.08→1.5 %W/f in 17 f (peak 1661) and then decays for 46 f. Template **ease-out** (rms .067). Settles around "right" (1706).
   - Hold 1708-1710 (3 f, speed 0.035-0.048).
   - C 1711-1779 (69 f): **pull-out + pan left + tilt up**, revealing the red house, the chimney and the graves. Scale ×0.82; the bell moves down 681→1230 px. Starts on "along" 1711 (0 f); peak 1750 (p .57). Template **ease-in-out** (rms .072); steps 0.17 / 1.71 / 0.33.
   - Hold 1780-1782 (3 f).
   - D 1783-1785: drift (0.06-0.09) to the last frame.
   - Hold frames 7, moving 202. The longest camera hold is 3 f. No static hold.
   - Parallax: FG snow mound and bell post, MG fence and houses, BG hill tree band and sky card = **3 layers + sky**. FG:BG speed ratio [uncertain]: the template track of far features failed (match <0.6). The scale evidence is bell ×0.36 against camA's global ×0.71 over 1588-1620.
   - Lens: normal to slightly wide, eye level to slightly high; no visible DOF blur outdoors.
2. CHARACTER: same as widow, now in daylight colours (design sheet below; measured at f1770).
3. ACTIONS (H≈267 px at f1770; ≈212 at f1660):
   - Hold 1622-1674 (53 f): stands holding the shovel (right hand) and an IOU booklet (left hand at the waist). Blink 1663-1665.
   - **Drop papers** 1675-1688: at 1675 the booklet is swapped in 1 f for fanned loose papers ("I.O.U. $40/$10/$9"). Papers in hand 1675-1679; they fall 1679-1684, land and scatter on the mound 1685-1688. Redraw (each frame a new paper arrangement). The left arm hangs bent at the waist (1680-1683).
   - **Dig/scoop** 1683-1690: the hand slides up and the shovel tilts (1683); the shovel crosses the face (1684); the blade swings to the front (1685); the blade lowers into the snow (1686-1689); the blade comes up loaded with snow (1690). Redraw (blade drawn from new angles). 8 f.
   - **Throw** 1691-1699: loaded hold 1691-1694 (anticipation 4 f; the left arm loops up to the handle near the face); throw 1695-1698 (4 f: blade tips, clods burst); settle 1699 (blade pressed into the new mound).
   - Lean on the planted shovel 1699-1707 (small tween of the handle, tilt 9.4→4.9°); hold 1707-1719 (13 f), the handle tip under her chin.
   - **Tamp** 1720-1735: 2 strokes. Handle top relative to the bell (camera-corrected): down 1720→1723 (+65 px), up 1723→1727, down 1727→1731 (+68 px), up 1731→1734. Period 7-8 f, stroke 3-4 f, amplitude 0.25 H. Tween: the visible handle length stays 185-196 px (a rigid prop sliding along its axis).
   - **Lift shovel to side** 1739-1747: travel 1739-1745 (handle crosses the face, 1743), settle 1746-1747 with the shovel upright at her right side. 8 f, redraw [uncertain: tween vs redraw].
   - Hold 1748-1785 (38 f) to the end. Face: blink plus a smile swap 1769-1771.
   - No squash/stretch, smear or motion blur on her at any frame. No legs (floor-length dress). Arms are curved noodle lines.
4. FACE: neutral half-lid, looking screen-left 1622-1630, toward the camera 1640+; **blink 1663-1665 = half, closed, half (3 f with in-betweens)**; neutral 1666-1695; **blink 1696-1698 = half, closed, half**; pursed neutral 1699-1712 looking down-left; blink 1733-1734 (closed; in-betweens [uncertain]); neutral 1745-1768 looking at camera; **1769 eyes closed, 1770 closed + smile appears, 1771-1785 smug smile with half-lid eyes** ("hers." VO 1768: smile at +2 f, eyes open at +3 f). No lip-sync (the narrator only).
5. ASSETS:
   - Bell: static the whole shot (no swing) on "finally stops", 1577-1785.
   - Snow flecks: small white flat dots drifting down from the bell roof, ~1590-1620. Particle stream, count and speed [uncertain].
   - Blue jay: enters already mid-air at 1625 (761,376), glides down-left, lands on the bell roof at 1639-1640 (256,801). dx per frame -84, -72, -62, -58, -47, -40, -32, -28, -26, -19, -14, -12, -8, -3 = **ease-out** into the landing (camera move A is also running). After landing the wings flap on ones (bbox width 50/35/50/38/51 at 1640-1644). Stays on the roof to the end. Flat 2D bird with an outline.
   - IOU papers: fall 1679-1684. Centre y (px at 1080, read on a y-grid crop, ±10 px): 1679 924, 1680 937, 1681 979, 1682 1020, 1683 1075, 1684 1130. Fit y = y0 + v0 t + ½ g t² gives g = 8,421 px/s² = **4.4 screen heights/s²**, R² 0.997 (accelerating; a linear fit gives R² 0.972). Land 1685-1688. No rotation measured; the drawings change per frame. No blur.
   - Clod burst 1695-1698: 8-10 flat outlined cream circles fly left/down from the blade and are gone by 1699. 4 f, on ones, flat 2D FX.
   - Snow mound scale pop 1695-1700: 1695 outline only (~333 px wide, flat); grows to ~455 px wide × 258 px tall by 1700 (0 to max in 5 f), no overshoot seen [uncertain]. Faceted low-poly snow with a dark outline (~10 px #361329).
   - Chimney smoke: a faint pale wisp rising above the red chimney, 1753-1785, stream [uncertain].
6. STYLE: snowy graveyard at dawn. Luma 0.62-0.71, p2 0.10-0.12, p98 0.90-0.93, sat 0.29-0.41 (f1600-1770). Sky gradient #5b78f0 (top) → #b792f2 → peach horizon. Bell gold #e79821 with a dark outline. The snow roof on the bell post is faceted low-poly (visible triangle facets). Maroon clapboard house #862c52 with a scalloped-shingle peach gable; teal clapboard house; red chimney; picket fence with snow caps; hills with small pine cards; snow ground with painted footprint dabs and dash flecks. 3D props carry thick dark plum outlines (#2d1724, 22-32 px on the bell post at f1600 in close-up; 10 px on the mound at f1720). Surface patch Laplacian 0-25,361 (high values come from fence and tree texture; sky patches 0). In-world lettering in serif: "S. HOLT 1849 - 1894" sign, "$1.25" price tag on the shovel, "CAST STEEL" on the blade, graves "MARY ELLEN BELOVED" and "J. DOYLE Shot 1891 R.I.P.", IOU slips "I.O.U. $40".
7. CAPTIONS: "when it" 1578-1584 (VO "when" 1577, +1); "finally" 1585-1599 (1585, 0); "stops." 1600-1615 (1598, +2); "You" 1616-1620 (1617, -1); "see," 1621-1630 (1619, +2); "with" 1631-1637 (1631, 0); "him in" 1638-1644 (1636, +2); "the ground," 1645-1663 (1643, +2); "every debt" 1664-1684 (1665, -1); "got" 1685-1691 (1685, 0); "buried" 1692-1703 (1691, +1); "right" 1704-1711 (1706, -2); "along" 1712-1719 (1711, +1); "with" 1720-1726 (1720, 0); "him." 1727-1731 (1725, +2); "And the" 1732-1738 (1733, -1); "house" 1739-1751 (1738, +1); "was all" 1752-1768 (1753, -1); "hers." 1769-1785 (1768, +1, holds to the last frame).
8. SOUND [picture only]: 1577 ambience change interior→exterior; ~1590 snow sifting off the roof; 1625-1640 bird flight and wing flaps, landing 1639; 1675 paper rustle; 1685-1687 papers land; 1684-1685 shovel swing whoosh; 1689-1690 shovel bites snow (crunch); 1695 throw and 1698 clods land / mound thump; 1722-1723 and 1730-1731 tamp thuds; 1745-1747 shovel planted; 1770 smug-smile payoff sting.
9. CHANGES: camera 7 (1577 drift, 1589 A start, 1642 stop, 1643 B start, 1708 hold, 1711 C start, 1780 hold/1783 drift); character pose 11 (1675, 1679/80, 1683, 1685, 1690, 1695, 1699, 1720, 1723/1727/1731 strokes, 1739, 1747); face 10; prop/FX 6 (snow flecks, bird, papers, clods, mound, smoke); text 19.

---

## Character design sheet: widow (first seen f1429; measured f1770 MS day, f1455 CU night, f1490 MS night)
- Head: round, slightly wider than tall. Fill width H = **267 px** at f1770 (row 1000, fill 478-744), outer 305 px. Head aspect (fill h/w) ≈ **0.93** [±0.05; the top is hidden by hair]. Fill **#fdecd2** in day; it takes the scene tint at night (#e1b1e5 / #c1b3fe). CU f1455: H ≈ 648 px (60 % W).
- Outline: monoline, warm dark plum-brown **#2d1a1e** (day) / **#24102c** (night). f1770: left 13-18 px, right 15-20 px, chin 21 px (5-8 % H, thicker on the bottom and right). f1660 (H≈212): left 11-12, right 17-19. f1490 night MS (H≈285): 7-8 px (2.6 %). f1455 CU: 13-15 px (2.2 %). f1431 wide (H≈224): 4 px. The day outlines are thicker than m.6's medium range [uncertain: the m.6 caveat about hair and shading applies; the right side may include shading].
- Hair: dark band cap (#1e1031 night; stripes in grey-violet #94817b day) with 4-5 lighter stroke lines, side-swept over the screen-right of the forehead, a round bun on top with a gold hairpin line. No visible ears.
- Eyes (f1455): dark ovals with a straight upper lid line ("half-lid"), height 47-64 px = **7-10 % H**, spacing centre-to-centre 152 px = **23.5 % H**, eye centre at ~47 % of head height above the chin. No highlight. Brows: thick short arcs, about 1 eye-width above. Nose: none. Mouth: a small dark dash/lens (62×26 px = 10 % H wide); shapes seen are closed dash, slight frown/purse, and smug curve smile (1770+). Neck: none (the head sits on the collar).
- Torso / dress (f1770): bodice from the chin (1123) to the waist line (~1340) = **0.81 H** tall, ~190 px = **0.71 H** wide, rounded shoulders; buttons are 5 dark dots down the front; an orange oval brooch at the collar; vertical pinstripe lines (2-3 px lighter). Skirt is a straight floor-length tube from the waist to the hem (1745) = 1.52 H, width 225 px = 0.84 H, with a lighter rim line on the left edge. Colours: dress #6d1c47 (lit) / #4f1434 (shade); night #431c53.
- Arms: **curved noodle**, a dark line 12-14 px (≈5 % H) running down the body side and curving to the hand. No elbow angle in any frame.
- Hand: dark ring/loop wrapping the shovel handle, ~37 px = **14 % H**; no fingers in any frame.
- Legs / feet: **hidden** (floor-length dress); no feet visible.
- Total height (top of head under the hair to the hem): 848→1745 = **3.36 H**.
- Shading: flat fill plus a soft gradient tint (lighter top-left, warm pink lower face at night) and a light rim line on the dress edge. No cel band on the face. A contact shadow under the skirt on the snow (soft lavender ellipse) [visible f1770].
- In the 3D set: a flat card facing the camera (never turns in this range). It takes the scene tint strongly (lavender at night, cream at dawn). No DOF blur on her in S4; in S1/S2 she is sharp while the BG is blurred.
- Costume cue: bun with hairpin, high-collar Victorian dress with brooch (widow).

## Counts summary (f1429-1785)
- Shots touched 5 (S0 partial; S1-S4 complete). Joins 4 (4 dissolves, of which 1 match dissolve), median 9 f. In-shot relight 1.
- Camera moves logged 9 (S0 drift, S1 push, S2 tilt, S3 push, S4 A/B/C plus 2 drifts: 1577-1588 in-dissolve drift and D 1783-1785). Camera hold frames 7 of 357; longest hold 3 f.
- Characters 1. Actions 9 rows (3 rocking, drop, dig, throw, lean, tamp, lift) plus 6 holds.
- Face events 26 (JSON rows); blinks 6 (1477, 1493, 1663, 1696, 1733, 1769); expressions seen 6 (neutral half-lid, eyes closed drowsy, one-eye-open, asleep "= =", pursed neutral, smug smile).
- Assets 8. Caption events 33 (31 complete: dwell mean 10.6 f, median 8, range 5-21; offset caption-on minus VO word frame median +1 f, mean +0.6, range -2..+2).
- Visual changes: camera 11, character pose 17, face 26, prop/FX 9, text 33. Longest run with only the caption changing: 3 f (1708-1710 and 1780-1782).

## NEW vs master guide
1. **Body motion carries the story rhythm**: the rocking-chair cycle mirrors the bell in the narration. Fast 11-f rock (0.30 H, ~8°) on "ring fast," then a 27-f rock (0.18 H, ~3.6°) on "then slow," then one slow lean (f1478-1536). Not in a/c/m.
2. **Blinks have in-betweens**: 3-f blinks drawn half, closed, half (f1663-1665, f1696-1698). Guide c says "hard swaps, no in-betweens". Other blinks are 2 f closed (f1477-1478, f1493-1494).
3. **Camera moves start exactly on word onsets**: B on "the" f1643 (0 f), C on "along" f1711 (0 f), the relight on "sunrise" f1556 (0 f), J4 on "when" f1577 (0 f). Move A peaks on "You see," (f1617-1624).
4. Push-ins in the night shots are **linear** (S1 ×1.138/24 f; S3 ×1.073/31 f). The big exterior moves are eased: A ease-in-out, B ease-out with a fast 17-f rise and a 46-f decay, C ease-in-out.
5. The guide's "#10 f1586-1785 one-take with 5 eased moves": I measure 3 eased moves (A, B, C) + 2 drifts and three short holds (1 f, 3 f, 3 f).
6. Day-scene head outlines measure 11-20 px (4-7 % H) at H 212-267, against 7-8 px (2.6 %) on the same character at night: above m.6's medium 7-12 px [uncertain].
7. Hands are a dark ring 14 % H (m.2 says mittens 7-13 %); arms are curved noodles with no elbow at all; legs are hidden by a floor-length dress (total height 3.36 H). Bodice 0.81 H agrees with m.2.
8. Relight ramp 18 f at 3-97 % (f1558-1575) **confirms** guide b "#10 f1558-1576 (in-shot ramp 18 f)". The head→bell match dissolve f1577-1586 (10 f) **confirms** guide b's f1578-1585.
9. Prop physics: papers fall with g ≈ 4.4 screen-heights/s² (R² 0.997). Flat 2D clod burst 4 f and mound pop 0→max in 5 f: stepped flat FX like m.5, here as an action payoff.
10. Shovel tamping is a **tween** (a rigid prop sliding along its axis, 2 strokes, period 7-8 f, 0.25 H); dig and throw are **redraws**.
11. A camA caveat for builders: a big rocking character makes the global tracker report a fake ±8° camera roll (S2). The BG-template track shows no roll.
12. Caption timing here: caption-on is a median +1 f AFTER the tsv word time (range -2..+2). Guide d says 0-3 f before [this may be a tsv timing bias].
13. Night grade luma 0.23-0.30 (below the v1.0 floor; fits m.4's dark-scene rule, face p98 0.84). Dawn exterior 0.62-0.71, sat 0.29-0.41.
14. Payoff: the smug-smile swap lands +2 f after the last word "hers." and is then held 15 f to the end. The video ends 0.57 s after the last word starts.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 7-10 f (median 9), always during camera motion. Evidence: J1-J4.
2. match_dissolve_bridge_offset ≤ 5 % W (head→bell). Evidence: f1577-1586.
3. relight_ramp = 18 f (3-97 %), S-curve, luma ×1.9, R-B +116, started on the time word. Evidence: f1556-1576.
4. night_push = linear, 0.25-0.55 % scale/f. Evidence: S1, S3.
5. reveal_pullout = ease-in-out, 53 f, near-prop scale ×0.36 in 32 f, truck 29 % W. Evidence: f1589-1641.
6. push_tilt_down = ease-out (17-f rise, 46-f decay), ×1.61. Evidence: f1643-1707.
7. move_start_on_word_offset = 0 f. Evidence: f1643, f1711, f1556, f1577.
8. camera_max_hold = 3 f inside a 7 s take. Evidence: S4.
9. rock_cycle_fast = 11 f, amplitude 0.30 H / ~8°, ease-in-out per half; rock_cycle_slow = 27 f (18 fwd linear + 9 back eased). Evidence: f1478-1519.
10. blink = 3 f (half, closed, half) or 2 f closed; about 1 per 1.3-2.3 s here. Evidence: f1663, f1696, f1477, f1493.
11. face_hold_in_CU ≥ 26 f with no swap. Evidence: f1442-1467.
12. tamp_stroke_period = 7-8 f, 0.25 H, tween. Evidence: f1720-1735.
13. paper_fall_g = 4.4 screen-heights/s². Evidence: f1679-1684.
14. FX_scale_pop = 5 f to full, no overshoot; particle_burst = 4 f, 8-10 flat circles. Evidence: f1695-1700.
15. outline_px_head_day_MS = 11-20 px @1080 (H 212-267) [uncertain]; night_MS 7-8 px. Evidence: f1660, f1770, f1490.
16. hand = dark ring 14 % H; arm = noodle line ≈5 % H, no elbow; dress-tube total height 3.36 H; bodice 0.81 H × 0.71 H. Evidence: f1770.
17. caption dwell mean 10.6 f (median 8, range 5-21); caption-on = VO word +1 f (median); one word per caption except 6 two-word captions. Evidence: 31 complete captions.
18. end_after_last_word = 17 f (0.57 s), payoff expression +2 f after the last word. Evidence: f1768-1785.

## Open [uncertain] items
- S0 shot start (before the range) and the type of the S0 tail move.
- S2 camera tilt speed is only just over the 0.05 %W/f threshold, so a hold share of 0 may become partly "still" in another measure.
- S4 FG:BG parallax ratio: the far-feature track failed. Depth layers 3 (+ sky) by eye.
- Light shaft sweep speed (S1) and the snow-fleck and smoke particle counts and speeds.
- Lift-shovel motion type (tween vs redraw); in-betweens of the f1733 blink.
- Day outline thickness: possible shading or hair contamination (m.6 caveat).
- Paper fall y samples were read by eye on a gridded crop (±10 px).
- Caption offset sign may reflect tsv word-time bias.

## Vocabulary groups (one line per shot)
- S0: T/LM same as captions spec (heavy rounded sans, white, black stroke, baseline 1377 = 71.7 % H, x-height 42 px, ascender 56 px, hard swap) · C night blue-violet + warm stove accent · S monoline dark outlines, painted wallpaper · CL widow lower-left third, window upper right · DL cool window key, warm stove fill, volumetric shaft, FG blur · CM drift tail · MD hold · CH widow neutral · IA 3D room, painted wallpaper · AV none · EXTRA none.
- S1: T/LM same · C lavender skin #e1b1e5, cool BG · S outline 13-15 px CU · CL head 60 % W centred, eyes at 47 % head height · DL light band sweep, BG blur Laplacian 1-2 · CM linear push ×1.138 · MD face hold 26 f · CH half-lid, no swaps · IA window with lamp post · AV caption swaps on words · EXTRA moving light shaft as the only motion on the face.
- S2: T/LM same · C same palette, complementary orange/blue · S chair outline · CL MS centred, look-room left · DL stove glow left, window right · CM linear tilt 4.2 % W · MD tween rock cycles 11 f / 27 f, ease-in-out halves · CH blinks 2 f, one-eye-open, asleep "= =" · IA rocking chair, teapot table, braided rug · AV rock rhythm = narration rhythm · EXTRA camA fake roll.
- S3: T/LM same · C night→dawn grade ramp 18 f · S thin plank lines · CL high-angle wide, the widow small at the centre · DL dawn warm light from the window · CM linear push ×1.073 · MD hold 31 f · CH asleep · IA stove, shovel by the door (setup prop) · AV relight on "sunrise" · EXTRA none.
- S4: T/LM same, plus in-world serif signs, tags and graves · C dawn sky gradient blue→pink→peach, maroon/teal houses, gold bell · S thick plum outlines on props, faceted low-poly snow · CL bell centre → widow right third → final wide with house, graves and bell · DL soft dawn key, contact shadow · CM pull-out + truck, push + tilt, pull-out + pan + tilt, eased, starting on words · MD redraw dig/throw, tween tamp, clod burst, scale pop, bird ease-out landing · CH blink in-betweens, smug smile payoff · IA IOU slips, price tag, epitaphs · AV moves on word onsets, smile on the last word · EXTRA ends 0.57 s after the last word.
