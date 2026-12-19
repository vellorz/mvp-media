# Frame log v3: #03 7xS87iActkU "Why Perfect Railroads Don't Work" (30,365,777 views), frames 1174-1564

- Video: 1080x1920, 30 fps, 1955 f. Range: f1174-1564 (391 f, t 39.10-52.10 s). **All 391 frames viewed** on every-frame contact sheets. Single frames and strips were opened for every fast motion (list below).
- Sheets opened, in order (20): sheet_f1129-1152 (context), f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584, f1585-1608 (context).
- Single full-res frames opened: f1400, f1350, f1564 (crop), crops c1350body, c1400boss. Strips (1080 crops, every frame): f1318-1325, f1350-1365 (cane), f1328-1391 and f1392-1440 (faces), f1417-1428 (head turn), f1380-1401 (worker face), f1282-1297 and f1314-1329 (arm), f1258-1281 (pages), f1364-1381 (boss), f1328-1349 (crane). Scratch: /root/work/zoom/a03/.
- Tools: my own LK + RANSAC similarity camera tracker on the 540 frames with the caption band masked (cam.py, per-frame tx, ty in % W, scale, roll, speed by the definitions section 5 formula). camA.csv does **not exist** for this video, and /root/work/out/03_7xS87iActkU/VIDEO.md does **not exist**, so there was no rea timeline to compare. I also used: blue-flag centroid and width tracking (a mid-depth background marker), a blend-weight fit for the dissolve, a 3-band LK parallax measure, white-fill head measures, dark-run limb and outline scans, a mouth-area lip-sync counter, and Laplacian/Canny patches. Word times come from words.tsv. The auto join file has 1 candidate in range (1439).

## Shot table
| shot | first f | last f | dur | in | out | notes |
|---|---|---|---|---|---|---|
| S1 | before range ([uncertain] 1084 if auto join 1080 is real; not verified by me) | 1321 | in range 148 f (4.93 s) | outside range | hard cut f1322 | rail-gap macro: thermal ramp, coin, calendar, paper |
| S2 | 1322 | 1446 (last blended) / 1434 clean | 125 f (4.17 s) incl. out-dissolve; clean 113 f | hard cut | dissolve 1435-1446 (12 f) | worker + boss two-shot, boss's quoted line |
| S3 | 1435 (first blend) / 1447 clean | past range (still moving at f1590) | in range 118 f clean (3.93 s) | dissolve | outside range | pier "perfect railroad", rails heat, sparks, swing to top-hat man |

Joins in range: **2**.
- J1, f1322: **hard cut** (same setup jump). On f1321 to f1322 the flag centroid jumps x 751.6 to 724.6 px and its width 127 to 137 px (+8 %), while the steps either side are 1 px and 6 px. The boss appears on f1322 (pop-in, 0 f), and the caption does not change ("and his" f1319-1327). After the jump the camera keeps craning smoothly. [uncertain: this could be a keyframe discontinuity inside one take, not a real cut.] The auto file did not detect it (**added**).
- J2, f1435: **dissolve, 12 f** (first blended f1435, last f1446). Blend weight from a least-squares fit of each frame against f1432 and f1449: .10 (1435), .18, .27, .38, .49, .60, .70, .79, .87, .92, .96, .97 (1446). The curve is linear in the middle with soft shoulders, as guide b says. Both shots move through it: the camera drifts with a slow pull, then a slow push. Bridge: none clear (canyon rails to pier rails, at different screen positions) [uncertain]. The auto candidate "1439, len 4" is **confirmed as a join, but its length is corrected to 12 f and its start to 1435**. The join lands on "Meanwhile," (caption on f1434; VO word 47.92 s = f1438.6).

---
## S1 (in-range part f1174-1321)
**0 Timing**: first frame [uncertain, before range] to 1321. In range 148 f, 4.93 s. Out: hard cut 1322.

**1 Camera** (moves from cam.py; definitions: moving if speed >= 0.10 % W/f; steps are in % W/f):
| start | end | type | size | easing (steps at 0/25/50/75/100 %) |
|---|---|---|---|---|
| 1168 (pre-range) | 1234 | push-in on the gap, slow pan right (content moves left) with apparent roll | scale 1.675, pan 9.3 % W, roll -8.8 deg total (-0.1 to -0.26 deg/f) | ease-in-out, peak f1200 (p .48, cv .30): .10/.49/.66/.45/.10 |
| 1235 | 1254 | HOLD 20 f on the caliper in the gap (coin drops in here) | | |
| 1255 | 1277 | pull-out + tilt (content up 3.8 % W) revealing the calendar box | scale 0.68 | ease-in-out, peak f1267: .27/.68/1.53/.97/.06 |
| 1278 | 1290 | HOLD 13 f | | |
| 1291 | 1307 | slow push (creep) while the arm places the paper | scale 1.036, pan 1.1 % W | linear (cv .07): .10/.13/.14/.13/.12 |
| 1308 | 1321 | HOLD 14 f | | |

- Hold frames 48, moving 100 (hold share 0.32). Longest still run: 20 f (1235-1254).
- Locked: the rail gap stays at the frame centre through the push. Nothing is tracked except the gap.
- Parallax (push 1200-1215): ballast at 80-95 % H moves 4.4 px/f, wall at 5-20 % H moves 2.36 px/f (540 scale). Ratio 1.87. Three depth layers: rail/ballast (FG), tool box + flag + calendar (MG), canyon wall (BG).
- Lens: macro/low, camera at rail height, about 24 mm feel [uncertain]. DOF: the near ballast is soft in the first frames (f1153-1160); the wall is slightly soft.

**2 Characters first seen**: W (worker), as an arm only from f1285 (full sheet under S2).

**3 Actions**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| W | reach/grab | 1285 | 1291 | 0 | 6 | 0 | 0 | tween | arm (dark straight rod + round dark mitten holding paper) swings in from the top-left corner. Hand tip y: 572 (1285), 610, 509*, 690, 791, 865, 959 (1291) px (*tracker jump) |
| W | push (paper wiggle) | 1292 | 1305 | 0 | 13 | 0 | 0 | redraw | hand tip y 953, 971, 912, 930, 940, 943, 887 ... 932, 953, then rests at 963 from f1305 |
| W | other (arm retract) | 1320 | 1328 | 0 | 8 | 0 | 0 | tween | arm withdraws up-left across the cut; from f1325 it is a curved noodle |
Holds: W arm 1305-1319 (15 f; only the caption changes; the flag keeps flapping). No elbow or knee is visible in S1.

**4 Face**: none in S1.

**5 Asset physics**
- Rails, thermal false-colour ramp. Median hue cluster, by frame: violet #5b0e8f (1160), magenta #cd35e7 (1168), #ce35c4 (1177), red #c23d44 (1189), #d2564b (1201), orange #e9a041 (1215), yellow #e9bd3b / #efc45f (1240). About 80 f from blue to yellow, smooth, no steps. It illustrates "gaps start shrinking" (heat).
- Blue flag: cloth flap loop. Blue-pixel width 96 px (1236) to min 74 px (1246-1247) and back to 87 px (1255): smooth sine, on ones, half-period about 10 f, so the loop is about 20+ f [uncertain].
- Coin: enters top-left and drops into the gap. Centre (x, y px @1080): (316, 323) f1238, (540, 756) f1239, (560, 913) f1240, (561, 1048) f1241, rest (561, 1063) f1242. Steps 433, 157, 135, 15 px, so it **decelerates (ease-out tween), not gravity** (a gravity fit is not applicable). It turns from edge-on (91x203 px box) to upright. No bounce, no squash. Lands f1241-1242 just before the word "coin" (41.52 s = f1246.6).
- Calendar page 1 (MAY -> JUNE): lifts f1261-1262, flies up-left f1263-1265, gone f1266 (5 f). Page 2 (JUNE -> JULY): f1274-1279, gone f1280 (6 f), tumbling. This is a "time passes" device: f1262 is on "By" (VO f1261), f1274 is just after "July" (f1268).
- Caliper tips over f1272-1279 [uncertain end]. A coin is squeezed out and drops onto the rail top f1276-1285 [uncertain].
- Paper sheet: carried in by the hand f1285-1291, wiggled f1292-1305, stays standing in the gap.
- Gap closing (rail ends sliding together) f1179-1290: [uncertain timing]. The gap fits a coin at 1249 and paper at 1291.

**6 Graphic style**: true 3D set. Steel rail with fishplate and bolts, individual 3D ballast stones (toon-banded, grey/pink/terracotta), wooden sleepers with grain, a green corrugated tool box ("B.C.S.L." stencil), a thermometer, a calendar card ("CALENDAR for the Year 1880 / MAY", red serif header), a blue cloth flag on a pole. The canyon wall is a painted low-poly faceted backdrop: triangular facets plus thin dark dashed "stitch" lines (f1350 shows three such lines across the wall).
- Palette f1210: #e28641 31 %, #4d1e22 26 %, #b6512d 18 %, #e7c3a3 18 %, #5d707d 7 %. Grade f1210: luma .479, p2 .094, p98 .914, sat .596.
- Laplacian variance / Canny on grid patches f1210: ballast 2001-3264 / 10-12 %, rail-wall edge 138-311 / 4.6-6.3 %, smooth wall top 1-8.
- Lighting: warm key from the upper left, cast shadows of the flag pole and characters on the wall, and specular on the rail top. In-world lettering: calendar, box stencil, chalk "30FT" on a sleeper (outside range, f1147). FX: emissive colour ramp. Vignette: none.

**7 Captions**: see the caption table (all shots).
**8 Sound events**: coin f1238/1241, page tears f1262/1274, caliper f1272-1279, coin out f1276-1285, arm swing f1285, paper f1291, pull-out whoosh f1255.

---
## S2 f1322-1446
**0 Timing**: 1322-1446 (125 f, 4.17 s; clean 1322-1434 = 113 f). In: hard cut. Out: dissolve 1435-1446 (12 f, no clear bridge).

**1 Camera**
| start | end | type | size | easing |
|---|---|---|---|---|
| 1322 | 1347 | crane up + pull-out from the rail to a two-shot | flag marker: width 137 -> 102 px (scale 0.74), y 484 -> 988 px (content down 46.7 % W), x +20 % W. Tool: scale 0.355, ty 52.2 % W (contaminated by the large near characters) [uncertain] | ease-in-out: flag y steps 6.4 (1323), 21.6 (1326), 33.6 (1331, peak), 27.6 (1336), 12.4 (1342), 1.2 (1347) px/f; p .37 |
| 1348 | 1353 | HOLD 6 f on the two-shot | | |
| 1354 | 1393 | push-in + tilt (content up 14.2 % W) into the two-shot | scale 1.52 | ease-in-out, peak f1374: .11/.42/1.61/.19/.11 |
| 1394 | 1419 | HOLD 26 f (speed < .10) | | |
| 1420 | 1446 | slow pull/drift into the dissolve | scale 0.979, pan 1.4 % W | ease-in (speed .11 -> .19) |
- Hold 34 f, moving 79 f (share .30). Longest still 26 f (0.87 s).
- Apparent roll +2 to +4 deg per move (orbit/perspective) [uncertain].
- Framing: worker left (head 29.6 % W at f1350), boss right; heads in the upper 30-55 % H; caption band clear (the cane crosses it from f1377).
- Parallax: not applicable for a crane (FG/BG ratio .97 measured f1336-1346, not a pan). Three layers: rail (FG, glowing), characters + box (MG), canyon wall (BG).

**2 Character design sheets** (f1350 full body; f1400 for close measures)
- **W, worker**. H = 320 px (29.6 % W) at f1350, from the head fill row width; a circle fit gives 309 px. Head round (circle fit; aspect about 1.0, top hidden by cap) [uncertain]. Fill #fdf8f5.
  - Outline #3d282f / #382c2e, 17 px on both sides at row 900 = 5.3 % H [uncertain: no ring method].
  - Engineer cap #44659c with white vertical stripes, button on top, 3D-shaded. Brown hair patch #784f2f on the back side.
  - Eyes half-lid dashes 30-32 x 12-14 px (4 % H tall), spacing 86 px (27 % H), centre 46 % of head height above the chin. Brows 62-64 x 12-13 px bars. No nose, no ears, no neck. Mouth: small dash or "o".
  - Torso: bean jacket tilted about 25 deg forward, 0.73 H tall (982-1215 px), 0.62 H wide (jacket only; 0.78 with the seat).
  - Jacket teal #268b7d with one darker cel band on the left, white stitch dashes, pocket, white buttons, brown suspenders with gold buckles, red polka-dot bandana #bf2a35, dark brown trousers.
  - Legs: dark lines 18 px (5.6 % H), jointed 2-segment, kneeling with the thigh vertical (~100 px) and the shin on the ground (~140 px). Knee about 90 deg. Leg length about 0.75 H bent.
  - Arms: in S1 a straight dark rod with a round dark mitten. Seen curving (noodle) at f1325-1328. Hidden in S2 holds.
  - Casts a shadow. Takes the warm scene tint. No DOF blur on him.
- **B, boss**. H = 237 px (22 % W) at f1350; circle-fit diameter 237.5, so aspect about 1.0. At f1400, H = 340. Fill #fcf7f5.
  - Outline 15 px left / 9 px bottom at f1400 = 2.6-4.4 % H [uncertain].
  - Bowler hat #403a48, 3D-shaded with a gloss highlight. Grey hair patch on the side.
  - Eyes oval dots 23 x 31 px (13 % H), spacing 67 px (28 % H), centre 47 % above the chin. Brows thick curved bars (65 px wide at H 340 = 19 % H) when smug. No nose, no ears. Neck: none (head sits on the collar).
  - Torso bean vest: 0.92 H tall (773-990 px), 1.04 H wide. Vest #cda32a with a cel shadow #9d761e, dotted texture, dashed stitched seams, 5 gold buttons, gold watch chain, pocket flaps, white shirt V #fbf0ec, black bow tie.
  - Legs: two rigid dark sticks, 20 px at f1400 (5.9 % H), no knee in any frame, 1.41 H (990-1325 px). Feet: tiny turned tips, about 7 % H [uncertain].
  - Arms: curved noodles about 24 px (7 % H at f1400). One hand on the hip, a round dark mitten about 13 % H [uncertain]. The other hand on the cane knob. No fingers.
  - Total height 3.32 H (head top 538 to sole 1325 at f1350).
  - Cane: brown #5a3822 shaft with a gold 3D sphere knob (specular).
  - Casts a dark shadow on the wall (f1350, behind the cane).

**3 Actions**
| char | class | start | end | ant | trav | over | settle | type | detail |
|---|---|---|---|---|---|---|---|---|---|
| W | other (arm retract) | 1320 | 1328 | 0 | 8 | 0 | 0 | tween | see S1 |
| W | stand-up [uncertain] | 1322 | 1336 | 0 | 14 | 0 | 0 | tween | rises into frame during the crane; ends in a kneeling lean, knee ~90 deg, torso ~25 deg |
| B | other (cane twirl) | 1351 | 1366 | 0 | 15 | 0 | 0 | redraw, on ones | cane at a new angle every frame: up 1355, left 1356, up-right 1359, left 1360, down 1362, about 90 deg/f [uncertain]. Arm redrawn every frame; body and legs rigid; grin held |
| B | other (cane snap to side) | 1366 | 1367 | 0 | 1 | 0 | 0 | snap | |
| B | talk-gesture (lean on cane) | 1376 | 1378 | 0 | 2 | 0 | 0 | snap | cane planted diagonally toward the worker on "See,"; torso tilt ~10 deg [uncertain] |
| W | turn (head) | 1422 | 1423 | 0 | 1 | 0 | 0 | snap with 1 in-between | f1422 = back-of-head drawing (hair mass). f1423 = mirrored face: hair and sweat drop swap sides, eyes look right at the boss. Body unchanged |
No squash/stretch, smear or motion blur on characters. No secondary motion: hats and cane stay rigid while the head turns.
Holds: B 1329-1350 (face swaps only); W 1336-1421 (86 f: blinks, brow swaps, sweat drop); B 1367-1375 (mouth); B 1378-1434 (57 f, lip-sync only); W 1424-1434.

**4 Face log**
- B: 1329 smug half-lid smile; 1335 raised brow; 1344 smug grin; 1345-1346 wink grin; 1347 toothy grin half-lid; 1350 big toothy grin with dot eyes; 1362-1363 eyes-closed grin; 1364 toothy smirk; 1367 closed smirk; 1369-1434 lip-sync; 1434 smirk; 1437 toothy grin inside the dissolve.
- W: 1333 deadpan; 1335 neutral half-lid; blinks 1383-1384, 1399-1400, 1420-1421 (each 2 f); 1395 sweat drop + annoyed brows; 1401 angry squint with "o" mouth; 1422 turn in-between; 1423 sly smirk looking right.
- Lip-sync: B on the quoted line "See, even your gaps know you were wrong." from f1369 to f1434. The mouth-area counter finds 36 shape changes in 65 f, a mean of **1.8 f per shape** (median 1 f). Shapes: closed line, small open, open oval, wide open, round O, smile line. The narrator voices the quote; there is no on-screen narrator.
- Face-swap cadence outside lip-sync: B 9 swaps in 40 f (1329-1368); W 10 swaps in 101 f.

**5 Assets**: cane rotate (above). The rail in the FG glows with a static emissive gradient: yellow centre to pink/magenta ends, with bloom (f1338-1434). The flag flaps.

**6 Graphic style**: same set as S1, now seen wider. Palette f1378: #ab8f88 25 %, #b83921 21 %, #493335 20 %, #e9954c 20 %, #efe4db 15 %. Grade luma .53, p2 .141, p98 .976, sat .484. Patch detail on wall/ground 87-2096 (Laplacian), Canny 1.2-12.9 %. Characters are flat 2D cards facing the camera inside the 3D set; their hats and cane knob are 3D-shaded.

**8 Sound events**: cut + pop-in + crane whoosh f1322; cane swishes f1351-1366; cane tap f1377; head swish f1422; dissolve ambience change f1435.

---
## S3 f1435/1447-1564 (continues past range)
**0 Timing**: in dissolve f1435-1446, clean from 1447. Still running at f1564 (in range 118 f clean).

**1 Camera**: **no still frame at all** (hold share 0.0, 118 f).
| start | end | type | size | easing |
|---|---|---|---|---|
| 1447 | 1470 | slow push/drift down the pier track | scale 1.07, roll +4.8 deg | ease-in (.20/.24/.21/.45/.32) |
| 1471 | 1521 | fast compound swing: the camera yaws and dives to a low angle over the near rail (the rail turns from receding to a diagonal) | content moves +122 % W horizontally and -28 % W vertically; scale 1.48 | ease-in-out, peak f1501 at 5.08 % W/f: .42/1.51/4.91/3.09/.24 |
| 1522 | 1564+ | swing back up: pans right and tilts up along the rail toward the top-hat man | content -96 % W, +60 % W; scale 1.10 | near-linear (cv .18), peak f1541 3.59: .66/2.83/3.31/2.70/2.01; still 1.7-1.9 % W/f at f1590 |
- Follows: the camera lands on the heating rail section exactly as it turns colour (f1509-1521). Then it travels along the hot rail.
- Parallax: f1480-1496 sleepers (FG, 80-95 % H) 34.6 px/f vs mesas (BG, 14-20 % H) 16.1 px/f, ratio **2.15**. f1530-1546 ratio 6.15 [uncertain: LK on large motion].
- Layers 4: rails/sleepers (FG), deck/fence/lamps/umbrella man (MG), mesas (BG), sky with cloud cards (far).
- Lens: wide, about 20-24 mm feel, low camera height [uncertain].

**2 Characters**: **T**, the top-hat man in a deckchair, first seen f1441 inside the dissolve. Tiny: head fill 69 px (6.4 % W) at f1564, outline about 3 px (4 % H) [uncertain]. Black frock coat with gold buttons, top hat with gold band, yellow/black striped 3D deckchair, 3D umbrella (yellow/black/red), side table with drinks. Static in range (hold 1447-1564). Face: happy closed-eye smile at f1564 [uncertain at that size].

**3/4**: no character actions; T holds.

**5 Assets**
- Specular glint sweeps along the rail f1500-1512 as the camera dives.
- Rail section heats f1509-1521: blue #250c7f (1512), violet #5b00af (1516), magenta, red (1519), orange (1520), white-hot section with a visible joint (1521). That is **12 f** from blue to white, versus about 80 f in S1. Afterwards the rail shows a gradient along its length: white, yellow #e9bd3b, pink, magenta #ae1574 (1545), muted rose #97495c (1560).
- Sparks: particle burst f1520-1530. Yellow emissive streaks rise right of the rail, peak f1522-1525, last few f1528-1530, with streak blur.

**6 Graphic style**: true 3D boardwalk/pier. Plank deck with grain lines, sleepers with long hard shadows, glossy steel rails, lattice fence railings, iron street lamps, mesas, flat blue sky with soft cloud cards. Warm low sun from the right, purple ambient.
- Palette f1460: #6f3947 28 %, #27182e 25 %, #5983d2 22 %, #a46e8c 14 %, #87ace5 12 %. f1505: #24192d 45 %, #b0aac8 22 %, #593949 20 %.
- Grade f1460: luma .37, p2 .071, p98 .714, sat .49. f1505: .341 / .059 / .922 / .376. f1545: .38 / .055 / .824 / .40.
- Patches: deck/fence 200-3813 Laplacian, Canny 0.6-21.9 %. Sky 0-1.
- Haze: lavender aerial haze on the far mountains. Bloom on the hot rail and sparks. No vignette.

**8 Sound**: swing whoosh f1471 (peak f1501); metal groan f1509-1521 (VO "groaning" 50.72 s = f1522.6); spark crackle f1520; swing-back whoosh f1522.

---
## 7 Captions (all of the range)
Style unchanged from guide d. White heavy rounded sans with a black outline, centred (f1210 "in May." spans x 412-667, centre 50.0 %), glyph top 1323, baseline about 1376 px (71.7 % H), cap height about 53 px. Every change is a hard swap; there is no pop, slide or scale. Captions stay full opacity over the dissolve ("Meanwhile," f1434-1452).

| on | off | dwell f | text | VO word (s -> frame) | offset f (on - word) |
|---|---|---|---|---|---|
| (1167) | 1178 | 12 | gaps | 39.04 -> 1172.2 | -5 |
| 1179 | 1187 | 9 | start | 39.44 -> 1184.2 | -5 |
| 1188 | 1204 | 17 | shrinking | 39.76 -> 1193.8 | -6 |
| 1205 | 1223 | 19 | in May. | 40.24 -> 1208.2 | -3 |
| 1224 | 1236 | 13 | You can fit | 40.88 -> 1227.4 | -3 |
| 1237 | 1248 | 12 | a coin | 41.36 -> 1241.8 | -5 |
| 1249 | 1256 | 8 | in them | 41.68 -> 1251.4 | -2 |
| 1257 | 1262 | 6 | by | 42.00 -> 1261.0 | -4 |
| 1263 | 1278 | 16 | July. | 42.24 -> 1268.2 | -5 |
| 1279 | 1289 | 11 | Barely | 42.72 -> 1282.6 | -4 |
| 1290 | 1301 | 12 | a sheet | 43.04 -> 1292.2 | -2 |
| 1302 | 1304 | 3 | of | 43.52 -> 1306.6 | -5 |
| 1305 | 1318 | 14 | paper | 43.68 -> 1311.4 | -6 |
| 1319 | 1327 | 9 | and his | 44.00 -> 1321.0 | -2 |
| 1328 | 1346 | 19 | boss is | 44.48 -> 1335.4 (his 44.24 -> 1328.2) | -7 (0 to "his") |
| 1347 | 1366 | 20 | thrilled. | 45.04 -> 1352.2 | -5 |
| 1367 | 1381 | 15 | See, | 45.76 -> 1373.8 | -7 |
| 1382 | 1390 | 9 | even | 46.16 -> 1385.8 | -4 |
| 1391 | 1407 | 17 | your gaps | 46.40 -> 1393.0 | -2 |
| 1408 | 1413 | 6 | know | 47.04 -> 1412.2 | -4 |
| 1414 | 1420 | 7 | you were | 47.20 -> 1417.0 | -3 |
| 1421 | 1433 | 13 | wrong. | 47.52 -> 1426.6 | -6 |
| 1434 | 1452 | 19 | Meanwhile, | 47.92 -> 1438.6 | -5 |
| 1453 | 1459 | 7 | on the | 48.48 -> 1455.4 | -2 |
| 1460 | 1473 | 14 | perfect | 48.88 -> 1467.4 | -7 |
| 1474 | 1488 | 15 | railroad, | 49.20 -> 1477.0 | -3 |
| 1489 | 1502 | 14 | the rails | 49.76 -> 1493.8 | -5 |
| 1503 | 1505 | 3 | have | 50.24 -> 1508.2 | -5 |
| 1506 | 1514 | 9 | started | 50.40 -> 1513.0 | -7 |
| 1515 | 1531 | 17 | groaning | 50.72 -> 1522.6 | -8 |
| 1532 | 1537 | 6 | in the | 51.12 -> 1534.6 | -3 |
| 1538 | 1550 | 13 | afternoon | 51.44 -> 1544.2 | -6 |
| 1551 | 1564+ | 14+ | sun, | 51.84 -> 1556.2 | -5 |
Summary: 32 captions start in range, plus "gaps" carried in. Dwell 3-20 f, mean 12.0 f. 1-3 words. **Every caption is on 2-8 f BEFORE the words.tsv word start (median -5 f)**. The guide says 0-3 f before. [uncertain: words.tsv start times may run late.] Captions on tsv entries that are not words ("[music]" at 49.12 s) are skipped. Casing does not follow sentence case: "in May." and "by" are lower case at sentence starts, "Barely" is capitalised mid-sentence.

## 9 Visual-change log (in range)
- Camera start: 1255, 1291, 1322, 1354, 1420, 1447, 1471, 1522 (8). Camera change/stop: 1235, 1278, 1308, 1348, 1364 (acceleration), 1394, 1501 (peak) (7).
- Character pose: 1285, 1292, 1305, 1320, 1322 (boss pop-in), 1322-1336 stand-up, 1351, 1366, 1376, 1422 (10).
- Face swaps: B 9 outside lip-sync, B lip-sync 36, W 10, T 0 (55).
- Prop/FX events: rail ramp S1 (continuous to f1240), coin 1238 and landing 1241, page 1261, caliper 1272, page 1274, coin out 1276, paper 1291, cane twirl 1351, glint 1500, rail heat 1509, sparks 1520 (12). The flag flap is continuous.
- Text: 32 swaps. Joins: 2.
- Longest run with nothing changing except the caption (and the continuous flag flap): f1308-1319 (12 f).

## Character design summary: see the S2 sheets (W, B) and S3 (T).

## Counts
shots 3 (S1 partial, S2 complete, S3 partial); joins 2; camera moves 9 (JSON rows; the S1 push starts at f1168); characters 3; actions 8; holds 7; faces 23 logged events + 36 lip-sync shapes; assets 11; caption events 33 (incl. the carried-in "gaps"); sound-picture events 16.

## Vocabulary groups per shot
- T (typography): S1-S3 caption system as guide d (heavy rounded sans, white, black stroke, single line, centred, baseline ~71.7 % H, cap ~53 px, tracking default). In-world text in S1/S2: calendar "CALENDAR for the Year 1880 / MAY / JUNE / JULY" in red-header serif, box stencil "B.C.S.L.", chalk "30FT" hand-lettered on a sleeper. S3: none.
- LM (lettering motion): hard swap, 3-20 f holds, on -2 to -8 f before the word [uncertain], no stagger or easing, spans the dissolve.
- C (colour): S1 warm canyon oranges + thermal rail ramp (violet to yellow). S2 same, with a yellow-magenta glow rail. S3 cool purple/blue deck and sky, magenta-white hot rail. The palette flips warm to cool across J2 (beat change "Meanwhile").
- S (shape and line): characters monoline dark outline (W 17 px, B 9-15 px, T ~3 px); set lines are thin dashed stitch lines on the canyon wall, and stones have thin dark edges; shapes are round heads, bean torsos and stick legs.
- CL (composition): S1 centred macro on the gap. S2 two-shot with heads in the upper half, caption band kept clear. S3 one-point perspective along the track (leading lines), with the top-hat man on the right third.
- DL (depth and lighting): S1/S2 warm key upper-left, cast shadows on the wall, rail bloom. S3 low warm sun from the right, long hard sleeper shadows, haze on the far mountains, bloom on the hot rail and sparks. No vignette.
- CM (camera): push-in, pull-out, crane, push + tilt, fast compound swing/dive and swing back; small apparent roll; no handheld.
- MD (motion design): ease-in-out on most camera moves; snaps for poses (head turn with 1 in-between); redraw cane twirl on ones; ease-out coin drop; dissolve 12 f.
- CH (characters): head 22-30 % W in the S2 MS and 6.4 % W in the S3 wide; boss 3.3 H tall; lip-sync 1.8 f per shape; blinks 2 f.
- IA (imagery and assets): true-3D props (calendar, tool box, thermometer, caliper, coin, paper, umbrella, deckchair, lamps); painted faceted cliff backdrop.
- AV (audio-visual): calendar pages tear on the month words; the rail heats on "groaning"; the coin lands just before "coin".
- EXTRA: thermal false-colour ramp as a story device; a same-setup hard cut with a character pop-in; 3D-shaded hats and props on 2D characters.

## NEW vs master guide (evidence)
1. **A same-setup hard cut inside a camera move** (f1322): the boss pops in while the camera jumps 8 % in scale. The guide only lists hard cuts as comic snaps or bookends [uncertain whether it is a cut or a keyframe glitch].
2. **Caption lead is longer**: median -5 f (range -2 to -8, n = 33) before the words.tsv word start. The guide says 0-3 f before [uncertain: tsv timing].
3. **Captions are not in sentence case**: "in May." f1205, "by" f1257, "Barely" f1279.
4. **Lip-sync is faster**: 1.8 f per mouth shape (f1369-1434, 36 changes). The guide says 2-4 f.
5. **Thermal false-colour ramp on rails as an FX device**: S1 about 80 f from violet #5b0e8f to yellow #e9bd3b (f1160-1240); S3 12 f from blue to white-hot (f1509-1521), with sparks f1520-1530. This is not in guide m.5.
6. **Apparent camera roll during pushes**: -8.8 deg over f1168-1234 (-0.1 to -0.26 deg/f); +4.8 deg over f1447-1470. The guide says no roll except on dives [uncertain: may be orbit parallax in the similarity fit].
7. **Head turn = snap with one back-of-head in-between** (f1422), with hair and sweat drop mirrored on f1423.
8. **Prop twirl drawn on ones at about 90 deg/f** (cane f1351-1366), while the body stays rigid.
9. **Coin "drop" is an ease-out tween, not gravity** (steps 433, 157, 135, 15 px/f, f1238-1242).
10. **Costumes carry cel shadow bands and textures**: vest dotted with stitch seams, shadow #9d761e; jacket darker teal band. The hats (bowler gloss) and cane knob are 3D-shaded on otherwise flat 2D characters.
11. **Boss is tall**: 3.32 H (guide 2.4-3.2), legs 1.41 H, torso 1.04 H wide (heavy-character range).
12. **Worker outline 17 px = 5.3 % H at H 320** (f1350 row 900, both sides). This is above guide m.6's 2-3.5 % [uncertain: no ring tool].
13. **S3 has hold share 0** over 118 f with two big swings (peaks 5.1 and 3.6 % W/f). S1/S2 hold shares are .32/.30, longest still 26 f (0.87 s), which is inside the guide's "no hold > 1.5 s".
14. **Wide-shot head 6.4 % W** (T, f1564), below the guide's 8-23 % for wides.
15. **Dissolve is 12 f** where the auto detector reported 4 f (blendfit .10 -> .97 over f1435-1446).

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 12 f, linear core, weights .10 .18 .27 .38 .49 .60 .70 .79 .87 .92 .96 .97 (f1435-1446, blendfit)
2. macro_push = scale 1.68 over 67 f, ease-in-out, peak speed 0.66 % W/f at mid (f1168-1234)
3. crane_reveal = scale 0.74, tilt 46.7 % W over 26 f, ease-in-out, peak at 37 % of the move (f1322-1347, flag marker)
4. two-shot push = scale 1.52 over 40 f, peak 1.6 % W/f at 50 % (f1354-1393)
5. swing_peak_speed = 5.1 % W/f (f1501), swing length 51 f, ease-in-out (f1471-1521)
6. hold_share = 0.30-0.32 in dialogue/macro shots, 0.0 in the payoff swing shot; longest still 20-26 f
7. parallax FG:BG = 2.15 (pan f1480-1496), 1.87 (push f1200-1215)
8. lipsync_frames_per_shape = 1.8 f mean (36 shapes / 65 f, f1369-1434)
9. blink = 2 f (3 of 3, worker)
10. head_turn = 2 f, 1 in-between drawing, mirror the face (f1422-1423)
11. prop_twirl = redraw on ones, about 90 deg/f, 15 f (f1351-1366) [uncertain rate]
12. coin_drop = 4 f ease-out tween, steps 433/157/135/15 px (f1238-1242)
13. heat_ramp = violet #5b0e8f -> magenta #cd35e7 -> red #c23d44 -> orange #e9a041 -> yellow #e9bd3b over 80 f (slow) or 12 f to white (fast, + 11 f spark burst)
14. caption_lead = -5 f median before the word (n = 33) [uncertain]; dwell mean 12 f, range 3-20
15. boss proportions: torso 0.92 H tall x 1.04 H wide, legs 1.41 H, total 3.32 H, legs 5.9 % H thick, arms 7 % H (f1350/f1400)
16. eye spacing 27-28 % H; eye centre 46-47 % of head height above the chin (W and B)
17. limb thickness 5.6-5.9 % H (W leg 18 px at H 320, B leg 20 px at H 340)
18. calendar page flips as time markers: 5-6 f per page, flying up-left, cued within ±6 f of the month word

## Open [uncertain] items
- S1 first frame (auto join 1080 not checked; outside range).
- Whether f1322 is a true cut or a keyframe discontinuity.
- Outline widths (no ring tool; hair and hats contaminate).
- Head aspect (tops hidden by hats).
- Boss torso tilt during the lean; cane rotation rate.
- Worker stand-up timing (mixed with the crane).
- Caliper and coin-out timings; gap-closing timing.
- Flag loop length (only a half period seen while the camera was still).
- The parallax 6.15 value; the S2 crane tool scale (0.355) against the flag marker (0.74).
- The words.tsv offset that sets the caption-lead finding.
- T's face at 69 px.
