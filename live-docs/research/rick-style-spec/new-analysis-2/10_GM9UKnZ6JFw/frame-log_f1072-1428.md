# Frame log 10_GM9UKnZ6JFw "What the Grave Bell Really Meant" (13,909,050 views), frames 1072-1428

- Video: 1080x1920, 30 fps, 1785 f. Range f1072-1428 (t 35.70-47.57 s), 357 frames. **All 357 frames viewed** (every frame on the every-frame sheets, plus single-frame strips through every fast passage).
- Sheets opened, in order: sheet_f1033-1056 (context), f1057-1080, f1081-1104, f1105-1128, f1129-1152, f1153-1176, f1177-1200, f1201-1224, f1225-1248, f1249-1272, f1273-1296, f1297-1320, f1321-1344, f1345-1368, f1369-1392, f1393-1416, f1417-1440, f1441-1464 (context). 18 sheets.
- Single frames and strips opened (full-res frames-1080, crops/montages in /root/work/zoom/10_f1072_*): f1158-1185 (push-through), f1180-1184 at 400 px, joins f1115-1128, f1203-1212, f1235-1248, f1384-1397; faces f1124-1135, f1134-1165, f1140-1163; bell f1136-1159; red-coat man f1176-1205; woman faces f1259-1354; buried head f1244-1339; dig/jump/exit f1334-1369; legs f1349-1366; clods f1336-1347; S4 f1210-1237; S6 face f1403-1428; full frames f1095, f1145, f1349, f1366, f1372 (+ crops); size check f1129, f1190, f1230, f1279, f1420.
- Tools: python PIL/cv2 (frame diff with caption band masked, blend-weight least-squares fit, flood-fill head fill, scan lines, radial outline runs, Laplacian sharpness, k-means palette, template tracking, connected-component clod tracking, quadratic fall fit), camA.csv (tool A camera track; speed and ease template fit per definitions s.5 + amendment v3.1, threshold 0.05 % W/f). rea-video tiles not needed (own every-frame montages from frames-1080 used instead).
- Conventions: shot "pure" span = first frame after the incoming join's last blended frame to the last frame before the outgoing join's first blended frame; blended frames belong to the join. camA sign: tx > 0 = background content moves right in frame (= camera moves left), ty > 0 = content moves down, scale > 1 = push-in.
- VIDEO.md comparison (/root/work/out/10_GM9UKnZ6JFw/video/timeline.md): it has only 11 shots for the whole video; for this range it gives #06 27.2-46.4 s (f817-1393) and #07 46.4-47.8 s (f1393-1435). **I do not agree** except at its 46.4 s boundary (= my J5 dissolve f1386-1395, centre f1390.5). It misses four joins inside its #06 (f1118, f1182, f1205, f1237) and labels the shots "live action", which is wrong (all are 2D characters in rendered 3D sets).

## Shot table

| shot | pure frames | in range | dur pure (f / s) | dur mid-join to mid-join | join in | join out | content |
|---|---|---|---|---|---|---|---|
| S1 | ...-1117 (starts before f1072) | 1072-1117 | 46 f in range | n/a (start outside range) | (before range) | J1 match dissolve f1118-1125 (8 f) | night parlour wall: bell + Morse note, push-in |
| S2 | 1126-1181 | yes | 56 f / 1.87 s | 1121.5-1182 = 60.5 f / 2.02 s | J1 | J2 push-through f1182 (1 f) | day parlour: Holt in coffin rings hand bell, bills pour in, push through window |
| S3 | 1183-1204 | yes | 22 f / 0.73 s | 1182-1207 = 25 f / 0.83 s | J2 | J3 dissolve f1205-1209 (5 f) | garden: queue of ~35 creditors |
| S4 | 1210-1236 | yes | 27 f / 0.90 s | 1207-1240 = 33 f / 1.10 s | J3 | J4 match dissolve f1237-1243 (7 f) | top-down: death certificate signed, $20 bribe |
| S5 | 1244-1385 | yes | 142 f / 4.73 s | 1240-1390.5 = 150.5 f / 5.02 s | J4 | J5 match dissolve f1386-1395 (10 f) | buried head, crane reveal of widow, dig-up, exit |
| S6 | 1396-1428 (continues to ~1435) | partial | 33 f in range | n/a | J5 | (after range; next dissolve starts ~f1435, auto 1432) | night parlour: widow in rocking chair |

Joins in range: 5 (4 dissolves + 1 push-through). Dissolve lengths 8, 5, 7, 10 f (median 7.5 f). 3 of 4 dissolves carry a bridge object.

---
## S1  f1072-1117 (pure; started before range)

**0. Timing.** In range f1072-1117 (46 f, 1.53 s). Join out J1 f1118-1125, 8 f, match dissolve, bridge = wall bell -> hand bell (wall bell centre ~0.35 W, 0.37 H at f1117; hand bell ~0.54 W, 0.41 H at f1124: offset ~0.19 W, not on the same spot). Blend evidence: first ghost of the man's head and dark coffin band on f1118, bell ghost last seen f1125, f1126 clean (montage 10_f1072_j1). Global blend fit wB 0.14 (f1118) ... 0.80 (f1126) is contaminated by motion in both shots.

**1. Camera.** Moving every frame (hold 0, moving 46). Rows:
- f(before)-1080: tail of a tilt/drift (bg down 3.5 % W, right 1.6 % W, scale 1.034), ease-out: speed 0.84 (f1072), 0.41 (f1076), 0.23 (f1080).
- f1081-1117 (continues into the dissolve to f1123): push-in, scale x2.29 (tool A product), tilt 5.6 % W, ease-in-out (template fit err 0.020), peak f1100; steps 0.24 (f1081), 1.01 (f1090), 2.17 (f1099), 1.19 (f1108), 0.20 (f1117). Locked: bell + Morse note stay near the centre axis while wallpaper and the door frame with dot columns expand out; nothing follows a character. The visible start (f1081) is on "Wait" caption, the peak (f1100) on "Practiced?".
- Parallax: n/a (push, no pan >= 8 f). Depth layers 2 (wall plane; door frame/curtain edge nearer). Lens feel: macro/tele on a wall detail, eye level. DOF: whole wall soft (Laplacian var 1-15 on clean patches); haze n/a; volumetric moon shaft crosses lower frame diagonally.

**2. Characters.** none.

**3. Actions.** none (no character). **4. Face log.** none.

**5. Assets.** No moving prop. Floating dust motes [uncertain] (single specks visible on sheet f1105-1116, too small to track).

**6. Graphic style.** Painted wall card in a 3D room: lavender stripe wallpaper with rose motif, bell prop with a dark toon outline ~14 px (scan f1095 y790: x386-399), red/white striped bell cord, pinned note with Morse "●●●▬ = [scrawl]" and a heart doodle, ghost-white handwritten dates "Aug 11 ✓, Jul 28, Jul 21, Jul 14, Jul 7, Jun 30, Jun 23" on the wall (practice log), column of dot-dash marks on the dark door frame. Palette f1095: #261432 32 %, #5753B8 28 %, #7B78D4 20 %, #412D6C 16 %, #DBD8EF 4 %. Grade: luma 0.32, sat 0.53, p2 0.07, p98 0.86. Lighting: cool moonlight key from the window (left), volumetric shaft, no warm emitter in frame. Set-edge lines: none on the wall; prop outline only. FX: none. Vignette: corners dark (night). In-world lettering: handwritten script dates, Morse note.

**7. Captions.** "practiced." (on f1056, off f1073), "Wait." f1074-1084 (11 f; VO 35.80 s = f1075.0; offset -1.0 f), "Practiced?" f1085-1106 (22 f; VO f1085.8; -0.8 f), "Well," f1107-1123 (17 f; VO f1108.6; -1.6 f). Hard swaps, box size identical on f1085/1086/1087 (x343-738, cap top 1322, baseline 1376) = no pop.

**8. Picture events.** none in-shot (static wall); dissolve f1118.

**9. Visual changes.** camera beat change f1081 (push starts); text f1074, f1085, f1107. Longest run with only caption changes: none (camera always moving).

---
## S2  f1126-1181

**0. Timing.** 56 f pure (1.87 s); mid-join 60.5 f (2.02 s). In: J1 (above). Out: J2 push-through, blended frame f1182 only (porch post ghost at ~0.85 W, montage 10_f1072_m1180), 1 f; bridge = the window: camera pushes across the coffin, up and through the window glass (frame bars pass f1176-1181) into the garden. Not in the auto list (added).

**1. Camera.** Hold 4 f (f1146-1149), moving 52.
- f1124-1145 pull-out + pan (bg right 33 % W), bg scale x0.31 (tool A), ease-out (fit err 0.030), peak f1127 inside the dissolve; steps 3.65 (f1124), 5.62 (f1129), 3.01 (f1135), 0.89 (f1140), 0.09 (f1145). Man's head width falls from ~508 px (f1129, thumbnail estimate) to ~290 px outer (f1145): ratio ~0.57 vs bg 0.47 over the same frames [uncertain: thumbnail estimate]. Arrives on "dead." (caption on f1140).
- f1146-1149 hold (speed <= 0.048), man centred at x ~0.52 W.
- f1151-1181 push-in x2.02 + tilt (bg down 27.6 % W) toward the window: ease-in to f1169 (fit err 0.013; steps 0.11 f1151, 0.53 f1155, 1.39 f1160, 2.55 f1165, 3.95 f1169), then near-linear f1171-1181 (1.6-2.5 % W/f) into the push-through. Not a tracking shot: the man leaves frame bottom (ducks) and the camera keeps going to the window.
- Rack focus (Laplacian var of head box 450-780 x 680-940): head 1659 (f1150) -> 251 (f1151) -> 38 (f1152) while the window/crowd sharpens 4 -> 30 (f1153): **snap rack in 2 f** on "He" (VO f1151.8). Back to the head f1160 27 -> f1161 173 -> f1162 3812 (2 f) on "money" (VO f1161.4).
- Parallax: n/a (no pan >= 8 f). Depth layers 3 (coffin + man FG; parlour wall/window MG; garden crowd outside BG). Lens ~35 mm feel, eye level; strong DOF (BG blur most of the shot).

**2. Character design sheet: Man (S. Holt).** First seen in range f1118 (dissolve), measured on f1349 (full figure, H = 316 px fill width at y177, crop 10_f1072_c1349man) and f1145.
- Head: wide circle/slightly squat oval; outer height/width ~0.86 (f1145: outer x413-709, y~655-909). Fill #F5EFEA lit, #DDD6E7 on the shade side (soft lavender gradient). Outline #231920, lit side 7-9 px (2.2-2.8 % H; rows y167-227 left), shade side 17-23 px (5.4-7.3 % H; right) [uncertain, AA and dark BG]. Hair: ginger cap #BE6C47 with 2-3 lighter stripes and a centre parting, sits on top ~30 % of head, no outline gap. Eyes: expression-dependent; in the "sly" set they are open ellipses 64 x 25 px (20 % x 8 % H) with dot pupils, centres 100 px apart (32 % H), at ~60 % of head height; brows short thick dashes. Nose: none. Mouth set seen: toothy grid grin, closed smirk, open dark smile, none (moustache only); orange handlebar moustache #CE5D16 with dark outline. Ears none, neck none (head sits on the torso).
- Torso: black-suit bean #242133 with soft gloss highlight, white shirt V + tie lines, white flower lapel pin; visible height (chin to bottom) ~300-344 px = 0.95-1.09 H; width 213 px = 0.67 H (y500); widest in the middle, round bottom.
- Arms: curved noodle (one smooth dark line, re-bent per pose), thickness ~19 px = 6 % H; hands = dark round mitten balls ~40 px = 12.5 % H (f1349 left hand x363-401, y398-437) with a tiny highlight; no fingers seen.
- Legs: curved noodle sticks ~19 px (6 % H), length torso-bottom to sole ~394 px = 1.25 H; feet tiny dark nubs [uncertain size]. Total height ~3.0 H.
- Clothing: flat colour blocks, no folds, no texture. Shading: flat + soft shade side + gloss on suit; blob contact shadow on soil under him (f1349). Sits in the set as a flat card that faces the camera but takes scene tint (lavender on shade side), DOF blur (f1152-1160) and casts a soft shadow. Costume cue: undertaker-black suit + lapel flower (the "dead man").

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| Man | other: ring bell (bell swings in a fixed hand) | 1124 | 1161 | 0 | 38 | 0 | 0 | cycle | body, arm and hand held; bell alternates tilt every 1-2 f, ~+/-15 deg [uncertain]; montage 10_f1072_bell |
| Man | other: duck into coffin | 1162 | 1165 | 0 | 3 | 0 | 0 | snap | head tips left (f1163) and is gone below the rim by f1164-1165 |
Holds: Man body f1126-1161 (36 f): only face (9 swaps) and bell change. No squash/stretch, no smear.

**4. Face log (Man).** f1124 sly toothy grin, half-lid eyes looking sideways; f1142 eyes drop (eye-direction change) + teeth; f1144 smug closed smirk; f1146 eyes to the right; f1149 open dark smile (1 f, an in-between); f1150 toothy grin; f1156 deadpan, no mouth; f1158 wide O-eyes startle; f1160 nervous side glance + sweat drop; f1162 curl/swirl eyes panic + sweat. 9 swaps in 38 f (7.1 swaps/s). No blink. No lip-sync (narrator only).

**5. Assets.**
- Hand bell: swing loop ~3 f, ~15 deg/f [uncertain], on ones, no blur, f1124-1161.
- Bills / IOU notes ("IOU $5", "FINAL NOTICE", "2ND NOTICE", "PAY UP", "OVERDUE", "S. HOLT $40", "KELLY BARBER"): particle burst f1158-1181, enter from frame right, tumble with rotation, fill the coffin by f1164-1165 and a second wave falls past the lens f1167-1176 (FG cards up to ~0.5 W). On ones, no motion blur, no squash. Fall gravity not fitted (camera pushing fast, cards overlap) [uncertain].

**6. Graphic style.** Day parlour: true 3D room (coffin on sawhorses with painted wood grain and 4-6 px dark edge lines; window with lace curtains and white sparkle dots; door frame with Morse dot columns; braided rainbow concentric rug; mint wallpaper with rose motif). Palette f1145: #78583B 31 %, #442C27 22 %, #90A1A1 21 %, #5C5371 19 %, #D4DDE4 6 %; luma 0.41, sat 0.39, p2 0.09, p98 0.89. Key: daylight through the window (back-left), soft; bloom on the window; no hard shadows. DOF: BG blurred except during the rack. ~15 props. In-world lettering: bills (stamp/serif/typewriter faces, red circle stamps). FX: none.

**7. Captions.** "he was" f1124-1133 (10 f; VO f1124.2; -0.2 f), "never" f1134-1139 (6 f; VO f1131.4; +2.6 f late), "dead." f1140-1150 (11; +1.4), "He owed money" f1151-1170 (20; -0.8), "to" f1171-1172 (2; +2.4), "half the town," f1173-1196 (24; +0.8; spans J2). All hard swaps.

**8. Picture events.** bell ringing f1124-1161; bills flutter in f1158; man ducks f1162; push through glass f1176-1182 (whoosh).

**9. Visual changes.** camera: f1124 start, f1146 hold, f1151 start, f1151 rack, f1161 rack back; pose: f1162; face: 9; FX/prop: f1158 bills; text: 6. Longest caption-only run: none (bell swings throughout).

---
## S3  f1183-1204

**0. Timing.** 22 f (0.73 s); mid-join 25 f (0.83 s). In: J2 push-through. Out: J3 f1205-1209, 5 f, dissolve; first ghost "CERTIFICATE" text on f1205, last grass ghost f1209, f1210 clean (montage 10_f1072_j3). Bridge: none found (crowd -> certificate; no shared shape at the same spot).

**1. Camera.** Moving 22, hold 0. f1183-1204 push-in x1.21 + truck (bg left 11.3 % W, up 5.8 % W), ease-out (fit err 0.033; steps 1.13 f1183, 1.18 f1188, 0.54 f1194, 0.23 f1199, 0.14 f1204), i.e. the push-through momentum decays. Porch post FG (right) slides out of frame right; crowd MG; house/trees/hills BG. Parallax: not measured (push dominates; tracked patches diverge from centre) -> null. Depth layers 3. Lens wide (~24 mm feel), eye level slightly high.

**2. Characters.** Townsfolk crowd (~35 figures, two queue rows winding back to the cemetery): stick bodies, round white heads ~97 px fill (9 % W, f1190 red-coat man), costume cues per figure (top hat, cap, bonnet, dresses), holding papers. Red-coat man (FG right): angry scowl, red coat. Design otherwise same construction as the Man (rigid stick legs at this size).

**3. Actions.** None detected (crowd held f1166-1206 across S2 window view and S3) [uncertain for tiny face swaps]. **4. Face log.** Red-coat man angry scowl/shout held from f1177.

**5. Assets.** none moving (sunflowers, clouds static).

**6. Graphic style.** Bright day exterior: painted grass texture (directional strokes), raised vegetable beds with cabbages, picket fence, cobblestone path, flat cloud cards, cut-out conifers, hills, cottage and cemetery far back. Patch detail very high (Laplacian 139-9170, Canny 1-30 %). Palette f1195: #64BA25 37 %, #4E3823 19 %, #ECE6E0 17 %, #67ABE9 16 %, #C1AE75 12 %; luma 0.58, sat 0.57, p2 0.09, p98 0.98. Sun key from upper left, soft shadows under figures. Haze: slight on far hills.

**7. Captions.** "half the town," continues to f1196; "so" f1197-1206 (10 f; VO f1198.6; -1.6 f).

**8. Picture events.** exterior ambience starts f1183 (crowd murmur) [picture only].

**9. Visual changes.** camera continuing; text f1197. Longest caption-only run: none.

---
## S4  f1210-1236

**0. Timing.** 27 f (0.90 s); mid-join 33 f (1.10 s). In J3. Out J4 f1237-1243, 7 f, match dissolve: head -> head (top-down head in the coffin -> same head buried in soil; centre x 0.50 W in both, y shift ~0.07 H); first ghost = candy-stripe cord on f1237, coffin outline last on f1243, f1244 clean (montage 10_f1072_j4).

**1. Camera.** f1208-1243 (starts inside J3, ends inside J4) top-down pull-out x0.41 + tilt (bg down 79.6 % W): from the clipboard on his chest up to the full head in the coffin. Ease-out by template (err 0.068), peak f1219 (p 0.31); steps 2.26 (f1210), 4.48 (f1216), 3.76 (f1223), 2.33 (f1229), 0.92 (f1236). Man's head held on the centre axis. Hold 0, moving 27. Parallax n/a. Depth layers 2 (body/clipboard, coffin lining). Lens: overhead, slightly wide.

**2. Characters.** Man (same as S2): CU, head fill ~751 px wide (f1230, ~70 % W), eyes closed arcs, pink blush ovals, moustache; arms = curved noodle lines along his sides. Coroner A. Hale: arm only (black rigid stick + dark ball hand holding a yellow pencil), enters from the left.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| Coroner arm | write/draw | 1210 | 1221 | 0 | 11 | 0 | 0 | tween | rigid arm slides L -> R; signature "A. Hale" writes on f1212-1218 |
| Man | reach/grab (gives $20 bribe) | 1221 | 1233 | 0 | 12 | 0 | 0 | redraw | right noodle arm enters from frame right f1221, bill visible f1222, held f1224-1226, taken f1227-1232, arm gone f1233 |
| Coroner arm | reach/grab (takes bill, exits left) | 1227 | 1233 | 0 | 6 | 0 | 0 | tween | bill leaves frame left by f1233 |
Holds: Man body f1210-1220 (11 f). Elbow angles n/a (noodle).

**4. Face log (Man).** f1210 eyes closed smug + blush ("playing dead", already on in J3); f1227 one eye opens (peek at the bribe); f1233 eyes closed again. 2 swaps in 27 f.

**5. Assets.** Signature write-on f1212-1218 (stroke reveal, ~1 letter per frame); $20 bill rigid translate f1222-1233. Certificate/clipboard rigid (moves only with camera).

**6. Graphic style.** Overhead coffin interior: grey quilted lining (screen-tone texture), golden wood sides with 3-4 px dark lines, clipboard prop with brass clip; certificate in a serif face: "CERTIFICATE OF DEATH / I hereby certify the death of / S. HOLT / Oct. 21, 1894 / A. Hale, M.D. Coroner" + red round stamp "DUNNING COLO."; bill "TWENTY DOLLARS / UNITED STATES" (green). Palette f1225: #F3E4C9 28 %, #968B7F 22 %, #281A20 22 %, #DCC38F 21 %, #B9723B 7 %; luma 0.60, sat 0.30, p2 0.09, p98 0.93. Warm soft top light, light bloom around the head. Rainbow rug visible at the frame edge in the wider end frames.

**7. Captions.** "he faked" f1207-1220 (14 f; VO f1205.8; +1.2), "his" f1221-1224 (4; +2.0), "death." f1225-1234 (10; +1.2), "And the" f1235-1242 (8; -2.0; spans J4).

**8. Picture events.** pencil scribble f1212-1218; money slide f1222-1233.

**9. Visual changes.** camera continuous; pose f1210, f1221, f1227, f1233; face f1227, f1233; prop f1212, f1222; text 3. Caption-only run: none.

---
## S5  f1244-1385

**0. Timing.** 142 f (4.73 s); mid-join 150.5 f (5.02 s). In J4. Out J5 f1386-1395, 10 f, match dissolve: shovel (standing in the garden, ~0.52 W) -> shovel leaning on the parlour door (~0.62-0.65 W): offset ~0.10 W. First ghost (bell/window at top-left) f1386, last grass ghost f1395, f1396 clean (montage 10_f1072_j5). Blend fit (both shots slow here): wB 0.10 (f1386), 0.32 (f1389), 0.52 (f1391), 0.80 (f1394), 0.93 (f1396).

**1. Camera.** Hold 28 f, moving 114.
- f1243-1274 crane up / pull-out: bg scale x0.345, bg down 47.8 % W, right 20 % W; ease-out (peak f1253, p 0.31; steps 0.50 f1244, 5.11 f1251, 4.06 f1258, 1.11 f1266, 0.08 f1273). From the buried head (CU, ~40 % W) up to a wide of garden + house + widow.
- f1275-1282 hold (8 f, 0.27 s): buried head bottom-centre, widow left third.
- f1283-1325 slow pull-out x0.78 + drift (right 5.6, up 6.1 % W), ease-in-out (peak f1296; steps 0.07, 0.66, 0.54, 0.24, 0.06).
- f1326-1344 hold (19 f, 0.63 s): the dig and the pop-up happen in a locked frame.
- f1345-1384 push-in x1.16 + truck (bg right 11.8 % W -> camera moves left; down 8.2 % W), ease-in-out (fit err 0.022; peak f1363; steps 0.06 f1345, 0.49 f1355, 0.63 f1364, 0.41 f1374, 0.05 f1384). Starts as the man jumps, lags behind the couple exiting left and settles on the standing shovel (the J5 bridge object).
- Parallax (f1366-1384, template tracking): FG grass patch +152 px x, MG house door window +59 px, far WEST sign +32 px. FG:far-BG = 4.8, FG:house = 2.6. 3 layers; FG fastest.
- Lens ~28-35 mm feel, eye level of the standing widow; DOF mild (FG grass slightly soft).

**2. Character design sheet: Woman (the widow).** First seen in range f1259 (enters frame left during the crane); measured f1349 (H = 309 px fill width at y276; crop 10_f1072_c1349wom).
- Head: circle, outer height/width ~0.90 (hair cap included, bun excluded). Fill #FBF6EF (f1349), shade side greyer; night: pink-lavender with a white moonlight band across the face (f1405-1441). Outline #241721, lit side 6-8 px (2-2.6 % H), shade side 16-23 px (5-7.4 % H) [uncertain]. Hair: black cap #261E2A with 3 grey highlight stripes + round bun on top with a gold hair pin.
- Eyes: black ovals under a heavy flat upper lid (half-lid), lid+eye block 32 px tall (10.4 % H), 26 px wide, centres 80 px apart (26 % H), at ~49 % of head height above the chin; brows thick flat dashes; nose none; mouth a small dark oval/lens (neutral); no ears, no neck.
- Body: long purple column dress #691E57 lit / #2C172B shade, buttons down the front, peach collar dot #F19572; width 213 px at the waist (0.69 H) widening to >= 346 px at the hem (1.12 H); neck to hem ~690 px (2.2 H). Legs hidden (dress to the ground). Total height (hair cap top to hem) ~3.25 H.
- Arms: curved noodle lines drawn over the dress; hands dark round balls ~41 px (13 % H); no fingers. Props: teacup + saucer (white, pink rim) in one hand throughout the day scene, shovel.
- Shading: flat + shade band; contact shadow at the hem; takes scene light (moon band, warm lamp spill on the shade side at night). Costume cue: Victorian mourning dress + bun.

**3. Actions.**
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| Man (buried) | nod/shake: head tilts ~30 deg | 1291 | 1294 | 0 | 3 | 0 | 0 | snap | small head, [uncertain] |
| Woman | reach/grab: picks up shovel | 1297 | 1311 | 0 | 14 | 0 | 0 | tween | shovel passes in front of her face f1304-1308; cup stays in other hand [uncertain path] |
| Woman | strike/hit: one-handed dig | 1325 | 1344 | 0 | 10 | 0 | 0 | tween | shovel rotates out to ~35 deg and pushes in f1325-1334, scoop f1335-1337, back to vertical f1338-1344; body + deadpan face held |
| Man (buried) | recoil: flinch as shovel arrives | 1328 | 1333 | 0 | 5 | 0 | 0 | redraw | [uncertain] |
| Man | jump: pops out of the ground | 1334 | 1338 | 0 | 3 | 0 | 1 | snap | head at soil f1334 -> waist out f1336 -> standing f1337 |
| Man | emote: arms up, shakes off dirt | 1337 | 1343 | 0 | 6 | 0 | 0 | redraw | noodle arms re-bent each frame |
| Man | jump: out of the hole to the widow | 1344 | 1351 | 2 | 4 | 0 | 1 | tween | head centre y 451 (f1343) -> 511 -> 529 (f1345 crouch, -78 px = 0.27 H) -> 472 -> 364 -> 262 (f1348) -> lands f1350; knee ~150 deg in crouch, lean ~10 deg [uncertain] |
| Man | pull: links arm round her | 1350 | 1355 | 0 | 5 | 0 | 0 | redraw | leans in ~15 deg |
| Man | point: arm up-right while leaving | 1355 | 1362 | 0 | 2 | 0 | 0 | snap | [uncertain start] |
| Man | walk: exits frame left | 1352 | 1366 | 0 | 14 | 0 | 0 | cycle | high-stepping noodle legs, a new leg bend every frame; contacts ~f1353, f1360, f1365 -> cadence ~6 f, ~6 distinct leg drawings per step [uncertain]; stride, bob not measurable (camera trucking, body leaves frame); feet do not visibly slide |
| Woman | other: exits left with him (glides, no leg cycle visible) | 1351 | 1363 | 0 | 12 | 0 | 0 | tween | dress right edge ~0.33 W (f1349) -> 0.12 W (f1355) -> 0.04 W (f1360) -> gone f1363 |
Holds (6+ f): Man head f1244-1290 (47 f; face changes), f1294-1327 (34 f; face changes); Woman f1259-1296 (38 f; blinks f1270-1271, f1283-1284), f1311-1324 (14 f), f1344-1350 (7 f). No squash/stretch, no smear on characters; secondary motion: leaf on his head rides rigidly with the head (no lag).

**4. Face log.** Man: f1244 eyes closed smug smile (continues from S4); f1251 eyes-closed grin [approx]; f1271 one-eye peek [uncertain]; f1311 wide O-eyes worried; f1328 flinch [uncertain]; f1335 toothy grin + sweat drop; f1338 toothy grin; f1350 swirl-eyes manic grin. Woman: f1259 deadpan half-lid (held the whole shot); blinks f1270-1271, f1283-1284, f1332-1333, f1339-1340 (2 f each, lids closed as flat lines, 4 blinks in 3.7 s on screen); eye direction mostly toward frame right (the man). No lip-sync.

**5. Assets.**
- Cabbage leaf: falls/drifts onto the soil f1256-1262 (lands ~f1261), stays; fit not possible (camera craning).
- Shovel in her hand: rigid rotate f1325-1344 (see action).
- Dirt clods: particle burst f1334-1366, on ones, no blur, clods rotate a little. Clod A (component tracking, camera locked): (f, y px) = (1340, 689), (1341, 661), (1342, 640), (1343, 627), (1344, 621), (1345, 626); x drifts -19 px/f. Quadratic fit g = 7232 px/s^2 = **3.77 screen heights/s^2**, R^2 0.9994 (accelerating, ballistic). Clod B (4 samples only, under the 5 minimum): (1344, 615), (1345, 627), (1346, 650), (1347, 683), g = 4.92 H/s^2.
- Leaf onto the man's head: snap f1336-1338 (flips up off the soil and lands on his head).
- Shovel left standing in the soil f1350 onward (static, bridge object).

**6. Graphic style.** Day exterior: raised bed with stippled soil (pebble ovals 10-30 px, white seed specks), cabbages, purple clapboard house #712F78 with 1-3 px dark siding/edge lines in the surface's own dark colour (profile f1372 y650: single-pixel to 2 px dips), white porch with lattice skirt, red flowers, "WEST" arrow sign (serif, red letters), cart, picket fence #F8F3EA, sky #2188E5 with flat cloud cards, grass #77D02A painted in directional strokes, soil #804219, a bell on a post at the bed's corner (the grave bell). Palette f1300: #793F1B 31 %, #542853 22 %, #CFD6D9 19 %, #85A441 17 %, #3695E9 12 %; f1372 luma 0.51, sat 0.59, p2 0.11, p98 0.98. Sun key upper left; blob contact shadows under the jumping man (f1349) and the hem. Patch detail: Laplacian 95-3560, Canny 0.7-23 %. ~20 props.

**7. Captions.** "second" f1243-1254 (12; +1.2), "that" f1255-1260 (6; 0.0), "bell" f1261-1267 (7; +1.2), "rang," f1268-1278 (11; -0.2), "she was supposed" f1279-1297 (19; 0.0), "to grab" f1298-1309 (12; +1.0), "the" f1310-1312 (3; +1.0), "shovel," f1313-1324 (12; +1.6), "dig him" f1325-1337 (13; -2.0), "up," f1338-1342 (5; +1.4), "and" f1343-1347 (5; +0.4), "skip" f1348-1357 (10; +0.6), "town" f1358-1365 (8; +1.0), "with" f1366-1370 (5; +0.6), "him" f1371-1376 (6; +2.0), "instead." f1377-1395 (19; -0.4; spans J5). Picture-on-word: the dig starts on "dig" (f1325 = caption on), the man pops up on "up," (f1337/1338), the leap on "skip" (f1347/1348).

**8. Picture events.** leaf lands ~f1261; shovel dig impact f1333-1334; dirt burst + pop-up f1334-1337; clods land f1340-1350; jump f1347, landing f1350; footsteps f1352-1366; day -> night ambience at J5 f1386.

**9. Visual changes.** camera: start f1243, hold f1275, start f1283, hold f1326, start f1345; pose: ~12; face: man 8, woman 5; FX/prop: leaf fall, shovel, dirt burst, leaf onto head; text 16. Longest run with only the caption changing: f1275-1282 (8 f, camera still, both characters held) [uncertain: the buried head's tiny face may change inside it].

---
## S6  f1396-1428 (continues past range to ~f1435)

**0. Timing.** In range 33 f. In J5. Out: next dissolve starts ~f1435 (blend fit wB 0.06 f1435, 0.27 f1437, 0.58 f1439, 0.86 f1441), outside my range; the auto candidate f1432 (len 10) starts ~3 f early by this fit.

**1. Camera.** f1395-1433 pull-out x0.548 (in range) + truck (bg right 36.6 % W -> camera moves left; down 11.6 % W); ease-out (fit err 0.031; peak f1403, p 0.21; steps 1.76 f1396, 2.13 f1404, 2.03 f1412, 0.87 f1420, 0.20 f1428). Reveals the widow in the rocking chair entering from frame left; ends with her on the left third and the shovel/door on the right. Rack focus: woman's head Laplacian 10 (f1410) -> 22 -> 35 -> 44 -> 555 (f1414): focus pulls from the shovel/door (sharp at f1396-1398, then soft) to her in ~3 f, completes 1 f after "sits" caption +6 f. Parallax not measured [uncertain]. Depth layers 3 (chair + woman FG, window/door MG, outside snow BG). Lens ~35 mm feel, eye level.

**2. Characters.** Woman: same as S5 (night lighting: pink-lavender fill, white moon band across her eyes, head ~200 px, ~18 % W, thumbnail estimate). Sitting in a rocking chair, hands in lap.

**3. Actions.** none; rocking chair does not rock in range. Hold: Woman f1407-1428 (22 f+), no blink, no face change (head soft until f1413).

**4. Face log.** f1405 deadpan half-lid with moon band (held).

**5. Assets.** none moving (candle/lamp glow static).

**6. Graphic style.** Night parlour (same room as S2): moonlit window (cool #BAB3F4 highlights), volumetric moon shaft diagonally across the room and her face, warm orange lamp spill on the floor at left (#612442 / orange), side table with tea set and candle, braided rug desaturated. Palette f1420: #25143D 44 %, #392A90 30 %, #7A5DAB 10 %, #612442 10 %, #BAB3F4 5 %; luma 0.23, sat 0.63, p2 0.08, p98 0.77 (night; dark rule of m.4 applies, face keeps highlights). Patch detail very low (Laplacian 1-151) = heavy DOF/soft render. Complementary cool moon key vs one warm emitter. Vignette yes.

**7. Captions.** "She" f1396-1402 (7; -0.6), "just" f1403-1407 (5; +1.6), "sits" f1408-1415 (8; +0.6), "there" f1416-1422 (7; +1.4), "all night" f1423-1440 (18; 0.0; off after range).

**8. Picture events.** night ambience (from J5); no other.

**9. Visual changes.** camera continuous; rack f1411-1414; text 5. Caption-only run: none.

---
## Vocabulary groups (per shot, one line each)

- **T (typography)**: all shots: heavy rounded sans, white #FFFFFF, black outline, cap height 54 px (y1322-1376), baseline 1376 = 71.7 % H, centred, 1-3 words, single line, sentence case with punctuation, tracking default; in-world: S1 handwritten script + Morse, S2 bill stamps/serif/typewriter, S4 serif certificate + red stamp, S5 serif "WEST" sign.
- **LM**: hard swap, no pop (box identical across f1085-1087, f1243-1245, f1279-1280, f1423-1424); on 2 f early to 2.6 f late of the VO word, mean +0.46 f, median +0.6 f (36 events in range incl. the 2 partial); dwell median 10 f (2-24); captions run over every join.
- **C**: S1 night violet (#261432/#5753B8), S2 warm wood + mint, S3/S5 saturated day green/blue/purple, S4 cream/wood, S6 night violet with one warm orange emitter; palette flips at J1 (night -> day), J5 (day -> night).
- **S**: characters monoline dark outline, thicker on the shade side; props 12-14 px toon outline; set lines 1-3 px in the surface colour on house/coffin; rounded shapes; textures: painted grass strokes, stippled soil, quilted lining.
- **CL**: S1 centred prop; S2 man centre then window centre; S3 queue on a diagonal leading line (path); S4 symmetric top-down centre axis; S5 widow left third + target (head/shovel) centre; S6 widow left third, door/shovel right third. Lower 30 % kept clear for captions except bills (S2) and soil (S5).
- **DL**: S1/S6 moonlight key + volumetric shaft, S6 warm practical; S2-S5 soft daylight; blob contact shadows (S5); snap rack focus S2 f1151, f1161; S6 f1411-1414; DOF heavy indoors; no film grain.
- **CM**: push-in (S1, S2, S3), pull-out/crane (S2, S4, S5, S6), compound truck (S3, S5, S6), push-through (J2); holds 4 f, 8 f, 19 f only; no handheld, no roll (rot < 0.8 deg/f).
- **MD**: eases measured above; snap pose changes 1-3 f; noodle limbs re-bent per frame; no squash/stretch; bills and clods on ones; dissolves 5-10 f.
- **CH**: round heads, dot/oval eyes, half-lid widow, expressive man (9 swaps in 38 f in S2), sweat drop and swirl-eye symbols, blinks 2 f.
- **IA**: 3D rendered sets with painted textures; in-world documents (certificate, bills, Morse note, date log) carry the facts.
- **AV**: dig on "dig", pop on "up", leap on "skip", rack on "He"/"money"; see section 8 lists.
- **EXTRA**: wall date log with ticks (Aug 11 ✓ ...) as a background running gag; 2-f snap rack focus; one-frame push-through ghost.

## Character design sheets (summary)
| label | measure frame | H px | aspect | outline (lit/shade) | torso h x w (H) | legs (H) | total (H) | arms / legs class | limb px | hand % H | eyes size / spacing % H | palette |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Man (S. Holt) | f1349 (aspect f1145) | 316 | 0.86 | 7-9 / 17-23 px [uncertain] | 0.95-1.09 x 0.67 | 1.25 | ~3.0 | curved noodle / curved noodle | 19 (6 %) | 12.5 | 8 / 32 (sly set) | head #F5EFEA, outline #231920, suit #242133, hair #BE6C47, moustache #CE5D16 |
| Woman (widow) | f1349 | 309 | 0.90 | 6-8 / 16-23 px [uncertain] | 2.2 x 0.69-1.12 (dress) | hidden | ~3.25 | curved noodle / hidden | [uncertain] | 13 | 10.4 / 26 | head #FBF6EF, outline #241721, dress #691E57 / #2C172B, hair #261E2A |
| Red-coat townsman | f1190 | ~97 | [uncertain] | [uncertain] | [uncertain] | [uncertain] | [uncertain] | curved noodle / stick | [uncertain] | [uncertain] | [uncertain] | red coat, white head |
| Coroner A. Hale | arm only, f1214 | n/a | n/a | n/a | n/a | n/a | n/a | rigid stick arm | [uncertain] | ball hand | n/a | black |

## Counts (range f1072-1428)
- Shots touched 6 (4 complete: S2-S5); joins 5 (4 dissolves, 1 push-through); camera moves 10 (holds 3: 4, 8, 19 f).
- Characters 4 (Man, Woman, Red-coat townsman/crowd, Coroner arm); actions 15; holds 9.
- Face events: Man 19, Woman 6 (4 blinks), Red-coat 1. Lip-sync runs: 0.
- Assets 8; caption events 36 (34 complete + "practiced." tail + "all night" head); sound-picture events 16.
- Visual changes (approx.): camera 14, character pose 15, face 26, prop/FX 11, text 35.

## NEW vs master guide
1. **Snap rack focus in 2 f** (head sharp 1659 -> 38 Laplacian over f1150-1152, BG 4 -> 30), and back in 2 f (f1160-1162), each on a VO word ("He", "money"); also f1411-1414 in S6. Guide e/m.5 only has a slow rack to the clue (#10 f897-940).
2. **Outline is ~2.5x thicker on the shade side** on both characters at f1349 (lit 6-9 px, shade 16-23 px); guide m.6 calls this a weak tendency of +2.5 px. [uncertain: dark BG next to the shade side]
3. **Debris gravity measured**: dirt clod g = 3.77 screen heights/s^2 (R^2 0.999, 6 samples, locked camera f1340-1345); not in the guide.
4. **Jump timing**: 2 f anticipation crouch of 0.27 H, 4 f travel, land, 1 f settle (f1344-1351); pop out of the ground in 3 f (f1334-1337). Guide c: anticipation 3 f, travel 8 f.
5. **Push-through ghost = 1 frame** (f1182 only), after a 31 f ease-in push (f1151-1181). Guide b lists #10 f1176-1183 as a 2 f micro-mix.
6. **Bridge offsets are larger than +/-5 %**: bell -> bell ~0.19 W, shovel -> shovel ~0.10 W; only head -> head is near (x equal, y 0.07 H). Guide b says the bridge sits at the same x,y +/-5 %.
7. **Caption timing in this range runs slightly late**: mean +0.46 f, median +0.6 f (range -2.0 to +2.6 f) against words.tsv starts; guide says 0-3 f before the word. [depends on the words.tsv timing]
8. **Night interior sets are almost flat in patch detail** (Laplacian 1-15 on S1/S6 patches vs 95-9170 on day exteriors): DOF and darkness, not missing paint detail.
9. **Exit while the camera trucks the other way**: the couple leaves frame left while the camera moves left more slowly (f1351-1366); the camera then settles on the left-behind shovel, which is the bridge object for the next scene.
10. **Woman's legs are hidden** (dress to the ground) and she glides with no leg cycle (f1351-1363); body tables in m.2 assume visible legs.
11. VIDEO.md (rea-video) misses 4 of 5 joins in this range and calls the shots live action.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 5-10 f (measured 8, 5, 7, 10), evidence J1/J3/J4/J5.
2. push_through = ease-in push 31 f (f1151-1181, peak speed ~2.5 % W/f) + 1 ghost frame of the next shot (f1182).
3. rack_focus_snap = 2 f (f1150-1152, f1160-1162), placed on a VO word.
4. camera_hold_max_in_range = 19 f (0.63 s, f1326-1344); hold share S5 = 0.20; S1/S3/S4/S6 = 0.
5. pull_out_ease = ease-out, peak at 0.06-0.31 of the move (S2, S4, S5, S6); push_in_ease = ease-in-out (S1, peak 0.53) or ease-in into a join (S2).
6. pull_out_scale per move = 0.31-0.55 (bg), crane reveal 0.345 over 31 f.
7. parallax FG:far BG = 4.8 (FG:MG 2.6), 3 layers, f1366-1384.
8. head H in full-figure MS = 309-316 px (29 % W); outline lit side 7-9 px (2.2-2.8 % H), shade side 17-23 px [uncertain].
9. body: torso 0.95-1.09 H tall x 0.67 H wide bean; legs 1.25 H noodle; total 3.0 H; limbs 19 px (6 % H); ball hands 12.5-13 % H; no fingers.
10. widow: column dress 2.2 H, waist 0.69 H -> hem 1.12 H, total 3.25 H, legs hidden.
11. face swap rate (expressive character) = 9 swaps / 38 f (S2); deadpan character: 0 swaps + 2 f blinks every ~0.5-1.4 s on screen (f1270, 1283, 1332, 1339).
12. pose change = snap 3 f (duck f1162-1165; pop-up f1334-1337); jump = 2 f crouch (0.27 H) + 4 f travel + 1 f settle.
13. walk cadence ~6 f/step, noodle legs re-bent every frame [uncertain].
14. debris gravity = 3.8 H/s^2 (dirt clods), particle bursts on ones, no motion blur.
15. caption: cap 54 px, baseline 1376 px (71.7 % H), hard swap, dwell median 10 f, on within -2..+2.6 f of the VO word.
16. bridge object at the join: same object class in both shots, offset up to 0.19 W.

## Open [uncertain] items
- Exact blend start of J1 (f1117 or f1118) and end of J4 (f1243 or f1244): both shots move hard; +/-1 f.
- Bell swing angle and loop length (small, ~30 px bell).
- Buried-head face swaps f1251-1333 (head 75-200 px; 135 px montages).
- Woman's shovel pick-up hand path f1297-1311.
- Walk cadence/contacts (legs partly behind the woman, camera trucking).
- Outline widths (anti-aliasing; dark backgrounds on the shade side).
- Head widths at f1129, f1279, f1420 (thumbnail estimates); man head aspect from f1145 (slight blur).
- Parallax in S3 and S6 not measured; S2 head-vs-BG scale mismatch (head 0.57 vs bg 0.47).
- Red-coat townsman and crowd: any small face swaps or idle motion.
- Fall of bills (no gravity fit) and leaf (camera craning).
