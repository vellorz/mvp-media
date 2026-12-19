# Frame log v3 — #12 0m6G8pDtzNs "The Job Nobody Wants in Japan" (18,827,231 views)

- Range: f364-f726 (t 12.10-24.17 s), 363 frames. **All 363 frames viewed** (every frame on the every-frame sheets, fast passages again as single-frame strips).
- Sheets opened, in order: sheet_f0337-0360 (context before), f0361-0384, f0385-0408, f0409-0432, f0433-0456, f0457-0480, f0481-0504, f0505-0528, f0529-0552, f0553-0576, f0577-0600, f0601-0624, f0625-0648, f0649-0672, f0673-0696, f0697-0720, f0721-0744, f0745-0768 (context after). 18 sheets.
- Single-frame strips made (own PIL/cv2 crops of frames-1080, scratch /root/work/zoom/12/): joins f410-418, f480-491, f521-530, f573-582, f600-609, f638-650; C2 walk-in f364-379, legs f366-393; C1 face f364-395; C2 face f392-411; box/moth f455-478; sit f486-501; boss f488-522; overhead f607-638 (every 2nd); cat f649-664; coworker turns f678-725. Full-res single frames measured: f370, f390, f400, f432, f479, f560, f590, f660, f687, f690.
- Tools: python3 + OpenCV (blend-weight fit, template tracking, dark-run scans for outline/limb px, caption-band change detector, Laplacian/Canny patches), camA.csv (camera hint), words.tsv. rea-video tiles not needed (own strips gave every frame). 
- rea-video VIDEO.md: **missing** (/root/work/out/12_0m6G8pDtzNs/ does not exist), so no shot-boundary comparison possible.
- Conventions: px at 1080 W; H = head fill width of the measured character at that frame; "shot frames" below = clean frames between blended frames.

## Shot table

| shot | first f | last f | clean frames | dur (s) | in | out | complete in range |
|---|---|---|---|---|---|---|---|
| S1 desk-slacker + coworker | <364 (starts before range; not verified) | 411 | 48 in range | ≥1.60 | n/a (before range) | dissolve J1 | no |
| S2 boss with gift box (MCU in doorway) | 417 | 482 | 66 | 2.20 | J1 | J2 | yes |
| S3 over-shoulder: C2 sits, boss in doorway | 488 | 522 | 35 | 1.17 | J2 | J3 | yes |
| S4 empty taped desk + phone payroll (top-down POV) | 527 | 575 | 49 | 1.63 | J3 | J4 | yes |
| S5 C2 CU grinning with phone | 580 | 601 | 22 | 0.73 | J4 | J5 | yes |
| S6 overhead: two workers sunbathing on office floor | 607 | 640 | 34 | 1.13 | J5 | J6 | yes |
| S7 POV walk down open-plan office, coworkers turn and stare | 648 | ≥726 (continues past range) | 79 in range | ≥2.63 | J6 | (in-shot push into phone screen, after range) | no |

Join-midpoint durations (half of each dissolve on each side): S2 71 f, S3 39.5 f, S4 53 f, S5 26.5 f, S6 40 f. 4 of 5 complete shots are under 2 s.

Joins (by eye on every frame; weight fit by least squares between the last clean frame before and first clean frame after, caption band masked — camera motion inflates the shoulders, so eye ranges are the record):

| join | first blended f | last blended f | len f | type | bridge | auto? | VO word at join |
|---|---|---|---|---|---|---|---|
| J1 | 412 | 416 | 5 | dissolve (both shots moving) | none clear [uncertain]; boss head appears between the two heads | yes (auto 412, 6 f) | "new" f412 |
| J2 | 483 | 487 | 5 | dissolve | same subject: boss at frame centre x 0.5 (MCU → small in doorway); door → door | yes (auto 480, 8 f; starts 3 f early) | "Just" f481 |
| J3 | 523 | 526 | 4 | match dissolve | the taped empty desk (FG prop of S3 → hero of S4) | yes (auto 524, 6 f) | "you're" f523 |
| J4 | 576 | 579 | 4 | match dissolve | phone at frame centre (on desk → held at C2's chest); C2's round head lands over the phone spot | yes (auto 578, 2 f; too short) | "for" f579 |
| J5 | 602 | 606 | 5 | dissolve | round CU head → two round heads near centre [uncertain] | yes (auto 602, 4 f) | "first" f602 |
| J6 | 641 | 647 | 7 | dissolve, palette flip (warm yellow sun patch → white/blue office) | none | yes (auto 642, 4 f) | 9 f before "Then" f650 |

Weight evidence (fit): J1 f412 .23, 413 .39, 414 .58, 415 .73, 416 .84; J3 523 .19, 524 .35, 525 .56, 526 .77; J5 602 .18 → 606 .78; J6 641 .18 → 647 .79 (frame values in /root/work/zoom/12/blend.py output). Median dissolve 5 f (range 4-7) — shorter than guide b (median 9, default 6-12).
Auto candidates in range: 412, 480, 524, 578, 602, 642 — all **confirmed** as real dissolves (start/length corrected as above); none rejected; none missed.

---

## S1 (≤364-411) — desk slacker (C1) on phone, coworker C2 walks in and leans to look

0. SHOT TIMING: starts before range; in range 364-411 (48 f, 1.60 s); out J1 dissolve 412-416 (5 f), no bridge.
1. CAMERA: one continuous move, two phases (camA + clock/desk template tracking):
   - m1 ≤364-393: truck/pan right + tilt up (BG moves left/down), tx −9.7 % W, ty +7.1 % W over 364-389, slight pull-back (scale 0.962). Steps (speed %W/f): f366 0.48, f378 0.50, f389 0.45 → linear (CV low; template fit "linear" err 0.064). Started before range.
   - m2 394-411: push-in 1.061 + slowing truck (tx −5.6 % W), speed f394 0.37 → f402 0.31 → f411 0.26 — decelerates into the join (ease-out tail, still moving at the join).
   - Follow: frames C2's entry (camera moves right as C2 walks in from the right edge at f366; C2 held at x ≈ 0.75-0.85 W while he enters). Hold frames 0 / moving 48.
   - Parallax (template track f370→f400): clock on back wall −100 px x; desk top-right edge −138 px; desk front-bottom corner −207 px → **FG:BG ≈ 2.1** (desk corner vs wall), 3 depth layers (wall, desk, characters). Lens ~28-35 mm feel, camera slightly high (looking down on desk top). No DOF blur visible; no haze.
2. CHARACTERS (first seen in range: C2; C1 first seen before range, design sheet below).
3. ACTIONS:
   - C2 walk-in: start ≤366 (enters right edge f366), legs: lifted curved leg f366-368, legs straight/passing f369-374, back leg lifts f375-378 → ~9 f between lifts [uncertain, partly off-frame], 2 drawn leg poses per step; body translates smoothly (tween slide) while legs swap; feet slide [uncertain]. Head turns 3/4 → front at f373 (snap).
   - C2 lean-in (react/peer): start 379, travel 379-381, held lean 381-385 (torso bent ~35-40° toward C1 [estimate from f383 silhouette], back leg held lifted), return 386-390, settle 391 (first held). motion_type tween (bean torso bends, drawing of face unchanged). No squash/stretch, no smear.
   - C1 show-phone (point/show, class "other: show phone"): start 385, end 391 (first held). Phone rotates through 5 distinct angles in 5 f (385 near face, 386 tilted, 387 at cheek, 388 raised, 389 upright, 390 screen out) — redraw/1-frame steps; anticipation 0, travel 5 f, overshoot 0, settle 1 f. Arm jointed, elbow ≈90° at extreme [estimate].
   - HOLDS: C1 364-384 (21 f; face changes 378-383), C1 391-411 (21 f), C2 391-411 (21 f; blink 394-396), C2 381-385 (5 f, lean held).
4. FACE LOG: C1 364 smug half-lid → 378 half-close → 379 eyes-closed content (379-380) → 381 half-lid → 383 dot-eyes smile (held). C2 369 3/4 suspicious half-lid → 373 front half-lid → 378 smug squint → 380 dot-eyes smile → blink 394 half / 395 closed / 396 half (3 f) → 397 smile. No lip-sync (narrator line).
5. ASSETS: phone in C1's hand (carried, shows beach wallpaper from f389); wall clock static (second hand [uncertain]). No particles.
6. GRAPHIC STYLE: 3D box room (two green brick walls meeting at a corner, blue tile floor), desk + drawer cabinet as true 3D with thick near-black outlines (**desk edge 15-16 px #1d1425/#221425**, f390 x300), brick joints thin 3-6 px in the wall's own darker green (#5a9368-#628974 on #7db888-#90c597). Painted yellow light shaft across the wall (#dcd445) as a flat diagonal band. Palette: wall #84c490, light #dcd445, floor #7a8db7, desk #b5b8bd, C1 shirt #15b0a2. Grade f390: luma 0.58, p2 0.09, p98 0.84, sat 0.39. Clean wall patches Laplacian var 4-19 (Canny 0-3.4 %). No vignette, no bloom, no DOF.
7. CAPTIONS: see caption table (his phone / like / he's on / vacation. / Your new).
8. PICTURE EVENTS [picture only]: C2 footsteps f366-378; lean whoosh f379; phone flip swish f385-390.
9. VISUAL CHANGES: camera change 394 (push begins); pose: 366, 373, 375, 379, 381, 386, 391 (C2), 385-390 (C1); face: 369, 373, 378, 380, 394-397 (C2), 378, 379, 381, 383 (C1). Longest run with only caption changes: none (camera always moving); longest body-still run 391-411.

## S2 (417-482) — boss "Your new job is nothing" with gift box, moth flies out

0. 417-482 (66 f, 2.20 s); in J1 (5 f), out J2 (483-487, 5 f; bridge boss at centre x).
1. CAMERA: one move 413(in blend)-482: tilt down (BG moves up, ty −17.1 % W) + push-in 1.31. Speed f423 0.19 → f456 0.78 (peak, p 0.59) → f476 0.10 → ease-in-out (template err 0.048). Peak f456 sits 1 f before "is" (f457) and 5 f before "nothing." (f461) and the box opening (f460). Not a follow; the boss is held at centre x 0.50 throughout. Hold 0 / moving 66. Depth: door frame (MG), boss (MG), office behind the door (BG, slightly soft [uncertain]). Parallax n/a (no pan ≥ 8 f).
2. CHARACTER: C3 boss — design sheet below (measured f432).
3. ACTIONS: C3 holds box 417-459 (hold 43 f, only mouth changes). Box opening 460-466: front panel drops open 460-462 (hinge down, 3 f, redraw), lid lifted up/right by both hands 463-466 (4 f, rotating ~70° [estimate], hands move with lid); lid held 467-482 (hold 16 f). No anticipation, no overshoot, no squash.
4. FACE: eyes closed-happy ^^ throughout. Mouth: 417 open laugh, 419 small smile, 420 teeth line, 422 open laugh, 428 teeth, **429-456 gritted-teeth grin held (28 f) while the narrator says "your boss says,"**, 457 open smile, 458 open teeth, 462 smaller teeth, 465 gritted, 466-468 open O laugh, 469 open, 470-480 wide teeth grin (held), 481 open, 482 gritted. Lip-sync runs 416-428 (~2.2 f/shape) and 457-469 (~2.2 f/shape); lips only on the quoted line.
5. ASSETS: gift box front panel (rigid rotate, 460-462, 3 f), lid (rigid rotate + translate, 463-466); **moth (flat 2D, beige-grey) flies out f465 → right edge by ~f480**: centre (x,y) 465 (580,1106), 466 (643,1082), 467 (708,1051), 468 (754,1021), 469 (778,989), 470 (791,960), 471 (800,934), 472 (809,918): rises up-right, ease-out (dx 63,65,46,24,13,9 px/f); wing flap 2-f loop on ones (bbox height 96/56/91/67/94/80 alternating).
6. STYLE: door and frame thin outlines (~3 px), box thick outline (≈8-10 px [estimate]); palette: door #c0d9ed, box #841a28, ribbon #8c792c, wall #80bc88, office floor blue; grade f450 luma 0.56, p2 0.10, p98 0.91, sat 0.39. Flat cel colour, box has a lit top face (lighter red) — simple 2-tone shading. Another worker's head peeks from behind the door at right (f432) — joke detail.
7. CAPTIONS: job, / your boss / says, / is / nothing. / Just.
8. PICTURE EVENTS: box front drop f460; lid pop f463-466; moth flutter f465-478 (the "nothing" gag).
9. Changes: camera peak 456; prop 460, 463; FX/creature 465; mouth ~every 2-3 f during quoted line, none 429-456.

## S3 (488-522) — over-shoulder: C2 sits at the taped desk, boss talks in doorway

0. 488-522 (35 f, 1.17 s); in J2, out J3 (523-526, 4 f, bridge taped desk).
1. CAMERA: push-in 1.197, ty +2.6 % W, linear (err 0.029): speed f491 0.24, f505 0.32, f519 0.22. Hold 0 / moving 35. FG = C2's back of head (huge, lower frame), MG = desk, BG = boss in doorway; 3 layers; parallax n/a.
3. ACTIONS: **C2 sit (class sit)**: head top y 489 971 → 490 1030 → 491 1128 → 492 1235 → 493 1296 → 494 1295; start 490, end 493, travel 4 f (steps 59/98/107/61 px → ease-in-out), drop 325 px ≈ 0.58 of the FG head width (~560 px), no anticipation (f486-489 flat), no overshoot, no squash; motion_type tween (rigid slide, drawing unchanged), on the word "sit" (f487)+3 f. HOLD C2 494-522 (29 f). Boss talk-gesture: left arm out palm-up 488-498, arm changes 499-500, out again 501-510, down by 512 [uncertain ±2 f, small figure]; boss hold 512-522.
4. FACE: boss eyes ^^; lip-sync run 488-~511 (mouth shape every ~2-3 f [uncertain]: 489 gritted, 490 open teeth, 493 open, 494 wide O, 495 teeth, 499 O, 500 teeth ...), teeth grin held 512-519, gritted 520-522.
6. STYLE: wall calendar "APR MON 7" (in-world lettering, red header), cardboard boxes, open door; desk top with yellow tape outlines. Grade f505 luma 0.56, p2 0.07, p98 0.86, sat 0.31.
7. CAPTIONS: sit / here / until / six and / you're.
8. PICTURE EVENTS: sit thump f493.

## S4 (527-575) — empty desk with tape outlines, phone lights up with payroll

0. 527-575 (49 f, 1.63 s); in J3 (4 f), out J4 (576-579, 4 f, bridge phone).
1. CAMERA: one move: near-still f527 (speed 0.046) → slow push 529-545 (scale 1.165) → fast push 546-575 (scale 2.76, tilt ty −5.8 % W); total push-in **3.2×** in 49 f; speed f531 0.13 → f551 1.48 → f566 2.27 (peak, p 0.80) → f575 1.19; **ease-in** (err 0.054) with the last ~9 f decelerating into the dissolve. Peak f566 = 3 f before "paid" (f569): the camera hit lands on the noun. Hold 1 f (527) / moving 48. Locked: phone stays at frame centre x 0.50 (camera pushes on it). POV arms (two dark sticks with ball hands) at the bottom edge slide out of frame as the push grows (f541-561).
3. ACTIONS: none by characters (POV arms only drift with the push).
5. ASSETS: phone screen on: f544 black → **f545 lit** (1-frame snap) showing "9:41 / PAYROLL DEPOSIT / +$4,850 / deposited". Cable + white charger block (static).
6. STYLE: desk top light grey #c6c6c6 with yellow masking-tape outlines (#d8c978) of the missing monitor/keyboard/mouse = visual joke "job is nothing"; desk edge outline 15+ px near-black (#1f1726); wall #7aba88; door #7493c9. Grade f551 luma 0.59, p2 0.09, p98 0.78, sat 0.34. Phone UI is clean flat UI art (no outline).
7. CAPTIONS: thinking, / Wait, / I'm / getting / paid.
8. PICTURE EVENTS: phone notification f545; push whoosh f546-575 (peak 566).

## S5 (580-601) — CU C2 grinning with phone

0. 580-601 (22 f, 0.73 s); in J4, out J5 (602-606, 5 f).
1. CAMERA: push-in 1.106, linear (err 0.039): 0.27 / 0.30 / 0.20 %W/f at 10/50/90 %. Hold 0 / moving 22. C2 held centre, head 68 % W (CU). Light yellow shaft on wall at left; "OUT OF ORDER" printer (in-world sign, black-on-yellow condensed sans) at right.
2. C2 CU measured here (see sheet).
3. ACTIONS: body hold 580-601 (22 f); only the face changes.
4. FACE: 580 (from J4) O-eyes + wavy "~" mouth (stunned), 582 O-eyes + teeth grin, 583 dot eyes + wide teeth grin (held to 606). Swaps on ones, no in-betweens.
6. Grade f591 luma 0.56, p2 0.10, p98 0.92, sat 0.34. Warm orange rim/tint on the head's upper left (light-shaft spill, #fe-ish orange glow) — head takes scene light.
7. CAPTIONS: for / this. / At / first.

## S6 (607-640) — overhead: C2 and a green-shirt worker sunbathing on the floor in a sun patch

0. 607-640 (34 f, 1.13 s); in J5, out J6 (641-647, 7 f, palette flip).
1. CAMERA: top-down (≈ 70-90° down, frame rotated so the room reads diagonal ~35°), push-in 1.188, linear (err 0.014): 0.22 / 0.29 / 0.23. Hold 0 / moving 34. Parallax n/a.
3. ACTIONS: both characters hold 607-640 (34 f) — no body change, no face change (sunglasses, smile). Small pink cocktail umbrella/drink and a desk fan beside them (fan blade motion not resolvable [uncertain]).
6. STYLE: warm sun patch on floor/desk (#fae298 / #e1cd92) as a flat painted light area; floor tiles #628cd6/#89aad3; card boxes; grade f624 luma 0.58, p2 0.10, p98 0.87, sat 0.39.
7. CAPTIONS: first / it's / paradise.

## S7 (648-726+) — first-person walk through the office; coworkers turn to stare

0. 648-≥726 (79 f in range); in J6 (641-647, 7 f); continues after range (push into the phone inbox from f713, phone fills frame ~f745).
1. CAMERA (POV walk): 
   - m1 648-709: forward dolly + pan right: tx −21.3 % W, ty +9.7 % W, scale 1.51, rot −6.9° (slight roll or wide-lens perspective [uncertain]); speed 10/50/90 %: 0.50 / 0.63 / (f700) 0.37; linear-ish.
   - **Walk bob** (screen-locked KEN mug tracked by template, R ≥ 0.6): vertical sine, top at f660, 675, 690, 705 → **15 f per step**, 27 px peak-to-peak (y 1299-1326); horizontal sway x 714↔726 with a **30 f period** (12 px p-p). Smooth sine, not drawn steps.
   - m2 710-726+: tilt down + push (ty −10.5 % W, scale 1.47) as the POV hand raises the phone; speed 0.35 (f710) → 1.97 (f718) → 1.67 (f726); ease-in, continues past range.
   - Parallax (f660→f672): window/skyline −14 px x, near filing cabinet −75 px x +92 px y → **FG:BG ≈ 5:1** (forward dolly); 4 layers (FG cabinet/chair + held mug, MG cubicles + coworkers, far coworkers, window skyline). Wide lens (~18-24 mm feel: strong ceiling-grid convergence). No DOF blur; bright high-key ceiling.
   - Follows: none (POV); mug locked to screen (held prop), phone enters from bottom f713.
3. ACTIONS: purple coworker head+body turn to camera **snap f682** (back → front with glasses in 1 f) = VO "starts" f682 (0 f); white-shirt coworker at desk: head snap f693 (back → front O-eyes) then torso rotates 693-697 (tween/redraw, 4 f), held from 697 — VO "staring" f692 (+1 f); green-shirt coworker head snap f709 (VO "you" f709); yellow coworker face swap f700. POV mug lowers out of frame 714-719 (accelerating). POV hand raises phone 713-726+. HOLDS: purple 648-681 (34 f) and 683-726 (44 f, camera only); white-shirt 648-692 (45 f), 697-726; yellow 648-699; green 648-708.
4. FACE: cat figurine (maneki-neko) eyes ^^ → O at **f658**; purple 682 stern flat face + glasses; white-shirt 693 O-eyes worried; yellow 700 ^^ → O-eyes; green 709 glasses neutral. All hard swaps.
5. ASSETS: KEN mug (held, sine bob, then lowering: (714,1421) (715,1447) (716,1503) (717,1589) (718,1699) (719,1818) centre y → quadratic fit 11.4 screen-H/s², R² 0.999 = accelerating exit); phone (rigid translate up + scale, ease [uncertain]); cat figurine (static, face swap).
6. STYLE: true-3D office set, white ceiling grid #e8e8ea, saturated blue carpet #1644ce/#1753e5, orange-red cubicle panels, skyline window band (flat blue building cards); furniture outlines thick near-black (10-23 px at f687, e.g. cabinet 21-26 px), in-world signs "TEAM PARTY", "READY", "KEN" (rounded bold sans), cork board. Grade f687 luma 0.64, p2 0.11, **p98 1.00** (clipped whites), sat 0.33.
7. CAPTIONS: Then / your coworkers / start / staring / when you walk / past.
8. PICTURE EVENTS: footsteps on each bob low (≈ f653, 668, 683, 698, 713); stare stings f658 (cat), 682, 693, 700, 709; phone raise whoosh 713-726.

---

## Character design sheets

**C1 desk slacker** (first seen before range, f337; measured f400 full res, crop y300-1500): head round, H = 203 px (18.8 % W) at y 920 (fill x 292-489), outer 212 px; head+hair height 225 → aspect ≈ 1.06 incl. hair [fill top hidden by hair]. Fill #fed78a (warm yellow-peach). Outline #2b1311, **variable: 16 px on the left side, 5-6 px on the right** (7.9 % / 2.7 % H). Hair: brown cap #643615 with 2-3 light strands, sits over the top third. Eyes: black ovals ~4 % W, no highlight; brows none; nose none; mouth line smile/ smirk. Neck none. Torso: teal bean #15b0a2, ~0.98 H tall, ~0.91 H wide, **white gloss stripe along the right edge**. Arms jointed 2-segment black lines 16-18 px (8-9 % H), elbow ~90° holding phone; hands black balls ~15 % H. Legs jointed black lines, knee bent (feet up on desk), shoes brown soles #7c544a seen from below (~0.4 H tall incl. heel; sole view, so not a foot-size measure). Shading: flat + gloss stripe; sits on a 3D chair, takes scene light (yellow shaft). Costume cue: feet on desk + phone.

**C2 office worker "you"** (first f366; measured f400 MS and f590 CU):
- f400: H = 306 px (28 % W; fill x 722-1027 at y 950). Head nearly circular, fill #cfd3de cool white with lilac shade on left (#bab6d7). Outline #201825, **22-25 px left / ~18 px right** (7.5 % / 5.9 % H). Black hair cap #000600 with white gloss strands, parted, covering the top ~25 % of the head. Torso: blue bean/capsule #3c8bea / #3177d7 with light-blue gloss stripe, height ≈ 330 px = 1.08 H, width 242 px = 0.79 H; striped navy tie, blue lanyard + white ID badge (costume cue). Arm: curved noodle line ~20 px (6.5 % H) running down the torso front, ball hand ~40 px (13 % H). Legs: curved noodle lines 20-24 px (≈7 % H), dark violet #3b3456 on the far leg; foot = flat rounded stub ~80 px (0.26 H) in the walk pose. Leg length (visible back leg) ≈ 0.75 H [partly hidden].
- f590 CU: H = 738 px (68 % W; fill x 217-954 at y 1000). Outline **60 px left / 18 px right** (8.1 % / 2.4 % H) — crescent stroke. Eyes black vertical ovals 109 px tall (14.8 % H), 65-77 px wide (≈9.5 % H), spacing 222 px centre-to-centre (30 % H), eye centre ≈ 51 % of head height above chin; no pupils/highlights; no brows (in this pose), no nose; wide teeth grin with 4-5 white tooth blocks. Fill aspect ≈ 0.98 (fill height ~720 / width 738). Orange rim tint top-left from the light shaft. Hands black balls gripping the phone (f590).
- Shading: flat fill + soft lilac gradient on the shadow side + gloss stripes on hair and shirt; takes scene tint; no cast shadow visible on the floor in S1 (soft blue floor shadow under the legs at f373-380 [uncertain]).

**C3 boss** (first f412 in J1; measured f432): head inverted-egg/bean (wider at the top), H = 423 px (39 % W; fill x 323-745 at y 860); fill height 389 → aspect 0.92. Fill #e8e6e7 near-white. Outline **9 px left / 26 px right** (2.1 % / 6.1 % H), #1e141c. Hair: grey cap with silver strands, centre part. Eyes ^^ arcs (closed-happy) ~18 px stroke; mouth: gritted teeth grid / open laugh / teeth grin. Suit navy #261829 with red tie (seen when the box opens, f465+). **Hands yellow mittens** (#e8b81c-ish, ~13 % H each) — not dark. Legs: two straight black sticks 25-26 px (6.1 % H), rigid, ~0.35 H apart; feet off-frame. Torso hidden by the box in S2; in S3 a navy bean torso with red tie, ~0.9 H tall [estimate, small figure]. Costume cue: grey hair + suit + gift box.

**C4 coworkers** (first f644-648, S7). Purple coworker measured f690: H = 296 px (27 % W; fill x 39-334 at y 920), fill height 270 (aspect 0.91). Outline 5-6 px left / 17 px right (2 % / 5.7 % H). Black hair cap, grey rectangular glasses, small "o" mouth, stern brows. Torso purple bean #af73f7 with gloss, height 270 px = 0.91 H, width 212 px = 0.72 H. Arms: noodle lines with ball hands (holding a cup). Legs: straight black sticks 17-18 px (6 % H), length 385 px = **1.30 H**; feet flat stubs ~60 px = **0.20 H**; total height (head top to sole) 960 px = **3.24 H**. Others same construction, colour-coded shirts: yellow #cbb444, green, orange, white shirt + red tie with brown hair.

**C5 green-shirt sunbather** (S6, f607): yellow-peach head with brown hair like C1 but a green (not teal) shirt — same as C1 [uncertain]; sunglasses. **Prop character: maneki-neko cat figurine** (S7) with gold coin, swappable eyes.

---

## Caption events (hard swaps, no pop/scale; white heavy rounded sans, black outer stroke + soft shadow; cap height ≈ 54 px ("Just" J top 1323 → baseline 1376 at f479), baseline y 1376 = 71.7 % H; centred)

| on | off | text | dwell f | VO word f | offset f (on − word) |
|---|---|---|---|---|---|
| 361 | 373 | his phone | 13 | his 361 | 0 |
| 374 | 377 | like | 4 | like 374 | 0 |
| 378 | 385 | he's on | 8 | he's 377 | +1 |
| 386 | 405 | vacation. | 20 | vacation 385 | +1 |
| 406 | 415 | Your new | 10 | Your 407 | −1 |
| 416 | 430 | job, | 15 | job 417 | −1 |
| 431 | 441 | your boss | 11 | your 433 | −2 |
| 442 | 454 | says, | 13 | says 443 | −1 |
| 455 | 460 | is | 6 | is 457 | −2 |
| 461 | 478 | nothing. | 18 | nothing 461 | 0 |
| 479 | 486 | Just | 8 | Just 481 | −2 |
| 487 | 491 | sit | 5 | sit 487 | 0 |
| 492 | 495 | here | 4 | here 491 | +1 |
| 496 | 503 | until | 8 | until 496 | 0 |
| 504 | 522 | six and | 19 | 6:00 503 (tsv text "6:00.", then "And" 520) | +1 |
| 523 | 526 | you're | 4 | you're 523 | 0 |
| 527 | 541 | thinking, | 15 | thinking 526 | +1 |
| 542 | 555 | Wait, | 14 | Wait 544 | −2 |
| 556 | 561 | I'm | 6 | I'm 557 | −1 |
| 562 | 567 | getting | 6 | getting 561 | +1 |
| 568 | 577 | paid | 10 | paid 569 | −1 |
| 578 | 582 | for | 5 | for 579 | −1 |
| 583 | 594 | this. | 12 | this 583 | 0 |
| 595 | 600 | At | 6 | At 597 | −2 |
| 601 | 615 | first | 15 | first 602 | −1 |
| 616 | 623 | it's | 8 | it's 619 | −3 |
| 624 | 646 | paradise. | 23 | paradise 625 | −1 |
| 647 | 660 | Then | 14 | Then 650 | −3 |
| 661 | 682 | your coworkers | 22 | your 662 | −1 |
| 683 | 690 | start | 8 | starts 682 | +1 |
| 691 | 704 | staring | 14 | staring 692 | −1 |
| 705 | 717 | when you walk | 13 | when 705 | 0 |
| 718 | 732 | past | 15 (ends after range) | past 718 | 0 |

Detector (white-with-dark-outline mask IoU in the caption band) confirmed every swap frame above; changes at 650-660 and 684-694 were false alarms from the white office background. 33 events in range (32 starting in range). Captions carry through every dissolve at full opacity. Offset median −1 f (range −3…+1). Text differs from the tsv three times ("six and" vs "6:00." + "And"; "start" vs "starts"; "your coworkers" vs "coworker") — the tsv or the captions are wrong [uncertain]; caption "this." and "At" sit over C2's body (f583-600), i.e. captions are allowed over a character's torso/phone.

## Counts summary
- Frames viewed 363/363. Shots touching range 7 (5 complete). Joins 6 (all dissolves, 4-7 f, median 5). Camera moves 9 (S1 m1, m2; S2; S3; S4; S5; S6; S7 m1, m2; the S7 walk bob is a component of m1). Characters with design sheets 5 (C1-C5) + cat prop. Actions 14. Holds 18. Face events 45. Lip-sync runs 3. Assets 8. Caption events 33.
- Visual-change classes (in range): camera start/change 9; character pose 14; face swap/blink 45; prop/FX 8 (box panel, lid, moth, phone screen, mug lower, phone raise, cat eyes, POV arms); text 33. Longest run with no character or prop change: S6 607-640 (34 f; only camera push + captions "first"→"it's"→"paradise.").

## NEW vs master guide (with evidence)
1. **Crescent outline**: every head outline in this range is strongly variable, thin on one side and ~3× thicker on the other: C1 5-6/16 px (f400), C2 18/25 px (f400) and 18/60 px (f590 CU), boss 9/26 px (f432), purple 5/17 px (f690) → thin side 2-2.7 % H, thick side 5.7-8.1 % H. Guide m.6 calls this a "weak tendency +2.5 px"; here it is consistent and large. The thick side is not always the same screen side (C1/C2 left, boss/purple right).
2. **Prop/furniture ink is thick**: desk edge 15-16 px #1d1425 (f390 x300, y1469-1483 and 1665-1680), office cabinets 10-26 px (f687). Guide m.1 says set lines 2-3 px; that holds only for wall brick joints here (3-6 px, own darker green, f390 x200).
3. **Clean set surfaces**: walls are flat painted tiles; clean-patch Laplacian variance 0-27 (f390, f505, f551, f591, f624, f687 patches without lines/characters), far under the guide's 75-142 [uncertain: patches chosen by eye from the fixed grid].
4. **Gloss stripe on clothing and hair**: white/light specular stripe along one edge of every bean torso (C1 f400, C2 f400, purple f690) and white strands on hair caps — not pure flat colour.
5. **POV walk camera**: first-person shot with a screen-locked held mug, sine bob 15 f/step, 27 px p-p vertical, 30 f / 12 px lateral sway (f648-713), mug exits with 11.4 H/s² acceleration (f714-719), then the POV hand raises the phone into an in-shot push transition.
6. **Stare reveal on the word**: four coworkers + a cat figurine swap from back/^^ to staring faces one after another (f658, 682, 693, 700, 709), each hard 1-frame swap, two landing on the VO word (0 and +1 f). Stagger 7-15 f.
7. **Dissolves shorter**: 4-7 f (median 5) here vs guide default 6-12 (median 9). All 6 joins are dissolves, placed on word onsets (J1 0 f, J3 0 f, J5 0 f, J2 +2, J4 −3; J6 −9).
8. **Boss hands are yellow mittens** (f432), not the dark mittens of m.2. **Feet 0.20-0.26 H** (purple f690, C2 f400) vs guide ≤ 0.12 H. Legs 1.30 H, total 3.24 H (purple f690) — top of / slightly above the guide's 2.4-3.2 H.
9. Lip-sync freezes on a held mouth (gritted grin 429-456, 28 f) during the narrator's tag "your boss says," between two quoted fragments — confirms "lips only on quoted lines" with a concrete hold behaviour.
10. Sit = rigid 4-frame ease-in-out slide down (f490-493), no anticipation, no overshoot (guide c: anticipation 3 f → travel 8 f → settle 1 f; here anticipation 0 and travel 4).
11. In-world UI screens drawn as clean flat app UI without outlines (payroll notification f545, inbox f721+), and in-world signs (calendar "APR MON 7", "OUT OF ORDER", "TEAM PARTY", "READY", "KEN").
12. Highlights clip in the white office: p98 1.00 at f687 (guide e: soft roll-off).

## CLONE SPEC (most codable parameters from this range)
1. dissolve_len = 4-7 f, median 5 (J1-J6).
2. join_on_word_onset = within ±3 f for 5 of 6 joins (J1 412/"new" 412; J3 523/"you're" 523; J5 602/"first" 602).
3. camera_never_still = 0 hold frames in 6 of 7 shots; 1 f in S4 (camA speed ≥ 0.05 % W/f).
4. slow_push_rate = scale 1.10-1.20 per 22-35 f, linear (≈ 0.45-0.55 %/f) (S3, S5, S6).
5. hit_push = 3.2× in 49 f, ease-in, speed peak 3 f before the noun "paid" (S4, f566 vs f569).
6. tilt_push_reveal = tilt 17 % W + push 1.31 over 66 f, ease-in-out, peak at the reveal word (S2, f456).
7. parallax_truck = FG:BG 2.1 (S1 f370→400); forward dolly FG:BG ≈ 5 (S7 f660→672).
8. pov_walk_bob = 15 f per step, 27 px (2.5 % W) vertical p-p, 30 f / 12 px lateral sway, sine (S7 f648-713).
9. head_outline = crescent: thin side 2-2.7 % H, thick side 5.7-8.1 % H (5 heads, f400/f432/f590/f690).
10. prop_outline = 10-26 px near-black #1d1425 on furniture; brick joints 3-6 px in surface's own darker hue (f390, f687).
11. torso = 0.91-1.08 H tall, 0.72-0.79 H wide bean with one gloss stripe (C2 f400, purple f690).
12. limbs = noodle or jointed lines 6-9 % H; ball hands 13-15 % H (dark) or yellow mittens (boss); feet 0.20-0.26 H stubs.
13. legs 1.30 H, total height 3.24 H (purple f690).
14. CU eyes = 14.8 % H tall, 9.5 % H wide, spacing 30 % H, centre 51 % of head height above chin (C2 f590).
15. face_swap = hard 1-frame swaps; blink 3 f (half/closed/half, f394-396).
16. lipsync = ~2.2 f per mouth shape on quoted lines; mouth held fixed during narrator tags (f429-456).
17. stare_cascade = 5 hard head/face swaps staggered 7-15 f, landing 0-1 f on the VO words (f658-709).
18. sit = rigid slide 4 f ease-in-out, 0 anticipation, 0 overshoot (f490-493).
19. captions = 1-3 words, swap −3…+1 f vs word (median −1), dwell 4-23 f, cap 54 px, baseline 71.7 % H.
20. moth_gag = flat 2D creature, wing flap 2-f loop on ones, ease-out flight up-right (f465-472).

## Open [uncertain] items
- S1 start frame (before range) not verified; the auto candidate at 283 is outside my range.
- Join edges ±1 f (camera motion confounds the weight fit; J1 f411 shows a very faint ghost).
- C2 walk cadence (~9 f between leg lifts, partly off-frame) and whether feet slide.
- Boss talk-gesture timings in S3 (small figure).
- S7 roll −6.9° (true roll vs lens perspective in the tracker).
- Set Laplacian values: patches chosen by eye from the grid, not by the strict tool.
- Caption/tsv word mismatches ("six and", "start", "your coworkers").
- Torso lean angle of C2 (~35-40°) and C1 elbow (~90°) estimated from silhouettes, not measured with a protractor tool.
- Desk fan motion in S6 not resolvable.
- C5 identity (C1 in a different shirt or a different character).

## Vocabulary groups per shot (one line each)
- T/LM: all shots — caption system as in the caption table (heavy rounded sans, white, black stroke + shadow, cap 54 px, centred, baseline 71.7 % H, hard swap, tracking default); in-world lettering: S3 calendar (bold red header), S5 "OUT OF ORDER" (black condensed caps on yellow), S7 "TEAM PARTY"/"READY"/"KEN" (rounded bold), S4/S7 phone UI (system-style sans).
- C: S1 green/yellow/blue analogous-cool with yellow accent; S2 red box accent on blue/green; S3 green + blue + red tie; S4 grey desk + yellow tape + violet phone; S5 white head + blue shirt + green wall; S6 warm yellow sun patch on blue (complementary); S7 white + saturated blue carpet + orange-red cubicles. Luma 0.56-0.64, sat 0.31-0.39, p2 0.07-0.11, p98 0.78-1.00.
- S: round/bean shapes; heads crescent outline; props thick near-black ink; walls thin same-hue joints; no paper/grain texture.
- CL: S1 two-shot left/right; S2 centred symmetric MCU in door frame; S3 OTS FG head bottom, boss centred in door; S4 centred hero prop top-down; S5 centred CU; S6 diagonal top-down two-shot; S7 one-point-perspective aisle, held mug lower right. Lower caption band kept mostly clear except S5.
- DL: soft ambient key, painted yellow light shafts (S1, S5, S6), gloss stripes, no bloom, no vignette, no DOF blur, no haze; whites clip in S7.
- CM: see camera rows; push-ins dominate; one tilt-push reveal; one POV dolly walk; no handheld shake (bob is smooth sine), no whip.
- MD: dissolves 4-7 f; snaps for faces/turns; tween slides for sit/lean; 2-f flap loop; sine bob; ease-in hit push.
- CH: see sheets; head:body ≈ 1:2.2 (purple 3.24 H total); face swaps every 1-15 f in active passages; blinks 3 f.
- IA: 3D-rendered sets + flat 2D characters; in-world UI screens; maneki-neko figurine; gift-box gag; tape-outline desk gag.
- AV: joins and swaps on word onsets; [picture only] events listed per shot.
- EXTRA: captions overlap a character's torso in S5 (f583-600).
