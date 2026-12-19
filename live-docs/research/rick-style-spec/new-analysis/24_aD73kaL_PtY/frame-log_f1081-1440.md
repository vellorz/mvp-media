# Frame log — 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views) — frames 1081-1440

- Range: f1081-1440 = 36.000-47.967 s (360 frames, 12.0 s) of 1783 f, 1080x1920, 30 fps.
- Method: all 360 frames viewed on contact sheets sheet_f1081-1104 … sheet_f1417-1440 (15 sheets), plus context sheets sheet_f1057-1080 and sheet_f1441-1464. Close-ups: per-frame head strips (f1081-1122 mechanic; f1123-1146 and f1271-1301 sheriff), car-repair strip f1100-1115, sign strip f1329-1355 (all from /root/work/24_aD73kaL_PtY/f/ 540x960 singles).
- Tools: full-res PNG grabs via ffmpeg (f1095, 1112, 1130, 1190, 1215, 1240, 1262, 1288, 1296, 1312, 1340, 1385, 1430) with PIL getpixel/7x7-mean hex sampling, dark-run outline measures (row scans, threshold luma <80-90), white-pixel caption bbox; per-frame mean-abs luma difference at 135x240 (f1065-1445) for cut/move detection; caption-band white-mask XOR (y 650-700 @540) for caption swap frames; `rea-video tiles` at 1/30 s for f1116-1126, f1201-1213, f1297-1310; words.tsv; joins auto.csv.
- rea-video decompose package: /root/work/out/24_aD73kaL_PtY/ did NOT exist at start or at end of this work (checked twice) → no shot-file agreement possible (see §rea-video).
- Frame n = time (n-1)/30 s. "@1080" = px on the 1080x1920 full-res frame.

---
## Shot table

| # | frames (in range) | full shot | s | dur | content | camera | in / out |
|---|---|---|---|---|---|---|---|
| S1 | 1081-1122 | 1070-1122 (53 f, 1.77 s) | 35.633-37.367 | 42 f in range | garage: wrecked cruiser repaired by mechanic, lightbar added | slow push-in + drift, one same-setup state jump f1103 | in: hard cut f1069/1070 (before range) / out: hard cut 1122/1123 |
| S2 | 1123-1206 | 1123-1206 (84 f, 2.80 s) | 37.400-40.167 | 84 f | sheriff drives: MCU through side window → crane up/back to high aerial following car, stump+sign revealed | tracking truck → crane-up pull-back (ease-out) → slow follow | in: hard / out: hard 1206/1207 |
| S3 | 1207-1307 | 1207-1307 (101 f, 3.37 s) incl. 7 f pupil transition | 40.200-43.533 | 101 f | lateral wide: "DON'T HIT THIS TREE" marquee sign + stump; car enters, hits stump, flips vertical, falls back; camera trucks/pushes to sheriff, crash-push into his eye, pupil carries the POV | locked → truck+push → crash push into eye | in: hard / out: pupil-mask push-through f1301-1307 |
| S4 | 1308-1369 | 1308-1369 (62 f, 2.07 s) | 43.567-45.600 | 62 f | night rain POV from driver seat, "TARGET FIXATION" overhead sign, wipers | slow dolly forward (constant) | in: pupil push-through / out: hard 1369/1370 |
| S5 | 1370-1440 | 1370-≥1464 (continues past range) | 45.633-47.967+ | 71 f in range | night rain chase from behind car, lone tree on horizon with rotating lighthouse beam | follow-cam rising (crane up / car pulls away) | in: hard / out: beyond range |

S1 timecodes: start f1070 = 35.633 s, end f1122 = 37.367 s. In-range part f1081-1122 = 36.000-37.367 s (42 f, 1.40 s).
S5: f1370 = 45.633 s; in-range part to f1440 = 47.967 s (71 f, 2.37 s); still running on sheet_f1441-1464.

Joins with first blended/changed frame in range: 4 (1123 hard, 1207 hard, 1301 pupil push-through 7 f, 1370 hard). Shots touching range: 5 (S1 and S5 incomplete).

---
## Joins and auto-candidate verdicts

| auto start_frame,len | verdict | evidence |
|---|---|---|
| 1120,4 | CONFIRMED as join but it is a HARD CUT at 1122/1123, no blend | luma diff f1121 <5, f1122 <5, f1123 69.9 (mean luma 113→144); tiles 37.2-37.5 s show no mixed frame |
| 1206,16 | CONFIRMED as HARD CUT 1206/1207 (not a 16 f blend) | diff f1207 27.7 then 9.2/7.6 (incoming camera still easing); tiles 40.0-40.4 s: f1206 aerial, f1207 lateral sign, no mix |
| 1305,16 | CONFIRMED, type = pupil/iris-mask push-through (in-world eye mask), core f1301-1307 (7 f); the 16 f window includes the crash push into the eye (f1293-1300) | diffs 1293-1307 = 24-61; tiles 43.4-43.6 s: dark ellipse (pupil) containing the POV grows 1303→1307, f1307 POV rectangle overflows ellipse corners, f1308 full POV |
| 1369,2 | CONFIRMED HARD CUT 1369/1370 | diff f1370 37.4; f1369 POV, f1370 chase |
| 1413,16 | REJECTED (false alarm) | no join; it is the in-shot lighthouse beam brightening (mean luma 73.9 → 96.1 peak at f1430, back to 78 by f1440) while the camera continues the same follow |

Missed by auto: none as joins. In-shot discontinuity not flagged: f1103 (S1) same-setup state jump (car still wrecked, mechanic re-posed leaning on hood, camera slightly re-framed; diff 12.1) — treated as a jump inside S1, not a join (same set, same camera path continues; the repair swap follows at f1105).

---
## S1 — garage repair (f1070-1122; in range f1081-1122)

**0 Timing.** First 1070 (35.633 s), last 1122 (37.367 s), 53 f / 1.77 s; in range 42 f. In: hard cut f1069/1070 (auto 1069,2 — outside range, seen on sheet_f1057). Out: hard cut 1122/1123, 0 f, no bridge (white car centre-left → white car door centre; loose shape match only: white cruiser body in both, [uncertain] whether intended).
Takes: T1a 1070-1102 (3/4 car, mechanic standing on red step stool, slow push); T1b 1103-1110 (re-framed slightly lower/closer, mechanic leaning over hood, car repaired at 1105); T1c 1111-1122 (lightbar placed, mechanic ^^ front pose).

**1 Typography.** Captions only (list below). Measured f1095/f1112: white #FFFFFF fill, black outline, x-height top y≈1322, baseline y=1376 @1920 (71.7 % H), descender to 1388. Heavy rounded geometric sans (Montserrat-Black/Arial-Black class), lowercase as spoken ("cruiser's", "fixed,"), single line, centred. In-world text: blue "SAFETY"-type sign on back wall right edge (f1095, cropped "SA", unreadable), small poster above cruiser (unreadable). No text cards.

**2 Color.** f1095 samples: ceiling #3c3439, red wall band #5f3438, dark green dado #333837, floor #846e68, cruiser cream #eed5b9 / #cab395, back wall block #a2947e. Analogous warm-neutral; red/teal accents (stool, mechanic shirt #1e8e86). luma 0.46, p2 0.125, p98 0.946, sat 0.20 (f1095). Warm interior, soft fluorescent key from ceiling, no strong grade; low saturation vs exteriors (0.20 vs 0.27-0.37).

**3 Composition.** Car 3/4 centre-left occupying ~65 % W, mechanic right third (head x≈805-975 @1080, y≈720-900). Focal: mechanic face + windshield. FG: red step stool and car; MG: cruiser + mechanic; BG: block wall, pegboard, red beam, ceiling lights. Leading lines: ceiling beams converge to upper right. Headroom ~37 % above head (ceiling). Lower 30 % = empty floor = caption zone. Prop count ≈ 10 (car, stool, pegboard, tools, poster, wall sign, 3 lights, cabinet, antenna).

**4 Illustration & character.** Mechanic: flat 2D white round head, head width ≈170 px = 15.7 % W (f1095 row y=800-820, left outline at x 805), outline 11-12 px dark (#2a1e1e-ish, run lengths 11-12 at y 820/960/1060), monoline. Red/white trucker cap with brown hair tuft. Body: teal bean/rounded-rect shirt with white buttons and pocket pens, painted grease smudges; width at shoulder ≈ 0.9× head, at hem ≈ 0.9× head; bottom corners fully rounded (radius ≈ 0.4 × body width). Limbs: dark stick limbs 10-11 px (legs at y=1150: two runs of 10 px, x 821 and 904), straight legs, arm bent ~90° at elbow reaching up to the roof (f1084-1102), hand a small round knob. Line of action: upright in T1a; strong lean ~30° forward over the hood in T1b (f1103-1109); upright in T1c. Poses: 3 (+1 arm variant) in 53 f. Faces (each hard swap): f1081-1083 smug side-glance half-lid smirk (3/4 head, pose carried from 1070); 1084 head snaps frontal, half-lid smirk; 1085-1086 eyes closed smile; 1087 half-lid smile; 1088-1089 open teeth grin; 1090-1091 grin + angled brows; 1092-1093 eyes closed grin; 1094-1102 brows-down cocky grin; 1103-1109 tilted head, side-glance smirk (cap tilted); 1110 half-lid smirk frontal; 1111-1122 ^^ content closed-eye smile. = 10 face changes in 42 in-range frames (7.1 swaps/s locally, above guide's 0.5-3.4). Asset: hand-drawn 2D character card in 3D set; cruiser is a 3D model with damaged→clean model swap.
OWNER PRIORITY A (set): block wall is a texture of painted blocks with soft hand-like mortar lines, no ink outlines on set edges; red beam and dado are flat-colour bands with soft gradient light falloff (f1095 #5f3438 band, wall #a2947e→ lighter near lamp). Shading comes from 3D lighting (soft ceiling key, AO in corners), not painted. Geometry is clean CG (straight beams, perfect perspective). Cruiser: clean CG with painted-looking low-spec cream paint; only gloss = small headlight glints (f1113-1117 star glint). Nothing inked on the set; the "drawn" read comes only from the outlined 2D character. Measured: wall/ceiling edge f1095 (x 300, y 300→330) changes #3c3439→#5f3438 with ~4-6 px soft transition, no dark line.
OWNER PRIORITY B (body): see above — bean torso, rounded hem, bent elbow, leg sticks straight, no knee bend visible; lean is a whole-body rotation (rigid card) rather than a curved spine; follow-through none.

**5 Lighting/camera.** Key: overhead fluorescent (top centre), warm fill; soft contact shadows under car; AO in wall-floor corner; mild bloom on lights; slight vignette top corners; DOF: background slightly soft. Camera: slow push-in/drift right 1070-1102 (luma diff 1-4/frame, constant), re-frame jump 1103, continued drift 1104-1122. ~35 mm feel, eye level of mechanic (slightly low on car).

**6 Motion.** Pose-to-pose hard snaps (1084, 1103, 1111), held 8-19 f. Car repair = model swap in 1 f (f1105 hood/grille/bumper clean), windshield crack fades over 4 f (cracks 1103-1107, faint 1108, clean 1109), lightbar swings in from upper left on 1 f (f1111 in motion, angled) and seats f1112 (2-frame drop, no overshoot). Headlight glint f1113-1117. On ones. No squash/stretch, no motion blur.

**7 Tracking.** None.
**8 Cuts.** see 0.
**9 Overlays.** Captions only.
**10 Audio.** VO: "…The second his cruiser's fixed, the sheriff…" (35.60-37.20 s). [uncertain: picture only] a magic "ding"/sparkle on the f1105 repair and lightbar clunk f1112 are implied.

**11 Visual-change log (in range).** camera-move: 1103 re-frame jump (1). character pose: 1084, 1103, 1111 (3). face swap: 1084, 1085, 1087, 1088, 1090, 1092, 1094, 1103, 1110, 1111 (10). prop/FX: 1105 car repaired swap, 1108 crack fading, 1109 windshield clean, 1111 lightbar swings in, 1112 lightbar seated, 1113 headlight glint (6). text pops: 1084, 1088, 1100, 1113, 1117 (5). Longest run with only caption change (camera drift continuous throughout): 1113-1122 = 10 f (mechanic held ^^, slow drift, glint fades by ~1117) → 6 f (1117-1122) of near-static except drift.

---
## S2 — sheriff drives out, crane to aerial (f1123-1206)

**0 Timing.** 1123 (37.400 s) - 1206 (40.167 s), 84 f / 2.80 s. In: hard cut. Out: hard cut 1206/1207. Takes: T2a 1123-1140 MCU through driver window tracking (car moving left-to-right relative ground, camera trucked with car); T2b 1141-1186 crane up + pull-back, eased (diff peak 17.7 at f1148, decays to 5.4 by f1186 = ease-out ~45 f); T2c 1187-1206 high-angle follow, slow drift; the sign + stump appear far up-left at f1180 (first visible, small red marquee) — the target is planted 27 f before the cut.

**1 Typography.** Captions "sheriff" … "and". In-world: "SHERIFF" door lettering in gold serif-ish caps (f1153-1170), roof number "12" (f1163+), star badge on door. Caption metrics same as S1 (cap top 1323, baseline 1376 @1920, f1130/f1190).

**2 Color.** f1190: sky #6a8ec6/#7495c9, horizon haze #a4b3d6, wheat field #dab147, grass #6b8625, asphalt #5f5457, road white line #a3949b. Luma 0.50-0.56, p2 0.14-0.15, p98 0.83-0.98, sat 0.27-0.28 (f1130, f1190). Warm afternoon sunlight, complementary blue sky vs ochre field; accent: cruiser green (#61ab4b-ish at f1130 x100,y1200) and red/blue lightbar.

**3 Composition.** T2a: sheriff head right of centre (x≈611-878 @1080 → head ≈255 px = 24 % W; MS-ish), framed by window (frame-in-frame), star badge on door lower-left third, green door stripe as diagonal leading line. T2c: car small (~20 % W) at centre-lower third, road diagonals as leading lines to upper-left where sign sits; horizon at ~33 % H; big painted clouds upper 30 %. Caption over road (calm area).

**4 Illustration & character.** Sheriff: white round head, brown campaign hat with gold aviator sunglasses on the brim, brown mustache, grey bandage patch over right side of head/eye area (continuity from earlier crash) [uncertain: patch vs hat shadow; reads as tape/bandage], olive shirt with badge. Outline ≈8-10 px (row y=820/860 runs 6-14 px at features; head contour edges 25-28 px dark runs include hat brim shadow — [uncertain] exact). Face: stern half-lid, constant 1123-1146 (no swap), head bobs 1-3 px with car (driving idle). Only head/shoulders visible; body n/a. PRIORITY B: n/a (body hidden).
PRIORITY A (set): road is a CG plane with a painted crack decal (dark wobbly hand-drawn crack line ~3-4 px, f1129-1139, f1188-1206 — these cracks are the most "drawn" element: irregular, wobbly, like ink); grass verge = dense painted blades (stylised, Ghibli-like tufts); wheat field = flat ochre plane with soft painted furrow stripes (no geometry); clouds = flat painted 2D cards with wobbly cartoon silhouettes and grey painted holes (clearly not volumetric, f1165-1206); cruiser = clean CG with soft bloom. No ink outlines on any set edge. Gloss: cruiser roof/glass specular bloom (f1130 p98 0.977).

**5 Lighting/camera.** Key: low warm sun from upper right, long soft shadows (car shadow to the right on grass f1153-1206), bloom on white car paint, slight haze at horizon. Camera: T2a trucking with the car (~35 mm, slight low angle), T2b crane up 0→~60° down-angle and pull back ~5× (car from ~100 % W to ~20 % W), eased out over ~45 f; T2c slow follow/drift. No roll.

**6 Motion.** Car drives smoothly, wheels rotating; lightbar not flashing. Camera move ease-out. On ones.

**7 Tracking.** Camera follows the car (3D camera parented/eased to car), graphics none.

**9 Overlays.** Captions only.
**10 Audio.** VO "sheriff drives back out to enjoy his nice empty road and" (37.20-40.20 s). [uncertain: picture only] engine/whoosh on the crane.

**11 Visual-change log.** camera: 1123 truck start, 1141 crane-up start, ~1186 crane settles into drift (3). character: none (sheriff static, idle bob) (0). face: 0. prop/FX: 1180 sign/stump enters view (reveal) (1). text pops: 1126, 1136, 1144, 1153, 1163, 1169, 1181, 1190, 1202 (9). Longest run with nothing but caption and continuous camera: 1187-1206 = 20 f (slow drift + car moving; no character/prop event). Longest face-static run: whole shot 84 f (sheriff face unchanged 1123-1146, then too small to read).

---
## S3 — the crash, push into the eye (f1207-1307)

**0 Timing.** 1207 (40.200 s) - 1307 (43.533 s), 101 f / 3.37 s. In: hard cut 1206/1207 (incoming camera still settling 1207-1211, diff 9.2→6.2). Out: pupil-mask push-through: crash push 1293-1300 (ease-in, diff 24→49), pupil grows from small dark ellipse holding the reflected POV (f1301-1302 pupil ~25 % W) to full frame (f1305 ~45 % W, f1306 ~55 %, f1307 POV rectangle overflows ellipse), first full POV frame 1308. Join length 7 f (1301-1307). Bridge object: the pupil (round dark ellipse) — the next scene is literally seen inside it. Takes: T3a 1207-1270 locked lateral wide (sign + stump, car action); T3b 1271-1292 truck right + push-in following the car (accelerating, diff 6→19); T3c 1293-1300 crash push into the sheriff's eye (~8 f, ease-in); T3d 1301-1307 pupil reveal (transition).

**1 Typography.** Captions "plows" … "happening?" (note: caption reads "plows" while words.tsv says "plow" at 40.30 s). In-world: marquee arrow sign "DON'T HIT THIS TREE" — hand-lettered slab/western serif, red + dark-brown letters on cream panel, stacked 4 lines, centred, letters ~45-60 px cap @1080 (f1215 crop), bulb border (white dots ~10 px) on a red arrow pointing down at the stump; on screen f1180 (tiny) and f1207-1278 continuously (72 f in this shot, exits frame-left during the truck at ~f1279). "SHERIFF" door lettering. Dwell of sign text readable: f1207-1276 = 70 f.

**2 Color.** f1215: sky #6f91c7, horizon #acb7d4, field #be9a63, verge shadow #58571f, sign red #fe6a77 (saturated accent), asphalt #6b5b58/#635352. luma 0.56, p2 0.294 (very lifted), p98 0.874, sat 0.37. f1240: luma 0.53, p2 0.21, p98 0.96. f1288 (push): luma 0.63; f1296 (CU face): luma 0.66, p2 0.14, p98 0.97. Pupil interior f1305-1307 = cold blue-grey night (#495265-ish) inside the lilac-white face #cfcde6-ish → palette flip day→night happens inside the eye.

**3 Composition.** T3a: symmetric-ish lateral flat staging, sign left third (x 40-320 @1080), stump left-centre on the verge, empty right 2/3 waiting for the car (look-room for entry from right), horizon at ~38 % H, road band bottom 35 % (caption zone). Car enters from right f1224, impact at stump x≈ 350. Vertical car f1234-1255 fills centre-left vertical (great 9:16 use). T3b-c: sheriff head pushed to fill frame: f1293 head ≈ 67 % W, f1296 >100 % W, f1300 eye only.

**4 Illustration & character.** Sheriff in car (small in T3a, visible at f1227 in window). T3b: dazed: small stars circling hat f1281-1289; face half-lid stern; face swap to wide round O-eyes + raised brow at f1291 ("happening?" word at f1291). CU f1296: outline on head contour 17-18 px @1080 (row y=900/1000, x≈887-889), brows 20+ px solid strokes, mustache brown #6b4a2e-ish with painted hair stripes (texture inside a 2D shape), hat brown with sunglasses (gold lens gradient + white glint lines) — 2D drawn props with gradient fills. Pupil is a flat dark-plum (#2a1c2a-ish) ellipse that acts as a mask/screen.
PRIORITY A (set): sign: 3D model, no ink outline, flat red with soft shading and emissive bulbs (white dots), lettering is a texture with a painted, slightly distressed hand-lettered look; stump: 3D mesh with painted vertical bark stripes (light/dark brown hand-painted streaks), no outline, soft AO into grass (f1215 crop); grass: dense stylised blades with painted yellow-green gradient (#6b8625→yellow tips); field: flat painted furrows; road: painted crack decals (wobbly dark line, 3-4 px, f1207-1270 x≈200-230 @540). Shading from 3D sun (soft car shadow), not painted. Clouds = flat painted cards. Dust puffs = soft painted sprites (f1235-1265, tan #c8b48a-ish).
PRIORITY B: body hidden in car; n/a.

**5 Lighting/camera.** Sun key from right/back, sign casts soft shadow on field; dust lit warm; no vignette; bloom on car paint. T3a locked camera (≈50 mm lateral, eye level). T3b truck right + push (accelerating, ~22 f), T3c crash push 8 f into the eye (ease-in, no blur), T3d pupil expansion 7 f. No roll.

**6 Motion.** Car: enters at speed f1224, impact f1231 (front wheels ride up stump), pitch-up to vertical by f1234 (3 f = snap), holds balanced vertical nose-down on the stump f1234-1255 (22 f) with wheels spinning and dust puffs pulsing (dust sprite cycle ~4-6 f), falls back f1255-1258 (4 f), bounce/settle f1258-1262, steam/smoke from hood after f1271 (thin white plume). Physics-ish but timed for comedy: up in 3 f, hang 22 f, down in 4 f. Stars over head 1281-1289. Face swap 1291. On ones.

**7 Tracking.** T3b camera follows the stopped car/sheriff (camera move, not graphics). None for graphics.
**8 Cuts.** In hard; out pupil-mask push-through (new pattern; guide's "push-through" row is closest).
**9 Overlays.** Captions only; the stars are in-world FX.
**10 Audio.** VO "plow straight into the stump. So how does this keep happening?" (40.30-43.00 s). Impact at f1231, "into" at f1237 (impact 6 f before "into"; car vertical hang covers "into the stump" 1237-1246). [uncertain: picture only] crash/crunch SFX at f1231, thud f1258.

**11 Visual-change log.** camera: 1207 settle-end, 1271 truck/push start, 1293 crash push start, 1301 pupil transition start (4). character: 1224 car enters, 1231 impact, 1234 vertical, 1255 falls back, 1258 lands (car as acting character, 5); sheriff pose 0. face: 1291 O-eyes (1) (+ stars FX). prop/FX: 1235 dust puffs start, 1271 hood steam, 1281 dizzy stars, 1289 stars end (4). text pops: 1208, 1219, 1235, 1257, 1269, 1285, 1291 (7). Longest run with nothing but caption: 1212-1223 = 12 f (locked camera, empty road, before the car enters; sign bulbs static [uncertain: possible twinkle not visible at 540]).

---
## S4 — POV "TARGET FIXATION" (f1308-1369)

**0 Timing.** 1308 (43.567 s) - 1369 (45.600 s), 62 f / 2.07 s. In: pupil push-through (7 f). Out: hard cut 1369/1370. One take: constant slow dolly forward (sign grows from y≈575/960 at f1308 to cropped by the top edge at f1363-1369).

**1 Typography.** Captions "Well," … "after"; caption sits on the dashboard over the gauge cluster (same y 1322-1376), still readable thanks to stroke (f1312 crop). Measured cap height "W" f1312: top y≈1324, baseline 1376 → 52 px @1920 (2.7 % H); outline ≈4 px per side + soft shadow (adjacent-letter dark runs 7-8 px). In-world: green US-highway-style overhead sign "TARGET / FIXATION" in a Highway-Gothic-like sans (white on #2f6a4a-ish green, rounded border), 2 lines centred. The sign's lettering is ANIMATED as emphasis: "TARGET" turns bolder and warm-yellow-glowing in steps from f1333 (caption "target" on f1332, word f1333) and stronger by f1339; "FIXATION" emboldens/glows from ≈f1350-1351 (caption "fixation" on f1346, word f1348) — ±2 f. In-world text dwell: f1301 (inside pupil) - 1369 = 69 f.

**2 Color.** f1340: sky #495265/#4f5a6f, fog/road glow #838c9f, headlight-lit rain #b0b0ad, dash black #14151a/#1c2331, wiper black. luma 0.27, p2 0.077, p98 0.71, sat 0.21. Cold blue-grey night storm; accent: sign green + yellow centre line + yellow dash panel (right edge) + orange gauge needles. Palette flip day→stormy night across the eye transition (guide rule 15 confirmed).

**3 Composition.** Frame-in-frame: windshield (upper 55 %) / dashboard (lower 45 %); road vanishing point centre x≈50 %, y≈45 %; sign upper centre; steering wheel centred lower third with the sheriff's stick arms (dark purple-brown, ≈10 px @540 → ~20 px @1080) holding it at 10-and-2. Symmetric centre axis.

**4 Illustration & character.** Only the sheriff's arms (2D stick limbs, rounded, dark #2a1c2a-ish) — PRIORITY B: limbs are straight sticks from frame edge to wheel, bent ~150° at elbow [uncertain], no hands drawn distinctly (round ends on wheel rim). PRIORITY A (set): car interior is clean CG (dashboard, gauges with legible numerals 0-7 and 20-60 mph, PRND), no outlines; exterior is volumetric rain/fog with particle streaks; road lines painted; this is the most "clean CG" shot in the range — no drawn texture except the sign's slightly rough letter edges.

**5 Lighting/camera.** Headlight beams = only key, pushing a bright cone into fog (p98 0.71); dashboard dark, slight rim on wheel; strong haze; rain streak particles on ones; wipers sweep once right→left→right f1315-1328 (14 f cycle). Camera: POV ~24 mm, slow forward dolly with tiny bob.

**6 Motion.** Wiper cycle 14 f, linear-ish. Sign text weight/glow steps (above). Rain particles constant. On ones.
**7 Tracking.** None (sign is in-world, not a tracked graphic).
**9 Overlays.** Captions; sign is in-world (fact delivered as in-world prop — guide rule 16 confirmed).
**10 Audio.** VO "Well, it's called target fixation. After" (43.60-45.60 s). [uncertain: picture only] rain + wiper SFX.

**11 Visual-change log.** camera: 1308 dolly (continuous, 1 move) (1). character: 0 (arms hold). face: 0. prop/FX: 1315 wiper start, 1328 wiper end, 1333 "TARGET" bold step, 1339 glow step, ~1351 "FIXATION" bold, ~1357 glow complete (6). text pops: 1316, 1324, 1332, 1346, 1365 (+1307 at transition) (5). Longest run with nothing but caption + constant dolly + rain: 1352-1369 = 18 f (1329-1332 = 4 f gap between wiper end and TARGET bold).

---
## S5 — night chase, tree "lighthouse" (f1370-1440, continues)

**0 Timing.** 1370 (45.633 s) - beyond 1464; in range 71 f / 2.37 s. In: hard cut 1369/1370. Out: n/a in range. One take: camera behind/above the cruiser, rising (crane up) while the car pulls away — car shrinks from ~45 % W (f1370) to ~12 % W (f1405) then holds ~12-14 % W (camera now keeps pace). Horizon tree centred (x≈50 %, y≈32 % H at f1405).

**1 Typography.** Captions "miles" … "out". In-world: rear licence plate and "SHERIFF" on tailgate (unreadable at size).

**2 Color.** f1385: sky #3d4253, road-fog #384154, verge #77624a, tail-light red wash on road #543039/#41252f. luma 0.27, p2 0.13, p98 0.59, sat 0.29. f1430 (beam on camera): sky #4d5263, beam band #908a8b, road glow #a09695, red wash #614b55; luma 0.37, p2 0.195, p98 0.78, sat 0.14. Cool night with one warm emitter (tree beam, white-cream) + red tail-light accent (complementary to blue-grey).

**3 Composition.** Strong one-point perspective: road converges to the tree at frame centre (leading lines = 4 road lines); car centre-lower third on the same axis (car → tree alignment literally draws the "fixation" line); sky top 30 %; red tail-light reflection fills bottom 25 % under caption.

**4 Illustration & character.** Car is the character (CG). Tree: small 3D tree silhouette. PRIORITY A: road surface has painted-looking wet sheen + painted red glow blobs (soft, blotchy, like airbrushed paint, f1385 bottom); clouds = flat dark painted shapes with cartoon silhouettes (f1370-1395 the cloud "B"-shapes), contrasting with otherwise CG rain/fog. No outlines.

**5 Lighting/camera.** Keys: car headlights (cone ahead), tail lights (red bloom + reflection on wet road), tree beam (rotating lighthouse-style beam from the tree's top: appears as a thin horizontal light band f1406, widens 1410-1424, swings to point at the camera f1427-1431 with full bloom flare (mean luma 73.9→96.1 at f1430), sweeps on to the right 1432-1440, continues past range). Fog/haze heavy, rain streaks. Camera: crane-up/pull 1370-1405 (ease-out, luma climbs 66→72), then slow follow 1405-1440.

**6 Motion.** Beam rotation ≈ one pass toward camera in ~25 f (1406-1431). Car steady. On ones.
**7 Tracking.** Camera follows car; none for graphics.
**9 Overlays.** Captions only.
**10 Audio.** VO "miles of nothing, that tree sticks out like a lighthouse," (45.80-48.30 s). Beam hits the lens at f1429 = "sticks" (47.60 s → f1429): exact hit (0 f). Beam first appears f1406 = 44 f before "lighthouse" (f1450) — visual simile set up before the word.

**11 Visual-change log (in range).** camera: 1370 crane start, ~1405 settles into follow (2). character: 0. face: 0. prop/FX: 1406 beam appears, 1427 beam turns to camera, 1429 flare peak, 1432 beam sweeps away (4). text pops: 1374, 1390, 1394, 1410, 1417, 1427, 1439 (7). Longest run with nothing but caption + continuous slow camera: 1371-1405 = 35 f (camera crane only; no prop/character event) — longest in range.

---
## VOCABULARY.md terms not covered above (per shot)
- T (captions): S1 width, italic none, word spacing ≈26 px @1080 ("into the stump." f1240), baseline shift none, rag/orphans/widows n/a (one line), ligatures/glyph variants none, gradient/glow/bevel/extrusion/text-on-path/warp/mask none, emphasis method none on captions. S2-S5 same as S1. In-world sign S4: emphasis by weight+glow ramp (NEW).
- LM: hard swap, 0 f entrance/exit, no easing/overshoot/stagger; hold 4-22 f; x centre 50 %, baseline 71.7 % H; reading time ≈ 0.3 s/word (VO-led). Same all shots.
- C: tint warm (S1-S3) → cool blue (S4-S5); vibrance moderate; gradients: sky vertical blue→pale horizon (S2/S3), headlight cone radial (S4/S5); highlight roll-off soft (bloom).
- S: shape language round (heads, clouds, marquee arrow) vs boxy car; character line monoline 11-12 px (MS mechanic), 17-18 px (CU sheriff), no taper; set lines none; outline colour dark plum/brown; silhouette readable (white head against mid-tone sets).
- CL: aspect 9:16; no visible grid; margins: caption ≥150 px from sides; repetition: fence posts, road lines; bleed: car/head crop out of frame in CU (f1296-1300); cropping tight on push.
- DL: falloff soft; contact shadows yes (car S2/S3, stool S1); AO yes; specular only on car glass/paint and sunglasses; film grain none; parallax: S2 grass/field vs clouds ≈ 2:1 [estimate].
- CM: roll none; zoom none (dolly/crane only); speed ramp: S3 truck accelerates into crash push (ease-in) — speed ramp into the join; punch-in: crash push f1293-1300.
- MD: hold (car apex 22 f), loop (wiper, dust), secondary motion (dust, steam, stars), match cut none, morph none, whip none, mask reveal = pupil (7 f).
- CH: head:body n/a except mechanic ≈1:2.2 (head 170 px, body+legs ≈380 px f1095); eyes dots/ovals spaced ≈ 1 eye-width; blink: f1085-1086 (2 f) and 1092-1093 (2 f) closed-eye frames; costume blocks: teal shirt + red cap (mechanic), brown hat + olive shirt + gold aviators (sheriff); prop scale normal (car real-scale vs characters ≈ 1/2 car height).
- IA: 3D sets/vehicles, 2D drawn characters, painted cloud cards, in-world documents = road signs; no icons/maps/logos.
- AV: hit points — repair swap f1105 (+3 f after "fixed"), impact f1231 (−6 f before "into"), O-eyes f1291 (0 f on "happening"), sign bold f1333 (0 f on "target"), beam flare f1429 (0 f on "sticks").
- EXTRA: set-up plant across a cut (sign visible tiny at f1180 before its shot); dizzy-stars FX; steam plume.

## Caption events (f1081-1440)
Offset = caption-on frame minus word frame (word frame = round(t·30)+1); negative = early. All hard swaps on one frame (caption-band XOR mask), no pop/scale, no gaps.

| on | off | text | dwell f | VO word t (s) | word f | offset f |
|---|---|---|---|---|---|---|
| 1072* | 1083 | second | 12 | 35.70 | 1072 | 0 |
| 1084 | 1087 | his | 4 | 36.10 | 1084 | 0 |
| 1088 | 1099 | cruiser's | 12 | 36.20 | 1087 | +1 |
| 1100 | 1112 | fixed, | 13 | 36.70 | 1102 | −2 |
| 1113 | 1116 | the | 4 | 37.10 | 1114 | −1 |
| 1117 | 1125 | sheriff | 9 | 37.20 | 1117 | 0 (spans cut 1122/1123) |
| 1126 | 1135 | drives | 10 | 37.50 | 1126 | 0 |
| 1136 | 1143 | back | 8 | 37.90 | 1138 | −2 |
| 1144 | 1152 | out to | 9 | 38.10 | 1144 | 0 |
| 1153 | 1162 | enjoy | 10 | 38.40 | 1153 | 0 |
| 1163 | 1168 | his | 6 | 38.80 | 1165 | −2 |
| 1169 | 1180 | nice | 12 | 39.00 | 1171 | −2 |
| 1181 | 1189 | empty | 9 | 39.40 | 1183 | −2 |
| 1190 | 1201 | road | 12 | 39.70 | 1192 | −2 |
| 1202 | 1207 | and | 6 | 40.20 | 1207 | −5 (spans cut 1206/1207) |
| 1208 | 1218 | plows | 11 | 40.30 ("plow") | 1210 | −2 |
| 1219 | 1234 | straight | 16 | 40.60 | 1219 | 0 |
| 1235 | 1256 | into the stump. | 22 | 41.20 | 1237 | −2 |
| 1257 | 1268 | So | 12 | 42.00 | 1261 | −4 |
| 1269 | 1284 | how does this | 16 | 42.30 | 1270 | −1 |
| 1285 | 1290 | keep | 6 | 42.80 | 1285 | 0 |
| 1291 | 1306 | happening? | 16 | 43.00 | 1291 | 0 (spans pupil join) |
| 1307 | 1315 | Well, | 9 | 43.60 | 1309 | −2 |
| 1316 | 1323 | it's | 8 | 43.90 | 1318 | −2 |
| 1324 | 1331 | called | 8 | 44.10 | 1324 | 0 |
| 1332 | 1345 | target | 14 | 44.40 | 1333 | −1 |
| 1346 | 1364 | fixation | 19 | 44.90 | 1348 | −2 |
| 1365 | 1373 | after | 9 | 45.60 ("After") | 1369 | −4 (spans cut 1369/1370) |
| 1374 | 1389 | miles | 16 | 45.80 | 1375 | −1 |
| 1390 | 1393 | of | 4 | 46.30 | 1390 | 0 |
| 1394 | 1409 | nothing, | 16 | 46.50 | 1396 | −2 |
| 1410 | 1416 | that | 7 | 47.10 | 1414 | −4 |
| 1417 | 1426 | tree | 10 | 47.30 | 1420 | −3 |
| 1427 | 1438 | sticks | 12 | 47.60 | 1429 | −2 |
| 1439 | 1442* | out | 4 | 48.00 | 1441 | −2 |
*on/off outside range (context sheets).
In range: 34 caption events touching range (33 starting in range), 12 s → 2.8 captions/s; mean dwell ≈ 10.6 f; offsets −5…+1, median −2; 4 multi-word captions ("out to", "into the stump.", "how does this", plus "out"/"like a" next range). Case: sentence case kept for "So", "Well," but "After" is shown lowercase "after" (f1365) — inconsistency.

## Visual-change log totals (in range, 360 f)
| class | S1 (42 f) | S2 (84) | S3 (101) | S4 (62) | S5 (71) | total |
|---|---|---|---|---|---|---|
| camera-move start/change | 1 | 3 | 4 | 1 | 2 | 11 |
| character move/pose | 3 | 0 | 5 (car) | 0 | 0 | 8 |
| face swap | 10 | 0 | 1 | 0 | 0 | 11 |
| prop/FX | 6 | 1 | 4 | 6 | 4 | 21 |
| text pop (caption) | 5 | 9 | 7 | 5 | 7 | 33 |
Visual events excluding captions: 51 in 12 s = 4.25/s; mean gap ≈ 7 f. Longest nothing-but-caption run (with camera still moving): 35 f (f1371-1405, S5 crane); with a fully locked camera: 12 f (f1212-1223, S3). No frame in range has a static camera AND no event for >12 f.

## rea-video agreement
/root/work/out/24_aD73kaL_PtY/VIDEO.md (and video/timeline.md, video/shots/) did not exist at start or end of this work (ls checked twice; other videos' packages exist in /root/work/out/). No agreement statement possible → [uncertain: rea-video package not generated]. `rea-video tiles` used for boundary checks (see joins).

## Counts summary
- Shots touching range: 5 (S1 partial 1070-1122, S2 1123-1206, S3 1207-1307, S4 1308-1369, S5 1370-…); complete in range: 3.
- Joins with first frame in range: 4 — hard 3 (1123, 1207, 1370), pupil-mask push-through 1 (1301-1307, 7 f). Dissolves: 0. Joins per 10 s: 3.3.
- Complete-shot durations: 2.80 s, 3.37 s, 2.07 s.
- Camera never fully static for > 12 f with no event; longest locked camera: f1212-1270 (59 f) but filled with car action.
- Face swaps: 11 (10 in 42 f of S1).
- Captions: 34, 2.8/s, median offset −2 f, dwell 4-22 f.
- Grade: day luma 0.44-0.66, night 0.27-0.37; p2 0.08-0.29; p98 0.59-0.98 (night S5 p98 0.59 below guide's ≥0.84).

## NEW vs master guide
1. Joins: zero dissolves in this 12 s (3 hard cuts + 1 pupil push-through) — guide says ~85 % dissolves (rule 4). Evidence: diffs f1123/1207/1370 one-frame jumps; auto 1206,16 and 1120,4 are hard cuts.
2. NEW transition: "pupil/eye-mask push-through" — crash push into a character's eye (8 f) then the next scene appears as a reflection inside the dark pupil, which scales up to full frame in 7 f (f1293-1307). Bridge object = pupil. Not in guide's table (closest: iris/lens POV mask, push-through).
3. NEW: in-world sign typography animated as emphasis synced to VO: "TARGET" bolds/glows from f1333 (word f1333), "FIXATION" ≈f1351 (word f1348). Guide says in-world text is static fact carrier; here it doubles as word emphasis.
4. NEW: visual simile staged literally and hit on the word: tree emits a rotating lighthouse beam (f1406-1440) whose flare hits the lens at f1429 = "sticks" (0 f), 21 f before "lighthouse".
5. Joke sign as story prop: neon marquee arrow "DON'T HIT THIS TREE" pointing at the stump (f1207-1278), planted tiny in the previous aerial at f1180 (27 f before the cut) — a set-up/pay-off plant across a cut.
6. Prop-state "magic repair" as an instant model swap (f1105) + crack fade 4 f + lightbar drop-in 2 f — a gag rhythm of 3 prop events in 8 f on "fixed,".
7. Face-swap rate in the mechanic beat is 10 swaps in 42 f (≈7/s), above guide's 0.5-3.4/s; conversely the sheriff holds one face for 84 f (S2).
8. Caption case break: "After" captioned lowercase "after" (f1365); caption word "plows" vs transcript "plow" (f1208) — captions not always verbatim to the TTS words file.
9. Captions are placed over the dashboard gauges in the POV (f1307-1369) — the calm-lower-30 % rule is broken; legibility held only by the stroke.
10. Night grade p98 0.59 (f1385) and 0.71 (f1340) < guide's p98 ≥ 0.84; night S4/S5 luma 0.27 < guide min 0.33. Day CU f1296 luma 0.66 > guide max 0.56.
11. Physical comedy timing on a vehicle: up 3 f, hang 22 f, fall 4 f (f1231-1258) — a "hold at the apex" gag beat.
12. Camera crane from MCU-through-window to high aerial within one take (f1141-1186, ~45 f ease-out, ~5× scale change).
13. Set "drawn" cues here are almost only: flat painted cloud cards with wobbly cartoon outlines/holes, painted road crack decals (wobbly 3-4 px dark lines), stylised grass tufts, painted bark stripes on the stump. No ink outlines on any set edge in 360 frames.

## Open [uncertain] items
- Whether the grey patch on the sheriff's head (S2) is a bandage or hat shadow.
- Marquee sign bulb twinkle (not resolvable at 540).
- Exact sign-weight step frames (±2 f) in S4.
- Thin vertical orange lines at f1306 (x≈0.48 W and 0.84 W @540) — likely edges of the 2D head card / hat seen during the eye push [uncertain]; render artefact kept in the final.
- Elbow angle of the sheriff's arms on the wheel (S4).
- All SFX/music statements are picture-only.
- rea-video shot agreement not possible (package missing).
