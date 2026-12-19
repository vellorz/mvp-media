# Frame log, #12 0m6G8pDtzNs "The Job Nobody Wants in Japan" (18,827,231 views), frames 1090-1452

- Range: f1090-1452 (t 36.30-48.37 s), 363 frames. **All 363 frames viewed** (every-frame sheets, plus single-frame strips through every fast motion).
- Sheets opened, in order (18): sheet_f1057-1080 (context), f1081-1104, f1105-1128, f1129-1152, f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464, f1465-1488 (context).
- Single frames / strips opened (full 1080 res unless said; my own every-frame montages under /root/work/zoom/12_*.jpg): J2 1181-1185 + 1191-1193 (540); full frames 1205, 1262, 1312, 1325, 1435, 1450; crop 1312 (NH sheet); crop 1319; walk strips 1297-1320 and 1321-1344; legs strip 1298-1321; face strips 1193-1224 and 1225-1272; kick strip 1214-1225; BG worker strip 1150-1181; door strip 1291-1302; chair strip 1362-1400 (every 2nd, 540); S5 faces 1429-1452; crop 1240; full 1435. rea-video tiles 47.40-47.73 s (J5, `12_0m6G8pDtzNs_tiles_1423_1.jpg`).
- Tools: python PIL/numpy pixel scans (`/root/work/zoom/12_scan.py`: dark-run widths, lum < 75, hex at run start), blend-weight fit per join (`12_blend.py`, least-squares w on caption-masked 540 frames), camera moves from camA.csv with the v3.1 rules (`12_moves.py`: threshold 0.05, k=50, template ease fit), caption-band change detector (`12_cap.py`, jaccard of outlined-white mask; after f1437 the white corridor defeats it, so captions 1438+ are read from the sheets), phase correlation on top/bottom bands for parallax, OpenCV k-means palette / Laplacian / Canny on the fixed 3x3 patch grid.
- rea-video VIDEO.md: **missing** (/root/work/out/12_0m6G8pDtzNs/ does not exist), so there are no rea-video shot boundaries to agree or disagree with.
- Measurement scale: px at 1080 W. H = head fill width of the measured character.

## Shot table (boundary = middle of the join's blend; durations include half of each join)

| shot | frames | dur f / s | complete | content | join in | join out |
|---|---|---|---|---|---|---|
| S0 | ...-1094 (5 f in range) | partial | no | warm office, idle man (IM) at desk, wide high angle, pull-out | (before range) | J1 |
| S1 | 1095-1188 | 94 / 3.13 | yes | night exterior: office tower facade, one warm window (IM inside) in a blue-lit glass building, city + pink dusk sky at right | J1 | J2 |
| S2 | 1189-1280 | 92 / 3.07 | yes | warm office: IM and new hire (NH) side by side, feet on desk, tropical drinks, clock | J2 | J3 |
| S3 | 1281-1358 | 78 / 2.60 | yes | cool office (same room, new day "MON 28"): door opens, NH walks in, leans to look, camera orbits on to the empty desk | J3 | J4 |
| S4 | 1359-1428 | 70 / 2.33 | yes | close high angle on the empty desk (two coffee rings) and pushed-in chair | J4 | J5 |
| S5 | 1429-1452 (continues to the ~1486 join) | 24 in range | no | white corridor: purple and yellow colleagues in the FG, NH in the doorway of "CAREER DEVELOPMENT ROOM" behind | J5 | (after range) |

Joins (all 5 auto candidates in range confirmed; none rejected; none missed; lengths corrected):

| join | first-last blended f | len | type | bridge | auto (start,len) |
|---|---|---|---|---|---|
| J1 | 1092-1097 | 6 | match dissolve | lit office interior (IM at desk) -> the same interior seen through the lit window from outside, at the same screen spot; both sides pulling out (S0 scale 0.955/f, S1 0.955/f) | 1092, 4 |
| J2 | 1184-1192 | 9 | match dissolve | warm window (centre ~50 %W, 45 %H) -> the two warm heads at the same spot; clock ghost from 1185 | 1188, 8 (starts 4 f late) |
| J3 | 1275-1285 | 11 | dissolve | left head -> "MON 28" calendar at about the same spot (sheet f1277-1279) [uncertain, weak] | 1275, 8 |
| J4 | 1354-1363 | 10 | match dissolve | same desk + chair, wide -> close; push continues | 1352, 10 |
| J5 | 1425-1432 | 8 | dissolve | coffee rings -> round heads at a similar height [uncertain] | 1427, 2 (length 2 wrong) |

Blend-weight evidence (w of incoming shot, endpoints 1090/1097, 1183/1193, 1273/1286, 1351/1364, 1423/1433): J1 .06 .13 .26 .44 .64 .83; J2 .09 .19 .31 .42 .55 .67 .78 .87 .95; J3 .02 .08 .15 .26 .36 .48 .60 .71 .81 .88 .93 .98; J4 .02 .02 .04 .07 .13 .22 .34 .47 .60 .73 .84 .92; J5 .02 .05 .13 .24 .37 .52 .67 .80 .91. The cameras move during every join, so ends are +/-1 f. The rea-video strip shows a faint purple head already on f1424.
Join rate: 5 joins in 363 f = 4.1 per 10 s. All five are dissolves of 6 to 11 f: no hard cuts and no fast joins.

---

## S0 (f1090-1094, tail of an earlier shot)
0. Timing: in range 1090-1094; J1 out (above).
1. Camera: pull-out in progress (camA 1088-1095: scale 0.949 rising to 0.982 per frame, total 0.755 over 8 f, decelerating). No hold.
2-5. IM content closed-eye smile, body held (hold 1090-1094). No assets moving.
6. Warm office: green brick wall, yellow light patch, bookshelf with colour-blocked books, red clock. Luma 0.55, sat 0.40, p2 0.09, p98 0.75 (f1091). Palette #92a24e #907986 #d6aa96 #2c1a21 #d9a82a.
7. Caption "looks" 1088-1093 (VO "looks" 36.20 s = f1087.0; +1 f late).
8. No new picture events.
9. Camera change: 1 (decelerating pull-out into J1).

## S1 (f1095-1188, night exterior, 94 f)
0. Timing: 1095-1188, 94 f / 3.13 s; in J1 match dissolve 6 f; out J2 match dissolve 9 f.
1. Camera:
| start_f | end_f | type | size | easing (evidence) | locked / moving |
|---|---|---|---|---|---|
| 1096 | 1132 | pull-out (+ pan/tilt) | scale 0.254 (about 4x out); pan +8.8 %W, tilt -9.6 %W | ease-out: speed 2.22 (1097) / 2.37 (1114) / 0.32 (1131) %W/f, peak 1105 (p = 0.25), template fit ease-out err 0.097 | window stays at ~55-60 %W, 45 %H (as the target), facade and floors sweep in from the edges |
| 1133 | 1141 | **fixed hold** (9 f) | speed 0.003-0.048 | - | whole facade |
| 1142 | 1188 | push-in + pan left + tilt | scale 1.52, pan -7.9 %W, tilt +5.0 %W | ease-in: 0.06 (1143) / 0.57 (1165) / 0.70 (1187), peak 1184 (p = 0.91), err 0.056; still accelerating into J2 | window held near centre |
Hold 9 f, moving 85 f. Tracking: none (window-centred zoom). Parallax: the facade is one plane: top and bottom bands moved 12.9 and 13.3 %W over 1110-1124 (phase correlation), ratio 1.0; the city/sky at the right is a second, slower plane [not measured]. 2 layers. Lens: long lens feel, level camera at floor height of the window, no DOF blur on the facade; slight haze/glow on the far city.
2. Characters: 3 tiny background workers inside the glass floors (green shirt with glasses and raised arms, upper floor; a tired man at a desk, upper right; a worker at a paper-stacked desk, lower). Heads about 25-35 px: too small for build measures [uncertain]. Flat 2D, blue-tinted with the scene. IM is visible small inside the warm window.
3. Actions: green BG worker, arms raised / horizontal alternating (emote, cycle) 1111-1188; loop length [uncertain] (figure about 30 px tall at 540). No other body actions. Holds: IM inside the window (too small to log).
4. Faces: none readable.
5. Assets: none moving except the camera. Window glow is static.
6. Style: 2.5D/3D facade of glass curtain wall with mullions, floors lit cyan (#338dea) against a deep navy night (#0d1960, #172e9d); one warm emitter (window, #f6c27a class) with bloom; dusk gradient sky pink to violet at the right; tiny lit city windows. Luma 0.27, sat 0.78 (very saturated), p2 0.075, p98 0.69 (f1140). Palette #0d1960 30 %, #172e9d 26 %, #464cb2 21 %, #338dea 16 %, #caa3be 3 %. Mullion edges dark navy, no black ink. Patch Laplacian median 847 (fine window detail). Volumetric light shafts inside the floors. FX: none.
7. Captions: happier 1094-1105 (VO 36.40 = f1093.0, +1), than 1106-1110 (+1), anyone 1111-1124 (-1.2), in 1125-1126 (+0.8), the building. 1127-1143 (+0.4), So 1144-1155 (-0.6), if they want 1156-1168 (+1.8), to pay 1169-1176 (+1.6), you 1177-1179 (+2.4), to do 1180-1186 (+1.8). All hard swaps, white with black outline, single line, centred, cap box y 1322-1388 px.
8. Sound-picture: 1095 night city ambience; 1096-1110 fast pull-out (whoosh candidate) [picture only].
9. Changes: camera 3 (pull-out start, stop 1132, push start 1142), BG worker loop, text 10. Longest run with only the caption changing: 1133-1141 (9 f; BG worker motion [uncertain]).

## S2 (f1189-1280, warm office, 92 f)
0. Timing: 1189-1280, 92 f / 3.07 s; in J2 9 f, out J3 11 f.
1. Camera:
| start_f | end_f | type | size | easing | notes |
|---|---|---|---|---|---|
| 1189 | 1266 | push-in (+ pan) | scale 2.39, pan -10.7 %W, tilt -2.6 %W | ease-in-out: 0.08 (1190) / 1.27 (1227) / 0.06 (1265) %W/f, peak 1234 (p = 0.58), err 0.092 | framing goes from a 2-shot with the desk and clock to a CU on both heads; the clock leaves the top edge at about 1247 |
| 1270 | 1280 | drift right | pan +0.5 %W | linear | into J3 |
Spike: scale 1.022-1.024/f on 1220-1222 (vs 1.009 around it) exactly when the feet land: either a 3-frame punch-in of about 4 % on "kick" or tracker pollution by the moving legs [uncertain]. Hold frames 3 (1267-1269), moving 89. Lens: medium, slightly low, looking up at the desk edge; wall sharp; no DOF.
Parallax: push only; depth layers 3 (FG desk + shoes, MG characters, BG wall + clock).
2. Characters: IM (sheet below; first seen before the range), NH (sheet below; first seen in range at 1184).
3. Actions:
| char | class | start | end | ant | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| NH | other: feet up onto desk | 1218 | 1221 | 1 (1218 legs drop into view below the desk edge) | 2 (1219 mid-air, 1220 land) | 0 | 0 (1221 settled) | redraw | thighs, shins, shoes; torso rigid | lands on VO "kick" (f1220.2); 3 distinct leg drawings |
| NH | lift (cup to mouth) | 1239 | 1244 | 0 | 5 | 0 | 0 | tween [uncertain] | forearm + cup; head and torso rigid | sip held 1244-1256 |
| NH | drop (cup down) | 1257 | 1259 | 0 | 2 | 0 | 0 | snap | forearm + cup | with the grin swap on 1257 |
Holds: IM 1189-1280 (92 f, body and face unchanged; only the camera moves); NH 1189-1217 (29 f, face changing), 1222-1238 (17 f), 1244-1256 (13 f), 1260-1280 (21 f). No squash/stretch, no smears.
4. Face log (NH): 1193 skeptical half-lid; 1194 raised-brow side glance; 1196 neutral half-lid; **blink 1197-1198 (2 f)**; 1199 half-lid; 1203 dot eyes, small frown; 1205 half-lid; 1209 side-eye; **closed 1211-1212 (2 f)**; 1213 half-lid side-eye; 1219 smirk side-eye; 1221 half-lid smirk; 1222 closed content smile; 1224 dot-eye smile; 1233 half-lid smirk + brow; 1238 closed relaxed; 1239 closed + "o" pucker (sip); 1257 open grin laugh; 1266 closed calm smile. 18 swaps in 92 f = 5.9 swaps/s; typical 2-6 f per face during 1193-1224, then 13-19 f holds. IM: one face (content closed-eye smile) for the whole shot. No lip-sync (narrator only).
5. Assets: drink cup in NH's hand moves with the arm (1239-1259). Straws, umbrella, lime garnish are rigid. Clock hands static.
6. Style: green brick wall (#9eb469, #859481) in a 3D box set with a blue/violet floor and ceiling; strong warm-yellow light pool on the wall (left) and cool violet fill (right/lower): complementary warm/cool split inside one interior; vignette-like darkening at the right and bottom. Luma 0.53, sat 0.36, p2 0.098, p98 0.83 (f1230). Palette #859481 29 %, #9eb469 23 %, #d2a98d 18 %, #566a84 17 %, #24172b 10 %. Brick joints thin darker green lines about 2-3 px (painted, not black). Props: desk, 2 chairs, lamp, clock, 2 drinks with umbrellas/straws (holiday cue), shoes. Patch Laplacian median 5 (large smooth wall areas; the brick lines are soft).
7. Captions: nothing, 1187-1198 (+1.6), fine. 1199-1215 (-2.0), You 1216-1220 (+0.6), kick 1221-1226 (+0.8), your 1227-1230 (+0.8), feet up 1231-1241 (+1.2), right 1242-1249 (-1.0), next 1250-1256 (-0.2), to him. 1257-1267 (-0.4), Then 1268-1279 (-0.2).
8. Sound-picture: 1189 warm interior; 1220 feet thud on desk; 1243-1256 sip/slurp; 1257 laugh [picture only].
9. Changes: camera 2, pose 3, face 18, text 10.

## S3 (f1281-1358, cool office, new day, 78 f)
0. Timing: 1281-1358, 78 f / 2.60 s; in J3 11 f, out J4 10 f.
1. Camera:
| start_f | end_f | type | size | easing | notes |
|---|---|---|---|---|---|
| 1281 | 1300 | drift right + slow push | pan +1.6 %W, scale 1.015 | linear, decelerating (0.20 at 1284 -> 0.07 at 1300) | holds on the door |
| 1301 | 1358 | **orbit/arc** (pan right around NH, + push 1.43) | tracker pan sum -117 %W (background slides left more than a frame width), tilt -20 %W, scale 1.43 | ease-in: 0.08 (1302) / 2.17 (1327) / 0.47 (1351) %W/f; peak 7.6 %W/f at 1338 (p = 0.73), err 0.091; then decelerates 1339-1352 into J4 | follows NH as he walks in and leans (head held at about 50-70 %W, the camera lags him), then swings past him; he leaves frame left at 1342 and the empty desk + chair land in frame on "gone." (VO f1336.6; desk fully in at 1337) |
Parallax 1328-1334: bottom band (FG desk/floor) -22.1 %W vs top band (wall/ceiling) +8.5 %W, **opposite directions**, so it is an orbit, not a pan; FG:BG = -2.6. 3 layers (FG desk, MG NH + bookshelf, BG walls). Hold 0, moving 78. Lens: wide (about 24 mm feel: strong converging ceiling grid), eye level, no DOF.
2. Characters: NH (full sheet below).
3. Actions:
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| NH | walk | 1298 | 1321 | 0 | 23 | 0 | 0 | redraw (cycle-like) | **pops in mid-stride on 1298** (absent on 1297, no entry frames); walks diagonally toward camera; leg drawings: lift with curved knee 1298-1300, both straight 1301-1303, rear leg bent 1304-1305, front leg lifted and curved 1306-1308, straight 1309-1310, rear bent 1311-1312, legs behind the desk 1313-1318, straight wide stance 1319-1320. Contacts about 1301, 1309, (1315), 1319: cadence about 6 f/step [uncertain +/-1], 3 drawings per step. Torso stays upright (lean 0), arms rigid against the body. Stride and bob: n/a (the walk is toward the camera while the camera pushes) [uncertain] |
| NH | other: lean/peer | 1322 | 1327 | 0 | 5 | 0 | 0 | tween | whole torso + head pivot at the hips toward the empty desk; legs stay planted; torso about 45-55 deg from vertical at 1326-1330 [eye estimate]; held 1327-1338 |
| NH | stand-up | 1339 | 1341 | 0 | 2 | 0 | 0 | snap | back upright with a half-lid face |
Holds: NH 1327-1338 (12 f, lean held while the face changes).
4. Faces (NH): 1298 dot-eye smile; 1321 closed smug smile; 1323 dot-eye smile; 1325 closed content; 1329 dot-eye smile; 1339 half-lid smug; 1341 half-lid deadpan. 7 swaps in 44 f visible (4.8/s). No lip-sync.
5. Assets: **door** rigid rotate, closed on 1292, opens 1293-1297 to edge-on (about 90 deg in 5 f = 18 deg/f, about linear: gap about 1/4, 1/2, 3/4, full), **overshoot 1 f**: swings back to about 70 deg on 1298 and holds from 1299 (settle 1 f). No blur, on ones.
6. Style: same room as S2 relit cool: mint-green brick (#60ae95), pale blue ceiling grid and floor (#8ba7d6, #aec7f0), blue door, red-topped "APR / MON / 28" tear-off calendar (in-world date lettering carries "one Monday"), beyond the door a saturated blue-carpet open office with red drawers. Luma 0.57, sat 0.44, p2 0.086, p98 0.85 (f1310). Palette #60ae95 29 %, #8ba7d6 24 %, #486ec3 19 %, #aec7f0 18 %, #1d1f39 7 %. **Set-edge ink: desk top edge 7 px #1a2b57, desk front 16 px, door/frame 2-5 px** (navy, not black). Brick joints 2-3 px. Same set as S2 in a different grade: the palette shift (warm afternoon -> cool morning) carries "then one Monday".
7. Captions: one 1280-1288 (-2.6), Monday 1289-1303 (+0.4), you 1304-1308 (-0.2), walk in 1309-1326 (0.0), and 1327-1332 (-2.4), he's 1333-1336 (0.0), gone. 1337-1350 (+0.4), His 1351-1357 (-1.2).
8. Sound-picture: 1293 door latch + swing, 1298 rebound; footsteps about 1301, 1309, 1319; 1330-1340 fast orbit swing (whoosh candidate); 1337 empty-desk reveal on "gone." [picture only].
9. Changes: camera 3, pose 3 (+ the walk), face 7, prop 1 (door), text 8.

## S4 (f1359-1428, empty desk close, 70 f)
0. Timing: 1359-1428, 70 f / 2.33 s; in J4 10 f, out J5 8 f.
1. Camera: 1359-1428 push-in / crane down over the chair toward the desktop, scale 1.66, pan +6.3 %W, tilt -1.9 %W; **linear** (0.45 at 1365 / 0.46 at 1394 / 0.32 at 1423 %W/f, template linear err 0.073). The chair looks fixed while the camera cranes over it (chair-to-desk spacing changes only with perspective, strip 1362-1400) [uncertain: a small chair slide cannot be ruled out]. Hold 0, moving 70. Lens: wide, high angle about 45 deg down. 3 layers (FG chair back, MG desk, BG shelf + wall).
2-4. No characters.
5. Assets: none confirmed moving (see chair note).
6. Style: blue desk with **thick navy ink, 6-22 px** (#0a1028, #0d1137: f1395 column scan 1136-1141, 1161-1182, 1318-1336), two brown coffee rings (the clue: "his desk is cleared"), bookshelf with colour-blocked books, cardboard boxes. Luma 0.46, sat 0.48, p2 0.078, p98 0.77 (f1395). Palette #58a08c 22 %, #3c5287 21 %, #a0b6d8 21 %, #557ec6 21 %, #1d1832 13 %. Soft window light patch on the wall (no visible source), gentle vignette at the bottom corners.
7. Captions: chair 1358-1366 (+1.0), is 1367-1369 (+1.6), pushed 1370-1378 (+1.0), in, 1379-1387 (-0.8), his desk 1388-1404 (-0.2), is 1405-1408 (+1.2), cleared, 1409-1420 (+1.6), and 1421-1427 (-2.0; the transcript has a [music] gap before "and").
8. Sound-picture: room tone only.
9. Changes: camera 1, text 8. Nothing but the caption and a steady push for 70 f.

## S5 (f1429-1452 in range; corridor)
0. Timing: from 1429 (J5 8 f); continues past 1452.
1. Camera: push-in between the two FG colleagues toward the doorway, scale 1.59 over 1429-1455, **linear/accelerating** (0.78 at 1434 / 0.98 at 1444 / 1.20 at 1454, peak at the end, template linear err 0.038). The FG colleagues slide out of the frame sides (purple gone left by about 1450, yellow by about 1452): an FG-wipe-like reveal of NH. Hold 0. Lens: wide, eye level. 3 layers (FG colleagues, MG doorway + NH, BG room inside).
2. Characters: purple-shirt colleague with glasses, yellow-shirt colleague (sheets below). The object above the yellow man's head at 1435 is a wall sconce, not a hat.
3. Actions: NH head tilt/glance 1440-1442 (snap). Holds: purple 1429-1452, yellow 1429-1452 (bodies static), NH 1429-1439 and 1443-1452.
4. Faces: yellow blink 1431 (1 f, inside J5) then half-lid deadpan; purple neutral (glasses) throughout; NH 1432 worried wide eyes with wavy mouth, 1440 annoyed half-lid frown, 1442 half-lid glance up-right.
5. Assets: none.
6. Style: very bright white corridor (#eaecf0 52 %), saturated royal-blue floor (#1e53de 19 %), mint stripe on the wall, sign on the door "CAREER DEVELOPMENT ROOM" (in-world lettering, red ROOM, green arrow, small Japanese line below), red fire alarm. Luma 0.66, sat 0.33, p2 0.11, **p98 0.99** (f1440). Door frame ink 2-3 px.
7. Captions: nobody 1428-1441 (-1.0), will 1442-1445 (-0.2), tell you 1446-1454 (+0.2).
8. Sound-picture: 1429 corridor ambience.
9. Changes: camera 1, face 4, pose 1, text 3.

---

## Character design sheets

### New hire (NH): first seen f1184 (J2 ghost), clean from 1189. Measured on full-res f1312 (crop 400,600-1080,1700) and f1319
- Head: circle, outer 268 w x 262 h -> aspect 0.98 (f1312 rows 930, column 770). **H = 242 px** (f1312 row 930 fill 641-882; 22 % W); 260 px on f1319, 362 px on f1240 (CU), 236 px on f1205.
- Fill: takes the scene grade: #ebf7ff / #d9e1f8 cool (S3), #fff1d7 / #edc9a9 warm (S2), #fffdff white (S5).
- Outline: #00001b-#000018 blue-black. **Asymmetric: 4-6 px on the left/lit side (2-2.5 % H), 18-28 px on the right and lower edge** (f1312 rows 900-990: right 18-27 px; f1319 right 20 px; f1240 right 28 px = 7.7 % H). Chin underside 16-18 px. Reads as a thick ink side or a dark shade band merged with the ink (colour on f1312 #2c2e54-#393b61, on f1319/f1240 #00011e/#25122e, i.e. ink).
- Hair: black bowl cap (#19172d) with 3-4 lighter curved highlight strokes, side hair down over the left ear.
- Eyes: solid black vertical ovals 23-25 w x 34 h px = **14 % H tall**, centres 66 px apart = **27 % H**, centre at y 896, about 52 % of head height above the chin. Variants: dots, half-lid (flat top line), closed arcs, worried open circles with pupils (S5).
- Brows: short dark strokes, only on skeptical/annoyed faces. Nose: none. Mouth: small arc smile, flat line, "o" pucker, wavy worry line, open grin with teeth row (1257). Ears: none. Neck: none (head sits on the collar).
- Torso: tall bean, neck at 1036 to hem at ~1290 = **1.04 H** (f1319: 1020-1291 = 1.04 H); width 0.67 H (row 1250) to 0.75 H (row 1150), widest just above the middle, round bottom.
- Clothing: flat blue suit (#446aab lit, #3d72be, shade #233e73), navy tie with diagonal stripes, white shirt V, lanyard + white ID badge, thin black seam lines. No folds, no texture.
- Arms: single dark lines (#071544) **17-20 px = 7-8 % H**, curved noodle (bends into a V to hold the cup in front); class: curved noodle [uncertain vs jointed 2-segment].
- Hands: hidden behind a white cup with a blue band in S3; dark round mittens in S2 (by the cup) [size uncertain].
- Legs: single dark lines (#000534) 16-20 px, curved when bent (walk), straight when planted; **leg length hem 1291 -> sole 1655 = 1.40 H** (f1319, H 260). Feet: short dark stubs toward the walk direction, about 60 px = 0.23 H [uncertain]; brown shoes in S2.
- Total height: hair top 739 -> sole 1655 = **3.52 H** (f1319).
- Shading: flat fill + one cel shade band on the right/lower side; full scene tint; no rim; contact shadow on the floor in S3 faint [uncertain]; no DOF on him.
- In the set: flat 2D card always facing camera (a 3/4 face only via side-glance eyes), turns by redraw; stands in 3D sets lit by them. Costume cue: lanyard ID badge.

### Idle man (IM): first seen before the range (f1075). Measured f1240 / f1205
- H about 336 px on f1240 (row 900 fill 120-455; left outline 7 px = 2.1 % H, right 12 px). Head aspect not measurable (cut off by the frame edge / overlapped).
- Fill #f4d1a7 warm; hair brown #674b57 with highlight strokes (bowl with fringe); teal sweater #116c67 with a darker teal shade; brown shoes; tropical drink #f6b125 with a red straw and an umbrella. Arms dark noodles, dark round mitten hands at the cup. Face: content closed arcs + smile, held through every frame in range.

### Yellow-shirt colleague: first seen f1425 (J5), clean 1431. Measured f1432
- **H = 354 px** (row 960 fill 662-1015; 33 % W); outer 388 w x 368 h -> aspect 0.95. Outline left 3-6 px, right 28 px, chin 26 px (#2d2230 / #1b0e18).
- Torso: chin 1062 to hem 1409 = **0.98 H**, width 0.67 H (row 1250, 750-986), bean; fill #f4d668 / #f0ca5d with a dark ochre shade band on the right (#4e2f00, 32 px).
- Arms: dark lines about 20 px hanging along the body, ending in round dark hands about 45 px = 13 % H [uncertain].
- Legs: two straight dark lines 20-21 px = 5.8 % H (row 1700), straight in every frame (rigid), legs about 1.33 H, total about 3.4 H [uncertain: feet near the frame bottom].
- Hair: black cap with grey highlight strokes. Eyes: half-lid ovals. Brows: short flat. Mouth: small flat dash.

### Purple-shirt colleague (glasses): f1425-1450
- Head cut by the frame edge (not measurable). Outline right 27 px. Thick black rectangular glasses, flat eyes, small mouth. Torso #6c4890 with shade #421c73, collar outline 38 px (col 260 f1432 1070-1107). Legs straight dark lines.

### Night-office background workers (S1): 3 tiny figures, same construction (round head, noodle arms), blue tint. Measures n/a.

---

## Counts summary
- Frames viewed 363 / 363. Shots touched 6 (4 complete: 94, 92, 78, 70 f; mean 83.5 f = 2.78 s). Joins 5 (all dissolves 6-11 f, median 9 f; 3 match dissolves).
- Camera moves 9 (pull-out 2, push-in 4, drift 2, orbit 1). Hold frames in the complete shots: 12 of 334 (3.6 %); longest camera hold 9 f (1133-1141).
- Characters logged 5 (NH, IM, yellow, purple, BG workers). Actions 8; holds 11; face swaps/blinks 33 (NH 29); lip-sync 0. Assets 2 (door, cup). Captions 40 (1-3 words, dwell 2-18 f, mean 9.2 f); caption on vs VO word start: median +0.4 f, range -2.6 to +2.4 f.
- Visual-change log (by class): camera start/change 11; character pose 9 (incl. the walk and the BG loop); face swap 33; prop/FX 2; text 40. Longest run where only the caption changes: 9 f (1133-1141; S4's 70 f is a steady push, so the camera is changing throughout).

## NEW vs master guide
1. **Head outline is strongly asymmetric**: 3-7 px on the left/top, 18-28 px on the right and under the chin, on every measurable head (NH f1312, f1319, f1240; yellow f1432; IM f1240; purple f1432). The guide (c, m.6) gives one width (2-3.5 % H); here the thin side is 2-2.5 % H and the thick side 7-8 % H. m.6 noted "thicker on the shaded side (median +2.5 px)": here it is +15 to +23 px, so it is a design feature (offset ink/shade side), not noise.
2. **Prop ink is heavy in this video**: desk edges 7-22 px navy (#1a2b57, #0a1028) in S3/S4, against the guide m.1 "median 2 px, on some edges". Walls stay thin (2-3 px brick joints).
3. **Camera orbit as the reveal**: S3 1301-1358 swings past the walking character (BG and FG move in opposite directions, FG:BG -2.6) and lands the empty desk on the noun ("gone.", within 1 f). The guide lists orbit but gives no timing: here 58 f, ease-in, peak 7.6 %W/f at 1338.
4. **Characters pop in mid-stride** (NH absent on 1297, mid-step on 1298, right after the door's 1 f rebound): no entry animation.
5. **Door swing with 1-frame overshoot** (18 deg/f, 5 f open, 1 f rebound) and a feet-on-desk redraw that lands on the word "kick": picture events on the word (guide l.8 confirmed).
6. **Same set, two grades as the time change**: S2 warm/yellow-lit green room -> S3 the same room cool mint/blue for "Then, one Monday", plus an in-world calendar "MON 28" carrying the date (guide a15/a16 confirmed, with a concrete example).
7. **Pull-out of about 4x in 37 f (scale 0.254, ease-out)** from inside the office to the building exterior via a match dissolve in which both shots pull out (guide b: "pull-out reveal up to 10x in 32 f" fits).
8. Night exterior saturation 0.78 (above the guide e band of 0.37-0.66); corridor p98 0.99 (above 0.98). Push-in speeds in S4/S5 are linear, not eased.
9. Face-swap rate for a reacting side character reaches 5.9/s in S2 (1193-1224 swaps every 2-6 f), above the guide's 0.5-3.4/s; the partner (IM) holds one face for 92 f.

## CLONE SPEC (most codable parameters from this range)
1. join_type = dissolve, len 6-11 f (median 9), 5 of 5 joins; 3 of 5 match dissolves (J1-J5 blend fits).
2. shot_len_complete = 70-94 f (2.3-3.1 s) (S1-S4).
3. camera_hold_share = 3.6 % (12 of 334 f); longest hold 9 f (S1 1133-1141).
4. push_in_size per shot = 1.5-2.4x (S1 1.52, S2 2.39, S4 1.66, S5 1.59); ease: S2 ease-in-out (peak p 0.58), S4/S5 linear (camA).
5. pull_out reveal = 0.254 scale in 37 f, ease-out, peak at p 0.25 (S1 1096-1132).
6. orbit reveal = 58 f, ease-in, peak 7.6 %W/f at p 0.73, FG:BG parallax -2.6, lands on the noun +/-1 f (S3).
7. head_H medium = 236-260 px (22-24 % W) (NH f1205/f1312/f1319); CU 336-362 px (S2 f1240).
8. head_outline = thin side 4-7 px (2-2.5 % H), thick right/under side 18-28 px (7-8 % H), colour near-black blue/brown (#00001b, #2d2230).
9. eye = black vertical oval 14 % H tall, spacing 27 % H, centre 52 % of head height above the chin (NH f1312).
10. torso = 0.98-1.04 H tall, 0.67-0.75 H wide, bean (NH f1319, yellow f1432).
11. leg_len = 1.33-1.40 H; total height 3.4-3.5 H; limbs single dark lines 17-21 px (6-8 % H) (NH f1319, yellow f1432).
12. walk = 6 f/step, 3 drawings/step, torso upright, character pops in mid-stride (S3 1298-1321) [cadence uncertain +/-1].
13. pose change = 2-5 f (kick 3 f redraw, cup lift 5 f, lean 5 f, stand 2 f); holds 12-92 f with faces changing.
14. face_swap = 5.9/s on the reacting character during setup, 13-19 f holds later; blinks 2 f (NH 1197-1198, 1211-1212); no lip-sync.
15. prop door = 90 deg in 5 f (18 deg/f) + 1 f overshoot/rebound (S3 1293-1299).
16. caption = 1-3 words, dwell mean 9.2 f (2-18), on at VO word start median +0.4 f (range -2.6..+2.4), hard swap (40 events).
17. prop ink = 7-22 px navy on desks; wall joints 2-3 px (f1310, f1395).
18. grade per scene: warm interior luma 0.53 sat 0.36; cool morning luma 0.57 sat 0.44; night exterior luma 0.27 sat 0.78; white corridor luma 0.66 p98 0.99.

## Open [uncertain] items
- Walk cadence (legs partly behind the desk 1313-1318); stride and bob not measurable (walk toward camera under a push).
- Whether 1220-1222 is a camera punch-in on "kick" or tracker pollution from the legs.
- Chair in S4: static (camera crane) vs a small slide.
- J3 and J5 bridge objects (weak shape match).
- BG worker arm loop period in S1 (figure too small).
- Hand and foot sizes (hands mostly hidden by cups); NH arm class (curved noodle vs jointed).
- Torso tilt of the lean (45-55 deg) is an eye estimate, not a segment measure.
- Outline thick side: ink vs dark shade band (colour varies #2c2e54 to #00011e).
- Patch Laplacian/Canny values are on the fixed grid without removing characters/captions (S2 and S5 patches include characters), so they are guidance only.
- SFX timing: picture events only; per-event SFX fields stay [uncertain] under amendment v3.2.

## VOCABULARY groups (one line per shot)
- T: S0-S5 captions as guide d (heavy rounded sans, white, black outline, cap box 1322-1388 px, centred, 1-3 words); in-world: "APR/MON/28" calendar (S3), "CAREER DEVELOPMENT ROOM" sign in bold sans with red ROOM, a green arrow and a small Japanese line (S5).
- LM: hard swap on every caption, no pop/slide; sync -2.6..+2.4 f; safe area centred, about 69-72 % H.
- C: S1 navy/cyan + one warm emitter + pink dusk (complementary); S2 warm yellow/green vs violet; S3 cool mint/blue; S4 same cool; S5 white + royal blue + yellow/purple shirts. Palettes in each shot block.
- S: round heads, bean torsos, line limbs; character ink asymmetric 4-28 px; prop ink 7-22 px navy; brick joints 2-3 px; no texture overlay or grain.
- CL: S1 window as the focal point at centre; S2 symmetric 2-shot -> CU; S3 door centred then orbit; S4 diagonal desk; S5 symmetric FG framing pair with the doorway centred (frame within a frame). Lower 30 % kept calm for the caption except S2/S4 (desk/chair behind the caption).
- DL: S1 bloom on the window, volumetric shafts; S2 warm key from the left; S3 soft daylight, no hard shadows; S4 soft wall light patch, gentle vignette; S5 flat bright. No DOF blur on any shot in range.
- CM: per the camera tables: pull-out, push-ins, orbit, drift; no handheld, roll, whip or zoom blur.
- MD: dissolves 6-11 f; door overshoot 1 f; snaps 2-3 f; tweens 5 f; no squash/stretch, no smears.
- CH: head:body about 1:3.5 (NH 3.52 H); face swaps as logged; costume cues: lanyard badge (NH), holiday drinks (IM), glasses (purple).
- IA: 3D-rendered sets with toon ink + 2D characters; in-world signage and calendar; no overlays, icons or maps.
- AV: feet land on "kick"; empty desk lands on "gone."; pull-out ends on "the building." (+6 f); push in S1 starts on "So".
- EXTRA: character pop-in without an entrance; same room re-graded for the time skip; FG colleagues used as a framing wipe while pushing in (S5).
