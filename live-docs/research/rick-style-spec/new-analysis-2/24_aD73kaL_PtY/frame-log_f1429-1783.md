# Frame log v3: #24 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views), frames 1429-1783

- Video: 1080x1920, 30 fps, 1783 frames. Range: f1429-f1783 (t 47.60-59.40 s), 355 frames, the last 355 frames of the video.
- **All 355 frames viewed** on the every-frame contact sheets (each frame seen once at sheet size). Fast motion and boundaries were also checked on single frames and strips.
- Sheets opened, in order: sheet_f1393-1416 (context before), f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584, f1585-1608, f1609-1632, f1633-1656, f1657-1680, f1681-1704, f1705-1728, f1729-1752, f1753-1776, f1777-1783. That is 17 sheets. No sheet exists after this one because the video ends at f1783.
- Single frames and strips opened (/root/work/zoom/):
  - join strips: 24_j1472 (f1470-1477), 24_j1552 (f1550-1555), 24_j1638 (f1636-1641), 24_j1754 (f1752-1757)
  - 24_s13cmp (f1474, 1500, 1525, 1551, 1640, 1694, 1719, 1745)
  - 24_reveal (f1740-1747, windshield crop)
  - 24_face1 (f1584-1591, face crop)
  - 24_eyes (f1616-1633)
  - 24_s2early (f1553-1586, every 3rd frame)
  - 24_s2face (f1553-1557, 1560, 1566, 1572)
  - 24_c1560, 24_c1605 (full-res character crops)
  - 24_hands1660, 24_hands1500, 24_hands1710, 24_hands_end (f1742-1754)
  - 24_crash (f1756-1780)
  - 24_aerial (f1429, 1450, 1473)
- Pixel work: python PIL/numpy/cv2 on frames-1080, using luma profiles, hex samples, colour masks, centroid tracks, k-means palettes and per-frame luma.
- Camera: /root/work/24_aD73kaL_PtY/camA.csv, with totals, moving/still counts (threshold 0.05) and ease template fits computed per segment.
- Narration word times come from transcripts/txt/24_aD73kaL_PtY.words.tsv.
- **rea-video VIDEO.md: /root/work/out/24_aD73kaL_PtY/ does not exist.** I could not compare with its shot boundaries, and I did not run the rea-video tiles command because PIL strips covered the same need.
- Definitions used: definitions_v3_2026-11-20.md, including amendment v3.1 (moving threshold 0.05, ease by template fit).

## Shot table

| shot | first f | last f | dur f / s | in | out | content |
|---|---|---|---|---|---|---|
| S0 (partial) | before 1393 (not in range) | 1473 | 45 f in range (1429-1473) | n/a | hard cut 1473/1474 | high chase cam behind the car on a wet night road. A lone tree sits on the horizon with a lighthouse-like beam. |
| S1 | 1474 | 1552 | 79 f / 2.63 s | hard cut | hard cut 1552/1553 | driver POV in the car. The flashing marquee sign "DON'T HIT THIS TREE" on the tree comes closer. Driver hands on the wheel. |
| S2 | 1553 | 1638 | 86 f / 2.87 s | hard cut | hard cut 1638/1639 | exterior medium shot through the windshield: Sheriff in a police SUV. Push-in to close-up, then the eyes hypnotize and the world relights dark. |
| S3 | 1639 | 1741 | 103 f / 3.43 s | hard cut | FG wipe (wiper) 1742-1745 | driver POV (lower, closer). Both hands on the wheel. The car steers toward the sign. |
| S4 | 1742 (first wipe frame; first clean frame 1746) | 1754 | 13 f / 0.43 s | FG wipe by wiper blade, 4 f | hard cut 1754/1755 | same dashboard. Outside, the tree is gone and the scene is cool blue: the sign stands by a stump. Crash approach. |
| S5 (complete; video end) | 1755 | 1783 | 29 f / 0.97 s | hard cut | end of video | side wide: the sheriff SUV mounts the stump next to the sign, bounces, and a hubcap rolls away. |

### Joins in range
| join | first blended f | len f | type | bridge | auto | verdict |
|---|---|---|---|---|---|---|
| S0>S1 | 1474 (cut between 1473 and 1474) | 0 | hard cut | none (bright sign/tree at upper right in both) | auto 1472 len 4 | position CONFIRMED, length REJECTED: 0 blended frames. f1473 is clean S0; the "ghost" on the road there is the headlight pool. |
| S1>S2 | 1553 | 0 | hard cut | windshield to windshield (we look out of one car, then into another) | auto 1552 len 2 | CONFIRMED as a cut |
| S2>S3 | 1639 | 0 | hard cut | none | auto 1638 len 2 | CONFIRMED as a cut |
| S3>S4 | 1742 | 4 (1742-1745) | FG wipe, windshield region only | **wiper blade**: its leading edge separates the old tree world from the new stump world. The dashboard below is continuous and camera-locked. | not detected | ADDED |
| S4>S5 | 1755 | 0 | hard cut | sign at left in both | auto 1754 len 16 | position CONFIRMED, length REJECTED: f1754 is clean S4 and f1755 is clean S5 |

Rejected candidates:
- auto 1590 (len 10): in-shot relight (the world goes dark f1582-1598) plus face swaps. Not a join.
- auto 1413 (len 16, ends f1428, just before the range): sheets f1393-1428 show one continuous aerial shot. The "blend" is the lighthouse beam brightening on the horizon (f1405-1428). Rejected.

Alternative reading of S3>S4: it can be read as an in-shot reveal, because the camera (car) is continuous. I log it as a join because the world beyond the glass is a new setup with a new grade, a new angle and the tree removed.

---
## S0 (f1429-1473 in range; partial)
0. **Timing:** started before f1393. In range 1429-1473 (45 f). Out: hard cut at 1474 on the VO word "especially" (word frame 1474, offset 0 f).

1. **Camera and tracking**
   - Tracking shot (object-follow) from high behind the car. The car is locked in frame.
     - Tail-light centre x = 599, 597, 602, 601, 600 px at f1429/1440/1450/1460/1473.
     - Car width stays 155 px.
     - Car y drifts 1504 > 1588 px (+84 px over 44 f, 1.9 px/f), measured with a red-light mask on frames-1080.
   - The whole scene (horizon, tree, car) slides down together, so the camera makes a slow tilt-up of about 4.4 % H over the shot. It is linear: 1504/1526/1545/1564/1588 at 11-12 f intervals gives about 20 px every 10 f, an even step.
   - The tree grows from about 125 px to about 175 px wide (f1429 vs f1473, strip 24_aerial): the car and camera dolly forward at constant speed.
   - camA reports scale 0.935 and ty +15.8 % W in total. I reject this as a camera measure: it locks on rain and road streaks. By eye, the camera follows the car with no zoom.
   - Hold frames 0, moving 45 (camA: all 45 >= 0.05).
   - Parallax: a forward truck. The road dashes stream past while the tree and horizon are nearly static. Ratio n/a under definition 6, because no pan was measured.
   - Camera height high (about 3-4 car lengths up), lens about 35 mm feel. Heavy haze: the far road dissolves into grey. No DOF blur on the car.

2. **Characters:** none visible (only the car).

3. **Actions:** none. Holds: n/a.

4. **Face log:** n/a.

5. **Asset physics**
   - (a) Lighthouse beam from the tree: a sweeping light (rigid rotate).
     - It points at the camera with a flare at f1428-1430 (beam peak on "sticks", word frame 1429, offset 0 f).
     - It sweeps to the right over f1431-1434, then lies as a thin horizontal band across the horizon from f1435 to f1473, re-intensifying at f1470-1473.
     - Only one pass is in range, so the loop length is [uncertain].
   - (b) Car: drive/ride at constant speed, locked in frame.
   - (c) Rain: stream of fine diagonal white streaks over the whole frame, every frame.
   - (d) Red tail-light reflections smear on the wet road.

6. **Graphic style**
   - True 3D road, verges and fence posts. The sky is painted: flat dark navy cloud cards with soft edges (#393541 to #5b5f6e).
   - No set-edge lines. Small painted marks are absent; the asphalt is a CG wet texture.
   - Palette at f1450: #4a4f5e 40 %, #393541 34 %, #5b5f6e 19 %, #8e878b 4 %, #ece9e1.
   - Luma 0.31, sat 0.22, p2 0.173, p98 0.584. The p98 is below guide rule 14's 0.84: a dark, foggy storm grade.
   - Lighting: point light at the tree, headlight pool on the road, red tail-light bloom.
   - Haze very strong. Depth layers: car and road FG, tree and horizon MG, cloud cards BG (3).
   - In-world lettering: none. FX: beam flare (bloom). No vignette.

7. **Captions:** see the caption table below.

8. **Picture events:** f1429 beam flare/sweep (whoosh or light hum) [picture only]. Rain and driving ambience continuous.

9. **Visual-change log**
   - f1429 beam at the camera, f1431 beam sweeps, f1435 beam settles, f1470 beam re-brightens (4 FX events).
   - Text changes at f1439, 1443, 1450, 1470.
   - The camera moves continuously.
   - Longest run with no event except the caption: f1436-1469 (34 f; only the camera drift continues).

---
## S1 (f1474-1552, 79 f, 2.63 s)
0. **Timing:** in: hard cut f1474. Out: hard cut f1552/1553.

1. **Camera and tracking**
   - In-car POV. The camera is locked to the car body: the dashboard, wheel and hands do not move. Lower-half frame diff stays at noise level, about 1-2 grey levels, f1474-1552.
   - Through the windshield the world approaches: a forward dolly at constant speed. The car is the camera.
     - camA scale per frame 1.0052 / 1.0080 / 1.0083 (start / mid / end) over 1475-1552, total 1.80x.
     - Pan +9.2 % W, tilt +8.4 % W in total (the world drifts right and down as the car passes the sign on the right).
     - Ease template fit: linear (rms 0.021).
     - The sign grows from about 14 % W to about 28 % W wide (f1474 vs f1551) and moves from x 57 % to 76 % W.
   - Hold frames 0 for the world. The FG cockpit is locked for all 79 f.
   - Parallax: FG cockpit 0 %W/f vs world (sign) about 0.12 %W/f lateral plus scale. Under def. 6, n/a (no pan).
   - Lens about 24-28 mm feel, eye height of a seated driver. DOF: everything sharp. Heavy rain haze on the road.

2. **Characters**
   - **C1 "POV driver" (hands only)**: one mitten hand at about 9 o'clock on the wheel, and one straight arm across to the right edge.
   - Full design sheet below (measured in S3).

3. **Actions:** none. **Hold C1 hands 1474-1552 (79 f)**, nothing changes in them.

4. **Face log:** n/a.

5. **Asset physics**
   - (a) Marquee sign chase-bulbs: loop cycle.
     - The sign's glow ramps up f1497-1540. Dash-top luma (540 px frame, y470-560) goes 74 > 102 (f1496-1503) > 125 (f1528) > 144 (f1540).
     - This is a warm in-shot relight of the cockpit by the sign.
     - Small stepped flicker of the cockpit luma about every 8-11 f (f1489, 1497, 1508, 1521, 1529, 1540, 1549) [loop length uncertain].
   - (b) Wiper: swing, f1535-1548, 14 f. It rises from rest at f1535, is near vertical at f1540-1541, and is back at rest by f1548 (about 7 f each way, about 90 degrees, about 13 deg/f [uncertain angle]). Ease: slow at both ends by eye.
   - (c) Rain: stream on the glass and in the air.
   - (d) Rear-view mirror and dash props: static.

6. **Graphic style**
   - True 3D interior: modelled dash, gauges, vents and a yellow-black hazard strip on the passenger dash (#e0b02a-ish).
   - Exterior: true 3D tree with leaf cards, grass verge, fence.
   - No set-edge lines.
   - Palette at f1513: #1d1c1f 46 %, #5e616b 18 %, #3e3b39 18 %, #9d9089 11 %, #d6c8b9 4 %. Luma 0.27, sat 0.18, p2 0.082, p98 0.839.
   - Light: sign glow (warm) key from front right, cool fog ambient. Bloom on the bulbs.
   - In-world lettering on the sign: "DON'T HIT THIS TREE", in red slab/western display capitals on a cream panel inside a red C-shaped marquee with bulbs and an arrow pointing down at the trunk. It is the fact-carrying prop.
   - Gauge numerals are readable. Vignette: dark cockpit frame (natural).

7. **Captions:** table below.

8. **Picture events:**
   - f1474 cut into the car: interior rain-on-roof ambience [picture only].
   - f1497 sign lights surge [picture only].
   - f1535-1548 wiper sweep (thunk at the top f1541, return f1548) [picture only].

9. **Visual-change log**
   - Camera: one continuous dolly (1).
   - FX: f1497 sign surge, f1535 wiper.
   - Text: 7 changes.
   - Character pose: 0.
   - Longest run with nothing but caption and steady dolly: f1474-1496 (23 f).

---
## S2 (f1553-1638, 86 f, 2.87 s)
0. **Timing:** in: hard cut f1553 ("So" VO word f1552, so the cut is +1 f). Out: hard cut f1638/1639 on "And" (VO word f1639, 0 f).

1. **Camera and tracking**
   - **Push-in f1554-1590 (37 f)**, scale 1.75x in total. Pan -0.35 % W, tilt -3.3 % W.
   - Per-frame scale: start 1.0012, mid (f1572) 1.0217, end 1.0004. Peak at f1578 (p 0.65).
   - Template fit: ease-in (rms 0.113); ease-in-out is close at 0.137. By eye it reads as an ease-in that lands on "lock" (VO f1588) and stops on f1590, with a short 2-f tail. **The push arrives exactly on "lock".**
   - The head grows from H about 338 px (31 % W, f1560) to about 585 px (54 % W, f1605): MS to CU.
   - **Fixed-camera hold f1591-1638 (48 f, 1.60 s)**: camA 0.01-0.04 % W/f. A blip at f1619-1623 is the eyelid animation, not the camera.
   - Hold frames 37, moving 49 (camA; includes the 1-f cut frame).
   - Parallax: the car body and windshield are FG, the light bar, cab interior and background trees farther away. During a push this is n/a under def. 6.
   - Lens about 50 mm feel at eye level, outside the car. No DOF. Rain on the glass.

2. **Characters:** **C2 "Sheriff"**, first seen f1553. Full design sheet below.

3. **Actions:** no body action. **Hold C2 body f1553-1638 (86 f)**. Head and torso do not change pose: the head only scales with the push (strips 24_s2early, 24_s2face). In the hold, the face changes (f1587, 1588, 1589, 1590, 1619-1629) and the lighting changes.

4. **Face log (C2)**
   - f1553 stern/skeptical: half-lid oval eyes, thick flat brow bars, right brow slightly raised. Held 34 f.
   - **f1587 wide dot eyes, brows gone (startle).** The swap happens while the wiper blade crosses the face (blade over the face f1585-1588), so the wiper hides the swap.
   - f1588 huge ring eyes: white with a thick black ring and small dot pupils.
   - f1589 ring eyes with a faint red marquee-arrow reflection (dissolving in).
   - **f1590 hypnotized: ring eyes holding the red dotted marquee-arrow reflection of the sign**, held f1590-1618 (29 f).
   - f1619-1621 lids lower (partial).
   - f1622-1627 heavy-lidded hypnotized (6 f).
   - f1628 lids half.
   - f1629 back to the open hypnotized eyes, to f1638.
   - Swaps: 7 in 86 f (2.4 per s while active). The reflection fade takes 2 f (f1589-1590). The lid droop is a 3-f close, 6-f hold and 2-f open (f1619-1629).
   - Blinks: none. Lip-sync: none; the mouth is hidden under the mustache and the narrator is not lip-synced.
   - Eye direction: straight at the camera the whole time.

5. **Asset physics**
   - (a) **In-shot relight f1582-1598**: whole-frame luma 0.362 (f1566) > 0.317 (f1582) > 0.246 (f1590) > 0.172 (f1597), flat after. The face region stays bright: luma 0.67 > 0.78, p98 0.86-0.89 throughout. The world goes dark and the face stays lit, the "trance" cue.
   - (b) Wiper on the sheriff's windshield: swing, f1575-1589 (15 f). It enters at the bottom left at f1575, crosses the face at f1576-1588 and exits at f1589. Linear-looking.
   - (c) Police light bar (red, blue, white): static colours, no flash seen [uncertain].
   - (d) Pine air-freshener: static. Rain streaks on the glass.

6. **Graphic style**
   - True 3D car (white body, chrome trim, light bar) with a 3D cab interior (seat grille).
   - A flat 2D character card inside, taking a warm orange interior tint.
   - Palette at f1600: #141213 51 %, #271f19 27 %, #473020 11 %, #f0cc9d 7 %, #9b6739 2 %. Luma 0.17, sat 0.28, p2 0.047, p98 0.867. f1566 before the relight: luma 0.36.
   - Key: warm light from below/front on the face. Cool night outside.
   - No set lines. Air-freshener lettering is too small to read.
   - Glass reflections soften the background. Vignette: produced by the relight.

7. **Captions:** table below.

8. **Picture events:**
   - f1553 cut to exterior (rain on the car body).
   - f1575-1589 wiper pass.
   - f1587-1590 eyes snap to hypnosis (cartoon "boing"/zap) [picture only].
   - f1582-1598 world darkens (drone/swell) [picture only].
   - f1619-1629 drowsy lids [picture only].

9. **Visual-change log**
   - Camera: start f1554, stop f1590 (2).
   - Face swaps: 7.
   - FX/prop: wiper f1575, relight f1582.
   - Text: 8.
   - Pose: 0.
   - Longest run with nothing but the caption: **f1591-1618 (28 f)**: camera still, face held, light flat after f1598, so in practice f1599-1618 (20 f).

---
## S3 (f1639-1741, 103 f, 3.43 s)
0. **Timing:** in: hard cut f1639 on "And". Out: wiper FG wipe f1742-1745 (first blend on "when", VO f1744, so the wipe starts 2 f before the word).

1. **Camera and tracking**
   - In-car POV, a new setup: lower and closer to the wheel than S1. Both hands are visible. The cockpit is locked.
   - World moves:
     - (i) f1640-1694 slow forward approach, scale 1.098 total, about 0.002/f, linear (rms 0.054).
     - (ii) **pan (car yaw toward the sign) f1695-1718**: world tx -25.2 % W, ty +3.9 % W, scale 1.13. Speeds 0.67 / 1.33 / 0.55 % W/f (start/mid/end). Ease-in-out (rms 0.072, p 0.56). The plateau f1704-1712 runs at about 1.3 % W/f.
     - (iii) f1719-1741 slow approach, scale about 1.06, the sign centred.
   - **Follows the steering**: the world pan begins 6 f after the hands start turning (hands f1689, big pan f1695) and ends 1 f after the hands finish returning (f1720 vs f1719). The pan lag on onset is 6 f.
   - Hold frames about 4 (camA < 0.05), moving about 99. Cockpit FG: 103/103 held.
   - Parallax: in the pan, cockpit FG 0 vs world about 1.3 % W/f. Inside the world, layer ratios not measured [uncertain].
   - Lens about 24 mm feel. Rain haze.

2. **Characters:** C1 "POV driver" hands (same as S1). Measured on f1660.

3. **Action table (C1)**
   - **Steer-left (class other: steer), f1689-1704**, tween.
     - Travel 15 f; anticipation 0, overshoot 0, settle 0. The wheel and both rigid arms rotate together.
     - Left-hand centroid (frames-540 x2) moves (147,1263) > (217,1211): +70 px x, -52 px y.
     - Per-frame x steps: 3, 3, 5 early; 6-7 mid; 2, 1 at the end, so ease-out.
     - The right hand moves down the rim: y 1275 > 1351, then x 922 > 880.
     - Wheel rotation about 20 degrees [uncertain; eyeballed from the spoke tilt at f1711].
   - Hold f1704-1712 (9 f).
   - **Steer-back f1713-1721**, tween. Travel 8 f. Left-hand x steps -1, -8, -14, -15, -10, -8, -9, -5: ease-in-out, faster than the turn.
   - No elbow, finger or hand redraw: the hands are rigid mittens fixed to the rim.
   - Holds: **C1 f1639-1688 (50 f)**; f1704-1712 (9 f); **f1721-1741 (21 f)**. In the holds only the light changes.

4. **Face log:** n/a.

5. **Asset physics**
   - (a) Wiper swing f1654-1668 (15 f; up f1654-1660, down f1661-1668).
   - (b) Steering wheel: rigid rotate with the hands (above).
   - (c) Sign bulbs: loop; glow constant.
   - (d) Rain.
   - (e) Gauges: static needles until f1744.

6. **Graphic style:** as S1. Palette at f1690: #171619 39 %, #454349 26 %, #2c2726 22 %, #817065 9 %, #e6c197 2 %. Luma 0.20, sat 0.18, p2 0.078, p98 0.702. The cockpit is tinted warm amber by the sign.

7. **Captions:** table below.

8. **Picture events:**
   - f1639 cut to interior.
   - f1654-1668 wiper.
   - f1689-1720 steering turn and tyre swerve (VO "slowly turn the wheel": "turn" VO f1699, action 10 f earlier) [picture only].

9. **Visual-change log**
   - Camera: approach, pan start f1695, pan end f1718 (3).
   - Pose: 2 actions.
   - FX: wiper.
   - Text: 9.
   - Longest still run: f1721-1741 (21 f; caption changes only, slow approach).

---
## S4 (f1742-1754, 13 f; clean from f1746)
0. **Timing:** in: FG wipe f1742-1745 (4 f). The wiper's leading edge sweeps left to right and up; behind it the tree and warm glow are replaced by a cool blue night scene with the sign tilted next to a stump (24_reveal). Out: hard cut f1754/1755 (VO "just" f1753, so +2 f).

1. **Camera and tracking**
   - Cockpit locked (lower-half diff about 0.5-2.8 grey levels).
   - World: **crash approach f1746-1754 (9 f)**, scale 2.13x, tilt +26 % W.
   - Per-frame scale accelerates: 1.068 / 1.094 / 1.154 (start/mid/end). Template fit linear (rms 0.064), but the per-frame values rise, so it reads as an ease-in.
   - It ends in the cut with no settle. The sign grows from about 30 % W to over 70 % W and fills the windshield.
   - Moving 9, hold 0 (camA misreads f1752, a tracker drop; it is not a duplicate frame, diff 16.4).

2. **Characters:** C1 hands (same as S1). Hold f1742-1754 (13 f). Only the light changes: the warm-to-cool relight f1744-1746.

3. **Actions:** none.

4. **Face log:** n/a.

5. **Asset physics**
   - (a) Wiper: swing up f1741-1745, then down across the sign f1749-1754.
   - (b) **Speedometer and tach needles rise from f1745** (rigid rotate). The tach needle goes from about 9 o'clock to about 1 o'clock by f1754, so the car accelerates (12 o'clock reading on the sheet at f1747).
   - (c) Grade flip in the windshield: top-region RGB (0.30, 0.26, 0.24) at f1742 > (0.26, 0.27, 0.33) at f1746.
   - (d) The stump and sign light up white in the headlights.

6. **Graphic style**
   - Cool palette at f1750: #1b1a1d 48 %, #343541 19 %, #4e4b5b 17 %, #7f7c7d 8 %, #b6ae9a 6 %. Luma 0.23, sat 0.19, p2 0.082, p98 0.725.
   - The sign is now unlit cream and red (#9d2239), tilted about 20 degrees.
   - Painted flat cloud cards are back in the sky. A shrub at right.

7. **Captions:** "when", "it's", "just a" (table).

8. **Picture events:**
   - f1742-1745 wiper reveal and mood flip (stinger) [picture only].
   - f1745-1754 engine rev or acceleration (needles) [picture only].
   - f1746-1754 rush toward the sign (whoosh into the cut) [picture only].

9. **Visual-change log:** FX 3 (wipe, needles, relight); camera 1; text 2.

---
## S5 (f1755-1783, 29 f, 0.97 s, end of video)
0. **Timing:** in: hard cut f1755. Out: video end (f1783 is the last frame; the last VO word "stump" is at f1762, so the video ends 22 f = 0.73 s after it, matching guide rule 19).

1. **Camera and tracking**
   - Side-on wide, eye level near the ground, a long-lens feel (flat ground plane, about 50-70 mm).
   - Small follow pan f1756-1763 (8 f): tx +1.11 % W total, speeds 0.21 / 0.22 / 0.14. Template fit linear (rms 0.033); by eye it decelerates.
   - Then **hold f1764-1783 (20 f)**, with a possible 1-frame jolt at f1773 (ty -0.40 % W then +0.17) exactly when the car lands [uncertain: the car covers much of the frame].
   - Hold 11 still frames by camA (17 moving, mostly at the start).
   - Depth layers: grass FG strip (bottom), road, verge with sign/stump/car (MG), painted cloud card sky (BG). That makes 3-4 layers.

2. **Characters:** C2 Sheriff tiny in the driver window (head about 4 % W [uncertain]), same as C2.

3. **Actions:** C2 rides with the car: no own body action visible [uncertain at this size]. Hold f1755-1783.

4. **Face log:** not readable at this size.

5. **Asset physics**
   - (a) **SUV: drive/ride then stop, bounce.**
     - It enters from the right at f1755. The front bumper is at about x 950 px at f1755, about 640 at f1756 and about 390 at f1759, so speed is about 100-150 px/f.
     - It stops on the stump at about f1760: a snap stop within about 4 f, no slide.
     - Rear tail-light y (frames-1080, red mask): 1758:1384, 1761:1355, 1762:1332, 1763:1312, 1764:1297, 1765:1286, 1766:1279, 1767:1277 (apex), 1768:1281, 1769:1293, 1770:1317, 1771:1352, 1772:1414, 1773:1416 (low), 1774:1408, 1775:1395, 1776:1384 (rebound), 1777:1391, 1778:1402 (rest = 1402).
     - Rise f1758-1767 (9 f) fits a decelerating quadratic: g = 2.0 screen-H/s², R² 0.9999.
     - **Drop f1767-1772 (5 f) is accelerating: g = 6.4 screen-H/s², R² 0.996.** The drop is about 3x faster than the rise.
     - Overshoot below rest 14 px (f1773), one rebound 18 px above rest (f1776), settled f1778.
     - Bounce count 1, on ones.
   - (b) **Hubcap: pops off the front wheel at about f1760 and rolls left** (x about 330 > 237 > 151 > 129 px at f1762/1765/1768/1771, decelerating). It tips over and lies flat at about f1773. Class roll; ease-out; no bounce; on ones.
   - (c) Water splash: particle burst at the front wheel f1760-1768 (white droplets, about 8 f).
   - (d) Green clumps (grass sods or debris) thrown under the rear, f1762-1770 [uncertain].
   - (e) Headlight beam onto the sign, a steady volumetric cone. A soft white puff (steam) rises above the bonnet from f1771 [uncertain].
   - (f) Rain over the whole frame.

6. **Graphic style**
   - True 3D car (white and dark green sheriff livery, "SHERIFF" door lettering, star badge).
   - Painted flat cloud cards (#3b3e4c / #21252e) as the sky backdrop, very cartoonish; no outline.
   - Palette at f1780: #3b3e4c 48 %, #21252e 42 %, #706f7a 4 %, #c5bdc4 2 %, #9d2239 1 %. Luma 0.23, sat 0.28, p2 0.118, p98 0.706.
   - No set-edge lines. The sign's bulbs are lit and dotted.

7. **Captions:** "just a" (from f1751, spans the cut), "stump." f1761-1783, held 23 f to the end.

8. **Picture events:**
   - f1755-1760 tyres on wet road.
   - **f1760 impact on the stump (crunch/thud)**.
   - f1760 hubcap pop (clink), f1762-1773 hubcap roll and clatter (falls flat at f1773).
   - f1760-1768 splash.
   - f1772-1773 landing thud.
   - f1776 suspension rebound.
   - f1771+ steam hiss [picture only].

9. **Visual-change log**
   - Prop/FX events: car stop, hubcap, splash, clumps, landing, rebound, steam (7).
   - Camera: 1 small pan.
   - Text: 1 (f1761).
   - Longest run of nothing but the caption: f1778-1783 (6 f).

---
## Character design sheets

### C2 "Sheriff" (first frame f1553). Measured on f1560 (MS, crop x150-800 y300-1000) and f1605 (CU, crop x100-1000 y150-1100), frames-1080.

**Head**
- Fill width **H = 338 px at f1560** (row y880: fill x371-709; 31.3 % W). At f1605, H = 585 px (54 % W).
- Shape: circle. The lower contour from the widest row (y about 870) to the chin (y1031) is 161 px, about H/2. The top is hidden by the hat, so aspect is about 1.0 [uncertain].
- Fill: lit side #f8d9ba, shade side #dbb7a1 (f1560). The CU under the trance light is #f2d4b0 to #f7c497. The fill is a soft gradient: lit left, shaded right.

**Outline**
- **No ink outline of measurable width.**
- The edge transition is 1 dark px (#441a01 at the chin y1032; luma 34 at x387; 28 at x249 in the CU), plus a 1-px light rim inside the edge (luma 209 at x693, 186 at y1030).
- That is at most 2 px = 0.6 % H (MS) and 0.3 % H (CU).
- **This contradicts guide a9/m.6 (2-3.5 % H)** for this character.

**Hat:** brown cowboy hat. Crown #6c401e, brim #915631, darker band. Gold aviator sunglasses rest on the hat band (lens #d89248, gold rims with a highlight streak).

**Eyes**
- Normal state: dark ovals (#49363a), about 36 px wide x 30 px tall = 10.7 % H x 8.9 % H. Flat top (half-lid).
- Spacing centre-to-centre about 93 px = 27.5 % H.
- Eye centre 163 px above the chin = 48 % of head height (assuming a circle).
- No pupils or highlights in the normal state.

**Brows:** thick dark bars about 10 px tall (y842-851), about 60 px long. The right one is slightly raised.

**Nose:** none.

**Mustache:** big brown handlebar shape #68462d, about 150 px wide (44 % H), with a darker hatch texture. It sits at y894-950 and covers the mouth. A small dark mouth notch shows beneath.

**Mouth shapes seen:** only the notch under the mustache.

**Ears and neck:** no ears, no neck.

**Hypnotized eyes (CU f1605)**
- Ring outer width 163 px = 28 % H each. The rings touch (centre-to-centre 163 px = 28 % H).
- Ring height 183 px = 31 % H. Ring stroke 17-19 px = 3 % H.
- Ring centre at 49 % of head height above the chin.
- Inside: a white fill with a black dot pupil and the red dotted marquee-arrow reflection.

**Torso:** brown coat #613721 (shoulders only, behind the dash), with an orange/yellow collar or badge detail at the neck. Torso height/width, legs and feet are not visible in range: n/a.

**Arms:** not visible in S2. **Shading:** soft gradient plus rim, no cel band.

**How he sits in the 3D set**
- A flat card facing the camera.
- He takes the scene tint: warm orange cab light, then the trance light, with his face as the brightest thing (p98 0.88) while the world drops to luma 0.17.
- He sits behind real 3D glass with reflections and rain over him.
- No DOF blur on him.

**Costume cue:** cowboy hat plus aviators (lawman).

### C1 "POV driver" (hands only; first frame f1474). Measured on f1660, frames-1080 (24_hands1660). Identity [uncertain]: possibly the Sheriff, but the sleeve colour differs from his brown coat.
- **Hands:** flat dark round mittens #241f26, no fingers, no outline, no shading. Width about 112-135 px (left hand x84-196 / 69-201 across rows y1240-1310; right hand x864-984).
- **Arms:** one straight tube from the hand to the frame edge, same colour.
  - Vertical extent at x=40 is 78 px at about a 48 degree slope, so perpendicular thickness is about 52 px (about 40 % of hand width).
  - **arm_class rigid card**: no elbow is ever visible in range.
- H n/a: no head visible, so the % H fields are n/a.
- Shading: flat. They take scene light only as a slight value change.

---
## Caption events (all hard swaps, no pop/scale; white heavy rounded sans, black stroke, soft shadow)
- Cap height about 54 px; "onto it" box rows y1322-1376, baseline 1376 = 71.7 % H, centred. This matches guide d.
- Offset = caption on minus VO word frame (word frame = t x 30 + 1).

| text | on | off | dwell f | VO word f | offset f |
|---|---|---|---|---|---|
| sticks | 1427 | 1438 | 12 (10 in range) | 1429 | -2 |
| out | 1439 | 1442 | 4 | 1441 | -2 |
| like a | 1443 | 1449 | 7 | 1444 | -1 |
| lighthouse. | 1450 | 1469 | 20 | 1450 | 0 |
| Especially | 1470 | 1488 | 19 (spans cut 1474) | 1474 | -4 |
| with a | 1489 | 1494 | 6 | 1489 | 0 |
| giant | 1495 | 1507 | 13 | 1495 | 0 |
| flashing | 1508 | 1520 | 13 | 1510 | -2 |
| arrow | 1521 | 1528 | 8 | 1522 | -1 |
| pointing | 1529 | 1539 | 11 | 1531 | -2 |
| at it. | 1540 | 1548 | 9 | 1540 | 0 |
| So | 1549 | 1554 | 6 (spans cut 1553) | 1552 | -3 |
| every | 1555 | 1566 | 12 | 1555 | 0 |
| driver's | 1567 | 1577 | 11 | 1567 | 0 |
| eyes | 1578 | 1584 | 7 | 1582 | -4 |
| lock | 1585 | 1595 | 11 | 1588 | -3 |
| onto it | 1596 | 1608 | 13 | 1597 | -1 |
| and | 1609 | 1612 | 4 | 1609 | 0 |
| won't | 1613 | 1621 | 9 | 1615 | -2 |
| let go. | 1622 | 1637 | 16 | 1624 | -2 |
| And | 1638 | 1640 | 3 (spans cut 1639) | 1639 | -1 |
| while | 1641 | 1647 | 7 | 1642 | -1 |
| they | 1648 | 1651 | 4 | 1648 | 0 |
| stare | 1652 | 1665 | 14 | 1651 | +1 |
| their | 1666 | 1670 | 5 | 1669 | -3 |
| hands | 1671 | 1679 | 9 | 1672 | -1 |
| slowly | 1680 | 1698 | 19 | 1684 | -4 |
| turn | 1699 | 1706 | 8 | 1699 | 0 |
| the wheel | 1707 | 1716 | 10 | 1708 | -1 |
| toward | 1717 | 1727 | 11 | 1717 | 0 |
| it, | 1728 | 1732 | 5 | 1729 | -1 |
| even | 1733 | 1741 | 9 | 1735 | -2 |
| when | 1742 | 1746 | 5 (spans wipe) | 1744 | -2 |
| it's | 1747 | 1750 | 4 | 1747 | 0 |
| just a | 1751 | 1760 | 10 (spans cut 1755) | 1753 | -2 |
| stump. | 1761 | 1783 | 23 (to video end) | 1762 | -1 |

- 36 caption events (35 starting in range).
- Offsets run -4 to +1 f, median -1. Dwell median 9 f.
- No other text cards. In-world text: the sign, the "SHERIFF" livery, and the gauge numerals.

---
## Counts summary (range f1429-1783)
- **Shots:** 6 touch the range (S0 partial, S1-S5). Complete in range: 5. Durations of the complete ones: 79, 86, 103, 13, 29 f.
- **Joins:** 5. That is 4 hard cuts and 1 FG wipe (wiper, 4 f).
- **Camera moves: 9.**
  - S0 follow/tilt (1)
  - S1 approach dolly (1)
  - S2 push-in (1) plus a hold
  - S3 approach, pan, approach (3)
  - S4 crash approach (1)
  - S5 small follow pan (1) plus a hold
  - plus the S5 jolt [uncertain, not counted]
- **Characters:** 2 (C1 POV hands, C2 Sheriff).
- **Actions:** 2 (steer-left, steer-back). Holds logged: 7.
- **Assets:** 20 rows in JSON.
- **Caption events:** 36.
- **Visual-change classes over 355 f:**
  - camera start/change: 11
  - character pose: 2
  - face swap: 7
  - prop/FX events: about 22
  - text: 35
- **Longest run with nothing changing but the caption:** S2 f1599-1618 (20 f, still camera, held face, relight finished).

## NEW vs master guide (with evidence)
1. **Cuts over FG wipes.** The ending (last 12 s) uses 4 hard cuts, 0 dissolves and 1 wiper FG wipe in 355 f. Guide b says about 85 % of joins are dissolves and hard cuts are 0-2 per video. Here every cut lands 0 to +2 f after a VO word onset (1474 "especially" 0; 1553 "So" +1; 1639 "And" 0; 1755 "just" +2), and each lands under a caption that started 1-4 f earlier.
2. **Wiper as a bridge and a hide.** The windshield wiper is the FG wipe (f1742-1745) that swaps the world (tree to stump, warm to cool grade) while the camera-locked cockpit is continuous. In S2 a wiper pass hides a face swap (f1587 swap under the blade, f1585-1588). Wiper sweep = 14-15 f per cycle, used 4 times (f1535, 1575, 1654, 1741).
3. **Sheriff head has no ink outline:** at most 2 px (0.3-0.6 % H) at H 338 and 585 (f1560, f1605). The facial features carry the heavy line instead (eye rings 17-19 px = 3 % H). The guide's 2-3.5 % H head outline does not hold here.
4. **Static camera hold of 48 f (1.60 s)** in S2 (f1591-1638), above guide a7's 1.5 s, carried by the relight and the face acting.
5. **POV hands** are flat dark mittens (#241f26, about 120 px) on straight 52-px arms with no elbow: rigid cards that rotate with the steering wheel as a tween. This differs from the guide's jointed limbs at 5-7 % H; this is a POV special case.
6. **World-follows-steering lag:** the world pan starts 6 f after the hands (f1689 vs f1695) and stops 1 f after them, ease-in-out, 25 % W in 24 f.
7. **Car physics:** the rise after the hit decelerates (2.0 H/s²); the drop accelerates (6.4 H/s², R² 0.996); 1 rebound, settled in 11 f after the apex. A hubcap rolls off and falls flat at about 13 f.
8. **Hypnosis face:** dot eyes, then ring eyes, then a reflection of the hero prop inside the eyes (2-f fade in), plus a 10-f heavy-lid droop. Combined with an in-shot world relight to luma 0.17 while the face holds p98 0.88 (confirms m.4 #24 f1588-1597).
9. **Crash approach:** 2.13x in 9 f with accelerating per-frame scale (1.068 to 1.154), straight into a hard cut, no settle. This is like m.5's crash zoom, but here it is real approach motion through a locked cockpit.

## CLONE SPEC (most codable parameters from this range)
1. join_type_ending = hard cut ×4 + FG wipe ×1 in 12 s; no dissolves (S0-S5)
2. cut_offset_to_VO_word = 0 to +2 f (n=4)
3. caption_on_offset = -4 to +1 f, median -1 f; dwell median 9 f; hard swap (n=36)
4. push_in_MS_to_CU = 1.75x over 37 f, ease-in landing on the stressed word ("lock"), then a static hold of 48 f (f1554-1638)
5. in_shot_relight = world luma 0.36 to 0.17 over about 16 f (f1582-1598), face p98 kept at 0.86-0.89
6. hypnosis_face_sequence = stern, then dot eyes (1 f), then ring eyes (1 f), then reflection fade (2 f), then hold 29 f; lid droop 3 f close / 6 f hold / 2 f open (f1587-1629)
7. eye_ring = outer 28 % H, stroke 3 % H, rings touching, centre 49 % head height (f1605)
8. sheriff_head_outline <= 2 px (0.3-0.6 % H), 1 px light rim inside the edge (f1560, f1605)
9. sheriff_eye_normal = 10.7 x 8.9 % H dark ovals, spacing 27.5 % H; mustache width 44 % H (f1560)
10. wiper_cycle = 14-15 f (about 7 f up, about 7 f down), about 1 pass per 4 s; usable as an FG wipe of 4 f (f1535, 1575, 1654, 1741)
11. steering_tween = turn 15 f (ease-out), hold 9 f, return 8 f (ease-in-out), about 20 degrees [uncertain]; world pan lags 6 f in, 1 f out (f1689-1721)
12. POV_world_pan = 25 % W in 24 f, ease-in-out, peak 1.3 % W/f (f1695-1718)
13. crash_approach = 2.13x in 9 f, per-frame scale 1.07 to 1.15 (accelerating), straight into a hard cut (f1746-1754)
14. car_impact_bounce: rise 9 f decelerating (g 2.0 H/s²), drop 5 f accelerating (g 6.4 H/s²), overshoot 14 px, 1 rebound 18 px, settle 11 f after apex (f1758-1778)
15. hubcap_roll = pops at impact, rolls about 200 px left decelerating, falls flat at +13 f (f1760-1773)
16. chase_cam_lock = car held at x 55.5 % W (±0.3 %), y drift 1.9 px/f; tree approach linear (f1429-1473)
17. end_after_last_word = 22 f (0.73 s), final caption held 23 f (f1761-1783)
18. dark_storm_grade = luma 0.17-0.31, sat 0.18-0.28, p98 0.58-0.87 (S0-S5 mid frames)

## Open [uncertain] items
- Lighthouse-beam loop length (only one pass in range).
- Sign chase-light loop length (about 8-11 f, from cockpit luma steps).
- Wiper and wheel rotation angles (eyeballed).
- S5 1-frame camera jolt at f1773.
- Identity of the POV hands.
- Sheriff head aspect (top under the hat).
- Steam puff and green debris in S5.
- Police light bar flash (none seen).
- Parallax ratios within the world layers (not measurable: no qualifying pans of the set itself).
- S0 start frame (outside range).
- rea-video VIDEO.md absent, so no comparison of shot boundaries.

## VOCABULARY groups (one line per shot)
**T (Typography)**
- All shots: captions heavy rounded sans, white, black stroke, cap height about 54 px, single line, tracking 0, centred at 71.7 % baseline.
- In-world text: S1, S3 and S4 show the sign in red western slab display capitals; S5 has the "SHERIFF" livery in small serif capitals. Shadows and strokes are as in guide d.

**LM (Lettering motion):** all shots hard swap, on -4 to +1 f, no entrance or exit animation. Captions span every cut.

**C (Colour)**
- S0: cool grey-navy, desaturated.
- S1 and S3: dark cockpit plus a warm amber sign glow.
- S2: warm orange, then dark with a glowing face.
- S4 and S5: cool blue-navy with a red accent (#9d2239).
- Palette flip warm to cool at the f1742 wipe.

**S (Shape and line)**
- Characters: round shapes, no outline on the head, thick lines only on facial features.
- Sets: no edge ink.
- Clouds: soft blobby flat cards.

**CL (Composition and layout)**
- S0: centred vanishing-point road with the hero tree on the axis.
- S1 and S3: hero sign at upper right third, wheel centred.
- S2: centred face.
- S5: low horizon with the sign at left, the car at right and big sky negative space.

**DL (Depth and lighting)**
- Strong haze (S0, S1, S3).
- Motivated emitters: beam, sign bulbs, headlights.
- The face lit as the brightest thing in S2.
- No DOF blur anywhere in range. Volumetric headlight cone in S5.

**CM (Camera and tracking)**
- S0: chase follow.
- S1 and S3: car-locked POV with world approach and yaw pan.
- S2: push-in then hold.
- S4: crash approach.
- S5: small follow, then lock-off.
- No roll, no handheld.

**MD (Motion design)**
- Tweens on the wheel.
- Snap face swaps.
- Ballistic car bounce with 1 rebound.
- Wiper swing.
- No squash/stretch, no smear.

**CH (Character design):** round flat heads (cream), costume cue hat plus aviators, mustache covers the mouth, mitten hands, swap cadence 7 per 2.9 s in S2.

**IA (Imagery and assets):** true 3D car interiors and exteriors, 3D trees, painted cloud cards, and a hero marquee-sign prop carrying the message.

**AV (Audio-visual sync):** cuts on word onsets (0 to +2 f), the push arriving on "lock", the beam flare on "sticks", the impact under "stump" (f1760 vs word f1762).

**EXTRA:** the hero prop is reflected inside the character's eyes as the hypnosis cue; the wiper is used as a transition device.
