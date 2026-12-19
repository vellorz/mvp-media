# Trace 04 + 10: RicksClips3000 walks, video 04_Mz72MuPgnGY (f941-955) and video 10_GM9UKnZ6JFw (f1349-1364)

All coordinates are in source pixels (1080x1920), 0-based decoded frame index, 30 fps. HW = head width.
**MEASURED** = read off pixels, either with an auto-mask or template match that I checked visually, or by hand from 2-3x zoom crops with a 25/50 px grid (hand readings are good to about ±10 px).
**INFERRED** = derived from those numbers, or an interpretation.
Floor references come from template tracking: shot 04 uses the rope coil on the deck, and shot 10 uses the shovel blade stuck in the lawn.
Both shots were inside the ranges I was given, so I did not need to scan the videos for other walks.

Annotated sheets:
- `trace_04_f941-952.jpg` and `trace_10_f1349-1364.jpg`. Markers:
  - red dot/line: head (eyes) and HW span
  - magenta line: torso axis (tilt)
  - green/cyan dots: the two feet
  - yellow `h`: hand
  - white cross: floor reference
- `trace_04_context.jpg` and `trace_10_context.jpg`: full frames, every 4th frame.

## Findings first

### Shot 10 (f1349-1364). The clearest walk: a goofy groom-type in a black suit and leaf hat walks off screen-left and toward the camera.
- **HW**: 335 px at f1349, 338 at f1353, ~350 at f1357, ~360 at f1361 (MEASURED by hand, edge to edge including the hair bump). That is 31-33% of frame width.
- **Step period**: about 6 frames (MEASURED, one sample: the right/back leg lifts at f1356 and the other leg lifts at f1362). **Cycle**: about 12 frames, 0.4 s (INFERRED).
- **Swing**: about 4-5 frames (MEASURED: lift f1355/56, contact f1360).
- **Stance**: leg A stays planted from f1353 or earlier through f1361, at least 9 frames, with double support around f1360-1361 (MEASURED).
- **Feet are planted, not sliding.**
  - Stance foot A relative to the shovel: x -74..-100, y 85..101 over f1353-1361. That is ±13 px of wobble, about 0.04 HW (MEASURED).
  - Front foot B after contact: x -349..-384 over f1360-1364 (MEASURED).
- **Step length**: at double support (f1361) the feet are (88,1300) and (346,1225), so dx 258 and dy 75, about 269 px = **0.77 HW** (MEASURED). Stride ≈ 1.5 HW (INFERRED).
- **Legs**: long, thin black "noodle" lines.
  - Hip to foot is about 380-470 px = **1.1-1.35 HW** (MEASURED from the sheets: torso bottom y≈820-860, feet y≈1200-1320).
  - The stance leg is near-straight with a slight curve.
  - The swing leg **bends sharply at the knee and kicks the foot back and up** (f1356: knee at about (367,1050), foot lifted about 125 px above the stance foot, about 0.36 HW). It then swings forward with the knee still bent (f1357: foot about 140 px up, 0.4 HW) and reaches out straight to contact (f1359-1360). The lift heights are MEASURED on screen and include some depth, so ±30 px.
  - The legs leave the torso bottom only about 20-40 px apart (≈0.06-0.1 HW, INFERRED from the sheets). Feet cross the midline at passing (f1353-1355 look crossed).
- **Feet**: tiny stubs or hooks at the end of the line, about 40-60 px (0.12-0.17 HW), mostly pointing in the direction of travel (INFERRED visual).
- **Torso**: a tall bean, about 225 x 390 px (0.65 x 1.1 HW) (MEASURED by mask). Tilt is -2..-9° (the top leans slightly toward travel, i.e. a small forward lean). The mask is noisy (±4°), and I saw no per-step roll.
- **Head bob**: small and irregular. Eye y over f1353-1362: 290, 291, 310, 290, 302, 292, 291, 279, 273, 261. There are dips of +20 px (f1355) and +12 px (f1357), about **0.04-0.06 HW**, near passing / single support, then a steady rise while he exits. There is no clean sine (MEASURED).
- **Speed**: pulsed, not constant. Eye x velocity relative to the floor (px/frame), f1353-1362: -45, -32, -13, -3, -9, -16, -27, -42, -51, -63.
  - The body nearly **stalls while the swing leg passes** (f1355-1357) and **surges after the foot lands** (f1359-1362) (MEASURED).
  - The mean is about -29 px/frame ≈ 0.085 HW/frame ≈ 2.5 HW/s.
  - The path is diagonal: screen-left and toward the camera (the feet move down the screen by about +10-15 px/frame relative to the floor).
- **Arms**: the near (screen-right) arm is a hail/wave gesture raised high, hand at about (611-656, 239-310). It moves ±25 px and has **no walk swing**. The other arm is hidden behind the woman (MEASURED visually).
- **Facing**: face and body point at the camera (front to slight 3/4) while he travels sideways and toward the camera. He is never in profile.
- **Drawing**: the leg drawing changes every frame, so it is on ones (or a smoothly interpolated rig). The head is the same drawing throughout: eye template match 0.85-1.0 over f1353-1362, and lower in f1349-1352, where the face is still turning (MEASURED).
- **Camera**: moves every frame. At the floor the reference drifts +6.4 px/frame in x and +7.6 px/frame in y. Near objects scale +17% and the far door scales -14% over f1346-1366 (MEASURED), which suggests a dolly-in with a widening lens (INFERRED).

### Shot 04 (f941-955). A yellow raincoat sailor scurries in from screen-right and diagonally toward the camera, then stops beside the chef.
This is a **frightened scurry**, not a calm walk. Feet are traceable only from f941 to f946: from f947 on, the legs are in heavy shadow/blur and cannot be measured, and the head enters the frame mid-move.
- **HW**: 237, 247, 255, 260, 264, 266 px over f947-952, then 256 once stopped (MEASURED by white mask). The growth comes from approaching the camera plus a 5% camera zoom (coil template scale 1.00→1.05). HW is about 23-25% of frame width.
- **Feet slide every frame**: no foot keeps its floor position. Relative to the coil, both feet move 30-120 px per frame (MEASURED, f941-946).
- **Leg pose flips almost every frame**: foot separation is 52, 90, 41, 112, 59, 117 px over f941-946 (MEASURED). The "step" is therefore 1-2 frames, a scramble (INFERRED).
- **Legs**: **straight sticks with no knee drawn**, splayed in a narrow inverted V, angled forward/down toward the camera. Hip to foot is about 320 px ≈ **1.4 HW** (MEASURED at f946, with HW ≥ 223).
- **Feet**: short flat horizontal bars, 45-50 px ≈ 0.2 HW. The front foot's toe points the way of travel (left) (MEASURED at 2x zoom).
- **Torso**: a bean of about 150 x 190 px (0.6 x 0.8 HW). It is tilted **+11 to +18°, with the top leaning away from travel** (top-right, leaning back) during the approach, then -20° at f952 as he leans into the chef (MEASURED by mask axis).
- **Speed**: head velocity relative to the floor over f947-954 is -57, -63, -51, -40, -38, -37, -13, 0 px/frame. The peak is about 0.25 HW/frame, followed by an **ease-out stop over about 6 frames** (MEASURED).
- **Arms**: the screen-left arm is held raised and out (alarm pose). The hand sits about 140 px left of and 85 px above the torso centre, constant to ±15 px, so the arm is rigid with **no swing**. The other arm hangs at the side with a dot hand (MEASURED).
- **Facing**: front, face to camera, while moving screen-left and down/toward the camera.
- **Head bob**: not measurable. Head y rises steadily with the approach.
- **Drawing**: the legs change every frame (on ones). The camera drifts +5..7 px/frame with slight rotation (rocking ship).

### Common to both (INFERRED)
- The character is a flat card that **faces the camera** and is **slid diagonally toward the camera** through a 3D set while the camera also moves. The walk is sold mostly by the legs; the torso and head stay rigid.
- Arms do not do a walk swing. They hold an acting pose (alarm, wave).
- Legs are thin lines about 1.1-1.4 HW long, coming from a narrow hip, with tiny stub/bar feet.
- Leg drawings change on ones.
- The head bob is tiny (≤0.06 HW) or absent.

## How ours differs (from ours_v8_S11_f690-713.jpg; INFERRED, visual comparison at thumbnail scale)
1. **Travel direction**: ours walks laterally across a flat street with the camera essentially static. Both Rick walks travel diagonally toward the camera, and the camera moves every frame.
2. **Leg action**: ours shows an even, symmetric, straight-leg scissor with a wide V. Rick's calm walk (shot 10) keeps the stance foot locked to the ground, and the swing leg **bends hard at the knee, kicks back, then swings forward**. Hips are narrow, so the legs nearly cross at passing.
3. **Timing**: ours reads as constant speed. Rick's body velocity pulses: it nearly stalls while the swing leg passes, then surges after contact. Arrivals ease out over about 6 frames (shot 04).
4. **Arms**: Rick's arms hold an acting pose (wave or alarm) and do not swing with the legs. Check whether ours adds a pendulum arm swing; if so, remove it.
5. **Body**: Rick's torso is a rigid card with a constant lean (forward about 5° in shot 10, or a stylised back-lean in the scurry), and the head bob is at most 0.06 HW. I could not judge ours' torso lean or bob at thumbnail scale; check it against these numbers.
6. **Step size**: Rick's calm step is about 0.77 HW, about 6 frames per step, with legs 1.1-1.4 HW long. Ours' step length and leg length were not measured here; compare them against these numbers.

## Per-frame table: shot 04 (video 04_Mz72MuPgnGY)
Columns:
- foot_L / foot_R: centres of the foot bars. L = bar drawn toe-left (ankle at the right end); R = bar drawn ankle-left.
- *_rel_coil: position relative to the floor reference (rope coil centre).
- head_centre and HW: from the white-face mask (MEASURED). In f945-946 the head is clipped at the frame edge.
- torso: yellow mask centroid and axis tilt (+ = top leans right) (MEASURED).
- From f947 the feet cannot be traced (heavy shadow).

| frame | floor_ref_coil | head_centre | HW | eyes | torso_centre | torso_tilt_deg | foot_L | foot_R | foot_L_rel_coil | foot_R_rel_coil | hand_raised | hand_low | head_vel_rel_floor_px |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 941 | 820,1167 |  |  |  |  |  | 978,1123 | 1022,1150 | 158,-44 | 202,-17 | 1013,741 |  |  |
| 942 | 825,1170 |  |  |  |  |  | 937,1138 | 1018,1178 | 112,-32 | 193,8 | 972,753 |  |  |
| 943 | 830,1173 |  |  |  | 1039,863 | 13.1 | 958,1190 | 980,1155 | 128,17 | 150,-18 | 927,779 |  |  |
| 944 | 836,1176 |  |  |  | 1012,873 | 17.4 | 836,1235 | 948,1245 | 0,59 | 112,69 | 874,786 |  |  |
| 945 | 841,1180 | 992,737 |  | 1023,723 | 967,895 | 17.8 | 840,1270 | 885,1232 | -1,90 | 44,52 | 824,818 |  |  |
| 946 | 846,1183 | 959,747 |  | 968,737 | 913,915 | 14.6 | 748,1300 | 865,1308 | -98,117 | 19,125 | 756,818 | 1051,1012 | -38,7 |
| 947 | 853,1188 | 909,762 | 237 | 907,751 | 858,936 | 15.3 |  |  |  |  |  |  | -57,10 |
| 948 | 859,1192 | 852,772 | 247 | 850,760 | 803,951 | 12.3 |  |  |  |  |  |  | -63,6 |
| 949 | 864,1197 | 806,780 | 255 | 803,767 | 761,965 | 10.6 |  |  |  |  |  |  | -51,3 |
| 950 | 871,1201 | 773,786 | 260 | 771,779 | 733,983 | 10.7 |  |  |  |  |  |  | -40,2 |
| 951 | 877,1206 | 741,792 | 264 | 737,784 | 720,997 | 16.5 |  |  |  |  |  |  | -38,1 |
| 952 | 884,1210 | 711,790 | 266 |  | 676,1003 | -20.1 |  |  |  |  |  |  | -37,-6 |
| 953 | 890,1214 | 704,788 | 256 |  | 679,999 | -0.2 |  |  |  |  |  |  | -13,-6 |
| 954 | 897,1218 | 711,787 | 257 |  | 685,1000 | -2.5 |  |  |  |  |  |  | 0,-5 |
| 955 | 903,1221 | 719,787 | 257 |  |  |  |  |  |  |  |  |  | 2,-3 |

## Per-frame table: shot 10 (video 10_GM9UKnZ6JFw)
Columns:
- eyes: template-match centre. eye_match < 0.7 (f1349-1352) means the face is turning and the position is less reliable.
- head_left_edge_x: from the white mask.
- HW: measured by hand.
- foot_A / foot_B: hand readings (±10 px). States are as labelled; 'low confidence' entries are partly hidden behind the shovel or the other leg.
- *_rel_shovel: position relative to the shovel-blade floor reference.
- torso tilt: dark-suit mask (noisy, ±4°).

| frame | floor_ref_shovel | eyes | eye_match | head_left_edge_x | HW | torso_tilt_deg | foot_A | foot_A_state | foot_A_rel_shovel | foot_B | foot_B_state | foot_B_rel_shovel | hand_raised | eyes_vel_rel_floor_px |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1349 | 394,1075 | 415,246 | 0.59 | 281 | 335 | -4.1 |  |  |  |  |  |  |  |  |
| 1350 | 397,1078 | 405,332 | 0.49 | 315 |  | -5.2 |  |  |  |  |  |  |  | -13,83 |
| 1351 | 399,1082 | 386,297 | 0.53 | 303 |  | -4.8 |  |  |  |  |  |  |  | -21,-39 |
| 1352 | 400,1085 | 348,298 | 0.61 | 271 |  | -3.2 |  |  |  |  |  |  |  | -39,-2 |
| 1353 | 402,1089 | 305,290 | 0.85 | 184 | 338 | 1.8 | 342,1158 | planted | -60,69 | 292,1150 | near A (passing/crossed) | -110,61 |  | -45,-12 |
| 1354 | 406,1093 | 277,291 | 0.8 | 157 |  | -5.2 | 308,1183 | planted | -98,90 | 392,1067 | lifted? low confidence | -14,-26 |  | -32,-3 |
| 1355 | 412,1099 | 270,310 | 0.83 | 148 |  | -7.5 | 338,1200 | planted | -74,101 | 320,1200 | crossed, low confidence | -92,101 | 640,310 | -13,13 |
| 1356 | 418,1104 | 273,290 | 0.87 | 148 |  | -3.3 | 333,1200 | planted | -85,96 | 408,1075 | lifted, kicked back, knee (367,1050) bent | -10,-29 | 656,272 | -3,-25 |
| 1357 | 424,1110 | 270,302 | 1.0 | 138 | 350 | -5.2 | 342,1208 | planted | -82,98 | 270,1067 | swinging forward, knee bent | -154,-43 | 611,239 | -9,6 |
| 1358 | 429,1118 | 259,292 | 0.91 | 129 |  | -2.0 | 333,1217 | planted | -96,99 | 188,1200 | reaching / near contact | -241,82 | 644,239 | -16,-18 |
| 1359 | 434,1125 | 237,291 | 0.89 | 105 |  | 0.8 | 342,1217 | planted | -92,92 | 100,1250 | contact-ish, still sliding | -334,125 | 633,261 | -27,-8 |
| 1360 | 440,1132 | 201,279 | 0.95 | 64 |  | -9.0 | 358,1233 | planted | -82,101 | 67,1267 | contact | -373,135 | 622,288 | -42,-19 |
| 1361 | 446,1140 | 156,273 | 0.9 | 16 | 360 | -9.1 | 346,1225 | planted (double support) | -100,85 | 88,1300 | planted | -358,160 |  | -51,-14 |
| 1362 | 453,1147 | 100,261 | 0.97 | 0 |  | -6.3 | 192,1080 | lifted, knee bent | -261,-67 | 88,1317 | planted | -365,170 |  | -63,-19 |
| 1363 | 459,1156 |  |  |  |  |  | 100,1217 | swinging, low confidence | -359,61 | 75,1325 | planted | -384,169 |  |  |
| 1364 | 466,1164 |  |  |  |  |  |  |  |  | 117,1317 | planted | -349,153 |  |  |
