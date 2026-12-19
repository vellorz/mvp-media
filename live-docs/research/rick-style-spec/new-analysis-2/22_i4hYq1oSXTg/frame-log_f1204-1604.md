# Frame log: 22_i4hYq1oSXTg "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1204-1604

- Range: f1204-f1604 (t 40.10-53.43 s), 401 frames. **All 401 frames viewed** on every-frame sheets; joins, the cloth rip, the torch moves and the range end also viewed as single-frame strips.
- Sheets opened (in order): sheet_f1177-1200 (context), f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584, f1585-1608, f1609-1632 (context). 19 sheets.
- Strips and single frames (scratch /root/work/zoom/22_f1204_*): j1 1209-1220, j2 1300-1309, j3 1350-1361, j4 1403-1414, j5 1448-1459, j6 1519-1530, rip 1458-1481, torch 1482-1517, s6end 1597-1608; full-res f1250, f1290, f1340, f1420, f1500 (crop 60,600-620,1450 and 4x zooms of outline).
- Tools: PIL/numpy/scipy scripts in /root/work/zoom/22_f1204_scripts/ (blend.py dissolve weights, moves.py camera moves from camA.csv by definitions s.5 + amendment v3.1, head.py/comps.py white-fill head boxes, ring.py radial outline scan, prof.py dark-run profiles, k-means palette). rea-video not needed (frame files used directly).
- /root/work/out/22_i4hYq1oSXTg/VIDEO.md **does not exist**: shot-boundary comparison skipped.
- Older every-frame log of this video not read. Shot convention used here: a shot runs from the first blended frame of its incoming join to the last blended frame of its outgoing join (shots overlap by the dissolve). Duration given join-midpoint to join-midpoint.

## Shot table
| shot | frames | dur (mid to mid) | in | out | content |
|---|---|---|---|---|---|
| S0 | (<1204)-1216 | tail only | - | J1 | army charge on grass with umbrella general (started before range) |
| S1 | 1212-1306 | 90 f, 3.00 s | J1 dissolve 5 f | J2 | group on the city wall: C1 inventor deadpan, C2 soldier, C3 officer, C4 clerk scream at him; cart behind |
| S2 | 1302-1357 | 51 f, 1.70 s | J2 dissolve 5 f | J3 | view over parapet to army on plain; C5 grinning soldier rises into frame |
| S3 | 1353-1410 | 53 f, 1.77 s | J3 match dissolve 5 f | J4 | wide army mass advancing on grass, boar banners, linear truck |
| S4 | 1406-1454 | 44.5 f, 1.48 s | J4 dissolve 5 f | J5 | close row of enemy soldiers (C6), shouting then grinning teeth |
| S5 | 1451-1528 | 72.5 f, 2.42 s | J5 dissolve 4 f | J6 | C1 rips cover off the cart (fuse box), torch, lights rope |
| S6 | 1522-1604+ | >= 80 f (continues) | J6 dissolve 7 f | (after range) | close-up of fuse rope, spark races up and splits into 82 fuses |

## Joins (definitions s.7; first/last blended frame by eye on strips, blendfit as check)
| join | first-last blend | len | type | bridge | auto candidate |
|---|---|---|---|---|---|
| J1 | 1212-1216 | 5 | dissolve | umbrella disc top-right -> pagoda eave top-right (weak) | 1213/4: confirmed (start -1 f) |
| J2 | 1302-1306 | 5 | dissolve | row of heads at mid-height -> army band at the same height | 1301/4: confirmed |
| J3 | 1353-1357 | 5 | match dissolve | helmeted head + army band -> helmeted army band, same y | 1352/4: confirmed |
| J4 | 1406-1410 | 5 | dissolve | crowd band -> near soldiers at same height | 1407/4: confirmed |
| J5 | 1451-1454 | 4 | dissolve | red plume of C2 left third -> same soldier's plume left third | 1452/6: confirmed (start -1 f, shorter) |
| J6 | 1522-1528 | 7 [+-1 uncertain] | dissolve | fuse box on cart -> fuse box close-up | 1520/8: confirmed |
None rejected, none missed (checked 1600-1608 for a hidden cut at the camA speed dip at f1602: continuous, no join). Blendfit weights are contaminated by camera motion (residual 20-50 grey levels), so eye readings are used. Median join 5 f: shorter than the guide's default 6-12 f.

---
## S0 (tail, 1204-1216)
0. Ends with J1. 1. Camera: compound push-in x1.138 + pan +3.3 % W in 8 f (1204-1211), linear, ~0.9-1.1 % W/f, still moving into the dissolve (outgoing move into join, as guide b). 2-5. Umbrella general and spearmen same as before range; no new action measured. 6. Real 3D grass with DOF, painted mountains, dust haze. 7. "charges." until 1204, "Everyone" from 1205. 9. Changes: camera continuous; caption 1205.

## S1 (1212-1306) wall group, "Everyone screams at him ... he just watches them"
0. 1212-1306, 90 f. In J1 (5 f), out J2 (5 f).
1. Camera (camA, threshold 0.05): 1216-1219 still (4 f); 1220-1271 slow push-in x1.057 (0.05-0.16 % W/f, linear; visually near-static drift); **1272-1296 push-in x1.77 + tilt 9.4 % W in 25 f, ease-in-out** (speeds 0.18 at 1272, 2.47 peak at 1283, 0.05 at 1296; peak 2 f before "watches" word f1285); 1295-1301 hold (5 f still) on C1 and C2 faces. The push is centred on C1's face, which stays locked near x 50 % while others leave frame. Hold 8 / move 77 frames. Parallax: walls, cart and characters at one depth; mountains far; no truck so ratio n/a. Lens ~28-35 mm, eye level, slight low angle; background mountains soft (DOF).
2. Characters (first seen):
 - **C1 inventor** (measure f1500, crop 60,600-620,1450): head fill W H = 193 px (17.9 % W), fill 149 px tall (aspect 0.77, top cut by headband/hair); round head. Fill #faf7f6. Outline dark #221c22, radial scan 4-15 px, clean scans ~10 px (5 % H) [uncertain, hair/collar contamination]; at f1290 (H = 356 px, 33 % W) clean scans median ~12 px (3.4 % H). Hair: dark curly cap wrapping the sides; white headband. Eyes: dash half-lid ovals, height ~6 % H, spacing 31 % H, at ~55 % head height; small brows; no nose; small mouth. No neck. Torso: white tunic with belt and buckle, 1.18 H tall x 0.75 H wide, straight-sided rounded rectangle. Arms: thin dark lines (curved noodle) mostly hidden. Legs: single dark stick lines, ~12 px (6.2 % H), straight (rigid, no knee seen), 1.22 H; feet small L ticks. Total 3.47 H. Flat colour, no shading; takes scene tint.
 - **C2 soldier** (f1500): H = 199 px, fill aspect 0.70 (helmet and beard cut fill). Steel dome helmet with brass studs and red plume (costume cue); brown beard. Eyes spacing 19 % H (close-set). Coat: navy #28325e with yellow stud dots (textured costume), 1.05 H tall x 1.13 H wide (heavy), red skirt flaps; belt. Legs dark sticks ~12 px, 1.43 H; total ~3.2 H.
 - **C3 officer**: navy peaked cap, orange beard, green plaid coat with strap; same head/leg construction. **C4 clerk**: small, round glasses, pale green pinstripe robe, helmet. Not measured [uncertain].
3. Actions: C2 walks in from left 1213-1226 (under dissolve, tween slide, no readable cycle); C2+C3 lean in on C1 1237-1250 (tween, torso tilt ~15 deg [estimate]); C3 snaps arm out pointing 1253-1256 (snap, arm straight), held to ~1271. Holds: C1 body 1217-1301 (85 f, only face unchanged deadpan), others hold 1256-1281 while mouths move.
4. Faces: C1 deadpan half-lid throughout (no swap); C3 and C2 angry shouting mouths 1218-1281, mouth shape every ~3-5 f [uncertain] (lip motion on a narrated, unquoted line: NEW vs guide c); C2 furious closed mouth at 1283, raised-brow side glance 1293.
5. Assets: torch flame on cart, flicker loop 1215-1301; cart wheels static.
6. Graphic: true 3D set (stone parapet, flagstone floor with painted mottling and thin dark joint lines ~2-3 px, pagoda eave), painted cloud sky. Palette f1260: #ab8d70 floor, #4f86d5 sky, #dbcfbe, #2e1f20, #656757. luma 0.52, p2 0.07, p98 0.98, sat 0.42. Key: warm sun from upper left, long soft shadows across floor. Mountains blurred.
7. Captions: see table below (Everyone ... them).
8. Sound picture: 1215 footsteps, 1218 shouting, 1273 whoosh on crash push.
9. Changes: camera start 1220, camera change 1272, 1296; pose 1213, 1237, 1253; face swaps ~6; text 10. Longest run with only caption/mouth change: 1257-1271 (15 f).

## S2 (1302-1357) "closer and closer until they're"
0. 1302-1357, 51 f.
1. Camera: one move 1307-1352, push-in x1.176 + tilt 5.1 % W, ease-in-out (0.53 at start, 0.34 mid, 0.12 end; decelerating). Hold 0 frames. Layers: parapet FG (sharp), army band MG, painted fields BG (toon-banded farmland cards). Camera high, looking down from wall.
2. **C5** grinning enemy soldier: spiked steel helmet with rivets, hair sides, yellow tabard with black horse emblem, noodle arms ending in round dark ball hands. Head ~240 px [estimate from sheet; caption breaks fill].
3. Actions: C5 rises from behind parapet 1311-1326 (rigid translate, tween, 15 f); hands-on-head 1325-1327 then arms snap wide, elbows bent down 1328-1331 (snap 3-4 f); hold 1331-1355 (25 f).
4. Faces: C5 sly smirk 1323, toothy grin 1324 to end.
5. Assets: army crowd shuffles in place (crowd cycle), banners flap.
6. Painted flat fields with stripe texture, small tree props; palette f1330 #546e55, #69a63f, #a49564, #252818, #d3c6b4; luma 0.45.
7. **Caption overlaps C5's face 1322-1353** (caption band crosses forehead): NEW confirmation of the guide's "captions over faces" note.
8. 1311 helmet rises, 1328 arms snap.

## S3 (1353-1410) "packed shoulder to shoulder, close"
1. Camera 1358-1405: truck/pan, -60.6 % W in 48 f, **linear** (1.13-1.36 % W/f constant, fit err 0.004), scale 1.01. Banners (nearest) cross fastest, mountains slowest: 3 layers; FG:BG ratio not measured [uncertain].
2. C6 crowd: hundreds of identical cards, yellow tabards, chevron shields, spiked helmets.
3. Crowd advance cycle, legs hidden in grass, cadence not measurable [uncertain].
5. Boar banners cloth flap 1372-1408.
6. Real 3D grass FG (dark, sharp), painted 3D mountains with haze. Palette f1380 #1d3918, #516f58, #7d99be, #d4d5e0, #c7ac2e; luma 0.38, sat 0.50.

## S4 (1406-1454) "enough to see their teeth. That's"
1. Camera 1411-1450: push-in x1.491 + pan -15.6 % W, speed 0.46 -> 0.91 (1431) -> 0.50, labelled linear by template, visually a smooth ease-in-out (p = 0.49). Hold 0.
2. C6 close row: heads 205 px (aspect 0.74) and 181 px (0.94) at f1420; beards, spiked helmets, yellow coats with horse emblem.
3. Bodies hold 1411-1450 (40 f); only faces change.
4. Faces: open-mouth shouts 1411; grins with clenched teeth from 1429 ("teeth" word f1426, +3 f); toothy grins on all four by 1437.
6. Palette f1430 #1f301e, #7697ce, #d0d4e5, #4c685d, #c29f27; luma 0.48.

## S5 (1451-1528) "when he rips off the coat and lights the rope. The spark"
1. Camera: near hold; drift 1471-1486 x1.02, slow push 1494-1521 x1.044 linear (0.06-0.15 % W/f); **1-frame jolt at f1461** (scale 1.013 then back) at the start of the rip; still frames 14 of 67, longest 7.
2. C1, C2 full bodies (measure sheet above, f1500).
3. Actions: C1 grabs and pulls the cover 1458-1468 (tween, head side-look); cover flies up-right off frame 1468-1478; torch move from C2 1478-1490; torch lowered to rope end 1490-1500 (tween), held 1500-1512 while rope lights; torch lifted upright 1513-1517 (snap). Holds: C2 body 1458-1477, C1 1469-1489, C2 1500-1521.
4. Faces C2: smug 1458, squint 1461, shock O-eyes open mouth 1464-1480, squint 1481, wink grin 1482, smug half-lid 1485, brow changes 1488, 1491, 1496. C1 side-look 1459-1463, deadpan front 1464 onward.
5. Cover: cloth flap, ease-in, flips to show cream underside; rope ignition glow 1500-1521.
6. Palette f1490 #407cd4, #b28f68, #ead1a0, #443a31, #8baadd; luma 0.57, p2 0.12. Fuse box: wooden case with grid of brass-ringed holes, orange glow inside.

## S6 (1522-1604, continues) "races down it and splits into 82 tiny"
1. Camera: 1529-1574 crane up / tilt following the spark (ty +25.3 % W, ease-in, 0.15 -> 1.06 % W/f); 1575-1602 compound pan -29 % W + tilt 21.7 % W, ease-in-out, settling at 1602 (0.05); 1603 a new crash push-in starts (0.56 -> 5.4 % W/f by 1610, past range). Object-follow: spark held in the lower-centre of frame. Scale from the similarity fit (0.90) is unreliable here (strong parallax, close 3D set) [uncertain].
5. Spark: bright point travels along the rope 1529-1566 (linear), rope behind it turns black 1550 on; flame reaches the bundle and splits 1562; glow spreads up the 82 fuses 1562-1604 (particle burst, ease-out), bloom grows (p98 0.91, luma 0.59).
6. Real 3D props with gloss and bloom; no outlines on props. Palette f1580 #e4c16e, #c38d38, #f0dea7, #594030, #7989bd.
8. 1529 fuse sizzle, 1562 flare, 1603 whoosh.

## Captions (on/off, VO word frame = round(t*30)+1, offset = on - word)
Everyone 1205-1217 (-2), screams 1218-1233 (-1), at him 1234-1240 (0), to do 1241-1252 (+1), something, 1253-1267 (-2), but 1268-1271 (-2), he just 1272-1281 (-1), watches 1282-1295 (-3), them 1296-1299 (-1), get 1300-1304 (0), closer 1305-1321 (-1), and closer 1322-1341 (+1), until 1342-1350 (-3), they're 1351-1353 (0), packed 1354-1363 (0), shoulder 1364-1377 (-2), to 1378-1379 (0), shoulder, 1380-1393 (-1), close 1394-1404 (-5), enough 1405-1411 (0), to see 1412-1419 (+1), their 1420-1423 (0), teeth. 1424-1439 (-2), That's 1440-1449 (-4), when 1450-1454 (-3), he rips 1455-1467 (-1), off 1468-1473 (0), the 1474-1476 (0), coat 1477-1484 (0), and 1485-1489 (-1), lights 1490-1500 (-2), the rope. 1501-1513 (0), The spark 1514-1531 (-5), races 1532-1546 (-2), down it 1547-1557 (-2), and 1558-1561 (-3), splits 1562-1575 (-2), into 82 1576-1601 (0), tiny 1602-(1614). All hard swaps, no pop, no gaps; 1-2 words; captions span every dissolve at full opacity. Median offset -1 f, range -5..+1. Dwell 2-26 f, median ~11 f.

## Counts summary
Shots 7 (5 complete), joins 6 (all dissolves, 4-7 f), camera moves 12, characters 6, actions 10, holds 6, face swaps logged 16, lip-sync runs 2, assets 7, caption events 39 in range (40 incl. "charges." tail). Visual-change classes: camera start/change ~14, pose ~10, face ~16+, prop/FX ~7, text 39. Hold share: S1 0.09, S5 0.21, others 0.

## NEW vs master guide
1. Joins here are 4-7 f (median 5 f), below the guide's default 6-12 f (J1-J6).
2. Crash push x1.77 in 25 f, eased, peaking 2 f before the word "watches" (f1283 vs f1285): matches rule a8 "camera hits on the word", with a precise size.
3. Shouting characters move their mouths on narrated (not quoted) lines (S1 1218-1281): exception to guide c "lips move only on quoted lines".
4. Caption over a face (S2 1322-1353), confirms m.5.
5. Linear constant-speed truck (S3, 1.3 % W/f, err 0.004): a non-eased move.
6. One-frame camera jolt on an action start (f1461), smaller than #22 f1138 jolt.
7. Legs are single dark sticks ~6 % H, straight in every frame seen (rigid, no knee) on C1/C2: no bent knees, against m.2 "knee bent in every effort pose".
8. Hero full-body characters 3.2-3.5 H tall, torso 1.05-1.18 H (above m.2 target 0.7-1.05 H).
9. Shots in this escalation run 1.5-3.0 s, 4 of 6 under 2.5 s.

## CLONE SPEC
- dissolve_len = 4-7 f, median 5 f (J1-J6)
- crash_push = x1.77 scale over 25 f, ease-in-out, peak 2.47 % W/f at 11/25, peak 2 f before the stressed word (S1 1272-1296)
- slow_push_drift = 0.05-0.16 % W/f, x1.04-1.06 over 30-50 f (S1 1220-1271, S5 1494-1521)
- crowd_truck = 1.3 % W/f linear, 60 % W in 48 f (S3)
- follow_cam = crane/tilt with the moving spark, ease-in to 1.0 % W/f then 2.0 % W/f pan (S6 1529-1602)
- escalation shot length = 1.5-3.0 s (S1-S5)
- head_fill_MS = 18 % W (193-199 px) in two-shot wides; 33 % W (356 px) at crash-push end (f1500, f1290)
- outline = ~10-12 px, 3.4-5 % H [uncertain]
- body = total 3.2-3.5 H, torso 1.05-1.18 H, legs 1.2-1.4 H, legs one dark straight stick 12 px (6 % H) (f1500)
- eye spacing = 19-31 % H, dash/half-lid eyes, no nose
- body hold = 20-85 f while faces swap every 3-17 f (S1, S4, S5)
- arm snap = 3-4 f, no overshoot (C5 1328-1331, C1 1513-1517)
- caption = 1-2 words, on -1 f median (range -5..+1), hard swap, spans dissolves
- grade day = luma 0.45-0.59, p2 0.05-0.14, p98 0.91-0.98, sat 0.42-0.50; night not in range
- palette: sky #4f86d5/#407cd4, flagstone #ab8d70/#b28f68, gold #c29f27, grass #1d3918, glow #e4c16e

## Open [uncertain]
Outline width (hair/collar contamination); C3-C6 body proportions not measured; crowd cadence; parallax ratio S3 (not measured); torch hand-over owner at 1490; J6 end +-1 f; S6 scale sign (parallax); mouth-shape rate in S1; all sound events are picture-only.
