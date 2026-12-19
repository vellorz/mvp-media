# Frame log: 22_i4hYq1oSXTg, "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1201-1600
Range: f1201-f1600 = t 40.000-53.300 s (400 frames, 13.33 s). 1080x1920, 30 fps, 2005 frames total.
Method: all 400 frames viewed on contact sheets sheet_f1201-1224 … sheet_f1585-1608 (17 sheets overlapping the range), plus sheet_f1177-1200 (before-context) and sheet_f1609-1632 (after-context). Singles at 540x960 and full-res grabs used for measures.
Tools:
- contact sheets (19 opened); singles /root/work/22_i4hYq1oSXTg/f/NNNN.jpg; face strips /root/work/zoom/22_i4hYq1oSXTg_faces_s2.jpg, _faces_s5.jpg, _faces_s6.jpg; check strip _chk1.jpg (f1305-1308, 1563-1566, 1616-1619).
- ffmpeg full-res grabs /root/work/zoom/22_i4hYq1oSXTg_{1205,1240,1290,1330,1380,1430,1470,1500,1560,1590}.png; caption zoom _cap1500.png.
- python PIL/numpy: "diff" = mean abs luma difference on 135x240 for f1160-1640; "spike" = diff[n] / median of ±3 neighbours; "bw" = per-frame dissolve weight w = projection of frame n onto (Q−P) between the last clean outgoing frame P and first clean incoming frame Q on a 27x48 RGB thumbnail of the top 62 % (caption excluded), with residual; "capdet" = white-glyph mask IoU in caption band rows 630-710 @960 (swap when IoU < 0.6); "phase" = Hanning-windowed FFT phase correlation of the top 600 px @540 over 5-frame steps (camera translation); median-cut palette; getpixel hex; luma/sat percentiles; run-length scans for outline and stroke widths.
- `rea-video tiles` at 1/30 s steps: /root/work/zoom/22_i4hYq1oSXTg_tiles_a1210_*, _a1273_*, _a1300_*, _a1352_*, _a1404_*, _a1449_*, _a1520_*, _a1601_* (join and fast-move checks).
- rea-video package /root/work/out/22_i4hYq1oSXTg/ (VIDEO.md, video/timeline.md, video/shots/04-09.md) — absent at start, present near the end; read (breakdown.json not read).
- words.tsv (word start times, 0.1 s resolution ⇒ caption offsets are ±3 f), joins auto.csv.

## Headline
Seven shots touch the range and **six joins** have their first blended frame inside it. **All six are cross-dissolves of 6-9 frames** (median 7 f) with the guide's soft-shoulder curve. **No hard cut, no jump, no wipe, no whip, no flash frame** anywhere in 1201-1600 (spike test: the only diff spikes > 1.35× neighbours are 1307 (end of dissolve ghost), 1351/1461/1501/1522 (character/prop moves, diff ≤ 9.5) and 1565 (spark flare); all checked by eye). What looked like possible jump cuts on the sheet (f1281→1282, 1284→1285, 1290→1291) is one continuous eased push-in: diff ramps smoothly 8.2 → 20.6 → 9.5 over f1274-1292 with no isolated spike, and the 1/30 s tiles (a1273) show continuous scaling.
Join rate: 6 joins in 13.33 s = **4.5 per 10 s** (top edge of guide rule 5). Shots average 1.5-3.0 s.

## Shot table
| shot | frames (first blended / first clean – last clean / last blended) | t (s) | dur (mid-join to mid-join) | in | out | camera | complete in range |
|---|---|---|---|---|---|---|---|
| S1 army charge, general's parasol | (≈1169 blend, auto 1169/6) – 1209 / 1218 | …–40.267 | in range 1201-1214 ≈ 14 f; whole shot ≈ 1172-1214 ≈ 42 f (1.4 s) | dissolve (before range) | dissolve 1210-1218 (9 f) | low ground-level truck/arc left, subjects drift right ≈ 4 px/f @540 | no (starts before 1201) |
| S2 wall-top: "Everyone screams at him" | 1210 / 1219 – 1300 / 1306 | 40.300-43.333 | 89.5 f (2.98 s) | dissolve 1210-1218 | dissolve 1301-1306 (6 f) | slow push 1219-1272, then eased fast push-in to MCU 1273-1292, settle 1293-1300 | yes |
| S3 high-angle over the parapet, army in fields, soldier pops up | 1301 / 1307 – 1352 / 1359 | 43.533-45.033 | 52.5 f (1.75 s) | dissolve 1301-1306 | dissolve 1353-1359 (7 f) | near-locked high angle, slow tilt/drift 0.2-0.4 px/f | yes |
| S4 ground-level wide, packed army + boar banners | 1353 / 1360 – 1404 / 1410 | 45.300-46.767 | 51.5 f (1.72 s) | dissolve 1353-1359 | dissolve 1405-1410 (6 f) | constant truck right ≈ 4 px/f @540 (phase +20-27 px/5 f), low eye-level in grass | yes |
| S5 MS four soldiers, "close enough to see their teeth" | 1405 / 1411 – 1449 / 1456 | 46.967-48.267 | 45.5 f (1.52 s) | dissolve 1405-1410 | dissolve 1450-1456 (7 f) | slow truck right 1-4 px/f (phase +4…+19 px/5 f) | yes |
| S6 officer + inventor at the cart, coat ripped off, rope lit | 1450 / 1457 – 1521 / 1529 | 48.533-50.667 | 72.5 f (2.42 s) | dissolve 1450-1456 | dissolve 1522-1529 (8 f) | locked-off (≤ 0.2 px/f, phase 0,+1/5 f) | yes |
| S7 macro under the cart: spark races up the rope, splits into the arrow fan | 1522 / 1530 – 1600+ | 51.633-53.300+ | ≥ 75 f in range (continues past 1640) | dissolve 1522-1529 | beyond range | tilt-up follow of the spark (accelerating, phase y −5 → −29 px/5 f) 1530-1583, push-in 1576-1600, push-through into the fan from 1601 | no (ends after 1600) |

Joins with first blended frame in range: 6 (f1210, 1301, 1353, 1405, 1450, 1522).

### Join detail (bw weights = incoming share per frame)
| join | first-last blended | len | incoming weights | phrase onset | bridge object | auto.csv |
|---|---|---|---|---|---|---|
| J1 S1→S2 | 1210-1218 | 9 f | .06 .13 .27 .41 .55 .69 .83 .92 .97 | "Everyone" 40.20 s = f1207 (caption on 1205); join centre 1214, "screams" f1219 lands on first clean frame | weak: big FG soldier helmet right of centre (x≈85 %) → green-coat soldier's cap right (x≈80 %); parasol top-right → pagoda roof top-right (both dark shapes in the same corner) [visual, sheet 1201-1224] | 1213 / 4 f — confirmed, but true length 9 f from 1210 |
| J2 S2→S3 | 1301-1306 | 6 f | .06 .19 .38 .58 .79 .91 | "get" 43.30 = f1300 → dissolve spans "get closer" (closer f1306) | weak position match: MCU heads row (y≈45-55 % H) → army band (y≈45-60 % H) | 1301 / 4 f — confirmed, true length 6 f |
| J3 S3→S4 | 1353-1359 | 7 f | .13 .27 .44 .61 .78 .90 .97 | "packed" 45.10 = f1354 (on word) | crowd → same crowd closer; grinning soldier head (centre, y≈70 %) fades over the FG grass (no shape match) | 1352 / 4 f — confirmed, true length 7 f |
| J4 S4→S5 | 1405-1410 | 6 f | .12 .27 .46 .65 .81 .93 | "enough" 46.80 = f1405 (exact) | **yes**: small crowd helmets (y≈60 % H) → large helmets of the MS soldiers at the same band; yellow shield ↔ yellow shield lower-left (tiles a1404) | 1407 / 4 f — confirmed, true start 1405, 6 f |
| J5 S5→S6 | 1450-1456 | 7 f | .04 .16 .32 .52 .71 .88 .98 | "when" 48.40 = f1453 (centre of join) | weak: left soldier helmet (x 10-30 %, y 40 %) → officer's helmet (x 10-25 %, y 35 %) | 1452 / 6 f — confirmed, true start 1450, 7 f |
| J6 S6→S7 | 1522-1529 | 8 f | .10 .19 .33 .48 .64 .76 .89 .97 | "The spark" 50.60 = f1519 (join +3 f after the phrase onset) | **yes**: the holed launcher board (yellow grid, centre-right) → the same board seen from below (filling the top half) with the rope; rope ↔ rope | 1520 / 8 f — confirmed, true start 1522 |

Curves: all six are linear-core with soft shoulders, 0.13-0.21 weight per frame in the core — the guide's curve (#14) compressed to 6-9 f. Both sides are moving during every join except J6, whose outgoing side (S6) is locked-off.
Missed by the detector: none. Rejected: none. Every auto candidate in range is a real dissolve; the detector's start frame is 0-3 f late and its length 1-5 f short for J1-J5 (it measures only the steep middle of the blend).

---
## S1 — "…charges." army charge (in range f1201-1218)
### 0. Timing
First frame before range (in-dissolve auto 1169/6, context sheet 1177-1200 shows clean picture from 1177). In range: 1201 (40.000 s) – 1209 clean, out-dissolve 1210-1218 (40.300-40.567 s). 9 clean frames + 9 blended in range.
Transition out: cross-dissolve 1210-1218, 9 f, bridge weak (see J1).
### 1. Typography
Captions "charges." (on 1185, off 1204 → 20 f dwell, VO 39.50 = f1186, offset −1 f) and "Everyone" (1205-1217, 13 f, VO 40.20 = f1207, −2 f). Same caption system as the rest of the video (see S2 §1 for measures). No in-world text: banners carry a black boar/beast pictogram on yellow (unreadable as text).
### 2. Color (full-res f1205)
Median-cut: #172f1a 21 % (dark grass), #324230 19 %, #beb5ae 18 % (sky/haze), #5d4826 15 % (dust/earth), #7b8385 15 %, #e9dcd1 13 % (clouds/heads). Luma 0.437, p2 **0.022**, p98 0.971, sat 0.460. Warm golden dust cloud behind the army (#c9a46a-ish band) against a cool violet-blue sky (sheet: lilac clouds) → complementary warm/cool. Blacks deeper than the guide (p2 0.022 < 0.05) because of the dark FG grass.
### 3. Composition
Low worm's-eye MS-wide from inside the grass: FG grass 40 % of frame height (bottom), MG soldiers with yellow chevron shields (heads at y≈52-58 % H), the general on a raised palanquin with a large ochre parasol in the upper right third (parasol 25-30 % W), BG green mountain range + dust cloud, sky top 30 %. Focal point: the general (only standing figure, highest, under the parasol) — drifts from x≈70 % (f1177) to exit frame right by f1212. Density ≈ 25+ soldiers, 6 banners, parasol, palanquin, mountains.
### 4. Illustration and character
- Characters: flat 2D cards, white heads, dark monoline outline, dot eyes, angry brows, open shouting mouths; FG soldier head ≈ 17 % W (45/270 px in sheet cell). General: dark lamellar coat with red belt, horned black helmet, open "O" shouting mouth.
- PRIORITY A (set): ground is dense realistic 3D grass blades (the least drawn element; strong blade-level detail and sun-lit highlights #7fbf3a-ish), mountains = CG terrain with soft painted gradient shading and aerial haze, the dust cloud is a soft volumetric/painted band. No ink lines on any set edge here: the "drawn" read comes only from the characters. Measured: f1205 dark grass p2 0.022 — crushed blacks between blades.
- PRIORITY B (bodies): soldiers are tube/bean bodies (shoulder ≈ 110 % of head width, hem ≈ 120 %, rounded bottom corners), stick legs; shields held flat in front; no limb bends visible in range; one pose per soldier (charge stance), rigid translation.
### 5. Lighting, 3D, camera
Key: low sun from back-left (rim on helmets, long grass shadows), sky fill; bloom on sky; slight DOF (FG grass sharp, mountains soft). Lens ≈ 24 mm wide, ground-level. Camera: lateral truck/arc left (subjects slide right ≈ 4 px/f @540; general's head x 70 % → 94 % W from f1177 to f1210 [sheet measure]), slight push; ease constant into the dissolve.
### 6. Motion
Soldiers bob/advance slowly; parasol sways; animation smooth on ones; no squash/stretch.
### 7. Tracking — none (captions screen-locked).
### 8. Cuts — in: dissolve (pre-range); out: dissolve 1210-1218.
### 9. Overlays — caption only.
### 10. Audio — VO "…the army charges. Everyone" (39.50-40.20 s). Music/SFX: charge rumble plausible [uncertain: picture only].
### 11. Visual-change log (in range)
| f | class | event |
|---|---|---|
| 1201-1209 | camera-move (continuing) | truck left, general sliding toward frame right |
| 1205 | text pop | "Everyone" |
| 1206-1212 | character move | general + parasol leave frame right |
| 1210-1218 | join | dissolve |
Counts (in range): camera 0 new (1 continuing), character 1, face 0, prop/FX 0, text 1. Longest static run: 0 f (camera always moving).

---
## S2 — "Everyone screams at him to do something, but he just watches them get" (f1210/1219-1300/1306)
### 0. Timing
First blended 1210, first clean 1219 (40.600 s), last clean 1300 (43.300 s), last blended 1306. 82 clean frames; 89.5 f mid-to-mid (2.98 s).
Takes:
| take | frames | move | evidence |
|---|---|---|---|
| T1 | 1219-1240 | near-hold, very slow push (group grows ≈ 3 % in 22 f) | phase 0,0 per 5 f; diff 3-6 |
| T2 | 1241-1272 | slow push + slight arc right; the group bunches toward the inventor | phase −9…+5 px/5 f; diff 4-8 |
| T3 | 1273-1292 | **eased crash push-in** to a two-shot MCU of officer + inventor: diff 8.2 (1274) → 20.6 peak (1282-1285) → 9.5 (1292); inventor head 15 % W (f1240) → 35 % W (f1290) | diff ramp; tiles a1273 continuous; full-res f1240/f1290 head widths |
| T4 | 1293-1300 | settle/hold MCU (diff 1.7-2.7) | diff |
Peak push speed f1282-1285 = caption "watches" on 1282, VO "watches" 42.80 = f1285 → **the camera hit lands on the verb ±0-3 f** (guide rule 8).
### 1. Typography (measured)
Caption system (f1240 "at him", f1500 "lights" full-res): heavy grotesque sans of the Arial Black / Helvetica Black class (single-storey "g" with open tail, square dots on i, flat terminals), weight ≈ 900, normal width, roman, lower/sentence case as spoken. Glyph white #FFFFFF-ish (min channel > 235). Ascender top y = 1322, baseline ≈ 1376, descender bottom 1389 @1920 → ascender/cap height ≈ 54 px (2.8 % H), x-height ≈ 38-40 px. Black outside stroke 5-7 px (letters' outlines merge into one black slab; inter-letter black gap 6-8 px at row 1350) → tracking ≈ 0 % or slightly tight; kerning default; one line, centred (f1500 "lights" x 439-643, centre 541 = 50.1 % W, width 18.9 % W; f1240 "at him" centre ≈ 50 %). Soft dark drop shadow down-right ≈ +3 px. No glow/bevel/gradient/warp/path. Word space ≈ 22-26 px. Hard swap on one frame.
Captions in S2: "Everyone" 1205-1217 (13 f), "screams" 1218-1233 (16 f), "at him" 1234-1240 (7 f), "to do" 1241-1252 (12 f), "something," 1253-1267 (15 f), "but" 1268-1271 (4 f), "he just" 1272-1281 (10 f), "watches" 1282-1295 (14 f), "them" 1296-1299 (4 f), "get" 1300-1304 (5 f). Caption spans the joins at full opacity (J1, J2).
In-world text: none legible (small sign on the right parapet? no).
### 2. Color
| f | median-cut (share %) | luma | p2 | p98 | sat |
|---|---|---|---|---|---|
| 1240 | #b38e6e 27 (floor), #618fc8 26 (sky), #7f685f 17, #2d4f84 13, #e0cfb7 12, #a2a6ae 5 | 0.511 | 0.060 | 0.979 | 0.443 |
| 1290 | #828d9f 24, #5f3734 23, #9ca5ad 17, #717075 14, #e7e3e2 12, #263e69 10 | 0.482 | 0.045 | 0.985 | 0.447 |
Point samples f1240: sky #2a64c3 / #276fda (saturated cobalt), floor #97743f, #c09775, #f0cd96 (sun patch), #a88870; wall stone #7d7b7c / #717277; pagoda roof #111621 with red beam #95192d. Warm sandstone floor vs saturated blue sky = complementary; accent red (plume, roof beam), magenta cloth on the cart. Grade inside guide (p2 0.045-0.06).
### 3. Composition
T1: four-character group shot, heads in a row at y≈45 % H (scholar left with glasses, officer, inventor centre-right, green-coat soldier right), cart behind them, pagoda roof corner top-right (dark diagonal mass leading into frame), lit torch top-left of centre (bright emitter). Floor occupies bottom 35 % with diagonal tile seams as leading lines toward the group. T3/T4: two-shot MCU, officer left third, inventor at centre (x≈55 %), green soldier cut by the right edge; headroom ≈ 30 % (sky + torch flame). Caption at 71.7 % sits on the bodies. Density ≈ 15 props (cart, wheel, rope coil, torch, roof, beam, wall, parapet, fence, hills, cloth, belts, sword).
### 4. Illustration and character
- Outline: dark navy-black #201e2e, monoline; inventor head right edge 7-10 px @1080 at MCU (f1290, head width 375 px = 34.7 % W → outline ≈ 2.3 % of head width, guide match). Legs/arms stick limbs 20-22 px thick at MCU (f1290 row 1700: 22, 20, 22, 21 px runs).
- Head widths: f1240 inventor ≈ 180 px = 16.7 % W (group shot); f1290 inventor 34.7 % W, officer ≈ 305 px white + outline ≈ 30 % W (cut by frame left).
- Faces (face strip _faces_s2.jpg, every 2 f): **inventor holds one deadpan half-lid face for the whole shot (1219-1300, 82 f, zero changes)** — the comic contrast; officer: angry V-brows with mouth flapping open/closed ≈ every 4-8 f (≈ 9 changes 1218-1270) [approx ±2], eyes shift to half-lid side-glance ≈ 1293-1296; green-coat soldier: angry brows, mouth open shouting with ≈ 8 changes [approx ±2], points a stick arm with a ball hand at the inventor from 1238; scholar (glasses): round "o" mouth, ≈ 4 open/close changes. Mouths move although no quoted line — "screams" is mimed as crowd shouting (NEW vs guide rule "lips move only on quoted lines").
- PRIORITY A (set surfaces), f1240: floor = large sandstone tiles with **dark brown seam lines 17-23 px wide in the horizontal scan (≈ 9-12 px perpendicular), colour #6b5138 / #57453c, straight but irregular spacing and slightly varying width (hand-placed, not a perfect grid)**; tile faces carry a painted mottled texture (blotches #97743f → #f0cd96 within one tile, soft sun-patch gradients from 3D light). Wall right: grey stone blocks with darker mortar lines 5 px (#4a4a4f-ish at col 960 rows 799-803, 875-879, 957-961) — evenly spaced, straight. Pagoda roof: near-black #111621 underside with red beam, crisp CG edges. Shading on floor and wall from real 3D sun (cast shadows of characters' legs and the cart on the floor) plus painted variation; no specular except the officer's steel helmet (soft highlight band). Hills BG: low-poly painted green with soft gradient; sky: painted clouds. What keeps it from clean CG: the dark painted seam lines on floor and wall (ink-like), the blotchy tile paint, the toon-flat characters.
- PRIORITY B (bodies): officer = pear/bean (shoulder ≈ 105 % head width, hip ≈ 115 %, hem flared red skirt ≈ 120 %), big rounded corners (corner radius ≈ 30 % of body width); green-coat soldier = bean leaning forward ≈ 15-20° toward the inventor from 1238 (line of action = forward C), arm a straight stick ending in a ball hand, no elbow bend; inventor = narrow tube (shoulder ≈ 95 % of head width, hem ≈ 100 %), legs straight sticks, stands bolt upright the whole shot (no pose change); scholar = narrow tube. Legs: two straight sticks with small flat feet, no knee bend visible. Distinct poses: officer 2, green soldier 2 (upright → lean + point), inventor 1, scholar 1-2.
### 5. Lighting, 3D, camera
Sun key from front-left high (floor shadows fall back-right), cool sky fill, bright torch flame emitter (bloom, flickering), mild DOF on BG hills. Lens: ≈ 28 mm feel in T1, push to ≈ 50 mm-equivalent framing in T4 (dolly, perspective changes: floor seams converge more in T1). Camera moves: see takes table; T3 ease-in-out (diff 8 → 20 → 9 over 19 f).
### 6. Motion
Mouth flaps hard-swapped on twos-to-fours; torch flame animated on ones; green soldier's lean is an eased 4-6 f move; no squash/stretch; no motion blur on characters.
### 7. Tracking — none.
### 8. Cuts — in J1 dissolve 9 f, out J2 dissolve 6 f.
### 9. Overlays — caption only; no grain, no CA.
### 10. Audio — VO "Everyone screams at him to do something, but he just watches them get" (40.20-43.30 s). Picture implies crowd shouting walla and torch crackle [uncertain: picture only]; push-in whoosh on 1273-1292 [uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1218 | text pop | "screams" |
| 1219-1270 | face | officer mouth flaps (≈ 9 swaps), green soldier mouth flaps (≈ 8), scholar (≈ 4) |
| 1234 | text pop | "at him" |
| 1238 | character pose | green soldier leans in and points at the inventor |
| 1241 | camera-move change | slow push + slight arc begins (T2); text pop "to do" |
| 1253 | text pop | "something," |
| 1268 | text pop | "but" |
| 1272 | text pop | "he just" |
| 1273 | camera-move start | crash push-in (T3) |
| 1282 | text pop | "watches" (push at peak speed) |
| 1293 | camera-move change | settle/hold MCU; officer side-glance |
| 1296, 1300 | text pop | "them", "get" |
| 1301-1306 | join | dissolve to S3 |
Counts: camera 3, character 1-2, face ≈ 22 [approx], prop/FX 1 (torch flame flicker continuous), text 10. Longest run with only the caption changing: f1295-1300 = 6 f (hold after the push; flames still flicker).

---
## S3 — "closer and closer until they're" high angle over the parapet (f1301/1307-1352/1359)
### 0. Timing
First blended 1301, first clean 1307 (43.533 s), last clean 1352 (45.033 s), out-dissolve 1353-1359. 46 clean frames, 52.5 f mid-to-mid (1.75 s).
Takes: T1 1307-1320 near-locked high angle (phase 0,+1/5 f); T2 1321-1330 soldier pops up into frame from below the parapet (in-shot event, camera unchanged); T3 1331-1352 hold with 0.2-0.4 px/f tilt drift (phase +1,+2/5 f).
### 1. Typography
"closer" 1305-1321 (17 f, VO 43.50 = f1306, −1 f), "and closer" 1322-1341 (20 f, VO "and" 44.00 = f1321, +1 f), "until" 1342-1350 (9 f, VO 44.80 = f1345, −3 f), "they're" 1351-1353 (3 f, VO 45.00 = f1351, 0 f). From f1325 the caption sits directly over the soldier's helmet/face (the caption keeps its 71.7 % baseline; the character is placed under it — no avoidance).
### 2. Color (f1330)
#48774f 22, #7e9450 19, #3c4236 17, #c1c08d 15 (wheat field), #80755d 15, #98a45b 12. Luma 0.486, p2 0.019, p98 0.969, sat 0.441. Samples: fields #bca669 (wheat), #529a3f (meadow), river #5179a4, parapet stone #6a4f31 / #c4aa91. Analogous yellow-green palette with one blue accent (river) and yellow army banners; flat midday light.
### 3. Composition
Top-down-ish high angle: BG = patchwork farmland (diagonal field boundaries as leading lines) filling the top 45 %, MG = the army as a dense horizontal band (y 45-62 % H, ≈ 300+ tiny figures, ≈ 20 yellow banners), FG = parapet top edge (y 88-100 %) with dark iron spikes/hooks. Soldier pops up centre (x 50 %, head y 63-75 %) → symmetric centre-axis frame. Head width of soldier ≈ 33 % W (sheet f1340). Strong figure/ground: the big white head against green.
### 4. Illustration and character
- Soldier: grey spiked helmet (rivets), black hair, white head, squint-smug eyes and a wide toothy grin (one face from 1324 to 1352), yellow tunic with a black boar emblem, stick arms ending in ball hands.
- PRIORITY A (set): the farmland is a **flat painted backdrop / low-poly terrain with flat colour fields and painted texture** — wheat field has visible painted stripe texture, meadows have dark green blotch "bushes" and lollipop trees with soft cast shadows; field edges are soft, no ink. Parapet top = beige stone strip with painted mottling; dark iron hooks cast thin shadows. The grass between army and wall = low-poly green with scattered painted tufts (more stylised than S1/S4 photoreal grass). Army = many instanced 2D cards.
- PRIORITY B (body): bean body (shoulder ≈ 100 % of head width), arms = noodle-ish sticks ≈ 12-14 px @1080 with **bent elbows ≈ 90° when hands are behind the head (1325-1327)**, then straight arms angled down-out ≈ 30° from horizontal with ball hands (1328-1352). 3 poses: rising (1321-1324), hands-behind-head (1325-1327), arms-out shrug (1328-1352). Overlap: none visible.
### 5. Lighting, 3D, camera
Flat overhead sun, soft short shadows (trees, hooks), no vignette, slight haze on far fields. Lens ≈ 35 mm, high angle ≈ 30-40° down. Camera essentially locked (≤ 0.4 px/f).
### 6. Motion
Pop-up = eased rise 6 f (1321-1326) with no overshoot; arm swing 3 f (1328-1330) snap; then hold. Army figures jitter/bob subtly.
### 7. Tracking — none.  ### 8. Cuts — in J2 (6 f), out J3 (7 f).
### 9. Overlays — caption only.
### 10. Audio — VO "closer and closer until they're" (43.50-45.00 s). Pop-up implies a comic "boing"/whoosh [uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1305 | text pop | "closer" (during J2) |
| 1321-1326 | character move | soldier rises into frame |
| 1322 | text pop | "and closer" |
| 1324 | face | grin face appears (first readable) |
| 1325 | character pose | hands behind head |
| 1328-1330 | character pose | arms swing out |
| 1342, 1351 | text pop | "until", "they're" |
Counts: camera 0 (locked, micro drift), character 3, face 1, prop/FX 0, text 4. **Longest static run: f1331-1350 = 20 f** (only drift ≤ 0.4 px/f and crowd jitter).

---
## S4 — "packed shoulder to shoulder, close" ground-level wide (f1353/1360-1404/1410)
### 0. Timing
First blended 1353, first clean 1360 (45.300 s), last clean 1404 (46.767 s). 45 clean frames; 51.5 f mid-to-mid (1.72 s). One take: constant lateral truck right ≈ 4 px/f @540 (phase +20…+27 px per 5 f, f1365-1400), plus slow rise.
### 1. Typography
"packed" 1354-1363 (10 f, VO 45.10 = f1354, 0), "shoulder" 1364-1377 (14 f, VO 45.50 = f1366, −2), "to" 1378-1379 (2 f, VO 45.90 = f1378, 0), "shoulder," 1380-1393 (14 f, VO 46.00 = f1381, −1), "close" 1394-1404 (11 f, VO 46.60 = f1399, **−5 f**). "to" held only 2 f — shortest caption in range.
### 2. Color (f1380)
#172b17 20, #5c776d 18, #3f5340 17, #979e8c 17, #22472a 16, #cfcbba 12. Luma 0.399, p2 **0.018**, p98 0.972, sat 0.509. Samples: sky #aeb8d8, mountains #2b5b55 / #0e332b, grass #3b5e3f / #273c1a. Cool green-teal world with the yellow army as accent (≈ 15-20 %). Darkest shot of the range (dense grass shadow).
### 3. Composition
Eye-level in the grass: FG grass bottom 35 % (soft, out of focus), MG packed army band y 40-62 % H filling full width (≈ 150+ figures), BG valley + mountains top 35 %, sky. From 1372 tall boar banners (yellow, black border, black boar) enter right and travel left, rising to the upper-right third — new focal point. Repetition/rhythm of identical soldiers = the point of the line ("packed").
### 4. Illustration and character
- Soldiers ≈ 3-4 % W heads; yellow chevron shields; faces too small to track (no face count) [uncertain].
- PRIORITY A (set): grass = dense 3D blades with bright sunlit tips (#7fbf3a-ish) and near-black gaps (p2 0.018): this is the most CG-looking surface; mountains = CG terrain with painted soft gradient, slight haze; banners = flat cloth cards with a printed pictogram, black ink border ≈ 6-8 px @1080 (sheet), soft cloth folds shaded by 3D light. Valley floor = painted patchwork (same farmland asset as S3).
- PRIORITY B: crowd bodies are identical tube cards; no limb motion visible.
### 5. Lighting, 3D, camera
Sun back-left, soft; strong DOF: FG grass blurred, crowd sharp; aerial haze in valley. Lens ≈ 24-28 mm. Camera: lateral truck right, linear speed (no ease visible inside the shot), revealing banners = parallax (FG grass moves faster than crowd, crowd faster than mountains ≈ 3 : 2 : 1 [sheet estimate]).
### 6. Motion — crowd bob, banners sway; truck constant.
### 7. Tracking — none.  ### 8. Cuts — in J3 (7 f), out J4 (6 f).
### 9. Overlays — caption only.
### 10. Audio — VO "packed shoulder to shoulder, close" (45.10-46.60 s) [music/SFX uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1360 | camera-move start | truck right (already moving in the dissolve) |
| 1364, 1378, 1380, 1394 | text pop | captions |
| 1372 | prop | banners enter frame right |
| 1385-1404 | prop | banners reach the upper-right third |
Counts: camera 1, character 0, face 0 [uncertain], prop 1, text 5 (incl. "packed" in-dissolve). Longest static run: 0 f.

---
## S5 — "enough to see their teeth. That's" MS soldiers (f1405/1411-1449/1456)
### 0. Timing
First blended 1405, first clean 1411 (46.967 s), last clean 1449 (48.267 s). 39 clean frames; 45.5 f mid-to-mid (1.52 s). One take: slow truck right 1-4 px/f (phase +4 → +14 → +10 px/5 f), slight push.
### 1. Typography
"enough" 1405-1411 (7 f, VO 46.80 = f1405, 0), "to see" 1412-1419 (8 f, VO "to" 47.00 = f1411, +1), "their" 1420-1423 (4 f, VO 47.30 = f1420, 0), "teeth." 1424-1439 (16 f, VO 47.50 = f1426, −2), "That's" 1440-1449 (10 f, VO 48.10 = f1444, −4).
### 2. Color (f1430)
#1e2920 29 (grass), #6393d1 17 (sky), #b5bbc2 16 (helmets/clouds), #47615c 15, #ad9b72 12 (yellow coats in shade), #e2e0de 11 (faces). Luma 0.477, p2 0.032, p98 0.980, sat 0.441. Samples sky #b6bad3, hills #417464, face #edeaf4, grass #355835. Yellow coats (#e5b51f-ish lit) + blue sky = complementary.
### 3. Composition
Low-angle MS of four soldiers in a row, heads at y 38-50 % H, sky top 35 %, grass bottom 25 %; more soldiers' helmets behind. Heads ≈ 28 % W (centre soldier, sheet f1430). Left soldier exits frame left by ≈ 1429 (truck right). Caption at 71.7 % on the coats.
### 4. Illustration and character
- Faces (_faces_s5.jpg): left soldier open-mouth grin 1411-1427 (then out of frame); centre soldier angry V-brows 1411-1433 → **toothy grin 1435-1449**; third soldier grimace → gritted teeth 1427-1449; far-right soldier open smile → toothy grin 1429-1449. ≈ 5 face changes, the "teeth" faces arrive 1427-1437 straddling the word "teeth." (caption 1424, VO f1426) → literal illustration of the line.
- PRIORITY A (set): grass 3D blades (sharp FG), mountains CG with painted gradient, sky painted clouds; no ink lines on set. Helmets: grey with dark rivets and dark ink outline ≈ 6-8 px; soft 3D-looking specular band on the helmet domes (the one glossy material here).
- PRIORITY B (bodies): yellow tunics = tall rounded rectangles / tubes (shoulder ≈ 110 % of head width, hem ≈ 115 %, corners rounded ≈ 15-20 % of width), belt line, small black boar emblem on chest; the tallest shields (teardrop, yellow with black chevrons and grey boss) cover the left soldier's body. Limbs hidden. 1 body pose each; no lean.
### 5. Lighting, 3D, camera
Sun from front-left, soft; low-angle ≈ 10° up; lens ≈ 35 mm; mild DOF on BG soldiers. Truck right as above.
### 6. Motion — face swaps hard (1 f); slight body bob; no squash/stretch.
### 7. Tracking — none.  ### 8. Cuts — in J4 (6 f), out J5 (7 f).
### 9. Overlays — caption only.
### 10. Audio — VO "enough to see their teeth. That's" (46.80-48.10 s) [uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1411 | camera-move start | truck right (continuing from dissolve) |
| 1412, 1420, 1424, 1440 | text pop | captions |
| 1421 | camera-move change | truck speeds up (+4 → +14 px/5 f) |
| 1427 | face | third soldier gritted teeth |
| 1429 | face | far-right soldier toothy grin; left soldier leaves frame |
| 1435 | face | centre soldier toothy grin |
Counts: camera 2, character 1 (exit), face ≈ 5, prop/FX 0, text 4 (+ "enough" in-dissolve). Longest static run: 0 f (camera always trucking).

---
## S6 — "when he rips off the coat and lights the rope." (f1450/1457-1521/1529)
### 0. Timing
First blended 1450, first clean 1457 (48.533 s), last clean 1521 (50.667 s). 65 clean frames; 72.5 f mid-to-mid (2.42 s). One take, locked-off (phase 0,0 / 0,+1 per 5 f; diff 1-3 outside character actions).
### 1. Typography
"when" 1450-1454 (5 f, VO 48.40 = f1453, −3), "he rips" 1455-1467 (13 f, VO "he" 48.50 = f1456, −1), "off" 1468-1473 (6 f, VO 48.90 = f1468, 0), "the" 1474-1476 (3 f, 0), "coat" 1477-1484 (8 f, VO 49.20 = f1477, 0), "and" 1485-1489 (5 f, −1), "lights" 1490-1500 (11 f, VO 49.70 = f1492, −2), "the rope." 1501-1513 (13 f, VO "the" 50.00 = f1501, 0), "The spark" 1514-1531 (18 f, VO 50.60 = f1519, **−5 f**; spans J6). rea-video OCR also reports in-world text "百福" (mid-frame) in this shot — I could not locate it at sheet resolution [uncertain].
### 2. Color
| f | median-cut | luma | p2 | p98 | sat |
|---|---|---|---|---|---|
| 1470 | #367cd8 30 (sky), #938075 25, #edd1a1 18 (lit floor), #494c67 14, #c2baab 8, #8d97a4 6 | 0.542 | 0.109 | 0.969 | 0.484 |
| 1500 | #c2a383 20, #73a1d7 20, #6484b2 19, #45506e 15, #f5dca9 13, #e2b97c 13 | 0.570 | 0.110 | 0.978 | 0.507 |
Accents: magenta-pink quilted coat (#e0307a-ish, sheet), gold board, red plume, torch flame. Brightest, most lifted shot (p2 0.11).
### 3. Composition
Two-shot MS-wide: officer left third (head x≈18 %), inventor centre-left (x≈40 %), the cart + launcher board centre-right (board ≈ 30 % W, y 40-55 %); floor bottom 40 % with diagonal seams; sky top 35 %. Heads ≈ 18 % W. Coat flies up and out top-right 1468-1477 (diagonal exit). Rope coil on the floor leads from inventor's hand to the cart (leading line).
### 4. Illustration and character
- Faces (_faces_s6.jpg): officer smug half-lid 1456-1459 → one-eye squint + open mouth 1462 → **wide O-eyes shock 1465-1471** → squint 1474 → O-eyes 1477-1480 → small smile 1483 → smug half-lid 1486-1521 (≈ 6 changes); inventor faces the cart (profile/back of head) 1456-1462, turns to camera 1465, deadpan half-lid 1465-1521 (1 change + turn).
- Actions: inventor grips the pink coat and rips it off the board 1461-1467 (coat stretches, 1468-1477 flaps up-right as a cloth sim, exits frame ≈ 1477); officer holds the torch 1456-1477; torch passes to the inventor ≈ 1478-1485; inventor lowers the torch to the rope 1495-1500; spark/glow on the rope at the board 1500-1513 (bright sparkle, rising glow); inventor raises the torch again 1514-1519.
- PRIORITY A (set): floor tiles as S2 (seams dark brown, mottled paint, strong 3D sun shadows of characters and cart — **large hard cast shadows**), fence + wall behind: brown wooden fence with ink-dark posts, stone parapet; the launcher board: flat ochre/gold with a regular grid of dark holes, dark ink edge frame ≈ 6-8 px [sheet]; cart wood: brown with painted plank lines. The cloth coat: magenta with a white dot/quilt pattern, white lining, red edge — soft cloth simulation (3D) shaded by light. Specular: helmet highlight only.
- PRIORITY B (bodies): officer bean (shoulder ≈ 105 %, hem ≈ 120 % of head width, red flared skirt), inventor tube (≈ 95-100 %); inventor's arms are noodle sticks that **bend at the elbow (≈ 100-120°) when gripping the coat (1461-1467) and when lowering the torch (1495-1500)**; legs straight sticks. Inventor 4 poses (back to camera / rip / stand / torch down), officer 2 (torch up, torch hand-over). Line of action: inventor leans back ≈ 10° on the rip.
### 5. Lighting, 3D, camera
Hard sun from front-left high (crisp long shadows on the floor = the strongest key in the range), cool sky fill, torch flame emitter + bloom, bright spark glow 1500-1513. No vignette. Lens ≈ 28-35 mm, eye level. Camera locked.
### 6. Motion
Rip = fast snap (≈ 6 f) with cloth follow-through (cloth keeps flying 10 f after the pull) — overlap/follow-through on a prop; face swaps hard; torch hand-over eased ≈ 6 f.
### 7. Tracking — none.  ### 8. Cuts — in J5 (7 f), out J6 (8 f, board bridge).
### 9. Overlays — caption only.
### 10. Audio — VO "when he rips off the coat and lights the rope. The spark" (48.40-50.60 s). Picture implies cloth whoosh 1461-1477 and fuse ignition fizz ≈ 1500 [uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1455 | text pop | "he rips" |
| 1461-1467 | character pose + prop | inventor rips the coat off |
| 1462 | face | officer squint/open mouth |
| 1465 | face | officer O-eyes; inventor turns to camera |
| 1468-1477 | prop/FX | coat flies up-right and exits |
| 1468, 1474, 1477 | text pop | "off", "the", "coat" |
| 1474, 1477, 1483, 1486 | face | officer squint → O-eyes → smile → smug |
| 1478-1485 | character pose + prop | torch hand-over |
| 1485, 1490 | text pop | "and", "lights" |
| 1495-1500 | character pose | inventor lowers torch to the rope |
| 1500-1513 | prop/FX | ignition glow/sparkle on the rope |
| 1501, 1514 | text pop | "the rope.", "The spark" |
| 1514-1519 | character pose | torch raised |
Counts: camera 0 (locked), character 5, face 7, prop/FX 3, text 9. Longest static run: f1486-1494 = 9 f (faces held, nothing moves but flame flicker).

---
## S7 — "races down it and splits into 82 tiny" macro under the cart (f1522/1530-1600, continues)
### 0. Timing
First blended 1522, first clean 1530 (50.967 s), still running at f1600 (53.300 s) and through the after-context (push-through into the arrows f1601-1640, diff 8 → 43). In range 71 clean frames (79 incl. dissolve).
Takes:
| take | frames | move | evidence |
|---|---|---|---|
| T1 | 1530-1545 | slow tilt up, spark crawling up the rope from the floor | phase y −5 → −11 px/5 f |
| T2 | 1546-1564 | accelerating tilt up following the spark up the rope (spark held near frame centre-low) | phase y −17 → −22 px/5 f; diff 9 → 13 |
| T3 | 1565-1583 | spark reaches the fan base (1562-1565 flare), tilt continues + slight truck; fan lights up arrow by arrow | phase y −22 → −29, x +10…+18 px/5 f; diff 13 → 22 |
| T4 | 1584-1600 | push-in toward the glowing fan (scale grows; phase unreliable, peak < 0.03) ending the range at diff ≈ 10 (eased) | diff 22 → 10 |
| T5 | 1601-1640+ (outside range) | fast push-through into the fan of arrows ("flames,") | diff 8 → 43 → 15 |
The camera **follows the object** (the spark) rather than cutting — guide's "camera follows objects".
### 1. Typography
"The spark" (from 1514, off 1531), "races" 1532-1546 (15 f, VO 51.10 = f1534, −2), "down it" 1547-1557 (11 f, VO 51.60 = f1549, −2), "and" 1558-1561 (4 f, VO 52.00 = f1561, −3), "splits" 1562-1575 (14 f, VO 52.10 = f1564, −2), "into 82" 1576-1601 (26 f, VO "into" 52.50 = f1576, 0; numeral as digits), "tiny" 1602-1614 (13 f, VO 53.40 = f1603, −1). Words file has "[music]" at 53.05 s (f1592) inside "into 82" — a music accent while the fan blazes [uncertain: picture only].
### 2. Color
| f | median-cut | luma | p2 | p98 | sat |
|---|---|---|---|---|---|
| 1560 | #d78e37 25, #745037 17, #d9ae65 16, #e8c47f 14, #f3d599 14, #a98764 14 | 0.609 | 0.124 | 0.905 | 0.528 |
| 1590 | #cd8b31 20, #584542 19, #dab16f 17, #ebca7f 17, #727991 14, #f8e69a 12 | 0.598 | 0.122 | 0.964 | 0.543 |
Monochrome warm amber/gold (analogous) with a blue-sky accent at top (#2f6fd0-ish) — a full palette flip from the blue/green of S4-S5 to saturated gold for the payoff mechanism (guide rule 15 "saturated payoff"). Brightest luma of the range.
### 3. Composition
Worm's-eye macro: rope runs vertically up the centre (x≈50-55 %) from the floor to the fan base at y≈35 % H; ≈ 80+ arrows fan out radially from that point to the top edge (radial leading lines converging on the ignition point = focal point); cart beams form diagonals left/right; a large out-of-focus FG wooden beam crosses bottom-left (depth layer). By 1590 the radial fan fills the top 60 % — symmetric centre-axis framing.
### 4. Illustration and character
- No characters.
- PRIORITY A (set/props): this is the **most CG-looking shot**: the arrows are true 3D cylinders with banded fletching and a lit glossy gold material (specular streaks), the rope a 3D twisted mesh turning black (charred) below the spark, the board a box with a hole grid; wood beams plain warm orange with soft painted grain (#d78e37 / #745037) and no ink edges; floor tiles below as S2 (seams visible, ≈ 6-10 px). Strong bloom/glow on the spark and fan base; sparkle particles. Thin dark lines appear only where geometry meets (panel seams on the board, ≈ 3-5 px) [sheet estimate]. Nothing hand-wobbly; the drawn feel here comes only from the warm painted wood and the toon-flat colour of the board.
- PRIORITY B: n/a.
### 5. Lighting, 3D, camera
Sunlight from above/behind (beams cast long shadows on floor), emissive spark (bloom radius ≈ 20-40 px @540 at 1561-1565), glow spreading to the arrows; DOF: FG beam soft, rope sharp. Lens wide ≈ 20-24 mm, low macro. Camera moves per takes; easing in (T1→T3) then push.
### 6. Motion
Spark travels up the rope ≈ 34 f from the floor (1530) to the fan base (1564) — accelerating (follows camera tilt); the "split" = arrows' fuses lighting in a staggered burst 1565-1600 (stagger across ≈ 35 f); rope burns black behind the spark (path animation).
### 7. Tracking — camera follows the spark (object-follow, not graphic tracking); captions screen-locked.
### 8. Cuts — in J6 (8 f, board→board bridge); out beyond range.
### 9. Overlays — caption only (numeral "82" in caption).
### 10. Audio — VO "races down it and splits into 82 [music] tiny" (51.10-53.40 s); fizz/sparkle SFX and a music hit near f1592 likely [uncertain: picture only].
### 11. Visual-change log
| f | class | event |
|---|---|---|
| 1530 | camera-move start | tilt-up follow |
| 1532, 1547, 1558, 1562, 1576 | text pop | "races", "down it", "and", "splits", "into 82" |
| 1546 | camera-move change | tilt accelerates |
| 1530-1564 | prop/FX | spark climbs the rope, rope chars black |
| 1562-1565 | prop/FX | spark flare at the fan base (diff spike 18.0 at 1565) |
| 1565-1600 | prop/FX | fuses light across the fan, staggered |
| 1584 | camera-move change | push-in toward the fan |
| 1600 | camera-move change | push-through begins (beyond range) |
Counts (in range): camera 4, character 0, face 0, prop/FX 3, text 5. Longest static run: 0 f.

---
## VOCABULARY.md terms not covered above (all shots unless stated)
- T: width normal; italic none; baseline shift none; rag/orphans/widows n/a (single line); ligatures/glyph variants none; gradient fill none; inner/outer glow none; bevel/emboss/extrusion none; text on path none; distortion/warp none; mask/knockout none; word emphasis method none (no colour/size emphasis; "82" as digits). In-world text: none legible (banner pictograms only).
- LM: reveal hard swap 1 f in / 1 f out; easing/overshoot/stagger none; hold 2-26 f; safe-area x 50 %, baseline y 71.7 % H; reading time ≈ 0.33 s/word (set by VO).
- C: dominant/secondary/accent per shot in §2 (e.g. S2 floor 27 % / sky 26 % / red accent < 5 %); temperature: warm floor/cool sky (S2, S6), cool green (S3-S5), hot amber (S7) — per-scene palette shift at J6; vibrance moderate-high; tint none; gradients only sky (vertical, light at horizon) and bloom.
- S: shape language round heads + tube/bean bodies vs straight-edged sets; line weight characters 7-10 px @MCU, set seams 5-12 px painted (not ink-stroked geometry); stroke taper none; texture painted mottling on stone/wood, no paper grain, halftone, hatching or film noise.
- CL: grid none; margins: caption block ≥ 25 % W from each edge; repetition/rhythm strong in S3/S4 (crowd); bleed: crowd and banners bleed off both sides; cropping cuts outer characters at frame edges (S2 T4, S5).
- DL: contact shadows yes (S2, S6 floor); AO soft under cart/feet; rim on helmets (S1); vignette none; film grain none.
- CM: crane none; orbit slight arc in S1/S2; roll none; handheld none; zoom none (dolly/push only); speed ramp: S2 T3 and S7 T2-T4 ease ramps.
- MD: smear none; mask reveal none; morph none; match cut none; shape-matched dissolve J4 (helmets) and J6 (board).
- CH: head:body ≈ 1:1.5-2 in MS (S2, S6); eyes dots/ovals, spacing ≈ 35 % head width; brows single strokes; mouth set seen: closed line, small o, open shout, toothy grin, gritted teeth, smile; blink none seen in range; costume colour-blocking: navy+gold dots (officer), white (inventor), green (scholar, soldier), yellow+black (army).
- IA: 3D CG sets with painted textures; painted backdrop farmland (S3); pictogram banners (boar); no maps, icons, documents, logos.
- AV: joins on phrase onsets (J3 "packed", J4 "enough" exact); camera hit on "watches"; spark flare on "splits" (f1562-1565 vs VO f1564); music accent [music] f1592 during "into 82" [uncertain: picture only]; no silence moments implied.
- EXTRA: captions sit over faces when the subject is centred (S3); a deadpan non-reacting hero as the visual punchline (S2, S6).

## Caption event list (frames on-off inclusive; VO = words.tsv start converted f = t·30+1; offset = on − VO frame; ±3 f precision)
| on | off | text | dwell f | VO f | offset |
|---|---|---|---|---|---|
| 1185 | 1204 | charges. | 20 | 1186 | −1 |
| 1205 | 1217 | Everyone | 13 | 1207 | −2 |
| 1218 | 1233 | screams | 16 | 1219 | −1 |
| 1234 | 1240 | at him | 7 | 1234 | 0 |
| 1241 | 1252 | to do | 12 | 1240 | +1 |
| 1253 | 1267 | something, | 15 | 1255 | −2 |
| 1268 | 1271 | but | 4 | 1270 | −2 |
| 1272 | 1281 | he just | 10 | 1273 | −1 |
| 1282 | 1295 | watches | 14 | 1285 | −3 |
| 1296 | 1299 | them | 4 | 1297 | −1 |
| 1300 | 1304 | get | 5 | 1300 | 0 |
| 1305 | 1321 | closer | 17 | 1306 | −1 |
| 1322 | 1341 | and closer | 20 | 1321 | +1 |
| 1342 | 1350 | until | 9 | 1345 | −3 |
| 1351 | 1353 | they're | 3 | 1351 | 0 |
| 1354 | 1363 | packed | 10 | 1354 | 0 |
| 1364 | 1377 | shoulder | 14 | 1366 | −2 |
| 1378 | 1379 | to | 2 | 1378 | 0 |
| 1380 | 1393 | shoulder, | 14 | 1381 | −1 |
| 1394 | 1404 | close | 11 | 1399 | −5 |
| 1405 | 1411 | enough | 7 | 1405 | 0 |
| 1412 | 1419 | to see | 8 | 1411 | +1 |
| 1420 | 1423 | their | 4 | 1420 | 0 |
| 1424 | 1439 | teeth. | 16 | 1426 | −2 |
| 1440 | 1449 | That's | 10 | 1444 | −4 |
| 1450 | 1454 | when | 5 | 1453 | −3 |
| 1455 | 1467 | he rips | 13 | 1456 | −1 |
| 1468 | 1473 | off | 6 | 1468 | 0 |
| 1474 | 1476 | the | 3 | 1474 | 0 |
| 1477 | 1484 | coat | 8 | 1477 | 0 |
| 1485 | 1489 | and | 5 | 1486 | −1 |
| 1490 | 1500 | lights | 11 | 1492 | −2 |
| 1501 | 1513 | the rope. | 13 | 1501 | 0 |
| 1514 | 1531 | The spark | 18 | 1519 | −5 |
| 1532 | 1546 | races | 15 | 1534 | −2 |
| 1547 | 1557 | down it | 11 | 1549 | −2 |
| 1558 | 1561 | and | 4 | 1561 | −3 |
| 1562 | 1575 | splits | 14 | 1564 | −2 |
| 1576 | 1601 | into 82 | 26 | 1576 | 0 |
| 1602 | 1614 | tiny | 13 | 1603 | −1 |
Swap frames confirmed by capdet (IoU < 0.6 at every "on" frame listed). In range: 39 caption events starting 1205-1602 (+ "charges." running in). Mean dwell 10.4 f, median 11 f, range 2-26 f; mean offset −1.3 f (range −5…+1). 1-2 words per caption (2-word: "at him", "to do", "he just", "and closer", "to see", "he rips", "the rope.", "The spark", "down it", "into 82"). No gaps between captions. Captions per second in range: 39/13.3 = 2.9/s.

## Visual-change log — totals by shot (in range)
| shot | camera | character | face | prop/FX | text | longest static run |
|---|---|---|---|---|---|---|
| S1 (part) | 0 (+1 continuing) | 1 | 0 | 0 | 1 | 0 f |
| S2 | 3 | 2 | ≈22 | 1 | 10 | 6 f (1295-1300) |
| S3 | 0 | 3 | 1 | 0 | 4 | 20 f (1331-1350) |
| S4 | 1 | 0 | 0 [unc.] | 1 | 5 | 0 f |
| S5 | 2 | 1 | 5 | 0 | 4 | 0 f |
| S6 | 0 | 5 | 7 | 3 | 9 | 9 f (1486-1494) |
| S7 (part) | 4 | 0 | 0 | 3 | 5 | 0 f |
| total | 10 (+joins 6) | 12 | ≈35 | 8 | 38 | max 20 f = 0.67 s |
Something other than the caption changes at least every 20 f (0.67 s) throughout the range; in 5 of 7 shots the camera never stops.

## rea-video agreement (package read near the end: VIDEO.md, video/timeline.md, video/shots/04-09.md)
| rea-video shot | time (s) → frames | my call | boundaries | class call |
|---|---|---|---|---|
| #04 39.1-40.467 | f1174-1215 | S1 | **agree**: end 40.467 = f1215 = centre of my J1 (1210-1218) | disagree: "live action 84 %" — it is a CG 3D set with 2D toon card characters (flat white heads, monoline outlines, identical instanced soldiers); the "sensor noise" evidence is the dense 3D grass |
| #05 40.467-43.433 | f1215-1304 | S2 | agree on both ends (J1 centre 1214, J2 centre 1303.5). Disagree on its transition_in "zoom 39.5-41.267 s": the join is a 9 f dissolve; the zoom it saw is S1's truck + S2's push | disagree (live action 55 %): same as above |
| #06 43.433-45.1 | f1304-1354 | S3 | agree (J2 centre 1303.5; J3 1353-1359, its end f1354 is the first blended frame, within ±2 of the centre 1356) | disagree (live action 67 %) |
| #07 45.1-48.433 | f1354-1454 | S4 + S5 | **disagree**: it misses my J4 dissolve 1405-1410 (banners/army wide → MS soldiers, bw weights .12→.93, tiles a1404) and merges two shots; ends agree (J5 centre 1453) | disagree (live action 88 %) |
| #08 48.433-50.767 | f1454-1524 | S6 | agree (J5 centre 1453, J6 centre 1525.5). Its "text 百福" mid-frame not found by me [uncertain] | disagree (live action 54 %) |
| #09 50.767-60.4 | f1524-1813 | S7 (+ beyond) | start agrees (J6 1522-1529); end outside my range | disagree (live action 64 %) |
rea-video's per-shot camera "smooth move" agrees with my finding that the camera is moving in 5 of 7 shots; its "medium close-up" framing is wrong for S1, S3, S4 (wides).

## Counts summary
- Frames viewed: 400/400 (+48 context). Shots touching range: 7 (5 complete). Joins with first blend in range: 6, all cross-dissolves, lengths 9, 6, 7, 6, 7, 8 f (median 7, mean 7.2). Hard cuts 0, wipes 0, whips 0, flash frames 0.
- Join rate 4.5 / 10 s; complete-shot durations 1.52-2.98 s (median 1.75 s).
- In-shot camera beats: 10 (S2 3, S4 1, S5 2, S7 4); one eased crash push-in landing on the spoken verb (S2 T3, peak 1282-1285 vs "watches" f1285).
- Captions: 39 events, mean dwell 10.4 f, mean offset −1.3 f.
- Faces: ≈ 35 face changes in 13.3 s ≈ 2.6 / s (inside guide 0.5-3.4 / s).
- Grade: luma 0.40-0.61, sat 0.44-0.54, p98 0.905-0.985; p2 0.018-0.124 (three grass shots below the guide's 0.05).

## NEW vs master guide
1. **Dissolves are shorter here: 6-9 f (median 7), none ≥ 10 f** — at the low end of guide rule 4 (4-14, default 6-12). Same soft-shoulder curve, compressed (J1 1210-1218 weights .06 .13 .27 .41 .55 .69 .83 .92 .97).
2. **Join density 4.5 per 10 s** with shots of 1.5-3 s in this escalation stretch — the edit speeds up during "closer and closer … packed … teeth" (guide's upper limit; earlier in this video f440-1103 was one 22 s take — so this video alternates a very long take with a burst of short dissolve shots).
3. **Crowd mouths flap on a non-quoted line** ("Everyone screams at him", S2 f1219-1270: officer ≈ 9, green soldier ≈ 8 mouth swaps) — guide says lips move only on quoted lines. Mimed shouting is allowed when the narration describes characters speaking.
4. **The deadpan hero holds one face for 82 f (2.7 s)** while everybody around him changes faces (S2) — stillness used as the joke; guide only lists face-change frequency.
5. **Literal illustration of the word**: "teeth." caption 1424 → all four soldiers switch to toothy grins 1427-1437; "watches" → camera crashes in on the watcher; "packed" → dissolve to the crowd on the word (J3 starts 1353, word f1354); "enough" → J4 starts on the word f1405.
6. **Blacks crushed in grass shots**: p2 0.018-0.032 (f1205, 1330, 1380, 1430) vs guide p2 ≥ 0.05; cart/wall shots stay lifted (0.045-0.124).
7. **Payoff-mechanism shot is the least "drawn"**: S7 (f1530-1600) has true 3D glossy arrows with specular, bloom and particles, no ink lines on any prop — the guide's "3D props may have no outline" holds; worth noting the warm painted wood and amber mono-palette keep it cohesive.
8. **Floor ink**: dark painted seam lines on the sandstone floor ≈ 9-12 px perpendicular @1080 (#6b5138), irregularly spaced, plus blotchy painted tile colour (#97743f-#f0cd96) under real 3D sun shadows (f1240) — a concrete recipe for Priority A.
9. **Two-stage body language with real elbow bends** (S3 soldier hands-behind-head ≈ 90° elbows, 1325-1327; S6 inventor elbows ≈ 100-120° on the rip and the torch-down) — Priority B evidence; otherwise legs stay straight sticks.
10. **Prop cloth follow-through**: the ripped coat flies on ≈ 10 f after the pull (1468-1477) and exits frame — secondary motion on props rather than on bodies.
11. **Camera follows the object up the fuse for 54 f** (S7 1530-1583) with an accelerating tilt that ends in a push — guide mentions object-follow; here it is the whole shot.
12. Caption "to" held only 2 f (1378-1379) and captions can sit right over a character's face (S3 1325-1352) — no avoidance of faces in the caption band.
13. rea-video class calls ("live action") are wrong for this channel's CG/toon look; its boundaries are right within ±2 f except it misses one dissolve (J4).

## Open [uncertain] items
- Face changes in S1 and S4 (crowd too small) — not counted.
- Exact mouth-flap counts in S2 (±2 per character; face strip sampled every 2 f).
- rea-video's reported in-world text "百福" in S6 — not located.
- Words.tsv resolution 0.1 s → caption offsets ±3 f.
- Lens mm values are visual estimates from perspective, not solved.
- Audio events marked [uncertain: picture only] throughout.
