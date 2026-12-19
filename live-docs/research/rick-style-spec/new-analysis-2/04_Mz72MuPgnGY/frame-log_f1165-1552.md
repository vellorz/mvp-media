# Frame log: #04 Mz72MuPgnGY "Why Sailors Carried Storm Oil" (16,853,441 views), frames 1165-1552

- Video: 1080x1920, 30 fps, 1937 frames. Range 1165-1552 = t 38.80-51.70 s, 388 frames. **All 388 frames viewed** (every frame on the every-frame sheets, plus single frames, crops and strips at the fast spots listed below).
- Definitions: definitions_v3_2026-11-20.md (incl. amendments v3.1, v3.2). Vocabulary: VOCABULARY.md. Master guide read: top block, a-f, m.
- Sheets opened, in order (19): sheet_f1129-1152 (context), f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464, f1465-1488, f1489-1512, f1513-1536, f1537-1560, f1561-1584 (context).
- Strips (rea-video tiles, /root/work/zoom/04_Mz72MuPgnGY_tiles_1165_*.jpg, _1279_*, _1494_*): 38.80-39.40 s (f1165-1182), 42.60-43.00 s (f1279-1291), 49.70-50.10 s (f1492-1504).
- Single frames / crops / grids made with PIL from /root/work/04_Mz72MuPgnGY/f and frames-1080 (scratch /root/work/zoom/04_*): full-res f1165, f1430 (+ arm crop 1430 at 2x), f1340, f1230, f1320, crops f1360 + f1417 (elbows), f1470, f1300; join-2 ghost strip f1286-1293 (full res); chef grids f1290-1337, f1338-1373, f1348-1361, f1362-1389, f1404-1431, f1440-1467; face grids f1384-1419, f1330-1336 (full res), f1434-1456 (full res), f1458-1493 (full res, blow face).
- Tools: camA.csv (tool A track, read as a hint; tx/ty = BACKGROUND translation in % W per frame: tx < 0 = background moves left = camera pans right; ty > 0 = background moves down = camera tilts up; scale > 1 = push-in); my own blend fit (least squares X = a*A + b*B on 135x240 frames, caption band masked); template-match tracks (cv2.matchTemplate, 80 px patches at 1080); pixel scans for head/limb/outline widths; caption band white-mask change detector; luma/sat/Laplacian stats.
- rea-video VIDEO.md: **/root/work/out/04_Mz72MuPgnGY/ does not exist**, so there are no rea-video shot boundaries to agree or disagree with.
- Context from the neighbouring log (frame-log_f0777-1164.md): the shot that is running at f1165 is that log's S5 (pirate rope swing, from the dissolve at 1100-1105). The chef was first seen in that log's S4 (923-1105).

## Shot table

Shot frames run from the first frame where the incoming dissolve weight reaches 0.5 to the frame before the outgoing weight reaches 0.5. "Clean" = no blend.

| shot | frames | clean | duration | in | out | content |
|---|---|---|---|---|---|---|
| S0 (= S5 of the f777-1164 log) | (1100)-1169; in range 1165-1169 | -1166 | n/a (starts before range) | n/a | dissolve 1167-1174 (8 f) | night: blue-bandana pirate swings on a rope off his ship's bow; camera pans with him |
| S1 | 1170-1287 | 1175-1281 | 118 f / 3.93 s (clean 107 f) | dissolve 1167-1174 | match dissolve 1282-1290 (9 f) | wide night sea: two ships (own ship with green lantern, small ship with warm lantern); a wave wall rises behind them; 3 lightning flashes; rain |
| S2 | 1288-1497 | 1291-1493 | 210 f / 7.00 s (clean 203 f) | match dissolve 1282-1290 | match dissolve 1494-1501 (8 f) | warm galley: pull-out from the porthole, pan right to the chef at his counter; he gestures, ducks, comes up with a STORM OIL can, sets it down, ducks to the bowl and blows on the soup |
| S3 | 1498-(~1571) | 1502- | n/a (continues past 1552; next dissolve starts ~1570, outside range) | match dissolve 1494-1501 | outside range | top-down insert of the soup bowl (ripples, oil spots) with a long push-in |

Joins in range: 3. All dissolves. Auto join candidates (/root/work/joins/04_Mz72MuPgnGY.auto.csv) in range:
- 1169 len 12: **confirmed, bounds corrected** to 1167-1174 (8 f). Blend fit wB: 1166 .14, 1167 .19, 1168 .28, 1169 .42, 1170 .55, 1171 .70, 1172 .82, 1173 .89, 1174 .95, 1175 .99. Both shots move, so the fit has a floor of ~.06-.09 on clean frames (f1162-1165); the green ship glow is first visible at f1167 on the 38.9 s tile. The neighbouring log says 1168-1174 (7 f): within 1 f.
- 1185 len 8: **rejected** = lightning flash 1 (in-shot relight, 1182-1193).
- 1219 len 2: **rejected** = lightning flash 2 (1220-1232).
- 1224 len 8: **rejected** = second pulse of flash 2.
- 1274 len 14: **confirmed, start corrected** to 1282-1290 (9 f). Fit wB: 1281 .02, 1282 .04, 1283 .09, 1284 .15, 1285 .25, 1286 .36, 1287 .48, 1288 .62, 1289 .74, 1290 .79; the ship-glow ghost is visible on the full-res strip at f1286-1289 and gone at f1290-1291. The tail is soft because the incoming shot pulls out fast (the B reference moves).
- 1497 len 2: **confirmed, length corrected** to 1494-1501 (8 f). Fit wB: 1494 .05, 1495 .12, 1496 .24, 1497 .37, 1498 .54, 1499 .70, 1500 .83, 1501 .93, 1502 .97.
- Missed by the auto list: none. Not a join although flagged by the frame diff: the lightning flash 1260-1272 and the porthole flash 1360-1366 (both in-shot relights).

---

## S0 tail: pirate rope swing (in range 1165-1169, visible to 1174)

**0. Timing.** Starts before range (dissolve 1100-1105 per the f777-1164 log). Out: dissolve 1167-1174 (8 f), first blended frame 1167. Bridge: none clear; the green bow-lantern glow of the incoming ship is the first thing to appear, near the pirate's hip/shoulder area [uncertain, not position-matched]. Join word: "a wave" caption on 1174; VO "a" at 39.16 s = f1175.8, so the dissolve ends ~2 f before the phrase onset.

**1. Camera.** 1165-1174 pan with the swinging pirate: background tx +0.65, +0.82, +0.98, +1.06, +1.16, +1.29, +1.59, +1.68, +1.76 % W per frame (sum +11.0 % W, tilt -4.6 % W, scale 1.002). Speed rises 0.78 → 1.38 → 1.90 % W/f (f1165, 1170, 1173): **the outgoing camera accelerates into the dissolve** (guide b: "start the outgoing move 10-30 f before the join"). Template fit says "linear" (err .044) because only 10 frames are in range and 1167-1174 are blended [uncertain]. Follows the pirate: he stays at about x 0.55-0.65 W, y 0.52-0.58 H (f1165 head at x 528-785 px). Holds: none. Depth layers: pirate (FG), rigging/mast/hull (MG), sea and sky (BG) = 3; parallax ratio n/a (the pan is mostly inside the dissolve). Lens feel: wide (~24 mm), low camera looking up at the rigging. DOF: none visible. Rain streaks across the frame.

**2. Characters.** Blue-bandana pirate (first seen before range; measured f1165): head fill white #fffcff, max white span 246 px at row 1020 (head tilted ~25°, so H ≈ 250 px = 23 % W) [uncertain ±10 px]; blue bandana #2365ef with white polka dots and a side knot; ring eyes with dot pupils; o-mouth; orange bean torso #ec8743 with soft gradient and a dark brown belt #4e0e1e with a pale buckle; legs = thin dark curved noodles #220c21 trailing behind; outline #302243 (dark navy-violet). Arms not visible (hands on the rope) → "hidden". Lookout pirate (green parrot on hat, angry face) tiny at top right f1165-1168 (H ≈ 85 px), swinging on another rope, leaves frame right by f1169 as the camera pans.

**3. Actions.** Pirate: ride (rope swing) 1165-1174, tween (rigid body rotating with the rope), legs trail; no anticipation/overshoot in range. No holds ≥ 6 f in range.

**4. Faces.** f1165 shocked o-mouth, pupils looking up; pupils shift up by f1167 (38.9 s tile) [uncertain ±1 f]. No lip-sync.

**5. Assets.** Rope swing (continues); rain streaks (diagonal, ~60° from horizontal, white, motion-blurred, every frame).

**6. Graphic style.** True 3D ship (hull, rigging, mast as modelled CG with dark violet toon fill), 2D pirate cards. f1170: luma 0.225, p2 0.029, p98 0.659, sat 0.74 (blended frame). Palette: sky #23288e, sea #436aeb, hull #130024, mast #1f092f, pirate torso #ec8743. Set-edge lines: none on the hull/mast (dark masses, no ink line).

**7. Captions.** "ahead," 1162-1173 (on before range), "a wave" from 1174 (spans the join, full opacity).

**8. Sound picture events.** f1163-1174 fast pan into the dissolve (whoosh) [picture only].

**9. Change log.** camera: continuous pan; pose: swing; face: 1; text: 1 ("a wave" 1174).

---

## S1: two ships, wave wall rising (1170-1287)

**0. Timing.** 1170-1287 = 118 f (3.93 s); clean 1175-1281 (107 f). In: dissolve 1167-1174 (8 f, auto-confirmed). Out: match dissolve 1282-1290 (9 f, auto 1274 corrected). Out-bridge: the round porthole of S2 appears centred over the wave crest (f1283-1285 porthole ring centre ≈ x 0.50 W, y 0.37 H, sitting on the crest line); the porthole's own painted view is the same storm. VO at the out-join: "You" 42.80 s = f1285 (dissolve midpoint 1286-1287). "dark." = f1269.4, so the join starts 12 f after the sentence's last word.

**1. Camera (camA, confirmed by eye on sheets: ships drift down and slightly right in frame, crest rises).**

| start_f | end_f | type | size | easing (speed %W/f at 10/50/90 %) | locked / moving | follows |
|---|---|---|---|---|---|---|
| 1175 | 1184 | drift (slow push) | scale 1.017 | ease-out (.13, .13, .07) | ships near frame centre-left | none |
| 1185 | 1189 | **hold** (5 f, speed ≤ .04) | | | during the decay of flash 1 | |
| 1190 | 1247 | compound: tilt up + push-in + pan right | scale 1.129, tilt +20.8 % W (bg moves down), pan -8.2 % W (bg moves left) | **ease-in-out** (fit err .016; .19, .64, .23) | ships slide down-right in frame from y ≈ 0.47 H (f1195) to ≈ 0.63 H (f1230) | the rising wave crest (camera tilts up as the wall rises) |
| 1248 | 1277 | push-in | scale 1.079, pan -1.3 % W, tilt -1.1 % W | linear (.17, .12, .13) | ships at x 0.25-0.55 W, y 0.62-0.66 H | none |
| 1278 | 1282 | settle (speed ≤ .05 on 1278-1280, 1282) | | | | |

Hold vs moving (S1, 1170-1287): 10 still frames (1182, 1185-1189, 1278-1280, 1282), 108 moving; longest hold 5 f (1185-1189, which is still busy with the flash decay). Total S1 push: ×1.218 over 1190-1277.
Parallax: not measurable. The sea is near-flat painted texture without trackable features (Farneback median 0 px), the crest is itself animated. Depth layers seen: near sea surface (FG), ships (MG), wave wall (BG), sky (far) = 4. Lens: long (~50-85 mm feel, compressed ships against the wall), camera at sea level. Haze: strong; the ships are low contrast violet silhouettes (sail #432997) against the wall (#4148d7); DOF: everything soft (no sharp edges anywhere; Laplacian on grid patches 0-265).

**2. Characters.** None (the ships carry no visible crew at this size).

**3. Actions.** None (no character). Holds: n/a.

**4. Faces.** n/a.

**5. Asset physics.**
- Wave wall rise (rigid translate up + reshaping crest): crest y in frame at x 700-760 px: f1191 934, f1200 845, f1215 847, f1230 724, f1245 737, f1260 678, f1281 632. Adding back the camera tilt (cumulative ty × 10.8 px): world crest y 930 (f1191), 824 (1200), 754 (1215), 544 (1230), 511 (1245), 459 (1260), 416 (1281) → **rises ≈ 514 px (27 % H) in 90 f, ease-out** (fast first 40 f, slow last 30 f). No overshoot, no bounce.
- **Lightning flashes (in-shot relight, not joins)**: top-band (rows 0-300 at 540) luma: f1181 61 → **1182 113 → 1183 79 → 1184 110 → 1185 110** → 101, 95, 90, 84, 79, 73, 67 → 1193 61. Flash 2: 1219 54 → **1220 97, 1221 97, 1222 67, 1223 93, 1224 93** → 83, 76, 72, 67, 62, 56, 53 → 1232 50. Flash 3: 1259 48 → **1260 85, 1261 85, 1262 61, 1263 83, 1264 83** → 75, 69, 66, 63, 59, 54, 51 → 1272 50. **Recipe: on 2 f, dip 1 f, on 2 f, then a linear decay over 8 f; peak +75 to +85 % over the base luma; flashes 38 and 40 f apart.** No bolt is drawn in this shot (bolts appear only in the S2 porthole). The whole frame lifts (sky, wave, sea).
- Rain: white diagonal streaks every frame (stream/flow), plus vertical white dashes on the wave face from f1222; on ones.
- Ships: float/bob [uncertain]; template tracks lost on the hazy hulls. Lantern glows (green #8af7d8 bloom on the own ship, warm pink-orange on the small ship) stay lit every frame.
- Night sky darkens slowly through the shot (top luma 61 at f1177 → 48 at f1259, besides the flashes): the scene gets darker as the wave rises.

**6. Graphic style.** Painted/3D seascape with no ink: no set-edge lines anywhere; crest drawn as a pale cyan band (#3d48c6 → lighter rim) over a flat violet wave face with painted vertical streaks; sky gradient #141e7d (top) to #3542b5; near sea #3d40cd with white foam dashes. f1240: luma 0.256, p2 0.107, p98 0.59, sat 0.738. Palette (5): #141e7d, #3542b5, #4148d7, #432997, #8af7d8 (accent glow). Lighting: monochrome blue-violet night with two warm/green point emitters (bloom ~30-40 px). Haze strong. Vignette: none obvious. In-world lettering: none. FX: lightning relights, rain.

**7. Captions.** a wave 1174-1189 · big 1190-1198 · enough 1199-1205 · to 1206-1208 · swallow 1209-1221 · both 1222-1232 · ships 1233-1244 · rises 1245-1260 · out of 1261-1267 · the 1268-1269 · dark. 1270-1283 · You 1284-1287 (spans the join). Hard swaps, no pop or scale. Two flashes start on a caption swap: flash 2 at 1220 vs "both" 1222 (2 f early); flash 3 at 1260 vs "out of" 1261 (1 f early). Flash 1 (1182) does not sit on a word (VO "wave" 39.24 s = f1178).

**8. Sound picture events.** 1182, 1220, 1260 lightning (thunder); 1190-1281 wave rise (swell/rumble); 1282 transition into the galley.

**9. Change log.** camera starts/changes: 1175, 1185 (stop), 1190, 1248, 1278 (settle) = 5; character pose: 0; face: 0; prop/FX: wave rise 1190, flashes 1182/1220/1260 = 4; text: 12. Longest stretch where only the caption changes: none (the camera, rain and wave move on every frame; 1185-1189 is the only camera hold and the flash is decaying through it).

---

## S2: galley, chef and the STORM OIL can (1288-1497)

**0. Timing.** 1288-1497 = 210 f (7.00 s); clean 1291-1493 (203 f). In: match dissolve 1282-1290 (wave → porthole). Out: match dissolve 1494-1501 (8 f): bridge = round on round. The top-down bowl's rim ring appears centred on the chef's head/bowl column (x 0.50 W; ring centre at y ≈ 0.55 H on f1497-1500 while the chef's head is at y ≈ 0.50 H and the bowl at ≈ 0.62 H). Out-join starts on "the oily" (caption 1495; VO "the" 49.80 s = f1495.0, 1 f after the dissolve's first frame).

**1. Camera.**

| start_f | end_f | type | size | easing (speed %W/f) | what is locked / moves | follows |
|---|---|---|---|---|---|---|
| 1286 (inside the in-dissolve) | 1300 | pull-out + pan right + tilt down | scale 0.592, pan -31.1 % W, tilt -14.9 % W | **accelerating** (1.90 → 2.83 → 4.31) | porthole shrinks from ~95 % W to ~45 % W and slides left | none (reveal) |
| 1300 | 1344 | pull-out + pan right + tilt down (continues) | scale 0.553, pan -32.3 % W, tilt -18.2 % W | **ease-out** (3.47 → 0.56 → 0.15) | chef arrives at x ≈ 0.50 W by f1310 and stays there | chef held centred while the set slides |
| 1286 | 1344 | whole reveal (definition run) | **scale 0.338 (3× wider), pan -59.7 % W, tilt -31.6 % W**, 59 f | ease-out (peak at p = 0.22) | | |
| 1345 | 1347 | hold (3 f) | | | | |
| 1348 | 1376 | push-in, slight tilt down | scale 1.336, tilt -3.8 % W | ease-in (.12 → .56 → 1.01) | chef head held at x 0.45-0.55 W | chef (tilts down as he ducks, 1368-1376) |
| 1377 | 1403 | push-in + tilt up | scale 1.420, tilt +15.1 % W | ease-out (1.03 → .81 → .39; peak 1.98 at 1380) | chef head held near y 0.30-0.40 H | chef rising with the can |
| 1348 | 1403 | (definition run segment) | **scale 1.897** | ease-in-out (peak p = 0.60) | | |
| 1404 | 1421 | pan right | pan -5.4 % W, scale 1.044 | ease-in-out (.30 → 1.36 → .23) | wall patch moves -89 px, cabinet knob -76 px | the can being set down at frame right |
| 1422 | 1438 | pan left (return) | pan +5.9 % W, scale 0.983 | ease-in-out (.13 → .67 → .17) | | chef's arm back to the bowl |
| 1439 | 1446 | drift tilt | tilt +1.5 % W | ease-out | | |
| 1447 | 1463 | tilt down | **tilt -16.8 % W**, scale 1.041 | **ease-in-out** (.33 → 1.80 → .39) | chef's head held at y ≈ 0.50 H while he sinks | chef ducking to bowl level |
| 1464 | 1493 | slow push-in | scale 1.175 (≈ 0.54 %/f) | **linear** (fit err .013; .27, .31, .28) | head + bowl centred | none |

Hold vs moving (S2): 3 still frames (1345-1347), 207 moving; hold share 0.014. camA values at f1413 (+1.35) and f1430 (-0.67) flip sign for one frame each: tracker locking onto the moving can/arm, ignored. "Follow and return": the camera pans right 5.4 % W with the prop and back 5.9 % W when the action returns (1404-1438).
Parallax: true 3D set. In the 1320-1344 pull-out, a uniform 2D scale does not fit the tracked points (fitted vertical scale centre is y 754-847 for wall, lantern and counter, but y 1129 for the floor at y 1800): the floor moves less than a flat card would → real depth. In the 1404-1421 pan the wall patch moved -89 px and the cabinet knob -76 px (ratio 0.85; with simultaneous push-in) → near-zero lateral parallax; the pan reads as a camera rotation [uncertain]. Depth layers: counter/cabinets/stove (FG-MG), chef (MG), wall with porthole and lantern, pillar at right (BG) = 3. Lens: normal (~35 mm), eye level with the chef's chest. DOF: none; everything sharp (inked). Haze: none. Warm volumetric glow from the lantern at upper right (bloom, the wall at upper right blows out to #ffffb6).

**2. Character design: chef (same character as S4 of the f777-1164 log; first seen in range at f1293 when his hat enters at frame right).** Measured on f1430 (crop x 260-780, y 980-1280 for the arms).
- Head: round, white fill #fffcfa / #fff4fe; **H = 390 px (max white span 396 px at y 776; scan rows 760/830 give 387 px) = 36 % W**. Head aspect: n/a (top hidden by the toque; visible height hat band to chin 704-984 = 280 px).
- Outline: #2c0e16 (very dark plum-brown); **left (lit) side 9-10 px (2.5 % H), right (shaded) side 23-25 px (6.2 % H)** (row 830: 330-339 and 727-752). The heavy shaded-side stroke reads as a crescent shadow.
- Hat: tall white toque #fffeff, puffy top, thin lavender vertical fold lines (#231016 contour, lavender inner lines), ink outline as head.
- Eyes: dark #2b161d half-lid ovals (flat top lid line), 22-23 px wide, 57 px tall incl. lid line (14.6 % H) [uncertain: the lid line merges with the eye in the scan]; spacing centre-to-centre 103.5 px = **26.5 % H**; eye centre 178 px above chin = 46 % of 390. Brows: thick dark strokes (~12 px), angled. Nose: none. Mouths seen: flat line, small "v"/smirk curve, o-mouth, closed grin with cheek curves, dark oval (blow).
- Ears / neck: none; head sits directly on the collar. Red neckerchief triangle #e91335 at the collar.
- Torso: white chef coat + white apron #fffeff with dark strap lines; round-shouldered tube; width at y 1100 ≈ 278 px = **0.71 H**; visible height chin to counter top ≈ 255 px (0.65 H); the rest is hidden behind the counter for the whole shot.
- Arms: **jointed 2-segment** dark stick limbs, **24 ± 3 px thick (6.2 % H)**, no taper, round elbows. f1430: left arm elbow ≈ 50° (hand on the counter beside the bowl), right arm ≈ 110°. f1360 raised arm almost straight (≈ 170°). f1417 arm holding the can ≈ 120°.
- Hands: dark round mittens, ≈ 45-50 px (**≈ 12 % H**); no fingers in any frame.
- Legs / feet: hidden (behind counter all shot). Total height: n/a.
- Clothing language: flat white colour blocks, strap lines only, no folds, no buttons, no pattern.
- Shading: flat fill; soft lavender-grey shadow on the hat and coat sides; pink blush ovals (#ffe3ed) only on the proud and blow faces.
- In the set: flat card always facing camera (no turns), takes the warm key (fill tints warm at frame right, lavender on the shadow side), no visible cast shadow on the wall; occluded by the counter (sits behind a 3D counter). Scale: H 207 px (19 % W) at f1340 in the wide, 390 px (36 % W) at f1430, ≈ 373 px at f1470.
- Costume cue: toque + neckerchief.

**3. Action table.**

| character | class | start_f | end_f | antic | travel | over | settle | type | parts | extreme pose | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| chef | talk-gesture (arm up) | 1352 | 1355 | 0 | 1 | 0 | 2 | snap | left upper arm + forearm + hand; torso, head rigid | elbow ≈ 170°, hand beside the head | 1351 → 1352 one-frame pose swap; the spoon stays in the pot; settles 1353-1354 |
| chef | other (lower arm, reach down) | 1367 | 1371 | 0 | 4 | 0 | 0 | redraw | arm only | arm horizontal at 1369-1370 | a new arm drawing each frame |
| chef | other (duck behind counter) | 1371 | 1374 | 0 | 3 | 0 | 0 | tween | whole body as one rigid piece | only toque + eyes above the counter | camera tilts down with him |
| chef | lift (rise with the can) | 1379 | 1383 | 0 | 3 | 0 [uncertain] | 1 | tween | body rigid; the can fades in | can at chest, held in both hands | **can at partial opacity 1379-1381, opaque 1382** |
| chef | other (set the can down) | 1413 | 1418 | 0 | 5 | 0 | 0 | tween + arm redraw | right arm, can | elbow ≈ 120° | camera pans right with it |
| chef | reach/grab (back to the bowl) | 1424 | 1431 | 0 | 7 | 0 | 0 | redraw | both arms | left elbow ≈ 50°, right ≈ 110° | camera pans back left |
| chef | other (duck to bowl level) | 1448 | 1458 | 0 | 10 | 0 | 0 | tween | arms re-pose 1448-1453, then the whole body slides down 1453-1458 | chin on the counter | a dark stick (spoon) crosses to the bowl at 1454-1455 |
| chef | other (blow on soup) | 1461 | 1497 | 0 | 0 | 0 | 0 | none (face + FX only) | face, blow arcs | | held into the dissolve |

No squash/stretch, no smear, no motion blur on the chef. No secondary motion (hat rigid, no cloth). No locomotion in range.
Holds (≥ 6 f, body unchanged): 1300-1351 (52 f; face: smirk 1316, blink 1333, closed eyes 1350-1351), 1355-1366 (12 f; face held), 1374-1379 (6 f), 1383-1412 (30 f; blink 1386-1387, proud face 1390-1402, smirk 1403, sparkles), 1418-1424 (7 f), 1431-1447 (17 f; blinks 1438-1439 and 1444-1445, smirk 1440), 1458-1497 (40 f; blow face fade-in 1461-1464, blow arcs). Body still on 162 of 210 frames (77 %); longest hold 52 f. Pose changes take 1-10 f.

**4. Face log (chef).** 1296 half-lid deadpan → 1316 half-lid smirk → **1333 blink (1 f)** → 1334 half-lid slight smile → **1350-1351 eyes closed (2 f)** → 1352 smug smile with raised brows (on the arm snap, same frame) → **1367-1369 eyes closed (3 f)** → 1370 half-lid side glance → 1372 determined brows (behind the counter) → **1386-1387 blink (2 f)** → 1388 half-lid, down-turned mouth → **1390 proud: closed grin with cheek curves + blush** (on "storm" 1387 + 3 f) → 1403 half-lid smirk → **1414 blink (1 f)** → 1415 knowing angled brows → **1438-1439 blink (2 f)** → 1440 smirk → **1444-1445 blink (2 f)** → 1446 smirk → **1454-1455 blink (2 f)** → 1456 focused small o-mouth → **1461-1464 blow face cross-faded in** (mouth drawn grey at 1461-1462, blush faint at 1462-1463, full at 1464) → held to 1497.
22 face events in 210 f (3.1 per s). **8 closed-eye events in 210 f (one per 0.9 s), 1-3 f each.** Eye direction: frontal except the side glance at 1370-1371. Lip-sync: none (narrator only; the mouth changes only with the expression).

**5. Asset physics.**
- Pot steam: white translucent wisps rising from the pot, every frame 1288-1497 (stream/flow), soft blur.
- Porthole storm view: lightning bolts drawn inside the porthole 1293-1300; **porthole flash 1360-1361 on, 1362 dip, 1363-1364 on, decay to ~1372**: same on-2/dip-1/on-2 recipe as S1, and the violet light spills onto the galley wall left of the porthole (in-shot relight).
- STORM OIL can: appears by **opacity fade-in over ~3 f (1379-1381 partial, 1382 opaque)** while the chef rises; carried at chest 1383-1412; set down on the counter 1413-1418 (rigid translate + arm redraw, no bounce, no squash); static after.
- Sparkle particles: small warm-white dots drift to the right off the can 1393-1410 (particle stream), glint on the can 1410-1412.
- Bowl steam / white glow streak above the bowl 1415-1456.
- Blow arcs: 3 concentric white arcs under the mouth, fade in 1464-1466, present to 1497; frame-to-frame change is small, a loop cycle [uncertain; loop length not measurable].
- Spoon: left in the pot when the arm snaps up (1352); no motion.

**6. Graphic style.** True 3D galley rendered in a 2D illustration style: **heavy ink on the set**: counter top front edge 9 px, porthole rings 6-9 px, cabinet lines 3-9 px, all near-black or dark plum (#010000, #2d0923); flat-filled planes with painted plank lines (wall planks #ffffb6 lit to #a97985 shade, floor #702c19/#592414 with dark seams, ceiling beam #200305). Brass porthole #ac6f43 with bolts, glass #604da7 showing the storm. Lantern at upper right is the key light: warm yellow-orange gradient across the wall (bloom; volumetric glow), right pillar #d56827. Palette (5): #ffffb6, #a97985, #752e12 (cabinet), #702c19 (floor), #604da7 (porthole storm) + accents #9f2d15 pot, #e91335 neckerchief, red/gold STORM OIL label. Stats: f1340 luma 0.325 / p2 0.027 / p98 0.994 / sat 0.684; f1392 0.475 / 0.030 / 0.997 / 0.569; f1430 0.515 / 0.030 / 0.997 / 0.545; f1478 0.544 / 0.033 / 0.999 / 0.558 (the scene brightens as the camera pushes into the lit wall). Laplacian variance on the 3x3 grid patches (not the strict no-character rule; many patches contain ink lines): f1392 93-6253, median 1211. Prop count in the wide (f1340): ≈ 14 (porthole, lantern, pot, spoon, stove, oven door, kettle (at f1288), counter, 2 cabinet doors, bowl, pillar, beams, floor). In-world lettering: "STORM OIL" label on the can (heavy serif/slab, cream letters on a red panel with a gold border), the fact shown as an in-world prop. FX: flat white steam, sparkle dots, blow arcs, porthole lightning. Gloss: highlights on the brass and the copper pot. Vignette: darker floor and ceiling corners (no measured value).

**7. Captions.** see, 1288-1296 · sailors 1297-1311 · really 1312-1323 · carried 1324-1333 · oil 1334-1343 · just 1344-1354 · for this. 1355-1370 · They called 1371-1382 · it 1383-1386 · storm 1387-1403 · oil. 1404-1414 · Ever 1415-1422 · blown 1423-1431 · on 1432-1435 · a bowl 1436-1443 · of 1444-1446 · soup. 1447-1457 · The broth 1458-1471 · ripples, 1472-1490 · but 1491-1494 · the oily from 1495 (spans the out-join). The chef's white toque crosses the caption band at f1295-1300 (detector noise, not a caption event); captions are drawn over his body there.

**8. Sound picture events.** 1293 bolts in the porthole; 1352 arm snap; 1360 lightning flash through the porthole; 1371 duck; 1379 can appears (pop/clink); 1393 sparkles; 1417 can down (thunk); 1453 duck to the bowl; 1461-1497 blowing; 1494 dissolve.

**9. Change log.** camera starts/changes: 1286, 1300 (ease-out phase), 1345 (stop), 1348, 1377 (tilt reversal), 1404, 1422, 1439, 1447, 1464 = 10; character pose: 7; face swaps: 22 (8 of them blinks); prop/FX: porthole bolts 1293, porthole flash 1360, can fade-in 1379, sparkles 1393, can down 1413, bowl steam 1415, blow arcs 1464 = 7; text: 20 swaps. Longest stretch where only the caption changes: none ≥ 3 f (1345-1347 is the only camera hold; the steam moves through it).

---

## S3: top-down soup bowl (in range 1498-1552)

**0. Timing.** From 1498 (dissolve 1494-1501), continues past 1552; the next dissolve to the ship starts ≈ 1570 (outside range; the auto list has 1571). Duration n/a in range (55 f seen).

**1. Camera.**

| start_f | end_f | type | size | easing (speed %W/f) | locked / moving | follows |
|---|---|---|---|---|---|---|
| 1502 | 1525 | push-in (top-down) + drift | scale 1.38, tilt -12.1 % W (bowl rises in frame) | ease-out (1.34 → .80 → .39) | bowl stays centred at x 0.50 W | none |
| 1526 | 1552+ | push-in | scale 1.735 in range, pan -2.5 % W, tilt -3.3 % W | **ease-in** (.46 → 1.02 → 1.71; still accelerating at 1552: 1.84) | rim leaves the frame by ~1555 | none |
| 1502 | 1552 | (definition run) | **scale 2.40 in 51 f** | V-shaped speed: decelerates out of the in-dissolve (min 0.39 at f1523), accelerates into the next join | | |

Hold frames 0, moving 55. Depth layers 2 (bowl, tabletop planks); parallax n/a (pure push). Lens: top-down, normal. DOF none.

**2. Characters.** None.

**3/4.** No actions, holds, faces.

**5. Assets.** Soup surface: yellow broth (#efff9b to #ffffa6) with orange oil-ring "spots", concentric ripple rings near the top, small green herb flecks, bubble circles; whether the rings animate is [uncertain] (the push-in hides small changes). Bowl rim cream #ffffc2 with a thin dark ink outline (≈ 2-3 px) on the rim edges.

**6. Graphic style.** Flat, bright, high-key insert: table planks orange #f48d2e / #fd9846 with dark seam lines, no lighting falloff. f1527: **luma 0.761**, p2 0.255, p98 0.984, sat 0.634. Palette: #f48d2e, #fd9846, #ffffc2, #efff9b, #ffffa6.

**7. Captions.** the oily 1495-1510 · spots 1511-1521 · stay 1522-1529 · perfectly 1530-1547 · smooth 1548-1560 (off outside range). Captions sit over the bowl rim (the rim passes through the caption band at f1510-1550).

**8. Sound picture events.** 1526+ accelerating push into the next join (rising whoosh).

**9. Change log.** camera: 2 (1502 start, 1526 acceleration); text: 4 swaps in range; prop: none certain.

---

## Captions, whole range (cap height / position check)

| caption | on | off | dwell f | VO word s | word frame | offset f (on - word) |
|---|---|---|---|---|---|---|
| ahead, | 1162 | 1173 | 12 | 38.72 | 1162.6 | -0.6 |
| a wave | 1174 | 1189 | 16 | 39.16 | 1175.8 | -1.8 |
| big | 1190 | 1198 | 9 | 39.72 | 1192.6 | -2.6 |
| enough | 1199 | 1205 | 7 | 39.92 | 1198.6 | +0.4 |
| to | 1206 | 1208 | 3 | 40.16 | 1205.8 | +0.2 |
| swallow | 1209 | 1221 | 13 | 40.28 | 1209.4 | -0.4 |
| both | 1222 | 1232 | 11 | 40.72 | 1222.6 | -0.6 |
| ships | 1233 | 1244 | 12 | 41.08 | 1233.4 | -0.4 |
| rises | 1245 | 1260 | 16 | 41.52 | 1246.6 | -1.6 |
| out of | 1261 | 1267 | 7 | 42.00 | 1261.0 | +0.0 |
| the | 1268 | 1269 | 2 | 42.20 | 1267.0 | +1.0 |
| dark. | 1270 | 1283 | 14 | 42.28 | 1269.4 | +0.6 |
| You | 1284 | 1287 | 4 | 42.80 | 1285.0 | -1.0 |
| see, | 1288 | 1296 | 9 | 42.92 | 1288.6 | -0.6 |
| sailors | 1297 | 1311 | 15 | 43.16 | 1295.8 | +1.2 |
| really | 1312 | 1323 | 12 | 43.76 | 1313.8 | -1.8 |
| carried | 1324 | 1333 | 10 | 44.12 | 1324.6 | -0.6 |
| oil | 1334 | 1343 | 10 | 44.48 | 1335.4 | -1.4 |
| just | 1344 | 1354 | 11 | 44.80 | 1345.0 | -1.0 |
| for this. | 1355 | 1370 | 16 | 45.12 | 1354.6 | +0.4 |
| They called | 1371 | 1382 | 12 | 45.68 | 1371.4 | -0.4 |
| it | 1383 | 1386 | 4 | 46.04 | 1382.2 | +0.8 |
| storm | 1387 | 1403 | 17 | 46.24 | 1388.2 | -1.2 |
| oil. | 1404 | 1414 | 11 | 46.76 | 1403.8 | +0.2 |
| Ever | 1415 | 1422 | 8 | 47.16 | 1415.8 | -0.8 |
| blown | 1423 | 1431 | 9 | 47.36 | 1421.8 | +1.2 |
| on | 1432 | 1435 | 4 | 47.68 | 1431.4 | +0.6 |
| a bowl | 1436 | 1443 | 8 | 47.80 | 1435.0 | +1.0 |
| of | 1444 | 1446 | 3 | 48.08 | 1443.4 | +0.6 |
| soup. | 1447 | 1457 | 11 | 48.16 | 1445.8 | +1.2 |
| The broth | 1458 | 1471 | 14 | 48.60 | 1459.0 | -1.0 |
| ripples, | 1472 | 1490 | 19 | 49.08 | 1473.4 | -1.4 |
| but | 1491 | 1494 | 4 | 49.68 | 1491.4 | -0.4 |
| the oily | 1495 | 1510 | 16 | 49.80 | 1495.0 | +0.0 |
| spots | 1511 | 1521 | 11 | 50.28 | 1509.4 | +1.6 |
| stay | 1522 | 1529 | 8 | 50.68 | 1521.4 | +0.6 |
| perfectly | 1530 | 1547 | 18 | 50.92 | 1528.6 | +1.4 |
| smooth | 1548 | 1560 | 13 | 51.52 | 1546.6 | +1.4 |

38 caption events touch the range (37 swaps inside it). On/off from the sheets, checked against a white-mask change detector on the caption band (65.5-74.5 % H). Offsets: median 0.0 f, range -2.6 to +1.6 f; 11 of 37 come on 1 f or more AFTER the word start (word times have about ±1 f error). Dwell (complete captions): mean 10.4 f, median 11 f, range 2-19 f. Entry and exit: hard swap on one frame, no pop, no scale, no fade; full opacity over all 3 dissolves. Geometry: baseline y 1376-1377 px = **71.7 % H** (f1236, 1250, 1430, 1540), centred (x centre 540-542 for "rises", "ships", "perfectly"), white fill with black outline + shadow (as guide d). 6 of 38 captions are two-word units pairing a function word with the next word ("a wave", "out of", "They called", "a bowl", "The broth", "the oily"). Other text: the in-world "STORM OIL" can label, 1379-1497 (≈ 119 f, i.e. through the end of S2).

## Counts summary (range 1165-1552)

- Frames viewed / in range: 388 / 388.
- Shots touching the range: 4 (S0 tail, S1, S2, S3 head); complete inside the range: 2 (S1 3.93 s, S2 7.00 s).
- Joins: 3 (all dissolves, 8-9 f; 2 are match dissolves with round bridges). Auto candidates: 6 in range, 3 confirmed (all with corrected bounds), 3 rejected (lightning), 0 added.
- Camera moves (rows in the table, incl. sub-beats): 12 in the JSON (S0 1, S1 3, S2 6, S3 2). Holds: S1 1185-1189 (5 f), S2 1345-1347 (3 f). Moving share: S1 92 %, S2 99 %, S3 100 %.
- Characters on screen: 3 (chef, blue-bandana pirate, lookout pirate); none is new to the video.
- Actions: 9 (pirate 1, chef 8). Holds ≥ 6 f: 7 (chef).
- Face events: 23 (chef 22, pirate 1); chef blinks/closed eyes: 8. Lip-sync runs: 0.
- Assets (moving props/FX): 13.
- Caption events: 38.
- Picture events for sound: 17.
- Visual-change log totals: camera 17, pose 8, face 23, prop/FX 11, text 37 swaps, joins 3.

## NEW vs master guide (with frame evidence)

1. **Blinks are frequent and used as beat punctuation**: 8 closed-eye events in 210 f of S2 (1333, 1350-51, 1367-69, 1386-87, 1414, 1438-39, 1444-45, 1454-55) = one per 0.9 s, 1-3 f each. Guide c says "rare, ≈ 1 per 4-6 s". The same chef in S4 (f929-1099) did not blink in 171 f (neighbouring log), so blink rate varies by shot: none when he is a static figure, frequent when he is "performing" to camera.
2. **Face change by cross-fade, not hard swap**: the blow face fades in over 1461-1464 (4 f; grey mouth and faint blush on the in-between frames). Guide c says "hard swaps, no in-betweens". All other 21 face changes here are hard swaps.
3. **Prop appears by opacity fade-in** (STORM OIL can, 1379-1381 partial, 1382 opaque) while the body rises 3 f. The prop is not drawn coming out from behind the counter.
4. **Lightning recipe, measured**: on 2 f, dip 1 f, on 2 f, linear decay 8 f; peak +75 to +85 % luma over the base; 3 flashes 38-40 f apart (1182, 1220, 1260), plus the same pattern through the porthole indoors (1360) as violet spill on the wall. Two of the three outdoor flashes land 1-2 f before a caption swap. Not in the guide as a recipe; it is also the main source of false joins (3 of 6 auto candidates).
5. **This interior set is heavily inked**: 6-9 px near-black/plum lines on the counter edge, the porthole and the cabinets (f1430: col 900 y 1366-1374 = 9 px; porthole rings 6-9 px). The guide's top block / m.1 says the newest videos use thin 2 px lines in the surface colour, never black. #04 has the older (#10/#14) inked look indoors and zero ink on the night sea (S1). Recorded both ways.
6. **Head outline is strongly asymmetric**: 10 px on the lit side vs 24 px on the shaded side (2.5 % vs 6.2 % H) on a clean scan (f1430 row 830). The guide m.6 calls a thicker shaded side a weak tendency (+2.5 px); here it is +14 px, in effect a shadow crescent drawn as line.
7. **Camera follows the character vertically and follows props laterally, then returns**: tilt down with the duck (1368-1376), tilt up with the rise (1377-1389), pan right 5.4 % W with the can and back 5.9 % W (1404-1438), tilt down 16.8 % W with the duck to the bowl (1447-1463, ease-in-out). Guide e mentions following objects (oil stream, falling ball), not this follow-and-return on a character's moves.
8. **Reveal by pull-out from the bridge object**: after the porthole match dissolve the camera pulls out to 0.338 scale (3× wider) while panning 60 % W and tilting 32 % W in 59 f. It is already moving at the blend: accelerating 1.9 → 4.3 % W/f through 1286-1300, then ease-out to 1344.
9. **V-shaped speed on an insert**: the S3 push-in decelerates out of the in-dissolve (1.34 → 0.39 % W/f at f1523), then accelerates into the out-dissolve (→ 1.84 at f1552, still rising); total ×2.40 in 51 f in range.
10. **Grade extremes in one minute**: S1 night sea luma 0.256 with p98 only 0.59 and no face in shot (the guide's dark-scene rule assumes a face keeps highlights ≥ 0.85); S3 top-down soup luma 0.761 (above the 0.65 day maximum in m.4).
11. Caption timing in this range: median offset 0.0 f, 11 of 37 come on 1-1.6 f after the word start (guide: 0-3 f before). [uncertain: within the ±1 f error of the word times.]

Confirmed (agrees with the guide): dissolves of 8-9 f, both shots moving (b); round-on-round match bridges (a6); captions hard swap, 71.7 % baseline, centred, 1-2 words, dwell mean 10.4 f (d); arms 6.2 % H thick and jointed, mitten hands 12 % H, no fingers (m.2); pose holds of 6-52 f with 1-10 f changes, faces changing during holds (m.3); the fact shown as an in-world prop label (a16); camera never stops longer than 5 f (a7).

## CLONE SPEC (most codable parameters from this range)

1. dissolve_len_f = 8-9 f (n = 3: 1167-1174, 1282-1290, 1494-1501), weights ≈ .05 .12 .24 .37 .54 .70 .83 .93 (J3 fit).
2. match_dissolve_bridge = round object at the same x (0.50 W) and y within ±0.1 H: wave crest → porthole (J2), head + bowl → top-down bowl (J3).
3. outgoing_camera_into_join = accelerating to 1.9 % W/f at the last frame (S0 1165-1174) or 1.8 % W/f (S3 1552+).
4. reveal_pullout = scale 0.34 in 59 f with a 60 % W pan, accelerate 15 f then ease-out 44 f (S2 1286-1344).
5. follow_tilt = 15-17 % W, ease-in-out, 17-27 f, keyed to a character's duck/rise (1377-1403 +15.1 % W; 1447-1463 -16.8 % W).
6. follow_pan_and_return = 5.4 % W out over 18 f, 5.9 % W back over 17 f, both ease-in-out (1404-1438).
7. slow_push_hold_substitute = linear push 0.54 %/frame (×1.175 in 30 f) instead of a static hold (1464-1493); S1 push 0.25-0.35 %/f.
8. lightning_flash = luma pattern on 2 f / dip 1 f / on 2 f / linear decay 8 f, +80 % peak, every 38-40 f, start 1-2 f before a caption swap (1182, 1220, 1260, 1360).
9. wave_rise = 27 % H in 90 f, ease-out, with the camera tilting up 20.8 % W ease-in-out over 58 f (1190-1247).
10. chef_H_MS = 36 % W (390 px) in the medium shot, 19 % W in the wide (f1430, f1340).
11. head_outline = lit side 2.5 % H, shaded side 6.2 % H (10 / 24 px at H 390; f1430).
12. arm = jointed 2-segment, 6.2 % H thick (24 px), hands 12 % H round mittens, elbows 50-170° (f1430, f1360, f1417).
13. eye_spacing = 26.5 % H; eye centre at 46 % of head height above the chin (f1430).
14. blink = 1-3 f, every ~0.9 s while a character performs to camera (S2); none while static (S4 of the previous log).
15. pose_snap = arm gesture in 1 f + 2 f settle (1351 → 1352-1354); body duck/rise tween 3 f; body still 77 % of S2, longest hold 52 f.
16. face_swap_rate = 3.1 per s (22 in 7.0 s), hard swaps, except the special face (blow) cross-faded in 4 f.
17. prop_reveal = opacity fade-in over 3 f during a 3 f body move (1379-1382).
18. caption = hard swap, baseline 1376 px (71.7 % H), x centre 540, dwell median 11 f (2-19), offset median 0 f (-2.6 to +1.6).

## Open [uncertain] items

- J1 bounds ±1 f (both shots moving; blend-fit floor .06-.09). J2 tail (1289-1290) soft.
- Chef head aspect (top hidden by the toque); eye height (lid line merges with the eye in the scan).
- Pirate outline width and limb data (tilted, partly blended).
- S1 parallax and ship bob (no trackable texture on the hazy sea and hulls).
- S2 pan parallax ratio 0.85 measured during a simultaneous push-in; the pan may be a pure rotation.
- Overshoot on the chef's rise (1379-1383): the camera tilt hides it.
- Whether the soup ripples and the blow arcs animate as loops, and their loop length.
- S0 pan easing (only 10 f in range, 8 of them blended).
- Caption offsets of +1 to +1.6 f could be word-time error.
- Per-event SFX are [uncertain] by amendment v3.2; section 8 events are picture-only cues.

## VOCABULARY groups, one line per shot

- **T / LM** (all shots): captions as guide d (heavy rounded sans, white, black stroke, baseline 71.7 %, hard swap, 1-2 words); in-world "STORM OIL" heavy slab/serif cream on red with a gold border, static, S2 1379-1497.
- **C**: S0 blue-violet night + orange pirate; S1 monochrome blue-violet (#141e7d-#4148d7) + green/warm lantern accents, luma 0.256; S2 warm analogous orange/cream (#ffffb6, #752e12, #702c19) with a violet porthole accent (complementary), luma 0.33-0.54; S3 high-key yellow-orange, luma 0.761.
- **S**: S0 no set ink; S1 no ink, soft painted shapes; S2 heavy 6-9 px dark ink on set edges, chef outline 10/24 px; S3 thin 2-3 px rim line.
- **CL**: S0 low angle, subject right of centre; S1 ships lower-left third under a horizon wall, sky top 40 %; S2 chef centred, symmetric counter, caption band over the cabinets; S3 centred bowl, symmetric.
- **DL**: S0 night key from above, rain; S1 flat moonlight + lightning relights + 2 point glows, strong haze; S2 lantern key from upper right with bloom, lavender shadow side, porthole violet spill on the flash; S3 flat, no falloff.
- **CM**: S0 pan following; S1 tilt-up/push compound, ease-in-out; S2 pull-out reveal, follow tilts, follow-and-return pan, linear push; S3 top-down push, V-shaped speed.
- **MD**: dissolves 8-9 f; snap gesture 1 f; tween ducks 3-10 f; face cross-fade 4 f (once); prop opacity fade 3 f; lightning flash pattern.
- **CH**: chef round head 36 % W in MS, half-lid eyes 26.5 % H apart, toque + neckerchief cue, 22 face changes in 7 s, blinks 1-3 f.
- **IA**: 3D ships and galley with toon/ink treatment, 2D characters, in-world can label; top-down food insert.
- **AV**: flashes 1-2 f ahead of caption swaps; joins on phrase onsets ("You" +1 f, "the oily" +1 f); proud face 3 f after "storm".
- **EXTRA**: steam wisps and sparkle dots as flat translucent 2D FX; blow arcs as a 3-arc glyph.
