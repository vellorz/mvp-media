# Frame log v3 — #24 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views) — frames 1072-1428

- Range: f1072-f1428 (357 frames, t 35.70-47.57 s). **All 357 frames viewed** (every frame on the every-frame sheets; fast stretches also opened as single frames / strips, list below).
- Sheets opened (in order): sheet_f1033-1056 (context), f1057-1080, f1081-1104, f1105-1128, f1129-1152, f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464 (context). 18 sheets.
- Strips (rea-video tiles, every frame): /root/work/zoom/24_aD73kaL_PtY_tiles_1119.jpg (f1119-1125), _tiles_1204.jpg (f1204-1210), _tiles_1366.jpg (f1366-1372).
- Own every-frame montages (PIL, from f/ and frames-1080/): m_1072 (f1072-1087), m_1098 (f1098-1113), m_dephead (deputy head crops f1072-1122), m_depbody (deputy body crops f1080-1122), m_1222 (f1222-1261), m_face1258 (f1258-1295 crops), m_1296 (f1296-1311). Full-res crops: c_dep1095b (f1095), c_sh1135 (f1135), c_1296 (f1296), h1276 (f1276), p1340 (f1340). All in /root/work/zoom/.
- Tools: PIL getpixel / luminance walk scans on frames-1080 (head width, outline run, torso, legs), numpy dark-pixel tracking (car topple f1229-1261), yellow-pixel count (sign glow f1326-1369), camA.csv per-frame speed with the v3.1 threshold (0.05 % W/f) and 4-template ease fit (my own recomputation per segment), metrics.csv (luma/sat/p2/p98), words.tsv for VO times. cv2 phaseCorrelate for parallax (low response, [uncertain]).
- rea-video VIDEO.md: **/root/work/out/24_aD73kaL_PtY/ does not exist** — no VIDEO.md / timeline.md to compare.
- Frame files are named f0001.jpg … (4 digits), e.g. /root/work/24_aD73kaL_PtY/f/f1072.jpg.

## Shot table

| # | first f | last f | dur f / s | in | out | content | complete in range |
|---|---|---|---|---|---|---|---|
| S1 | 1070 | 1122 | 53 f / 1.77 s (in range 1072-1122 = 51 f) | hard cut at 1070 (from fence/lawn-chair shot) | hard cut 1122/1123 | garage: deputy (red cap, teal shirt) on red step beside wrecked cruiser; cruiser "repairs itself" | no (starts 1070) |
| S2 | 1123 | 1206 | 84 f / 2.80 s | hard cut | hard cut 1206/1207 | sheriff driving cruiser on a farm road: side CU in window → crane up to high aerial | yes |
| S3 | 1207 | 1307 (footage to 1300; 1301-1307 = iris blend) | 101 f / 3.37 s (94 f clean) | hard cut | iris through the pupil 1301-1307 | roadside "DON'T HIT THIS TREE" marquee sign + stump; cruiser hits stump, stands on its nose, falls back; crash push into sheriff's eye | yes |
| S4 | 1308 (visible inside pupil from 1301) | 1369 | 62 f / 2.07 s (69 f incl. blend) | iris (pupil) | hard cut 1369/1370 | night storm POV through windshield, "TARGET FIXATION" overhead sign, wiper | yes |
| S5 | 1370 | ≥1428 (continues; next join after 1440) | ≥59 f | hard cut | — | night rain chase cam behind cruiser; lone tree on horizon with lighthouse beam | no |

Joins in range: 4 (hard cut 1123, hard cut 1207, iris 1301-1307, hard cut 1370). Hard-cut ratio here is high (3 of 4); master guide default is dissolve.

Auto join candidates (/root/work/joins/24_aD73kaL_PtY.auto.csv) in or touching the range:
- 1069 len 2 (just before range): confirmed as a hard cut (f1069 lawn, f1070 garage) → S1 starts 1070.
- 1120 len 4: **confirmed join, corrected**: it is a hard cut, first new frame 1123 (tiles_1119: 37.333 s garage, 37.367 s car). No blend frames.
- 1206 len 16: **confirmed join, corrected**: hard cut, first new frame 1207 (tiles_1204: 40.133 s aerial, 40.167 s sign). Length 0, not 16.
- 1305 len 16: **confirmed join, re-typed**: not a dissolve; an iris/push-through in the shape of the sheriff's pupil, POV visible inside the pupil from 1301, pupil-oval fills frame at 1308 (7 blended frames 1301-1307).
- 1369 len 2: confirmed hard cut, first new frame 1370 (tiles_1366: 45.567 s POV, 45.600 s exterior).
- 1413 len 16: **rejected** — no join; a horizon light band brightens (lighthouse-beam FX f1407+), camera keeps moving continuously.
- Missed by the auto list: none. f1103 checked and rejected as a join: the background (ceiling lamp, red door frame) is identical f1102/f1103; only the cruiser model and the deputy pose swap (in-shot state change).

---

## S1 — f1070-1122 garage (range part 1072-1122)

### 0 Shot timing
first 1070 (outside range), last 1122; 53 f / 1.77 s; in = hard cut (1069→1070, no bridge); out = hard cut 1122→1123, no blend, no bridge object (garage deputy → sheriff in window; both "cruiser" scenes, matching subject = the cruiser, not position-matched).

### 1 Camera and tracking
| start_f | end_f | type | size | easing (evidence) | locked / moving | follows |
|---|---|---|---|---|---|---|
| 1071 | 1096 | push-in (slight pan) | scale 1.126, pan -1.03 % W, tilt +0.32 % W | ease-out: speed 0.48 (1071) → 0.20 (1084) → 0.05 (1096) % W/f; template fit ease-out err 0.0007 | whole set moves as one; deputy held right third (head x ≈ 895 px) | no (frames cruiser + deputy) |
| 1097 | 1122 | fixed hold | — | — | ceiling lamp and red door frame at the same px f1097-1122 (m_1098, m_depbody) | — |
Hold frames (eye) 26 (1097-1122), moving 25 (1072-1096). Tracker calls only 1097-1102 still: f1103-1112 spikes (ty 3.93 at 1103, -2.09 at 1107, -1.9 at 1111-1112, inliers 44-130) are the cruiser model swaps, not camera — rejected by eye. Parallax n/a (push only). Lens: normal ~28-35 mm feel, camera at deputy chest height, slight low angle. DOF: deep, back wall slightly soft; no haze. Push-in continues straight through the cut-in (incoming already moving, rule b5).

### 2 Character design — "Deputy" (first seen before range; measured here; label Deputy)
Measured on f1095 full-res (crop 760,650-1080,1500 = c_dep1095b.png):
- Head: round, white fill #FFFAF8 / #FBF8F3, very light warm shade towards chin (#E1D4DD at y 874). H = **166 px** (x 812-978 at y 808) = 15.4 % W (medium-wide). Head top hidden by cap, so head aspect [uncertain]; visible fill below cap band 762-876 = 114 px; cap top y 682 → cap+head 194 px = 1.17 H.
- Outline: dark #1A0A14-#352D2B. Chin 8-10 px (x 870/930, y 870-880) = 5-6 % H [uncertain: collar line touches]; left side 12-13 px contaminated by the raised arm line. [uncertain] overall.
- Cap: baseball cap, white crown with centre seam, red front band #F6ADC0/#D67D8F trim and dark red brim band; worn reversed/turned in 3/4 views (red side shows). Hair: orange-brown tuft at right temple (#FFD7AD-#F2B588 region at x 930, y 900-910 is collar; hair visible in crops right of head).
- Eyes: solid dark ovals, no highlight; ≈16 px tall (y 786-802) = 9.6 % H; spacing ≈ 45 px = 27 % H; eye centre ≈ 81 px above chin. Brows: short dark angled strokes (smug) — eyebrow shape changes with expression. Nose: none. Mouth: dark shape with white teeth band (grin), simple arc smile, closed ^^ eyes in happy face.
- Ears: none. Neck: none (head sits on collar).
- Torso: bean, teal #26BA9E / #27B59F, darker teal #1F8975 folds, dark outline, white round buttons (4) down the front, chest pocket with blue pens, pale yellow placket stripe; torso height neck 880 → hem 1042 = **162 px = 0.98 H**; width ≈ 130 px = 0.78 H; rounded bottom.
- Arms: one dark line per arm ≈ 11-12 px (6.6-7.2 % H); right arm akimbo with bend (elbow ≈ 95° [eye]), raised arm a curved noodle over the head onto the car roof → class **curved noodle**. Hands: dark round mittens ≈ 20 px ≈ 12 % H [eye]. No fingers seen (thumb-like nub at f1115-1122 [uncertain]).
- Legs: two straight dark lines 11-12 px wide (x 899-910 at y 1080; 902-913 at y 1160), no visible knee → **rigid card**; hem 1046 → sole ≈ 1240 = **≈ 194 px = 1.17 H**. Feet: small dark rounded ends ≈ 0.12-0.15 H [eye].
- Total height: cap top → sole 558 px = 3.36 H (with cap); estimated without cap ≈ 3.1 H [uncertain].
- Clothing: flat colour blocks + one dark-teal fold/grease-smudge set, buttons, pocket, pens (small detail props). Shading: near-flat with soft warm/cool gradient on the head, slight darker teal on the shaded side — not cel bands.
- In the 3D set: flat card facing camera, turns by drawing swap (3/4 drawing f1072-1083 and f1103-1109, front drawing f1084-1102 and f1110-1122); stands on a true-3D red step stool; contact with step but no clear cast shadow [uncertain]; takes the garage's warm-grey tint lightly. Costume cue: red/white cap + teal mechanic shirt.

### 3 Action table (Deputy)
| class | start_f | end_f | antic | travel | over | settle | type | parts | joint angles | s/s | smear | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| turn | 1084 | 1084 | 0 | 1 | 0 | 0 | snap | head + torso drawing 3/4→front (whole drawing swap) | — | none | none | on VO "his" (f1084) |
| reach/grab | 1084 | 1088 | 0 | 4 | 0 | 0 | redraw | left upper arm + forearm (one curved line) rises to the car roof; legs, torso rigid | elbow n/a (curve) | none | none | arm draws up over 1085-1087 |
| other (lean on car) | 1103 | 1103 | 0 | 1 | 0 | 2 [uncertain] | snap | whole body leans left over the hood, torso tilt ≈ 20° [eye], head to 3/4 | torso 20° | none | none | same frame as cruiser swap 1; small drift 1104-1106 |
| stand-up (back upright) | 1110 | 1111 | 0 | 2 | 0 | 0 | snap (1 in-between f1110) | torso upright, head front | torso ≈ 0-5° | none | none | f1110 is the in-between |
| talk-gesture (hand to chin / thumb) | 1112 | 1116 | 0 | 4 | 0 | 0 | redraw | right forearm + hand rise to chin; legs rigid | elbow ≈ 45-60° [eye] | none | none | then hold |
Holds (6+ f, body unchanged): 1072-1083 (12 f; face constant smug, camera pushing), 1088-1102 (15 f; face swaps + blink inside), 1103-1109 (7 f; tiny drift [uncertain]), 1116-1122 (7 f; happy face).
No locomotion. No squash/stretch, no smear. Secondary motion: none (cap rigid).

### 4 Face log (Deputy)
1072 smug half-lid smirk (3/4, continuing from 1070) · 1084 neutral smirk (front) · 1085-1086 eyes closed (2 f blink / smug close) · 1087 open-eye smile · 1088 smug grin, teeth, angled brows · 1092-1093 eyes closed (2 f blink) · 1094 smug grin · 1103 smug grin (3/4) · 1110 smile (front, in-between) · 1111 happy ^^ closed-eye smile (held to 1122). Swaps: 9 in 51 f (5.3 /s). Blinks 2 f (1085-1086, 1092-1093). Lip-sync: none (narrator). Eye direction: to camera throughout.

### 5 Asset physics
| object | class | start | end | easing | overshoot | bounces | rot/f | s/s | blur | twos | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cruiser self-repair (state swaps) | other: stepped state swap (closest closed class: scale pop, no scale) | 1103 | 1112 | snap steps | no | 0 | — | none | no | n/a | swaps on 1103 (less crumpled body), 1105 (front + grille fixed, white paint), 1108 (windshield fixed), 1111-1112 (lightbar); steps 2, 3, 3 f apart, on VO "fixed," (f1102) |
| lightbar | rigid rotate + translate (drop-in) | 1111 | 1112 | snap | no | 0 | ≈ 30°/f [eye] | none | no | ones | enters tilted from upper left at 1111, seated 1112 |
| step stool, car | static | | | | | | | | | | |

### 6 Graphic style
True 3D set: garage with cinder-block back wall (light grout lines, mottled), red painted door frame, dark ceiling beams (#2E282C/#3E383C), fluorescent ceiling lamps (bloom), pegboard with tools, "SAFE…" blue sign, dark green dado, greige concrete floor #826D68/#89746F with soft reflections. Set-edge ink: none seen on walls/floor; masonry joints painted, not inked. Palette: #3E383C, #826D68, #9A928F, #EADFE3 (car), #27B59F (deputy). Lighting: top fluorescent key, soft AO under car, slight vignette (top beams dark). Grade f1096: luma 0.459, sat 0.197, p2 0.129, p98 0.933. Depth: FG step stool/car, MG deputy, BG wall (3 layers). Props ≈ 10. In-world lettering: "SAFE…" sign (sans, cut off). FX: none besides swaps. Gloss: car paint and floor sheen. Vignette: light.

### 7 Captions (hard swaps, white heavy sans, black outline, 1-3 words, centred ≈ 71.7 % H)
| on | off | text | dwell | VO word t → f | offset f |
|---|---|---|---|---|---|
| ≤1072 | 1083 | second | ≥12 | 35.70 → 1072 | 0 |
| 1084 | 1087 | his | 4 | 36.10 → 1084 | 0 |
| 1088 | 1099 | cruiser's | 12 | 36.20 → 1087 | +1 |
| 1100 | 1112 | fixed, | 13 | 36.70 → 1102 | -2 |
| 1113 | 1116 | the | 4 | 37.10 → 1114 | -1 |
| 1117 | 1125 | sheriff | 9 (spans the cut) | 37.20 → 1117 | 0 |
Entry/exit: hard swap, no pop/scale.

### 8 Picture events for sound [picture only]
1084 deputy turn/pose snap; 1103 first repair swap (clunk); 1105 second; 1108 windshield fixed (glass "ting"); 1111-1112 lightbar drops in (clank).

### 9 Visual-change log
camera: 1071 push (pre-range start 1070), 1096 push ends; pose: 1084, 1085-1088, 1103, 1110, 1111, 1112-1116; face: 1084, 1085, 1087, 1088, 1092, 1094, 1103, 1110, 1111; prop: 1103, 1105, 1108, 1111, 1112; text: 1084, 1088, 1100, 1113, 1117. Counts: camera 2, pose 6, face 9, prop 5, text 5. Longest run with only the caption changing: 1116-1122 (7 f; camera still, body and face held).

### Vocabulary (S1)
T/LM: see section 7 (hard swap, single line, white fill, black outline; not re-measured). C: warm-grey interior, teal + red accents, low sat 0.197. S: round/bean characters, dark monoline; set uninked. CL: deputy on right third, cruiser left-centre diagonal, caption band clear. DL: overhead fluorescent key, bloom on lamps, AO under car, floor sheen, mild vignette, no DOF blur. CM: ease-out push-in then fixed. MD: snap pose changes 1-2 f, stepped prop swaps 2-3 f apart, no s/s. CH: see sheet. IA: true 3D props, flat 2D character card. AV: swaps on "fixed,". EXTRA: magic-repair gag done by model swaps, not animation.

---

## S2 — f1123-1206 sheriff drives out

### 0 Shot timing
1123-1206, 84 f / 2.80 s. In: hard cut. Out: hard cut 1206→1207 (aerial car → roadside sign; the sign seen tiny at top-left of the aerial from f1181 becomes the hero of S3 — a content bridge, not position-matched).

### 1 Camera and tracking
| start_f | end_f | type | size | easing (evidence) | locked/moving | follows |
|---|---|---|---|---|---|---|
| 1124 | 1140 | object-follow truck (car-mount) with vertical bob | scale 0.972, pan -2.20 % W, tilt -1.12 % W | linear (fit err 0.0027); speed 0.37/0.35/0.50; ty alternates -0.48…+0.59…-0.52 % W with ≈ 10-12 f period = simulated road bob | sheriff head locked at ≈ x 700, y 870 px; road and field slide | sheriff (in window) |
| 1141 | 1189 | crane up + pull-out (compound) | scale 0.086 (≈ 11.6× out), pan +4.11 % W, tilt 62.3 % W | template fit linear (err 0.003) but speed peaks early: 1.11 (1141) → 4.63 (1149) → 2.8-3.0 plateau (1165-1181) → 1.41 (1188); peak p = 0.16 → early-peak / ease-out shape | car held centre, shrinking from full-frame side view to a top-down toy; horizon falls | cruiser |
| 1193 | 1206 | pan/truck following car | pan -6.49 % W, scale 1.002 | linear (0.44-0.48 % W every frame) | car held centre | cruiser |
Holds: 0 frames (no frame under 0.05). Moving 84/84. Parallax: strong in the crane (near grass vs far field vs sky card); phaseCorrelate on bands gave low response (r 0.12-0.35) → ratio [uncertain]. Sky/cloud card moves least (backdrop). Lens: wide 24 mm feel at the side CU (window frame distortion), high aerial at end; no DOF blur; light warm haze on the far field.

### 2 Characters — "Sheriff" (first seen f1123)
Measured f1135 full-res (crop c_sh1135.png):
- Head round, white fill #FBF2F5/#FFFCFE with a **cool lavender shade band on the lower right (#CDCBE3-#D2CEE5)** and a **thin warm gold rim line (#C6A673-#C59D7A, ≈ 3-6 px) inside the outline at the lower right** (x 660-760, y 940-952; also clear in the CU f1296). H = **246 px** (x 576-822, y 908) = 22.8 % W.
- Outline dark plum #2D212B-#30262F, **≈ 8 px** (top and bottom runs at x 604) = 3.3 % H.
- Hat: brown campaign/ranger hat #644B44 family with darker band, gold aviator sunglasses #D6B16A resting on the brim, small grey hat pin; hat crown bigger than head width. Grey/white hair swept at the right temple (grey patch #888380).
- Eyes: dark half-lid ovals under one heavy flat brow line (stern) — at f1291+ round wide eyes. Mustache: brown #6B4A33 with dark horizontal hatching stripes and a dark outline (textured!). Nose none, mouth hidden by mustache. Ears: one small dark-outlined round ear at left in 3/4 (f1135 crop x≈380).
- Body: khaki/olive shirt with gold star badge and name tag (visible at collar); arms hidden in S2/S3 (in car); in S4 POV the arms are two dark plum curved lines (#24-#2A dark) from the lower frame corners to the wheel → **curved noodle**, ≈ 40-50 px thick at that close distance [uncertain].
- Torso / legs / total height: n/a (inside the car, never seen).
- Shading: soft gradient + rim (new vs "flat"). Sits in the 3D car as a flat card facing camera; occluded by the window frame (true depth sorting); takes warm daylight tint.

### 3 Action table
Sheriff: body hold 1123-1206 (84 f), head locked in the window, no pose change; face constant stern half-lid [from sheets 1123-1160]. Visible in the aerial as a tiny figure.

### 4 Face log
1123 stern half-lid (held all shot). Blinks none. Lip-sync none.

### 5 Asset physics
| object | class | start | end | easing | note |
|---|---|---|---|---|---|
| cruiser | drive/ride | 1123 | 1206 | linear | locked to camera; wheels roll; body has no own bob separate from camera [eye] |
| road dashes / grass | rigid translate (slide) | 1123 | 1206 | linear | slide right-to-left under the car |
| marquee sign "DON'T HIT THIS TREE" | static prop | 1181 | 1206 | — | appears top-left as tiny red marquee arrow, set-up for S3 |

### 6 Graphic style
True 3D: road (asphalt #5D4E51 with painted dark crack lines), double yellow line, white edge line, green verge grass #84A725 (blade strands), ploughed field stripes #D6B16A, fence posts + wire, sky gradient #7593C5→#ABB5D8 with **flat painted cloud cards** (soft-edged, cotton shapes with holes). Cruiser glossy white/green (#EADFE3 / green), "SHERIFF" lettering, roof number "12". Set-edge ink: none; cracks on road are painted dark lines (3-5 px). Palette: #7593C5, #D6B16A, #84A725, #5D4E51, #EADFE3. Light: warm sun from upper right, car casts soft long shadow, specular on paint/windows, bloom on lightbar. Grade f1165: luma 0.533, sat 0.29, p2 0.122, p98 0.949. Depth layers: car / verge / field / sky (4). Props ≈ 6. Lettering: "SHERIFF" (car decal, serif-ish caps), "12". FX: none.

### 7 Captions
| on | off | text | dwell | VO → f | offset |
|---|---|---|---|---|---|
| 1117 | 1125 | sheriff | 9 | 1117 | 0 |
| 1126 | 1135 | drives | 10 | 37.50 → 1126 | 0 |
| 1136 | 1143 | back | 8 | 37.90 → 1138 | -2 |
| 1144 | 1152 | out to | 9 | 38.10 → 1144 | 0 |
| 1153 | 1162 | enjoy | 10 | 38.40 → 1153 | 0 |
| 1163 | 1168 | his | 6 | 38.80 → 1165 | -2 |
| 1169 | 1180 | nice | 12 | 39.00 → 1171 | -2 |
| 1181 | 1189 | empty | 9 | 39.40 → 1183 | -2 |
| 1190 | 1201 | road | 12 | 39.70 → 1192 | -2 |
| 1202 | 1207 | and | 6 (spans cut) | 40.20 → 1207 | -5 |

### 8 Sound picture events
1123 cut to driving (engine ambience starts) [picture only]; 1141-1189 crane rise (whoosh/air) [picture only].

### 9 Visual-change log
camera: 1124 start, 1141 change (crane), 1190 change (pan); pose 0; face 0; prop/FX: 1181 sign enters; text: 1126, 1136, 1144, 1153, 1163, 1169, 1181, 1190, 1202. Counts: camera 3, pose 0, face 0, prop 1, text 9. Longest run with only the caption changing: none — camera never stops (0 still frames).

### Vocabulary (S2)
C: day farm palette (blue sky, ochre field, lime verge, purple-grey road). S: hard 3D shapes, painted cracks, cloud cards. CL: car centred, horizon high, leading lines (road stripes) diagonal. DL: warm sun, long contact shadows, specular car paint, slight far haze, no DOF. CM: car-mount follow with bob → crane/pull-out to aerial (11.6× out in 49 f) → follow pan. MD: no character motion; all life from camera. CH: sheriff design (above). IA: 3D vehicle, flat character card. AV: crane to aerial on "nice empty road". EXTRA: set-up of the S3 sign inside the aerial.

---

## S3 — f1207-1307 crash at the stump (crash push into the eye)

### 0 Shot timing
1207-1307, 101 f / 3.37 s (94 f footage + 7 f iris). In: hard cut (no blend; S2 aerial → S3 low side view). Out: iris through the pupil, first blended frame 1301 (POV visible inside the black pupil), pupil-oval mask expands 1303-1307 (oval ≈ 150 px wide at 1303 [540 view ×2], ≈ 300 at 1305, ≈ 540+ at 1307), full frame 1308. Length 7 f. Bridge object: the pupil (black oval) becomes the window into the windshield POV.

### 1 Camera and tracking
| start_f | end_f | type | size | easing (evidence) | locked/moving | follows |
|---|---|---|---|---|---|---|
| 1208 | 1216 | push-in (settle after cut) | scale 1.153, pan +1.74, tilt -2.16 % W | ease-out: 2.52 → 0.46 → 0.04 % W/f | sign/stump left third | — |
| 1217 | 1228 | fixed hold | — | speed 0.01-0.11 (1218-1221 ≤ 0.11 micro-drift) | sign, stump, road static; car enters | — |
| 1229 | 1240 | shake (impact jolt) | tilt -1.4 % W down over 1229-1232 then back +1.3 over 1233-1240; scale 1.010 | snap down (0.29, 0.61, 0.59 % W/f) then eased return | everything | — |
| 1241 | 1258 | creep push (sub-threshold) | scale 1.013 | linear 0.03-0.06 % W/f (invisible) | — | — |
| 1259 | 1267 | shake (landing jolt) | tilt -0.85 % W then back +0.67; scale 1.009 | snap then ease | — | — |
| 1268 | 1307 | crash push-in + pan left + tilt | tracker scale 28× by 1300 (186× incl. iris) [uncertain: 34-64 inliers when the flat face fills frame]; by eye head fill 76 px (f1276) → ≈ 810 px (f1296) = 10.7× in 20 f; pan -38 % W, tilt -12 % W | **ease-in** (fit err 0.0003): 0.13 (1268) → 5.77 (1287) → 16.3 (1307) % W/f | aims at the sheriff's (viewer-right) eye; head held lower-left, then the pupil centred | sheriff's eye |
Hold frames 24 (tracker < 0.05: 1216-1217, 1222-1228, 1241-1257 minus 2), moving 77. Parallax n/a (push/shake). Lens normal 35 mm feel, eye-level low; DOF deep; soft warm haze on field.

### 2 Characters
Sheriff: same as S2. Post-crash: hat knocked askew to his right, head tilted. Tiny sheriff seen in the car 1227-1231 (H ≈ 30 px).

### 3 Action table
| char | class | start | end | type | note |
|---|---|---|---|---|---|
| Sheriff | react (body) — hat askew | 1258 | 1258 | snap | appears post-landing already askew; body otherwise hidden |
Holds: Sheriff 1258-1300 (43 f; face swap at 1291 inside, dazed stars FX).

### 4 Face log
1258 dazed half-lid, one brow raised (hat askew) · 1291 snap to **wide round eyes (shock)** on VO "happening?" (43.00 s → f1291, offset 0) · held to the iris. No blinks, no lip-sync.

### 5 Asset physics
| object | class | start | end | easing | over | bounces | rot/f | s/s | blur | note |
|---|---|---|---|---|---|---|---|---|---|---|
| cruiser drive-in | drive/ride | 1223 | 1228 | ease-out [eye] | no | 0 | — | none | wheel blur | enters at right edge 1223-1224; front x ≈ 880 (1225) → 740 → 600 → 420 (1228) px = 140-180 px/f, then ≈ 0 (1228-1231, stopped against stump) |
| cruiser pitch-up on the stump | rigid rotate | 1231 | 1235 | ease-out | small (rocks back) | 0 | ≈ 22°/f (5° 1231, 35° 1232, 70° 1233, 85° 1234, 90° 1235 [eye]); top y 774 → 520 → 381 → 326 → 327 px | none | no | measured topmost underbody px |
| cruiser balanced on nose | wobble/spring | 1235 | 1254 | damped sway | — | — | — | none | no | right extent x 681 (1235) → 614 (1240) → 653 (1246) → 628 (1252); top y sags 327 → 349 (1239) → 343; period ≈ 12 f |
| cruiser topples back | fall (rotation) | 1254 | 1258 | accelerating | — | 1 (lands 1258, rocks 1259-1262) | ≈ 13°, 20°, 30°, 22°/f [eye] | none | no | top-y samples (1253,344)(1254,341)(1255,368)(1256,489)(1257,613); quadratic fit g ≈ 44,700 px/s² = 23.3 screen-heights/s², R² 0.993 (top point of a toppling body, not free fall) |
| wheels | rotate (spin) | 1235 | 1285 | linear | — | — | fast | — | yes (rear wheel blur 1263-1285) | spinning wheels in the air and after landing |
| dust | particle burst / stream | 1235 | ≈1272 | ease-out | — | — | — | — | soft | tan puffs at the stump while upright, big cloud on landing 1258-1270 drifting left |
| hood steam | stream/flow | ≈1275 | 1290 | — | — | — | — | — | soft | white wisp from crumpled hood |
| dazed stars | loop cycle (orbit) | ≤1276 | 1290 | — | — | — | — | — | — | tiny dark/gold star icons circling the hat [start ±3 f uncertain] |
| pupil iris | other: shaped iris mask | 1301 | 1307 | ease-in | — | — | — | — | — | see join |

### 6 Graphic style
True 3D roadside: "DON'T HIT THIS TREE" red marquee arrow sign with bulb lights (glossy red #DAB3C8 highlights, white bulbs), wooden tree stump (painted bark stripes), red + green bins, fence, verge grass, ochre field #B29365, road #6D5D5D with hand-drawn dark crack line, double yellow line in FG, sky #7391C5 with flat cloud cards. Set ink: none on 3D; crack lines painted. Palette: #7391C5, #B29365, #84A725, #6D5D5D, red #E0303A [eye]. Lighting: warm side sun, car shadows, specular on cruiser. Grade f1240: luma 0.533, sat 0.355, p2 0.216, p98 0.941; f1290: luma 0.634 (CU face). Layers: road FG / stump+sign+car MG / field / sky (4). Props ≈ 8. Lettering: marquee "DON'T HIT THIS TREE" (hand-lettered red on cream, stacked), car "SHERIFF". FX: dust (painted soft particles), steam, stars (flat 2D). Close-up face shows 2D drawing scaled hugely: outline and rim line stay crisp at 810 px head (vector-like).

### 7 Captions
| on | off | text | dwell | VO → f | offset |
|---|---|---|---|---|---|
| 1202 | 1207 | and | 6 | 1207 | -5 |
| 1208 | 1218 | plows (VO "plow") | 11 | 40.30 → 1210 | -2 |
| 1219 | 1234 | straight | 16 | 40.60 → 1219 | 0 |
| 1235 | 1256 | into the stump. | 22 | 41.20 → 1237 | -2 |
| 1257 | 1268 | So | 12 | 42.00 → 1261 | -4 |
| 1269 | 1284 | how does this | 16 | 42.30 → 1270 | -1 |
| 1285 | 1290 | keep | 6 | 42.80 → 1285 | 0 |
| 1291 | 1306 | happening? | 16 (spans iris) | 43.00 → 1291 | 0 |

### 8 Sound picture events [picture only]
1223 car whooshes in; 1229-1231 impact on stump (crunch) + camera jolt; 1232-1235 car flips up (screech/creak); 1235-1254 wheels spinning, dust; 1254-1258 topple, **1258 landing thud** + camera jolt 1259; 1275 steam hiss; 1276-1290 dazed stars twinkle; 1268-1307 accelerating crash-push whoosh; 1301-1307 iris into the pupil.

### 9 Visual-change log
camera: 1208 (settle), 1217 hold, 1229 jolt, 1241 creep, 1259 jolt, 1268 crash push; pose: 1258 (askew); face: 1258, 1291; prop/FX: 1223 car in, 1231 impact, 1235 vertical, 1254 topple, 1258 land, 1275 steam, 1276 stars, 1301 iris; text: 1208, 1219, 1235, 1257, 1269, 1285, 1291. Counts: camera 6, pose 1, face 2, prop/FX 8, text 7. Longest run with only the caption changing: 1217-1222 (6 f, hold before the car enters).

### Vocabulary (S3)
C: saturated day palette, red sign accent. CL: sign + stump left third, car enters from right (look-room left), road lines lead. DL: warm sun, specular. CM: settle → hold → impact jolts → 40 f ease-in crash push into the eye (≈ 10× head growth in 20 f, ends inside the pupil). MD: vehicle physics with ease-out rise, damped sway, accelerating fall, 1 landing bounce. CH: dazed + shock faces. IA: hand-lettered marquee sign. AV: shock face exactly on "happening?"; impact on "straight"/"into". EXTRA: the hero object of the next shot is visible small in the previous aerial.

---

## S4 — f1308-1369 POV "TARGET FIXATION"

### 0 Shot timing
1308-1369 (62 f / 2.07 s; visible inside the pupil from 1301 → 69 f). In: pupil iris 1301-1307. Out: hard cut 1369→1370 (POV road → exterior chase; same road and lane lines continue = content match).

### 1 Camera
| start | end | type | size | easing | locked | follows |
|---|---|---|---|---|---|---|
| 1309 | 1321 | push-in (settle after iris) | scale 1.043, tilt -1.07 % W | ease-out (0.20 → 0.19 → 0.07) | dashboard/wheel locked to camera (car interior), world beyond moves | — |
| 1322 | 1351 | push-in + tilt (forward dolly toward sign) | scale 1.129, pan -1.64, tilt +6.30 % W | linear (fit err 0.0004; 0.13 → 0.33 → 0.43) | interior + world zoom together (tracker on whole frame) | sign |
| 1352 | 1369 | push-in | scale 1.036, tilt -1.18 | ease-in-out | — | sign |
Holds 1 frame (1369), moving 61. Sign in frame: glow bbox top y 316 px (1336) → 158 px (1364); it grows and rises → reads as driving toward it. Parallax: interior (wheel, dash) vs road/sign: [uncertain] (tracker mixes layers). Lens: wide 24 mm interior POV. DOF: interior sharp; heavy rain haze on the road far end (bright fog #DCDFE8 at horizon). 

### 2 Characters
Sheriff's arms only (POV): two dark plum curved noodle lines from the bottom corners to the wheel, static (hold 1308-1369, 62 f). No face.

### 3/4 Actions / face
Hold of arms 1308-1369. No faces.

### 5 Asset physics
| object | class | start | end | easing | rot/f | note |
|---|---|---|---|---|---|---|
| wiper (left blade, one sweep) | swing | 1314 | 1329 | ease-in-out [eye] | ≈ 20°/f mid-sweep | up from bottom-right 1315 → vertical-left 1319-1322 → back down 1323-1328, gone 1329; one cycle 15 f; only one sweep in the shot |
| rain | stream/flow (particles) | 1308 | 1369 | linear | — | white streaks + droplets, continuous, on ones |
| sign "TARGET" glow | other: in-world text light-up | 1336 | 1347 | ease-in ramp | — | warm yellow lit-letter pixel count 5 (1336) → 168 (1344) → 363 (1347); VO "target" 44.40 s = f1333 → glow starts +3 f |
| sign "FIXATION" glow | same | 1348 | 1363 | ease-in | — | second line lights at 1348 = VO "fixation" 44.90 s = f1348 (0 f); both lines full glow 1353-1363 (count 752 → 9,798), dims 1364-1369 as the sign leaves frame top |

### 6 Graphic style
True 3D night storm: dark car interior #161719/#1A191E, dashboard gauges lit (orange needles, blue "D" display), steering wheel, A-pillars; through the glass: rain, wet road with yellow + white lines, overhead gantry sign green #2E5A3C [eye] with white border and white highway-sans letters (Highway Gothic class), lamp post with a bright pool. Palette: #4B5465, #6C7487, #DCDFE8, #161719, sign lit #C7C690. Lighting: cool blue-grey storm, headlight pool, emissive sign letters with bloom. Grade f1340: luma 0.266, sat 0.216, p2 0.075, p98 0.702 (dark-scene rule m.4: below the day band, face rule n/a). Layers: interior / road+rain / sign / sky (4). Lettering: "TARGET FIXATION" — the narration's term is placed as an in-world road sign that lights word by word with the VO. FX: rain streaks (3D/2D particles), sign glow bloom.

### 7 Captions
| on | off | text | dwell | VO → f | offset |
|---|---|---|---|---|---|
| 1291 | 1306 | happening? | 16 | 1291 | 0 |
| 1307 | 1315 | Well, | 9 | 43.60 → 1309 | -2 |
| 1316 | 1323 | it's | 8 | 43.90 → 1318 | -2 |
| 1324 | 1331 | called | 8 | 44.10 → 1324 | 0 |
| 1332 | 1345 | target | 14 | 44.40 → 1333 | -1 |
| 1346 | 1364 | fixation | 19 | 44.90 → 1348 | -2 |
| 1365 | 1373 | after | 9 (spans cut) | 45.60 → 1369 | -4 |
Caption sits over the dark dashboard between the gauges; still at the standard band.

### 8 Sound picture events [picture only]
1308 storm/rain ambience and engine interior start (scene flips day → night); 1314-1329 wiper swish (one); 1336 and 1348 sign letters light (hum/zap); 1353 full glow.

### 9 Visual-change log
camera: 1309, 1322, 1352; pose 0; face 0; prop/FX: 1314 wiper, 1329 wiper gone, 1336 TARGET glow, 1348 FIXATION, 1353 full glow, 1364 dim; text: 1307, 1316, 1324, 1332, 1346, 1365. Counts: camera 3, pose 0, face 0, FX 6, text 6. Longest run with only the caption changing: none (camera always moving; rain constant).

### Vocabulary (S4)
C: palette flip warm day → cool night storm across the iris (rule a15). DL: emissive sign + bloom, fog, no character light. CM: forward dolly POV. LM: in-world word light-up synced to VO (0 to +3 f). IA: highway sign as concept card. AV: word glow on the spoken term.

---

## S5 — f1370-1428 (continues) chase cam in the rain

### 0 Shot timing
1370 → beyond 1428 (≥ 59 f in range; camstats next boundary 1473 [auto]). In: hard cut.

### 1 Camera
| start | end | type | size | easing | locked | follows |
|---|---|---|---|---|---|---|
| 1371 | 1410 | crane up + pull-out (rise behind car) | scale 0.665, pan +11.6 % W, tilt +49.3 % W | linear (fit err 0.009; speed 0.60 → 2.05 → 0.86, noisy from rain) | cruiser held centre-low, shrinking (rear width ≈ 330 px at 1370 → ≈ 110 px at 1428 [eye from sheets]) | cruiser |
| 1411 | 1428 | continued rise / slight push | tracker scale 1.062, tilt +6.5 % W | ease-in | [uncertain: f1425-1428 jumps coincide with the light-beam flare] | cruiser + tree |
Holds 0. Parallax: sky-cloud layer 0.02 px/f vs road ≈ 7 px/f in 1372-1390 (phaseCorrelate, r 0.21-0.23) → sky behaves as a far backdrop [uncertain ratio]. Lens normal → high; haze heavy toward horizon; DOF: road FG slightly soft [eye].

### 2/3/4 Characters
None visible (sheriff inside the car, not readable).

### 5 Asset physics
| object | class | start | end | note |
|---|---|---|---|---|
| cruiser | drive/ride | 1370 | ≥1428 | linear, held in frame; red taillights with bloom + long red reflection streaks on the wet road |
| rain | stream/flow | 1370 | ≥1428 | continuous |
| lone tree "lighthouse" beam | other: light sweep (rotating beam FX) | 1407 | ≥1440 | horizon light band appears 1407, brightens; beams sweep/flare from 1425 (side beams 1427-1434) — lighthouse gag before the VO word "lighthouse" (48.30 s = f1450) |

### 6 Graphic style
3D night road, dark sky #393C4B with **flat painted cloud shapes** (dark blobs with soft edges), green verges, fence, wet asphalt #414048 with red reflection #833A57/#44202C. Palette: #393C4B, #414048, #833A57, #44202C, #3B2F39. Grade f1400: luma 0.28, sat 0.252, p2 0.149, p98 0.525; f1428 luma 0.336, p98 0.761. Layers: road FG / car / verge+fence / tree+horizon / sky (5). FX: bloom on taillights and beam, rain.

### 7 Captions
| on | off | text | dwell | VO → f | offset |
|---|---|---|---|---|---|
| 1365 | 1373 | after | 9 | 1369 | -4 |
| 1374 | 1389 | miles | 16 | 45.80 → 1375 | -1 |
| 1390 | 1393 | of | 4 | 46.30 → 1390 | 0 |
| 1394 | 1409 | nothing, | 16 | 46.50 → 1396 | -2 |
| 1410 | 1416 | that | 7 | 47.10 → 1414 | -4 |
| 1417 | 1426 | tree | 10 | 47.30 → 1420 | -3 |
| 1427 | 1438 (beyond range) | sticks | 12 | 47.60 → 1429 | -2 |

### 8 Sound picture events [picture only]
1370 cut to exterior storm (rain ambience, tyre hiss); 1407 horizon glow appears; 1425 beam flare/sweep.

### 9 Visual-change log
camera: 1371, 1411; FX: 1407, 1425; text: 1374, 1390, 1394, 1410, 1417, 1427. Counts: camera 2, pose 0, face 0, FX 2, text 6.

### Vocabulary (S5)
C: cool storm with one warm emitter (tree beam) + red taillights (complementary accent). CM: rising chase crane. DL: bloom, wet reflections, fog. AV: beam begins before the "lighthouse" line. EXTRA: punchline object (tree) placed dead-centre on the vanishing point.

---

## Character design sheets (summary)
| label | first f | measure f | H px | outline | torso H | legs H | total H | arms | legs | eyes | palette |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Deputy | <1072 | 1095 | 166 | 8-10 px chin [uncertain] | 0.98 (h) × 0.78 (w) | 1.17 | 3.36 with cap (≈3.1 without [unc.]) | curved noodle, 11-12 px (6.6-7.2 % H), mittens ≈12 % H | rigid card, 11-12 px | 9.6 % H tall, spacing 27 % H | head #FFFAF8, outline #1A0A14, shirt #26BA9E, legs dark #2F2E2C |
| Sheriff | 1123 | 1135 | 246 | ≈ 8 px (3.3 % H) | n/a | n/a | n/a | curved noodle (POV) | n/a | half-lid ovals; wide ovals at 1291 | head #FBF2F5 + lavender shade #CDCBE3 + gold rim #C6A673, outline #2D212B, hat #644B44, glasses #D6B16A, mustache #6B4A33 |

## Counts summary (range 1072-1428)
- Shots 5 (S1 partial, S5 partial), joins 4 (3 hard cuts, 1 pupil iris 7 f), camera moves 14 (11 moves + 2 shakes + 1 sub-threshold creep; fixed holds not counted), characters 2, actions 6, assets 21, caption events 34 (in range incl. the carried "second"), sound-picture events 25.
- Hold share by shot (camera): S1 0.51 (eye), S2 0, S3 0.24, S4 0.02, S5 0.
- Face swaps: Deputy 9 in 51 f; Sheriff 2 in 43 f (+1 hold whole S2).

## NEW vs master guide (with evidence)
1. **Character heads are not flat**: Sheriff head has a cool lavender shade band (#CDCBE3) on the lower right and a thin warm gold rim line (#C6A673, 3-6 px) inside the outline (f1135 x 660-760 y 940-952; f1296 CU). Guide c says flat fill.
2. **Pupil iris join**: crash push (40 f ease-in) ends inside the character's pupil; the pupil oval becomes the mask that opens onto the next scene (f1301-1307, 7 f). Guide b lists iris only for telescope/peephole POV and push-through only into glass; m.5 mentions "POV inside the pupil" for #24 without timing — now timed.
3. **Hard cuts dominate here**: 3 of 4 joins are hard cuts (1123, 1207, 1370), all with the incoming camera already moving (1208-1216 settle push; 1124 car-mount; 1371 crane). Guide a4 says ≤ 2 hard cuts per video.
4. **Magic-repair gag by stepped model swaps** 2-3 f apart (1103, 1105, 1108, 1111-1112) on the word "fixed," — not in the guide.
5. **In-world concept sign that lights word by word with the VO** ("TARGET" glow starts +3 f after the word, "FIXATION" at 0 f; f1336/f1348). Guide d says in-world text carries facts; the synced light-up is new.
6. **Impact camera jolts**: two small tilt jolts (≈1.4 % W and ≈0.85 % W down, eased back over 8-12 f) on the stump hit (1229-1240) and the landing (1259-1267). m.5 lists shake only as alternating 6 f on #22.
7. **Car-mount bob**: S2 follow camera bobs vertically ±0.5 % W/f with ≈10-12 f period (1125-1137). Guide says "no handheld".
8. **Crane-out to aerial 11.6× in 49 f** with an early speed peak (f1149) then plateau (S2) — fastest pull-out recorded in this range.
9. Vehicle physics numbers: pitch-up ≈ 22°/f ease-out, balance sway period ≈ 12 f, topple accelerating (fit R² 0.993), 1 landing bounce.
10. Mustache drawn with dark hatching stripes (textured facial hair) — guide m.5 notes textured costumes only.
11. Deputy legs 1.17 H, torso 0.98 H × 0.78 H: inside the m.2 targets (confirms); limbs 6.6-7.2 % H (top of the 5-7 % band).
12. Caption timing here leans early: offsets 0 to -5 f, median -2 f (34 events); guide says 0-3 f before the word — consistent, with 4 events at -4/-5 (1202 "and", 1257 "So", 1365 "after", 1410 "that").

## CLONE SPEC (most codable parameters from this range)
1. join_hard_cut_incoming_motion = camera already moving at the cut; settle push-in ease-out scale 1.15 over 9 f (f1208-1216).
2. crash_push_into_eye = 40 f ease-in, speed 0.13 → 16 % W/f, head 76 → 810 px in 20 f (f1268-1307), pan toward the eye -38 % W.
3. pupil_iris_join = 7 f; POV appears inside the pupil first, oval grows ≈ 2× per 2 f to full frame (f1301-1307).
4. car_mount_follow_bob = vertical ±0.5 % W per frame, period 10-12 f (f1125-1137).
5. crane_out_to_aerial = scale 0.086 over 49 f, tilt 62 % W, speed peak at p≈0.16 then plateau (f1141-1189).
6. impact_jolt = 3-4 f snap down 1-1.5 % W, eased return 8 f (f1229-1240, f1259-1267).
7. vehicle_pitch_up = 90° in 4 f, ease-out, ≈22°/f (f1231-1235); balance sway period 12 f, amplitude ≈ 60 px (f1235-1253); topple 4 f accelerating (f1254-1258); 1 landing bounce.
8. stepped_repair_swaps = 4 state swaps at gaps 2, 3, 3 f on the keyword (f1103-1112).
9. in_world_word_light_up = each word of the concept sign lights 0 to +3 f after its VO word, ramp 10-12 f, bloom (f1336-1363).
10. character_pose_snap = 1 f (turn f1084, lean f1103), one in-between when returning (f1110), arm redraw 4 f (f1084-1088, f1112-1116).
11. face_swap_rate = 9 swaps / 51 f (5.3 /s) when the character "performs"; blinks 2 f (f1085-1086, f1092-1093).
12. shock_face_on_word = swap to wide eyes exactly on the stressed word (f1291 "happening?", 0 f).
13. head_shading = lavender lower-right band + 3-6 px warm rim line inside an 8 px (3.3 % H) plum outline (f1135).
14. deputy_proportions = torso 0.98 H tall × 0.78 H wide, legs 1.17 H, limbs 11-12 px = 6.6-7.2 % H, eyes 9.6 % H tall at 27 % H spacing (f1095).
15. caption_offset = median -2 f (range -5..+1), dwell 4-22 f, 1-3 words, hard swap (34 events).
16. wiper_sweep = 15 f per cycle, ≈20°/f, one sweep only (f1314-1329).
17. grade flip across the iris: day luma 0.53-0.63 / sat 0.29-0.36 → night luma 0.27 / sat 0.22, p98 0.70 (f1290 → f1340).

## Open [uncertain] items
- Deputy head aspect and outline width (cap covers head top; arm line touches left outline).
- Tracker scale for f1268-1307 (34-64 inliers on flat face; eye-measured 10.7× over 1276-1296 used instead).
- Parallax ratios for S2/S5 (phaseCorrelate response 0.12-0.35).
- Start frame of the dazed stars (≤1276, ±3 f).
- Camera f1411-1428 type (beam flare may bias the tracker).
- Deputy foot size and finger/thumb at f1115-1122.
- Exact iris oval sizes (eye from 540 px frames).
- SFX per definitions 9/amendment v3.2: no listening claims; all section 8 items are picture-only.
