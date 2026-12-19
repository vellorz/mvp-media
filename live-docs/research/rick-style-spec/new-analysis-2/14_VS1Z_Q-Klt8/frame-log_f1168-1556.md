# Frame log v3: #14 14_VS1Z_Q-Klt8 "The Ancient Jar That Warned an Empire" (35,154,460 views), frames 1168-1556

- Video 1080x1920, 30 fps, 1945 f. Range f1168-f1556 = 389 frames (t 38.90-51.83 s). **All 389 frames viewed** (every frame on the every-frame sheets, plus single-frame strips through every fast or ambiguous stretch).
- Measurement is independent: the older every-frame log for this video (../frame-logs/) was NOT read. Definitions: definitions_v3_2026-11-20.md (sections 1-8, 11 used). Vocabulary: VOCABULARY.md. Master guide read: top block, sections a-f, m.
- **/root/work/out/14_VS1Z_Q-Klt8/VIDEO.md does not exist** (folder holds only shots/ and stems/). The shot-boundary comparison against it was skipped.
- Sheets opened (19, in order): sheet_f1129-1152 (context before), f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584 (context after).
- Single frames / strips opened (scratch /root/work/zoom/14_f1168_*): full-res f1185, f1225 (head, body), f1290 (whole guard, head edges zoom), f1345 (body, head); strips f1164-1211 (inventor face), f1216-1251 (guard A), f1252-1307 (guard B), f1314-1381 (feet), f1312-1380 (inventor face), f1384-1421 (inventor S4), f1397-1406 (tower, full res crop), f1403-1408 and f1414-1419 (camera jolts), f1452-1463 (join 4).
- Tools: python PIL/numpy/scipy/OpenCV (pixel scans, flood-fill head masks, dark-blob eye finder, blend-weight fit `14_f1168_blend.py`, template tracking), camA.csv (camera track A) segmented with the v3.1 rule (`14_f1168_moves.py`: speed_f = sqrt(tx²+ty²+(50(s-1))²), moving >= 0.05 %W/f, runs >= 4 f, gaps <= 2 bridged, blend frames excluded, ease = best template fit). Narration words: transcripts/txt/14_VS1Z_Q-Klt8.words.tsv (frame = round(30 t)+1).
- Shot convention used here: a shot starts at the first blended frame of its incoming dissolve and ends on the frame before the first blended frame of the outgoing one.
- Not done: SFX audio fields (definitions amendment v3.2: per-event SFX is [uncertain] project-wide); a second-tool camera check (camB) was not used, so camera rows are tool-A plus eye only.

## Shot table

| # | first f | last f | dur f / s | in | out | content |
|---|---|---|---|---|---|---|
| S1 | (<1168; auto join 1111, outside range) | 1212 | 45 f in range / 1.50 s (incomplete) | outside range | dissolve 1213-1218 | night, city gate interior: inventor's face behind a portcullis (CU), torches |
| S2 | 1213 | 1306 | 94 f / 3.13 s | dissolve 1213-1218 | dissolve 1307-1313 | night rampart walkway: guard A (FG, talks), guard B (BG, then MS, talks, laughs) |
| S3 | 1307 | 1378 | 72 f / 2.40 s | dissolve 1307-1313 | dissolve 1379-1388 | night road outside the gate: inventor walks toward camera, sad, lantern |
| S4 | 1379 | 1457 | 79 f / 2.63 s | dissolve 1379-1388 (night→morning) | dissolve 1458-1463 via dust haze | morning wide: inventor + dragon jar in FG; palace tower topples, explosion, crash push to rubble, tilt up the smoke |
| S5 | 1458 | (>1556) | 99 f in range / 3.30 s (incomplete) | dissolve 1458-1463 | outside range | inside the jar, top-down: pendulum, ring of rods, lamps; push-in, then orbit/roll + pull-out |

Joins in range (blend fit X ≈ (1-w)A + wB, caption band masked, anchors = last clean frames each side):

| first blend f | len f | type | weights | bridge | auto candidate |
|---|---|---|---|---|---|
| 1213 | 6 (1213-1218; 1212 and 1219 at 0.03/0.97 edge) | dissolve (match dissolve: head→head) | .12 .32 .50 .67 .83 .95 | inventor's round head (x≈540, y≈1000) → guard A's round head (x≈620, y≈1100) | 1212 len 10: CONFIRMED (start ±1, length 6-8 by 3-97 % rule) |
| 1307 | 7 (1307-1313) | dissolve (match dissolve: head→head) | .10 .25 .37 .52 .68 .82 .94 | guard B laughing head (x≈560, y≈1150) → inventor head (x≈555, y≈965) | 1307 len 8: CONFIRMED |
| 1379 | 10 (1379-1388) | time/mood dissolve (night → morning; grade flip blue → peach) | .05 .15 .27 .42 .57 .71 .84 .91 .95 .97 (anchors moving, residual 10-14: ±2 f [uncertain]) | inventor stays at x≈470 (MS night → small wide figure) | 1378 len 8: CONFIRMED (start +1 f, length 10 ±2) |
| 1458 | 6 (1458-1463) | dissolve with dust-haze bridge (outgoing frame whites out into dust 1453-1457 in-shot; incoming opens hazy and clears to ~1468) | weight fit unreliable (outgoing tilts at 4-5 %W/f); judged by eye: tower/smoke structure last visible 1459, jar lamps first visible 1458 | round smoke puffs at centre → round jar lid at centre | 1460 len 4: CONFIRMED as a join, start corrected to 1458 (-2 f), length 6 [±2 uncertain] |

No auto candidate rejected; no join missed (every sheet checked for cuts; none found 1168-1556 besides the four).

---
## S1 (… to 1212; in range 1168-1212)
**0. Timing.** In range 1168-1212 (45 f, 1.50 s); shot started before the range. Out: dissolve 1213-1218 (6 f), head→head bridge.

**1. Camera.** Tool A: move 1168-1203 (continuing from before the range), pull-out with pan: scale 0.934 over 36 f, pan -2.66 %W, tilt -1.64 %W, ease-out (speeds 0.27 at 1168, ~0.4 mid, 0.06 at 1198; best template ease-out, err 0.096). Frame-to-frame values oscillate ±0.4 %W between 1171 and 1196 because the large face behind moving bars confuses the track [uncertain]; by eye the arch narrows from f1153 to f1200 (more wall visible right). Camera still from 1197 to 1212 (16 f, under 0.07 %W/f). Locked: portcullis centred. Follows: no. Parallax: bars (FG) vs city/moon (BG) — pan too small (<8 f clean) for a ratio: n/a. Lens feel normal (~35 mm), eye level. DOF: background city slightly soft, bars sharp. Haze: night blue on BG.

**2. Character.** Inventor (label INV) — design sheet below (measured in S3; S1 is a CU at H ≈ 420 px ≈ 39 % W, partly hidden by bars, f1185). In S1 his face fill reads cool lavender #aeb4ed (f1185) — scene tint.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| INV | other (arrival at the bars, approach toward camera) | 1168 (began ≤1153) | 1171 | 0 | 3 | 0 | 0 | tween [uncertain] | whole figure scales/translates; body rigid | from sheets f1153-1170 he runs up and grows; settles 1171 |
| INV | turn (head to 3/4 right) | 1170 | 1170 | 0 | 1 | 0 | 0 | snap | head redraw (eyes shift right), face swap and tint swap in the same frame | f1169→f1170 |
Holds: INV body 1171-1212 (42 f); face and mouth change, sweat drop held.

**4. Face.** 1168 nervous toothy grin + sweat drop, warm-pink tint (sweat drop pops on at 1168); 1170 swap: O-eyes (round eye with dot pupil), toothy grimace, face turns lavender (1-frame tint swap); 1175-1191 lip-sync on the narrated line "for everyone to get out" (VO "everyone" f1175, "get" f1190): mouth shapes flat 1175, open oval 1176-1177, flat 1178-1180, small open 1181, open 1182-1183, flat 1184-1188, open 1189-1191 (7 shapes, 2.4 f mean); flat/sideways mouth 1192-1210; toothy grimace again 1211. No blink in 1168-1212. Eye direction: to camera throughout.

**5. Assets.** Wall torches flicker (loop cycle, left and right of arch, whole range, loop length [uncertain]); sweat drop scale-pop at 1168 (appears in 1 f, no overshoot seen).

**6. Graphic style.** Set: 3D stone arch interior with drawn portcullis (wooden bars with dark knots, iron rivet straps), outlined; BG painted night city/hill card. Palette (k-means f1190): #535180 38 %, #342b48 25 %, #76515b 20 %, #af9ebb 7 %, #5471cd 7 %. Grade f1190: luma 0.33, p2 0.08, p98 0.72, sat 0.42. Key: warm torches either side (bloom), cool moon fill; violet ambient. Laplacian variance on grid patches f1190: 46-800, median 261; Canny 2.0-11.9 %. Haze on BG; no vignette measured. Depth layers: bars FG / character MG / city BG = 3.

**7. Captions.** see table at end.  **8. Picture events.** 1168-1171 figure arrives at the bars (footsteps stop, bar rattle?) [picture only].  **9. Changes:** see counts.

## S2 (1213-1306)
**0.** 1213-1306, 94 f, 3.13 s. In: dissolve 1213-1218 (6 f, head→head). Out: dissolve 1307-1313 (7 f, head→head).

**1. Camera.** Drift 1213-1218 under threshold (in blend). One compound move 1219-1295 (77 f): push-in scale 1.352, pan 8.50 %W, tilt 8.94 %W, rot -0.8° total; best template ease-in-out (err 0.096); peak p 0.39 (smoothed speed peak ~1246-1249, 0.77-0.88 %W/f). Step sizes: 0.07 %W/f at 1220, 0.47 at 1257 (middle), 0.04 at 1293. Phases: slow creep 1219-1232 (scale 1.017), fast truck/push 1233-1263 (scale 1.246, pan 6.76, tilt 5.90 %W) that carries guard A out of frame right (exits 1247-1251) and re-frames on guard B, then slow push 1264-1287 (scale 1.063) settling to a hold. It is a hand-off: the camera leaves the speaker of the first line ("Hey, it's the toy guy", ends 1245) for the speaker of the second line ("Did your frogs…", starts 1255). Hold 1288-1306 (19 f; speeds 0.02-0.08). Locked: tower/hill BG nearly fixed; follows: re-frames to guard B, holds him at x≈55-60 % W, head at y≈58 % H.
Parallax 1242→1247 (template track): tower top moved 14 px, hill 4 px, guard B head ≈150 px [match 0.41, uncertain], guard A head ≈270 px [match 0.54] → 3 layers (FG guard A, MG guard B + wall, BG tower/hill/sky); FG:BG ≈ 20:1 [uncertain]. Lens: wide-ish (strong convergence of walkway and wall, ~24-28 mm feel), camera at head height of guards. DOF: none visible; BG hill painted softer.

**2. Characters.** Guard A (GA, first seen 1213 in the dissolve) and Guard B (GB, first seen 1213 small in BG) — sheets below.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | parts moving / rigid | angles |
|---|---|---|---|---|---|---|---|---|---|---|
| GA | talk-gesture (raises near arm from wall to point up-right) | 1235 | 1235 | 0 | 1 | 0 | 0 | snap (no in-between, f1234→f1235) | whole arm line rotates as one piece (~35° up); hand ball follows; torso, head, other arm rigid | elbow 180 (straight line), knee n/a, torso tilt ~0 |
| GB | turn (from leaning 3/4-left to facing camera) | 1258 | 1258 | 0 | 1 | 0 | 0 | snap | head redraw + torso; arms stay on wall | elbow 180, torso tilt ~5° toward wall |
No squash/stretch, no smear, no secondary motion (plume and skirt rigid).
Holds: GA 1216-1234 (19 f; mouth/face change), GA 1235-1246 (12 f, arm up, until out of frame); GB 1216-1257 (42 f; face changes 1230, 1254, 1257), GB 1258-1306 (49 f; lip-sync, wink, laugh), and on into the dissolve.

**4. Face.** GA: lip-sync on the quoted line "Hey, it's the toy guy" 1216-1245 (≈12 shapes, ≈2.5 f per shape: open-o 1216, open 1217-1221, flat 1222-1223, small 1224-1226, open 1227, flat 1228-1229); 1230-1232 smug half-lid (eyes as lines); 1233 dot eyes; 1237-1239 O-mouth laugh; 1241 open smile; 1245 closed smile. GB: 1216 smirk (brows down); 1254-1256 wink smile; 1257 smirk; 1258-1297 lip-sync "Did your frogs get hungry again?" (≈19 shapes, ≈2.1 f per shape); 1279-1280 wink (one eye closed, 2 f); 1298 swap to laugh (^^ arcs, toothy grin), held 1298-1313. Blinks: none other. Eye direction: GA to camera; GB toward GA then camera after 1258.

**5. Assets.** Wall torches and brazier flame at left (loop cycle, whole shot); colour tint on GB shifts from pink (torch side) to blue between 1262 and 1264 as the camera moves (light cards, not a cut).

**6. Graphic style.** True 3D walkway (stone wall, crenellations, flagstones) with drawn set lines: wall joints 7 px dark navy #273773 on a #8a8fd0-ish surface (~55 % darker), with a 1 px light lip (f1290, x900/x1000, y889-896); grainy stipple/noise texture and green moss specks on wall faces. Palette f1260: #725b94 36 %, #393e75 21 %, #315dc9 21 %, #a48fbf 13 %, #3c1c38 7 %. Grade f1260: luma 0.37, p2 0.08, p98 0.76, sat 0.52. Lighting: warm torch key from left/rear (pink cast), cool moon ambient; contact shadow ellipse under GA (ground L 56 → 40). Laplacian variance f1260 patches 3-2623 (median 766; several patches include lines/characters); Canny 0-13.6 %. BG: painted hill with river-like swirl lines, tower with glowing door, moon with bloom. In-world lettering: none. FX: none.

**8. Picture events.** 1235 arm snap [picture only]; 1298 laugh [picture only]; 1233-1263 fast camera truck (soft whoosh?) [picture only].

## S3 (1307-1378)
**0.** 1307-1378, 72 f, 2.40 s. In: dissolve 1307-1313. Out: dissolve 1379-1388 (time dissolve).

**1. Camera.** Tool A: no move. Every frame 1314-1378 is under 0.05 %W/f (0.015-0.044); per-frame scale 0.9993-0.9996 = a sub-threshold pull-out of about 4 % over 65 f (product 0.96) [uncertain]. By the v3 definition this whole shot is a hold: 65 still frames out of 65 non-blend frames (2.17 s). What the camera stays on: the inventor centred (x 46-52 % W) in front of the gate, gate locked top-right. Parallax n/a. Lens ~35 mm, eye level slightly high (looking down the road).

**2. Character.** INV — design sheet below (measured at f1345).

**3. Actions.**
| char | class | start | end | type | cadence | notes |
|---|---|---|---|---|---|---|
| INV | walk (toward camera, drifting left) | <1307 | 1378+ (into dissolve) | cycle | ≈17 f per step [uncertain] | head-centroid track (pink mask) chin-y lows at 1338, ~1356, ~1374 and highs at 1331, ~1348, 1366 → period ≈17-18 f; bob 950→1002 px centroid = ≈21 % H [uncertain: includes head tilt]; head x drifts 558→467 px (left) and head width grows 217→293 px (approach) over 64 f; feet: one shoe drawing alternates under the robe hem (left shoe 1325-1330, other 1331-1338…), poses per step [uncertain]; lean ≈0°; feet slide [uncertain]; lantern swings with the step |
Holds: none (cycle runs the whole shot); face keeps changing.

**4. Face.** Sad face (worried ^-brows, curly moustache, no mouth) from 1311; blinks (eyes to curved lines) 1319-1320, 1329-1330, 1339-1340 (2 f each, every 10 f); 1341-1366 open sad; 1367/1368 eyes close (resigned) and stay closed to the dissolve.

**5. Assets.** Lantern in hand: swing (pendulum with the step) 1311-1378, on ones [uncertain]; wall torches flicker (loop); grass blades static.

**6. Graphic style.** 3D road (cobbles drawn as dark ellipses), fence, haystack, castle wall with masonry joints ~8-9 px dark (f1343 col 540 y343-356), banners, lit windows; moon with bloom top-left. Warm lantern pool of light on the road (pink #d3a8b9) — the character's face is lit pink by it (#f0bfdc), versus lavender in S1. Palette f1343: #585087 30 %, #7670b2 23 %, #3a2f58 20 %, #2043a2 18 %, #d3a8b9 6 %. Grade: luma 0.35, p2 0.09, p98 0.79, sat 0.52. Long cast shadows of fence/road edge (pale violet light streaks diagonal, f1315-1378). Laplacian variance f1343 median 1078 (206-3313); Canny 2.9-18.8 %.

**8. Picture events.** footsteps every ≈17 f (1338, 1356, 1374) [picture only]; lantern creak [picture only].

## S4 (1379-1457)
**0.** 1379-1457, 79 f, 2.63 s. In: time dissolve 1379-1388 (night → morning, palette flip blue-violet → peach; matches guide rule 15). Out: dissolve 1458-1463 with dust-haze bridge.

**1. Camera (tool A + eye; six beats in one take).**
| start | end | type | size | easing (step sizes) | notes |
|---|---|---|---|---|---|
| 1384 | 1404 | pull-out (slight tilt) | scale 0.933, tilt 0.96 %W | ease-out (0.20 → 0.18 → 0.10 %W/f) | begins inside the dissolve |
| 1405 | 1415 | shake (impact jolt) | 1-frame punch-in scale 1.058 + 1.32 %W down at 1405, then settle scale 0.934 over 10 f | snap in, ease-out back (0.71, 0.36, 0.08) | tower impact frame 1405 |
| 1416 | 1418 | shake (second jolt) | scale 1.049, pan 0.87, tilt 0.71 %W in 1 f, settle 2 f | snap | same frame as caption "was a" and VO "was" (1416) and the inventor's body turn |
| 1419 | 1427 | crash push-in + tilt up | scale 2.118, pan 11.9 %W, tilt 64.4 %W in 9 f | ease-in-out (1.15, 15.76 peak at 1423, 1.06) | peak speed on VO "pile" f1423 exactly; caption "pile of" on at 1423. Tracker inliers fall to ~200 [size uncertain ±10 %] |
| 1429 | 1440 | tilt up (+push) | scale 1.082, tilt 7.0 %W | ease-in-out (0.15, 1.09 peak 1435, 0.17) | up the smoke column; hold 1441 (1 f) |
| 1442 | 1459 (into join) | tilt up + push into the dissolve | scale 1.243 (to 1457), tilt 38.9 %W (to 1457) | ease-in, linear speed ramp 0.32 → 4.61 %W/f at 1457 (5.4 at 1459) | speed ramp into the join |
Hold frames: 1 (1441) of 69 non-blend frames. Locked: none. Follows: debris/smoke column (object-follow upward 1429-1459). Parallax during the pull-out: FG jar/inventor vs BG palace — move too small; n/a. DOF: FG grass and jar sharp, palace soft with heavy aerial haze; in the crash push the palace is soft and dusty. Lens: wide establishing (~28 mm) then tele feel after the push.

**2. Character.** INV small in FG (head ≈ 70 px, ≈6.5 % W, f1390), seen from the front then from behind.

**3. Actions.**
| char | class | start | end | type | notes |
|---|---|---|---|---|---|
| INV | turn (head swapped to back-of-head, no face) | 1397 | 1397 | snap | f1396 O-eyes → f1397 blank head; body still front-facing |
| INV | turn (whole body to back view; hair bun now visible) | 1416 | 1416 | snap | same frame as camera jolt 2 |
Holds: INV 1384-1396 (13 f; face changes), 1397-1415 (19 f; nothing changes on him); leaves frame bottom in the crash push 1420-1422.

**4. Face.** 1384-1388 dot eyes; 1389-1391 half-lid "- -"; 1392 open mouth; 1393-1396 O-eyes + small o mouth (alarm on "the palace"); 1397 face gone (back of head).

**5. Asset physics.**
- Palace tower topple 1398-1404 (fall / rigid rotate about its base): tilt from vertical ≈0, 3, 12, 25, 40, 58, 75, 88° at 1397-1404 → rotation steps 3, 9, 13, 15, 18, 17, 13 °/f (accelerating; mean 12.6 °/f). Tip y (px @1080, ±10, read from f1397-1404 full-res crop): (1397,258) (1398,263) (1399,272) (1400,287) (1401,317) (1402,375) (1403,467) (1404,583). Quadratic fit R² 0.992, g ≈ 17,700 px/s² = 9.2 screen heights/s² (accelerating per definition 8; a cubic fits better, R² 0.9996 — rotational topple). No squash, no blur, no bounce; on ones. Impact on 1405 (disappears into dust).
- Impact dust burst 1405-1420: flat-shaded round puff cards (toon smoke), particle burst, ease-out growth; debris chunks (dark-outlined pebbles) thrown up 1406-1457 and falling slowly (float more than fall [uncertain]).
- Smoke column (stream/flow) 1406-1457: stacked round puffs, warm peach lit side / violet shade side (two-tone cel), rising; reaches frame top within ≈6 f (1406-1412) [uncertain].
- Ground dust wave 1406-1418: a horizontal band of dust rolls toward camera across the fields (expanding band, ease-out).
- Birds (crowd cycle, flapping flock, 6-8 silhouettes) 1418-1430, flying out top-right during the push; wing drawings change every frame (on ones) [uncertain].

**6. Graphic style.** Painted morning valley: walled city on the plain, mountain, sun bloom top-left, rows of round trees, road curve; FG 3D props (dragon jar — dark stone with gold dragon heads, toads, cauldron, easel, lantern). Palette f1395: #deac7b 23 %, #a28a5a 22 %, #7b6f46 22 %, #f7d5ac 20 %, #4f443f 10 %; f1435 (dust): #f2b788 36 %, #fcd9aa 27 %, #d69a73 21 %, #a77965 10 %, #716942 4 %. Grade f1395 luma 0.60, p2 0.14, p98 0.98; f1435 luma 0.72, p2 0.38, p98 0.97 — far above the guide's 0.33-0.56 day band (dust whiteout). Strong aerial haze on the city; sun rays. Laplacian variance f1418 median 159 (1-406). City edge lines thin (≈2-3 px [uncertain]).

**8. Picture events.** 1399 tower starts to lean (creak); 1405 impact (crash + jolt); 1406-1418 rumble/dust wave; 1416 second jolt; 1419-1427 crash-push whoosh (peak 1423); 1418-1430 birds take off; 1442-1459 rising whoosh into the join [all picture only].

## S5 (1458-1556 in range)
**0.** 1458 → beyond 1556 (99 f in range, 3.30 s, incomplete). In: dissolve 1458-1463.

**1. Camera.**
| start | end | type | size | easing | notes |
|---|---|---|---|---|---|
| 1462 | 1488 | push-in (crane down toward the jar centre) with tilt | scale 1.312, tilt -14.7 %W | ease-in-out (0.24, 1.44 peak ≈1475, 0.05) | starts inside the dissolve; hold 1489-1491 (3 f) |
| 1493 | 1533 | orbit about the vertical pendulum axis, seen top-down = image roll, plus pull-out (crane up) | rot -74.8° total (peak -4.66 °/f at 1516), scale 0.779, pan -10.9 %W, tilt -11.7 %W (pan/tilt partly rotation artefact) | ease-in-out (0.27, 0.83, 0.22; template err 0.028) | rods sweep around the centre; a rod collar passes near the lens 1510-1515 |
| 1541 | 1556 (continues) | orbit/roll (same axis, same direction) | rot -21.6° in range, scale 0.964 | linear in range (0.10-0.25 %W/f) | still running at range end |
Hold frames: 1489-1491, 1534-1540 (speed < 0.05) = 12 non-blend still frames (longest 7, 1534-1540); moving 81. Locked: pendulum bob stays at frame centre (x 50 %, y ≈ 45-55 % H) during the whole orbit — the camera orbits around it. Parallax: rods (near) vs floor rings (far) move at different angular speeds in the orbit, ≥2 layers; ratio [uncertain] (rotation, not a pan: n/a by definition 6).

**3. Actions.** No characters. Holds: n/a.

**5. Assets.** Floating dust motes (float/bob, faint white specks, 1462-1556); pendulum and rods static (all motion is camera); lamp glow static.

**6. Graphic style.** Clean 3D render (no drawn outlines on most parts; thin dark edge on rods [uncertain]), brass/gold toon-shaded metal with specular highlights and bloom on the bob and lamps, god-ray light shafts from 4 lamps, soft shadows of rods across the floor rings, rivet dots (white) on rings. Palette f1520: #434250 33 %, #9f7b64 31 %, #795f52 16 %, #362828 10 %, #e0b683 8 %. Grade f1475 luma 0.49 (p2 0.16, p98 0.92, sat 0.39); f1520 0.39 (0.12, 0.86, 0.32). Laplacian f1507 median 59 (1-3667). Symmetric centre-axis framing (radial rods).

**8. Picture events.** 1458 interior ambience begins (resonant hum?); 1462-1488 push; 1493-1533 orbit whoosh [picture only].

---
## Character design sheets (H = head fill width, px @1080)

**INV — inventor ("toy guy")** — first seen in range f1168 (probably earlier in the video; not checked). Measured f1345 (crop x100-800, y600-1920) and head zoom f1345 (x340-740, y760-1110).
- Head: round, H = 254 px (flood mask, lum > 170, widest row y952; scan row 960: fill 399-650). Visible fill height 205 (hair covers the top) → visible aspect 0.81; full head ≈ round [uncertain]. Fill #f0bfdc / lit #f9c7dc in S3 (lantern), #aeb4ed in S1 (night) — takes scene tint fully. Gradient lit→shade across the head.
- Outline: dark plum #2d152f; **variable width**: lit (left) side ≈10 px (3.9 % H), shade (right) side 14-30 px (5.5-11.8 % H) (rows 920/960); chin 14 px.
- Hair: black cap with fine stripe texture + top bun, gold hairpin #ba953f with teal bead #569ea6.
- Eyes: black vertical ovals ≈21x28 px (h 11 % H), spacing ≈52 px (20 % H) [±3 %]; brows: single curved strokes (worried); nose: none; mouth: mostly hidden by curly moustache; open mouths seen in S1 (toothy grimace, O, flat).
- Ears: none. Neck: none (head sits on collar).
- Body: long robe #6c5da0 (blue-violet), orange sash #ec964d, pale collar V; robe chin→hem ≈2.0 H (1068→≈1575), width at hem ≈0.82 H; legs hidden (hem to sole ≈0.2 H); shoes black with light sock, ≈50 px (20 % H). Total height ≈3.1 H [uncertain: head top estimated].
- Arms: hidden in sleeves; one hand holds a lantern at the hip. Fingers: none seen.
- Shading: gradient + scene tint; contact shadow under feet (S3) [uncertain]; flat card facing camera, swaps to a back-view drawing (S4 1397/1416).

**GA — guard A (talks first)** — first seen f1213 (in the dissolve). Measured f1225 (crop full frame y300-1920; head zoom x420-820, y860-1260; body zoom x380-900, y1180-1820).
- Head round, H ≈ 258 px (widest rows 254-263; f1225), 24 % W. Fill lit #c1ade6, shade side #9491da (gradient). Visible fill below helmet band 170 px (aspect visible 0.66). Outline #22132a, lit side ≈10 px, shade side ≈18 px.
- Helmet: ribbed grey bowl (#877aba), tan band, red plume (#a52427), grey cheek flap. Eyes: black ovals 26x36 / 24x32 px (13 % H), spacing 61 px (24 % H), eye centre ≈122 px above chin. Mouth: dark flat line/oval 81x17 px. No nose, ears, neck.
- Torso: lamellar armour vest (grey scale tiles #4c4776 with dark gaps), rounded bean shape, chin→belt ≈192 px = 0.74 H, width ≈0.76 H; red belt with yellow buckle; maroon trapezoid skirt (#541932) to hem 1690 → neck→hem 1.88 H, skirt width ≈0.91 H.
- Arms: single straight dark lines, no elbow (rigid card), ≈20 px, round dark ball hands. Legs: two straight dark sticks below the skirt ≈10-12 px (4-5 % H), visible hem→sole ≈0.33 H, tiny dark stroke feet. Total ≈3.2 H [uncertain].
- Shading: head gradient, flat costume blocks with small highlight on scales; contact shadow ellipse ≈206 px wide (row 1730). Faces camera as a flat card.

**GB — guard B (talks second, laughs)** — first seen f1213 (BG). Measured f1290 (crop x300-1080, y500-1920; edge zooms x500-620 / x760-880, y1100-1300).
- Head round-squat; H = 284 px (row 1180: fill 534-817), 26.3 % W. Visible fill below helmet 198 px (aspect visible 0.70). Fill lit #c1ade8 → shade #9496df (gradient left→right).
- Outline #282142: lit side 7-11 px (2.5-3.9 % H), shade side 20-29 px (7-10 % H) — clearly tapered (zoom f1290).
- Eyes ≈30 px high (≈10.6 % H, merged with brows in the blob finder [uncertain]), spacing 71 px (25 % H). Brows short angled strokes. Mouth: dark rounded shapes; laugh = toothy grin with ^^ eyes.
- Torso: lamellar armour chin 1272 → 1540 = 0.94 H, width ≈0.77 H; belt #5d0f14 with buckle #a38030; skirt to frame bottom.
- Arms: straight dark lines (rigid card), ≈20 px thick (7.0 % H; profile f1290 x880), angle ≈12° below horizontal resting on the wall; hands round balls ≈36 px (12.7 % H). Legs hidden by framing in the measure frame. Same costume as GA.

## Counts summary (range 1168-1556)
- Shots 5 (3 complete: S2, S3, S4; S1 and S5 partial); joins 4 (all dissolves; lengths 6, 7, 10, 6 f; median 6.5).
- Camera moves 11 (S1 1, S2 1, S4 6, S5 3; S3 none) + 1 sub-threshold drift. (JSON shot S1 start_frame 1111 is the auto candidate outside the range, not verified.)
- Characters 3 (INV, GA, GB). Actions 7 (1 approach, 5 turns/gesture snaps, 1 walk cycle). Holds 7.
- Face entries logged 31 (expression swaps incl. blinks); lip-sync runs 3 (INV narrated 1175-1191 2.4 f/shape; GA quoted 1216-1245 ≈2.5 f; GB quoted 1258-1297 ≈2.1 f); blinks 4 (GB wink 1279-1280; INV 1319-1320, 1329-1330, 1339-1340).
- Assets 12. Caption events 33. Picture events for sound 18.
- Visual-change log by class: camera start 11; camera change (direction/jolt) 4 (1405, 1416, 1419, 1442); character pose 7; face swap 31; prop/FX 8 (sweat drop 1168, tower lean 1398, impact 1405, dust wave 1406, smoke 1406, birds 1418, dust whiteout 1453, motes 1462); text 33. Longest run where nothing changes but the caption: 1197-1210 (14 f; inventor body and mouth held, camera < 0.07 %W/f, only torch flicker). Every other stretch has a moving camera, a cycle or a face change within 10 f.

## Captions (all in range; hard swaps, no pop/scale/fade; white heavy rounded sans with black outline and shadow; glyph tops y 1321-1323, descenders to 1388-1389 px; "again?" width 249 px = 23 % W)
| on | off | dwell f | text | VO word frame | offset (on − word) |
|---|---|---|---|---|---|
| 1168 | 1171 | 4 | for | 1167 | +1 |
| 1172 | 1186 | 15 | everyone | 1175 | -3 |
| 1187 | 1188 | 2 | to | 1187 | 0 |
| 1189 | 1210 | 22 | get out. | 1190 | -1 |
| 1211 | 1223 | 13 | Hey, | 1213 | -2 |
| 1224 | 1229 | 6 | it's | 1224 | 0 |
| 1230 | 1241 | 12 | the toy | 1229 | +1 |
| 1242 | 1253 | 12 | guy. | 1242 | 0 |
| 1254 | 1259 | 6 | Did | 1255 | -1 |
| 1260 | 1273 | 14 | your frogs | 1259 | +1 |
| 1274 | 1278 | 5 | get | 1273 | +1 |
| 1279 | 1289 | 11 | hungry | 1279 | 0 |
| 1290 | 1302 | 13 | again? | 1289 | +1 |
| 1303 | 1315 | 13 | The guards | 1303 | 0 |
| 1316 | 1325 | 10 | laughed | 1316 | 0 |
| 1326 | 1339 | 14 | him all | 1326 | 0 |
| 1340 | 1348 | 9 | the way | 1340 | 0 |
| 1349 | 1359 | 11 | back up | 1349 | 0 |
| 1360 | 1372 | 13 | the hill. | 1359 | +1 |
| 1373 | 1396 | 24 | The next morning, | 1375 | -2 |
| 1397 | 1415 | 19 | the palace | 1399 | -2 |
| 1416 | 1422 | 7 | was a | 1416 | 0 |
| 1423 | 1440 | 18 | pile of | 1423 | 0 |
| 1441 | 1452 | 12 | rubble | 1441 | 0 |
| 1453 | 1467 | 15 | inside | 1455 | -2 |
| 1468 | 1481 | 14 | the jar | 1469 | -1 |
| 1482 | 1487 | 6 | hung | 1482 | 0 |
| 1488 | 1499 | 12 | a heavy | 1488 | 0 |
| 1500 | 1515 | 16 | pendulum | 1500 | 0 |
| 1516 | 1521 | 6 | with | 1518 | -2 |
| 1522 | 1534 | 13 | a rod | 1521 | +1 |
| 1535 | 1545 | 11 | pointing | 1535 | 0 |
| 1546 | 1556 (continues to 1556; "dragon," on 1557) | 11 | at each | 1545 | +1 |
Captions stay on top through every dissolve at full opacity. Mean dwell 11.8 f; offsets -3 … +1 f (median 0). No other text cards; no in-world lettering in range.

## Vocabulary groups (one line per shot; "n/a" = not used)
- T/LM: all shots same caption system as table above; tracking default; hard swap; no in-world text. 
- C: S1 violet night + warm torches; S2 violet/blue + pink torch cast; S3 blue-violet + pink lantern pool; S4 warm peach/olive day, dust whiteout to luma 0.72; S5 brass/bronze + slate blue. Palette flips at the time dissolve (1379-1388).
- S: characters dark plum/navy tapered outlines (thin lit side, thick shade side); set lines 7-9 px navy on masonry (S2, S3); S4 thin city lines; S5 mostly unlined render; stipple noise on S2 walls.
- CL: S1 centred arch symmetric; S2 diagonal walkway leading line, speaker hand-off; S3 centred walker, gate top-right; S4 thirds (city upper, jar right FG, inventor left FG) then centred smoke column; S5 radial symmetric top-down.
- DL: torch/lantern bloom (S1-S3), moon bloom, contact shadows (S2, S3), aerial haze + sun bloom (S4), god rays + specular + soft rod shadows (S5); no film grain; vignette not measured.
- CM: as camera tables; no handheld; zoom-like crash push is a dolly with tilt; orbit read as roll in S5.
- MD: snaps 1 f, no anticipation/overshoot on characters; camera eases (ease-out pulls, ease-in-out pushes, ease-in ramp into a join); dissolves 6-10 f; 1-frame impact jolts with 10-f decay.
- CH: round heads 0.23-0.39 W; dot/oval eyes; lip-sync 2-2.5 f per shape; blinks 2 f; hard face swaps.
- IA: 3D sets with painted textures; true-3D hero prop interior (S5); toon smoke/dust cards; bird silhouettes.
- AV: crash push peak and caption on the punch word "pile" (1423); jolt 2 on "was" (1416); join 4 on "inside" (1455 word, blend 1458); join 3 on "The next morning" (1375 word, blend 1379).
- EXTRA: dust-haze whiteout as a dissolve bridge (1453-1463); character face tint swaps with the light (pink under lantern, lavender at night).

## NEW vs master guide (with evidence)
1. **Outline is not monoline**: on all three heads the lit side is 7-11 px and the shade side 18-30 px (GB f1290 rows 1150-1250 and zoom; GA f1225; INV f1345 rows 920/960). Guide c/a9 says monoline, no taper; m.6 lists thicker-on-shade only as a weak tendency. Here it is 2-3x, consistent on 3 of 3 heads.
2. **Head fill is a gradient** lit #c1ade8 → shade #9496df (GB f1290; GA f1225), not a flat white/cream fill.
3. **Character tint follows the light**: same inventor face #aeb4ed in S1 (f1185) vs #f0bfdc in S3 (f1345); a 1-frame tint swap at 1169→1170 together with the face swap.
4. **Lip-sync on a narrated (not quoted) line**: INV mouths "for everyone to get out" 1175-1191 (VO 1175/1190). Guide c says the narrator is never lip-synced. One instance only.
5. **Impact jolt form**: 1-frame punch-in (scale 1.058, 1.3 %W down) at the impact frame 1405, then a 10-frame ease-out settle; a second 1-frame jolt (1.049) at 1416 on the word "was". Guide m.5 has shakes only for the newest videos (alternating 6 f shake).
6. **Crash push confirmed and sized**: 1419-1427, 9 f, scale 2.12 with a 64 %W tilt, peak speed on 1423 = VO "pile" (guide a8 cites f1419-1427 without size).
7. **Ease-in speed ramp into a join measured**: 1442-1459, speed rises linearly 0.32 → 5.4 %W/f (constant acceleration) and the dissolve starts at the fastest frame; plus a dust whiteout (1453-1457) as the bridge.
8. **Strong roll**: the S5 top-down orbit rotates the image -74.8° in 41 f (peak 4.66 °/f). Guide e: "no roll except a slight roll on dives".
9. **Rhythmic blinks**: 2-f blinks every 10 f (1319, 1329, 1339) on the sad walk; guide says blinks rare, ≈1 per 4-6 s.
10. **A 2.17 s camera hold** by the v3 definition (S3 1314-1378, all frames < 0.05 %W/f; only a 4 % sub-threshold drift) while the character walks toward camera. Guide rule 7 says no static hold > 1.5 s.
11. **Set lines 7-9 px** dark navy (#273773) with a 1 px light lip on rampart and gate masonry (f1290, f1343) — above both the newest-video 2 px and the guide's 2-6 px for #10/#14.
12. **Arms are rigid straight lines** (elbow 180°) on both guards in every frame of S2 (GA arm raise rotates as one piece, 1235). Guide m.2 target "jointed, real elbow" does not hold for these guards.
13. **Grade above band in dust**: f1435 luma 0.72, p2 0.38 (guide day band 0.33-0.56).
14. Head sizes in medium shots 23-26 % W (INV 254 px, GB 284 px), CU 39 % W (INV f1185) — agrees with guide m.4 (newer videos frame wider than v1.0's 30-39 %).
15. Agreements: dissolves 6-10 f with head→head bridges (2 of 4) and a time dissolve with grade flip (1379-1388) — guide b/a6/a15; captions hard swap, 0-3 f early, 1-3 words, over every dissolve — guide d.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 6-7 f (time-of-day dissolve 10 f); weights ≈ .12 .32 .50 .67 .83 .95 (≈+0.17 per frame) — joins 1213, 1307, 1379.
2. dissolve_bridge = round head → round head at the same screen x (±8 % W) — 1213, 1307.
3. speaker_handoff_move = compound push-in scale 1.35 + truck 8.5 %W over 77 f, ease-in-out, peak at the line change — S2 1219-1295.
4. crash_push = 9 f, scale ×2.1, ease-in-out, peak speed frame = punch-word start frame — 1419-1427 / VO 1423.
5. impact_jolt = 1 f punch-in +5 to +6 % scale and +1.3 %W down, decay to rest in 10 f ease-out — 1405-1415.
6. ramp_into_join = linear speed ramp 0.3 → 5 %W/f over 16-18 f, dissolve starts at peak speed — 1442-1459.
7. pull_out_open = scale 0.93 over 20 f, ease-out (0.20 → 0.10 %W/f) at the start of a new scene — 1384-1404.
8. topdown_orbit = 75° in 41 f, ease-in-out, with pull-out ×0.78, subject locked at centre — 1493-1533.
9. outline_px = lit side 2.5-4 % H, shade side 7-10 % H (taper ×2-3) — f1290, f1225, f1345.
10. head_fill = gradient, lit #c1ade8 → shade #9496df (night); tint follows the local key light — f1290, f1185 vs f1345.
11. arm = straight dark line, 7 % H thick, no elbow; hand = dark ball 12-13 % H; legs = dark sticks 4-5 % H — GB f1290, GA f1225.
12. pose_change = snap in 1 f, no anticipation/overshoot; body holds 12-49 f while face changes — 1235, 1258, 1397, 1416.
13. lipsync = 2.1-2.5 f per mouth shape on quoted lines — GA 1216-1245, GB 1258-1297.
14. blink = 2 f; sad-walk blink interval 10 f — 1319, 1329, 1339.
15. walk_cadence ≈ 17 f per step [uncertain], camera held while the character approaches — S3.
16. caption = hard swap, offset -3…+1 f (median 0), dwell 2-24 f (mean 11.8) — 33 events.
17. topple = rotation accelerating 3 → 18 °/f over 7 f, impact frame = camera jolt frame — 1398-1405.
18. set_line = 7-9 px, surface's dark navy (#273773), 1 px light lip — f1290, f1343.

## Open [uncertain] items
- S1 camera values (tracker confused by bars and the moving face 1171-1196); S1 shot start (outside range).
- Join 3 length 10 ±2 and join 4 length 6 ±2 (moving anchors).
- Walk cadence, bob, poses per step, foot slide in S3 (head tilt mixes into the bob).
- Parallax ratio S2 (≈20, low template confidence on the characters).
- Crash-push size (tracker inliers ≈200).
- Head aspect (all heads partly covered by helmet/hair): visible-fill aspects only.
- Smoke rise speed, bird cycle length, torch loop lengths: not measured.
- Camera tool B not run here; no two-tool agreement for any camera row in this log.
- Sound events are picture-only cues; no audio was measured.
