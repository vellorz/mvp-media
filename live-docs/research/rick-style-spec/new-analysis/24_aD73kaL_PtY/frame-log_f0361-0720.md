# Frame log: 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views), frames 361-720
- Video: 1080x1920, 30 fps, 1783 frames. Range f361-f720 = 12.000-23.967 s (360 frames).
- Method: all 360 frames viewed on contact sheets sheet_f0361-0384 to sheet_f0697-0720 (15 sheets). Context sheets also viewed: sheet_f0337-0360 (before) and sheet_f0721-0744 (after).
- Tools: per-frame mean abs luma diff on 135x240 frames (f355-725, file /root/work/zoom/24_diff.txt). Least-squares blend-alpha fit, frame = A + a(B-A), run at each join candidate. White-pixel caption-band diff (y 650-720 @540) to find caption swap frames. `rea-video tiles` at 12.55-13.0 s, 14.65-15.25 s and 18.85-19.25 s. Full-res PNG frames f372, 400, 420, 470, 505, 525, 585, 640, 670 and 705 via ffmpeg, measured with PIL (getpixel, row run-lengths, median-cut 6-colour palettes, luma/sat percentiles). Face-crop montage f404-478. Words file for VO times.
- Not available: no rea-video decompose package exists at /root/work/out/24_aD73kaL_PtY/. I checked at the start and again near the end; only 10_, 14_ and BF_ folders exist. So there are no rea-video shot notes to agree or disagree with.
- Frame n = time (n-1)/30 s. The px values are @1080x1920 unless marked @540.

## Shot table
| # | frames | t start-end (s) | dur f / s | in | out | content |
|---|---|---|---|---|---|---|
| P | ...-369 (in range 361-369) | ...-12.267 | 9 in range | (before range) | dissolve 362-369 | tail of previous shot: DAYS SINCE LAST CRASH "0" sign, tyre stack, road |
| 1 | 362-522 | 12.033-17.367 | 161 / 5.37 | dissolve 8 f | dissolve 6 f | Roadside oak. A worker nails up a giant marquee arrow plus a HIT THIS TREE sign, a hi-vis official presents it, DON'T is added, the light goes from day to dusk, and two cars crash into the tree |
| 2 | 517-663 | 17.200-22.067 | 147 / 4.90 | dissolve 6 f | dissolve 6 f | Tow truck (TREE TOWING / CASH ONLY). The driver climbs out, walks forward with a lawn chair, sits by the road and rakes in money in sunglasses |
| 3 | 658-687 | 21.900-22.867 | 30 / 1.00 | dissolve 6 f | hard cut | Low angle on the sheriff asleep in his patrol car under the SHERIFF'S OFFICE sign; he wakes |
| 4 | 688-732 (in range 688-720) | 22.900-24.367 | 33 in range (45 total) | hard cut | dissolve at f732 (after range, from context sheet) | Chase cam behind the sheriff car driving into town, with a smoke plume on the horizon |

Joins with a first blended frame in range: 4 (3 dissolves, 1 hard cut). That is 4 joins in 12.0 s = 3.3 per 10 s.

## Join verification (auto candidates in /root/work/joins/24_aD73kaL_PtY.auto.csv)
| auto start,len | verdict | measured | evidence |
|---|---|---|---|
| 360,10 | CONFIRMED dissolve | first blended frame f362, last f369, 8 f | alpha fit f361 .03, f362 .11, .19, .34, .47, .60, .73, .87, f369 .95, f370 .98. The curve has soft shoulders and a linear core, the same as the guide's curve. On the sheet, the ghost tree trunk is visible f362-368 and the faint red DAYS sign is still visible at f368. |
| 442,16 | REJECTED as a join: in-shot lighting ramp | day to dusk relight f441-460, about 19 f, camera continuous | alpha rises smoothly .07 to .77 but the residual grows (6 to 21), so it is not a two-image mix. On the crop montage f442-450 the DON'T plank lowers continuously into the panel (f443 above, f444 touching, f445 inside); no double image at any frame. The sky darkens progressively: f400 luma 0.50 vs f470 0.27. |
| 515,6 | CONFIRMED dissolve | f517-522, 6 f | alpha .12 .29 .47 .65 .82 .91 (f523 .96). Sheet f517: ghost TOWING letters at bottom; f522 clean. Auto start is 2 f early (within ±2). |
| 656,4 | CONFIRMED dissolve, longer than auto | f658-663, 6 f | alpha .11 .35 .60 .80 .90 .96. Sheet f659-661: double image of the money shot and the sheriff car. |
| 685,4 | CONFIRMED join, retyped HARD CUT | cut between f687 and f688 | luma diff f688 = 69.7, against ≤12 for neighbouring frames. Alpha f687 .00, f688 .97. Auto start is 3 f early: the detector smeared a hard cut into a 4 f blend. |
| (missed) | none added | - | No other diff spike in range. f378-388 (diff up to 37.6) is a continuous fast camera pull-back: the tiles at 12.55-12.98 s show the scaffold and hi-vis man sliding in smoothly, no double image. f564-610 (diff about 20-25) is a continuous orbit: tiles 18.85-19.25 s show smooth motion. f600 to f601 (driver standing, then seated) is a pose pop inside a continuous camera move (diff 17.4, no spike). |

Join after range (context): f732, 2 f (auto 732,2). Sheet f732 to f733 shows the chase cam cut to a side view of the sheriff car with a purple pedestrian and a YOUR SPEED sign. It looks like a near-hard 2 f join; not analysed further (outside range).

---
## Shot P (tail, f361-369), short block
0. Last 9 frames of a slow push/drift on the DAYS SINCE LAST CRASH "0" sign. It dissolves out f362-369 (8 f). Bridge: the "0" digit (round, centre x≈0.45 W, y≈0.45 H on sheet f361) is overlaid by the worker's round head at the same spot (sheet f364-366: head sits inside the "0"). Caption "So" (on ≤f353, off f363) spans the join.
Sections 1-11: same look as shot 1 (day exterior). Visual changes in range: only the dissolve. Longest static run: n/a (it is all blend).

---
## Shot 1: f362-522 (12.033-17.367 s, 161 f, 5.37 s)
**0. Timing.** In: dissolve f362-369 (8 f), bridge "0" digit → head. Out: dissolve f517-522 (6 f), bridge lit arrow signboard → TREE TOWING signboard (both boards in the upper third; loose match). Takes inside the shot:
- T1a f362-377: slow drift/push on the worker on the ladder at the trunk. The camera is already moving at f370.
- T1b f378-388: fast eased pull-back plus pan left, 11 f. Diff peaks at 37.6 on f382. It reveals the wire-frame arrow scaffold, the road and the hi-vis official (who enters at f385-388).
- T1c f389-440: slow drift while the arrow pops in and is dressed.
- T1d f441-460: drift through the in-shot day-to-dusk relight (about 19 f).
- T1e f460-497: eased pull-out with a slight tilt down. The tree shrinks from about 45 % W to 25 % W of the trunk area (sheet f459 vs f497), revealing road and lanes. Car 1 enters at f478, car 2 at f492.
- T1f f498-522: slow settle/drift into the dissolve.

**1. Typography.** Captions use the house style (see caption list). Measured on f372 "the town": white glyph rows y 1324-1376, so ascender/cap height ≈ 52 px @1920 (2.7 % H). x-height ≈ 40 px (y 1336-1376). Baseline y 1376 = 71.7 % H. Text spans x 376-698 = 322 px (29.8 % W), centred at x 537 (49.7 %). Black outline/shadow rows reach y 1385, so stroke plus drop ≈ 6-9 px. Heavy rounded geometric sans, about 800-900 weight, lower case as spoken, 1-2 words. Word space "the|town" ≈ 25-30 px (row scan at y 1350). Tracking 0 (default). No hierarchy, glow or animation; hard swap.

In-world text (separate system):
- "DAYS SINCE LAST CRASH" red sign: condensed sans, white on red (tail shot).
- "HIT THIS TREE" panel, drops in at f407 and stays to the end of the shot (116 f). Slab/display serif in red plus dark brown, on a cream board with a red frame, letterpress/wood-type feel.
- "DON'T" plank, appears at f424 and slots in at f445 (98 f to shot end). Red condensed slab.
- None of it is screen-locked; all of it is lit in the 3D scene.

**2. Colour.**
- Day, f400: luma 0.50, sat 0.31, p2 0.115, p98 0.944. Palette (median-cut): #2f3025 24 %, #947368 20 %, #9b947f 16 %, #ddd2b9 16 %, #8c5c49 12 %, #b1c19f 12 %.
- f420 adds warm #ddb288 / #e9e0bb (lit arrow).
- Point samples f372: bark #907852, #7a623c, #b4a188; wheat field #e3c276; sky #bcc8da.
- Dusk, f470: luma 0.27, sat 0.29, p2 0.093, p98 0.765. Palette #302a29, #211f1a, #4e3f37, #685644, #af9577, #4e2c25.
- Night crash, f505: luma 0.22, sat 0.24, p2 0.092, p98 0.724.
- Harmony: analogous warm (brown/olive/cream) with saturated red-and-cream marquee accents (5-10 %). After the relight it becomes a complementary blue-grey dusk sky against warm bulb light.
- The dusk/night values fall below the guide (luma ≥ 0.33, p98 ≥ 0.84): see NEW.

**3. Composition.** The trunk is the vertical axis: centre-left in T1a (x≈0.3 W), centre in T1c-d. Focal point moves from worker (right third, f370) → arrow (left half, f390+) → crashing cars (lower right, f478+).
- Depth: FG grass and the road edge; MG the tree, arrow, two characters and the electrical box at left; BG fence, wheat field, sky and distant tree line.
- Density at f420: about 12 props (tree, ladder, tool belt, arrow, HIT panel, scaffold struts, light clamps, electrical cabinet, fence, posts, road, grass clumps).
- The lower 30 % (road/grass) stays calm under the caption band.
- Hi-vis man is framed bottom-left with look-room to the right toward the arrow. The arrow's own curve is a giant leading line pointing at the trunk.

**4. Illustration and character.**
- Set, OWNER PRIORITY A:
  - The tree is true 3D. The bark is sculpted geometry with vertical grooves plus painted dark dashes/ticks (crop f372 x 180-460, y 700-1500: groove darks #7a623c against ridge lights #b4a188, with short dark dash marks about 3-6 px). That gives a hand-carved, drawn feel without ink lines.
  - No ink outline on the tree silhouette, branches, fence or road. Edges are defined by 3D shading and value contrast.
  - Grass is dense stylised cards with a strong yellow-green gradient (tip highlight #b1c285 range).
  - Leaves are clumpy, toon-like masses with darker painted cores.
  - The arrow is a glossy 3D marquee prop: red rim, cream inner channel, emissive bulbs. Highlights on the bulbs, no other specular.
  - The road is plain grey with painted white/yellow lines, flat.
  - Geometry is perfectly straight CG (road edge, sign panel), but the tree is irregular and hand-sculpted. Shading comes from 3D lighting (cast shadow of the tree on the field, sheet f370-377), not painted into the texture.
- Characters:
  - Worker in orange hard hat (green shirt, tool belt): round white head, outline dark. Legs bend at the knee about 90° on the ladder (f372 crop: left leg up on a rung). Arms are noodle tubes, elbow bent reaching up to the clamp.
  - Hi-vis official (white helmet, yellow vest): bean/tube torso about 60-70 % of head width, stick legs (very thin, about 3-4 px @540), arms out at f418 (presenting pose, elbows bent).
  - Head width in this wide: worker about 12 % W (f420 sheet), hi-vis about 10-11 % W, so in the guide's wide range.
- Faces (hard swaps, no in-betweens; f404-478 montage at 2 f steps):
  - Hi-vis: f388 neutral; f404 skeptical half-lid looking up; f412 head-tilt sideways glance; f418 ^^ closed-eye grin, held to about f483; f486 round O-eyes shock, held to f516.
  - Worker: f370 deadpan half-lid; about f395 squint/frown; about f405 annoyed brows; f460 smirk; f463 ^^ grin (sheet). The worker frames are [uncertain ±2 f]: small at sheet resolution.
- Asset types: characters are 2D drawn cards; set and props are 3D.

**5. Lighting, 3D, camera.**
- Day: key is warm sun from upper left/back, giving a long cast shadow of the trunk across the field (f370). Soft fill, contact shadows under the characters (f420).
- f441-460 relight: the sky goes grey-violet, the sun drops, the marquee bulbs become the key emitter with bloom (f466+). A headlight glow on the road appears at f489-492.
- No vignette in day; mild darkening at the corners in night frames [uncertain].
- DOF: background field soft, slight blur on far trees.
- Lens: about 30-35 mm feel, perspective.
- Camera moves as in the T1 takes. All eased; T1b has a fast centre (diff 36-38 over f381-386) and slows into f388.

**6. Motion.**
- Arrow appears at f390 with a scale pop and settle f390-393 (diff 10.3, then 17-24 at f393-395 as it settles/drifts).
- Bulbs switch on f401-402, then chase.
- HIT panel drops in at f407 and settles by about f409.
- DON'T plank lowers on a cable f424-445 (about 21 f, eased to a stop).
- Cars are physics-like: car 1 drives in f478, hits about f484, rocks back with debris f486-497. Car 2 enters FG at f492 and rear-ends at about f497-500. Leaves/debris particles f493-510.
- Character poses snap (1-2 f). Animation is on ones for camera and props.
- No squash/stretch, no motion blur on characters; light motion blur on the cars at f478-482.

**7. Tracking.** None. Captions are screen-locked.

**8. Cuts/transitions.** Dissolve in (8 f), dissolve out (6 f). The in-shot relight replaces a time-dissolve.

**9. Overlays.** No graphic overlays (the arrow is an in-world 3D prop). Captions only. No grain or chromatic aberration.

**10. Audio** [uncertain: picture only]. VO: "the town nails a giant flashing arrow to it so nobody can miss it. Yet the crashes double. The tow". Implied SFX: hammer/sparks f379-386, bulb buzz/switch-on f401, two crash impacts about f484 and f497.

**11. Visual-change log.**
- Camera, 5: f362 drift (in motion); f378 fast pull-back/pan start; f389 slow drift; f460 pull-out start; f498 settle.
- Character, 6: f378 worker hammering arm; f385 hi-vis enters frame; f418 hi-vis arms-out present pose; f459 worker turns/leans; f484 hi-vis recoil; f497 second flinch [uncertain].
- Face, 9: f388, 395, 404, 405, 412, 418, 460, 463, 486.
- Prop/FX, 14: f379 sparks; f380 scaffold appears; f390 arrow pops; f401 bulbs on; f407 HIT panel; f424 DON'T plank starts; f442 relight starts; f445 plank seats; f478 car 1 in; f484 impact; f489 headlight sweep; f492 car 2 in; f497 impact; f500 debris/leaves.
- Text pops: 13 captions (f364-511).
- Longest run with frame diff < 2.0 (nothing moving): 5 f (ends f375).
- Median frame diff: 8.5.

**Vocabulary (T, LM, C, S, CL, DL, CM, MD, CH, IA, AV, EXTRA).**
- T/LM: as in section 1 and the caption list. Reveal is a hard swap, mean −1.05 f before the word; safe area x 50 %, baseline 71.7 % H.
- C: as in section 2. Palette shift inside the shot (day → dusk → night); no gradient overlays.
- S: rounded shapes on characters and the arrow; monoline character outline; set has no outline; texture is sculpted bark plus painted ticks; no grain or halftone.
- CL: 9:16; one focal point per take; FG/MG/BG; caption band clear.
- DL: sun key → emissive bulbs plus headlight; contact shadows; bloom on bulbs; slight DOF; no grain.
- CM: pull-back, pan, pull-out; no roll, no handheld, no zoom.
- MD: eased moves; prop pop with overshoot (arrow f390-393); stagger of props (f390 arrow, f401 bulbs, f407 panel, f424 plank: about 8-17 f apart).
- CH: head:body about 1:2.
- IA: in-world signs carry the joke (HIT THIS TREE → DON'T HIT THIS TREE).
- AV: crash hits land near "crashes" (VO 16.00 s = f481; impact f484, +3 f).
- EXTRA: the sign gag is built in 3 staged prop beats synced to words: arrow on "giant" (f388 word / f390 pop), bulbs/panel on "flashing" (f406 word / f401-407), DON'T on "to it / so nobody" (f424-445).

---
## Shot 2: f517-663 (17.200-22.067 s, 147 f, 4.90 s)
**0. Timing.** In: dissolve f517-522 (6 f). Out: dissolve f658-663 (6 f), bridge head → head (tow guy's head at x≈0.8 W, y≈0.47 H → sleeping sheriff head with Zs, x≈0.6 W, y≈0.6 H) [uncertain, loose].
- T2a f522-528: slow push on the driver in the cab (CU, the cab fills the frame).
- T2b f529-550: long eased pull-back plus descend (22 f; diff peaks at 28.9 at f535).
- T2c f551-563: near hold while the driver opens the door and climbs out.
- T2d f564-610: arc/orbit left with a truck-in as the driver hops down toward the camera. 47 f, diff 20-25 throughout, ease-out f600-610. It ends low at a 3/4 angle with the crashed blue car in the BG (revealed f583).
- T2e f611-657: slow drift on the seated driver while money accumulates.

**1. Typography.**
- Captions: as in shot 1.
- In-world text:
  - "TREE TOWING / $ CASH ONLY $" roof board, visible f517-657 (141 f). Red and dark-teal hand-painted slab serif/western, with green $ glyphs, on a cream board. It reads clearly at f523-535 at about 40 % W.
  - Door "TOWING 24 HR": white condensed sans with yellow "24 HR".
  - DON'T HIT THIS TREE board in the BG, f577 onward.

**2. Colour.** f525: luma 0.60, sat 0.30, p2 0.129, p98 0.974. Palette #653630, #9f766b, #feeccb, #9aabc3, #dfbdae, #ebe4d2. f585: luma 0.47 sat 0.32 p98 0.970. f640: luma 0.51 sat 0.28. The truck is saturated red with a white bed; the driver is in teal (#06807 6 sample at f585 x620,y1150 = rgb 6,128,118), with green/white checker chair and green money. The palette flips back to bright day after the dissolve: the time cut is done by the join, not by a ramp.

**3. Composition.**
- T2a: CU, board at top third, face centre-left.
- T2d-e: driver central or right-of-centre, with the road as a strong diagonal leading line from lower left. The crashed blue car sits upper-left at the vanishing point and the tree/arrow is the upper-centre landmark, a 3-layer joke stack (cause, victim, profiteer).
- Density f640: about 14 items (tree, arrow sign, truck, blue car, steam, chair, money stack, flying bills, fence, field, road lines, gravel shoulder, grass, clouds).
- Headroom about 25 % in T2e.

**4. Illustration and character.**
- Set, OWNER PRIORITY A:
  - The truck is clean CG with soft gloss; there is a specular sheen on the red door (f525 highlight #feeccb band). No ink lines on the vehicle.
  - The gravel shoulder is a displacement/normal-map texture with visible stone relief (f585 lower half), which reads as illustrated stipple.
  - Grass is the same stylised cards as shot 1. The road is flat.
  - The board's lettering is hand-painted with uneven baselines; it carries the "drawn" feel.
  - Shading is all 3D lighting (sun from upper right, shadows on the road from the tree).
- Character, tow driver, measured f585 (row scans at 1080 px):
  - Head left edge at x 549. Outline run 9 px at y 1000; column x 640 shows the cap-top outline at 8 px and the chin outline about 8 px.
  - Head width ≈ 230-265 px = 21-25 % W (a medium-wide, below the guide's MS range of 30-39 %).
  - Head fill #FDF6F3 (rgb 253,246,243). Cap white with a red band; brown hair tuft.
  - Body is a bean/pear: about 175 px wide at mid torso (y 1150: outline 539 → 707), so about 70 % of head width. Widest at the hip and rounded at the hem: a full semicircle bottom, no corners.
  - Arms are noodle tubes about 15 px thick (y 1150 runs at x 504 and 747, 15 px each), elbows bent about 90° with hands on hips (f585), dark outline colour.
  - Legs are straight sticks 13-15 px (y 1400 runs at x 562 and 672) with no feet drawn. When seated (f601+) the knees bend about 100-110° and the shins angle forward.
  - Line of action: slight lean back when seated (f625-657).
  - Body poses: in cab (f522-546), climbing out (547-556), reach/arm wave (557-566), hop forward (567-572), stand hands-on-hips (573-599), seated (600/601, a 1-frame pop), money toss (612+). That is 7 poses in 147 f, about 21 f per pose.
  - Overlap/follow-through: the chair swings behind him as he walks (f570-582); bills fly with follow-through.
- Faces: baseline f522 smug half-lid smile; then f553 squint grin, f555 smirk, f562 angry-brow grin, f571 grin, f572 smug, f578 eyes-closed content, f579 smug, f590 ^^, f601 "o" mouth with round eyes, f612 round eyes plus open mouth, f625 sunglasses grin, f631 wide toothy grin. 12 swaps in 4.9 s = 2.4/s.

**5. Lighting, 3D, camera.** Bright sun key from upper right/behind, so faces are backlit and the rim is soft. Sky luminous. Contact shadows under the chair. Bloom on the sky edge. Faint aerial haze on the far field. Camera moves as in T2a-e; parallax is strong in T2d (the tree trunk sweeps across the frame from right to left, f571-577).

**6. Motion.** The camera eases in and out on every take. The character hops down in about 5 f (f567-572) with no squash. The seated pose pops on 1 frame (f600 → f601). Money bills are particle-like, tumbling on ones (f609-657), and a stack grows in his lap (f631-657). Steam rises from the blue car's hood as a loop (f595-657).

**7. Tracking.** None.

**8. Cuts.** Dissolves in and out (6 f each).

**9. Overlays.** None besides captions.

**10. Audio** [uncertain: picture only]. VO: "truck guy starts parking out there with a lawn chair, and he's never made more money in his life. Eventually,". Implied: a door creak at f547, money flutter f609+.

**11. Visual-change log.**
- Camera, 5: f522, 529, 551, 564, 611.
- Character, 8: f547, 553, 562, 567, 572, 590, 601, 612.
- Face, 12: listed above.
- Prop/FX, 8: f547 door opens; f562 chair appears; f583 crashed car revealed; f595 steam visible; f601 chair under him; f609 bills start; f625 sunglasses; f633 money pile grows.
- Text pops: 17 captions (f512-652 overlap).
- Longest run with diff < 2.0: 3 f (ends f617). Median diff 11.4.

**Vocabulary.** Same as shot 1 for T, LM, S, DL (no night), CM (adds orbit/arc), MD (adds 1-frame pose pop), CH (head:body about 1:2.2 standing). IA: the business sign plus "CASH ONLY" carries the gag. AV: the seated pose lands on "never" (f601 = word f601, 0 f). EXTRA: money rain as a particle system.

---
## Shot 3: f658-687 (21.900-22.867 s, 30 f, 1.00 s)
**0. Timing.** In: dissolve f658-663 (6 f). Out: hard cut f687/688, landing exactly on the VO "drives" (22.90 s = f688; 0 f). One take: slow low-angle drift (diff about 5-6 throughout).

**1. Typography.**
- Caption as house style.
- In-world: "SHERIFF'S OFFICE" hanging board with a star, f658-687 (30 f). Yellow/cream heavy slab serif on dark green #436651-range with a yellow border.
- Star decal on the car door.
- "SHOULDER" storefront sign (BG, partially cropped).

**2. Colour.** f670: luma 0.43, sat 0.39, p2 0.113, p98 0.941. Palette #7ba7cf 20 %, #1f2f2c 19 %, #2b4a36 17 %, #454d45 15 %, #dcdacd 15 %, #6381a1 14 %. Point samples: sky #64a0db, car white #f6f4f2, car green #264f34. Green/white car against cyan sky, with a warm brick accent (red-orange storefronts).

**3. Composition.** Worm's-eye low angle: the board fills the top-right corner and the car door the lower third. The sheriff's head is just below centre (x≈0.4-0.6 W). The diagonal of the roof bar leads to the head. BG storefront row.

**4. Illustration and character.**
- Set, OWNER PRIORITY A: the clean-CG look is strongest here. Storefronts are low-poly boxes with tiled brick textures (f670 crop: regular brick pattern, no wobble). The car has true glossy paint with reflections in the windows. No ink lines on the set or the car. Light bar is emissive red/blue.
- Sheriff:
  - Round head with a brown 3D-shaded hat with a toon outline, plus yellow aviator glasses and a mustache.
  - Head width ≈ 320 px = 30 % W (c670 estimate from crop x 160-320 @540-scale, [uncertain ±20 px]).
  - Body not visible.
- Faces: f658 asleep (Zs); f663 eyes closed, mustache droop; f669 wakes, flat deadpan; f675 irritated half-lid. That is 3 changes in 1 s.

**5. Lighting/camera.** Hard sun, sky gradient. Slow drift/push. No DOF on BG, which reads sharp.

**6. Motion.** Zs float and fade f658-662. The head lifts at f669 (pose change).

**7. Tracking.** None.

**8.** Dissolve in, hard cut out.

**9.** None.

**10.** VO "Eventually, the sheriff". Implied snore.

**11. Visual-change log.**
- Camera, 1 (drift).
- Character, 1 (f669 head lift).
- Face, 3.
- Prop/FX, 1 (Zs fade).
- Text pops: 3 (f673, f676, f686).
- Longest static run: 1 f (diff < 2.0 only at isolated frames). Median diff 5.0.

**Vocabulary.** Same as shot 2 for T/LM. C: cooler palette, a complementary green-red accent. CM: low angle, about 24 mm feel. EXTRA: shortest shot in range (1.0 s), below the guide's minimum of 1.5 s.

---
## Shot 4: f688-732 (22.900-24.367 s; f688-720 in range, 33 f)
**0. Timing.** In: hard cut on "drives" (0 f). Out: f732 join (after range). One take: a chase cam behind the car. The camera loses speed relative to the car, so the car shrinks from about 45 % W (f688) to about 22 % W (f720). This is an eased pull-away (diff 7 → 12 at f693-697, then decaying to about 5 by f708).

**1. Typography.** House-style captions sit on the car's back window at f700-720 (white on light grey, still legible thanks to the outline). In-world text: "SHERIFF" on the tailgate, plate "SO 1142", f688-720 (33 f), tiny.

**2. Colour.** f705: luma 0.56, sat 0.29, p2 0.147, p98 0.923. Palette #5b8ecc, #868fa3, #4c4c59, #c3cbcd, #92a9c1, #7e9dc2. Blue sky, grey road, double yellow line accent, dark grey-blue smoke plume #96a5c4.

**3. Composition.** One-point perspective: the road's vanishing point sits at the centre horizon, and the double yellow lines are leading lines to the car and on to the smoke plume (the story's next destination). Symmetric centre axis. Storefronts frame left and right. Density about 15 elements (buildings, factory tower, smoke, tree, lamp posts, clouds).

**4. Set, OWNER PRIORITY A.** Clean CG town: flat-shaded box buildings with simple window and awning modules, no outlines, perfect straight geometry. The smoke is a volumetric/sim plume. The road is flat grey with crisp painted lines. Nothing is drawn or painted-looking here, apart from stylised clouds (flat cards with soft edges). No characters visible.

**5.** Sun key from front-left, a hard car shadow on the road. Aerial haze at the horizon. No vignette.

**6.** The car moves smoothly; slight body roll [uncertain].

**7.** Tracking: the camera follows the car (a follow cam, not graphic tracking).

**8.** Hard cut in.

**9.** None.

**10.** VO "drives out to see what's going on." Implied engine.

**11. Visual-change log.**
- Camera, 1 (pull-away eases out about f708).
- Character, 0. Face, 0.
- Prop/FX, 1 (smoke plume billows continuously).
- Text pops: 5 in range (f696, 700, 708, 712; plus "drives" carried over from f686).
- Longest run with diff < 2.0: 2 f. Median diff 5.4.

**Vocabulary.** CM: follow/chase cam at about 1.5 m height, about 28 mm. Other groups the same as shot 3. EXTRA: the destination (smoke) is planted in BG before the narration names it.

---
## Caption event list (f361-720)
Carry-in: "So", on ≤ f353 (context sheet), off f363, VO 11.90 s (f358).

| on | off | text | dwell f | VO word time | offset f (on − word frame) |
|---|---|---|---|---|---|
| 364 | 375 | the town | 12 | 12.10 (f364) | +0 |
| 376 | 387 | nails a | 12 | 12.60 (f379) | -3 |
| 388 | 402 | giant | 15 | 12.90 (f388) | +0 |
| 403 | 414 | flashing | 12 | 13.50 (f406) | -3 |
| 415 | 423 | arrow | 9 | 13.90 (f418) | -3 |
| 424 | 432 | to it | 9 | 14.10 (f424) | +0 |
| 433 | 439 | so | 7 | 14.50 (f436) | -3 |
| 440 | 453 | nobody | 14 | 14.60 (f439) | +1 |
| 454 | 458 | can | 5 | 15.10 (f454) | +0 |
| 459 | 465 | miss | 7 | 15.30 (f460) | -1 |
| 466 | 470 | it. | 5 | 15.50 (f466) | +0 |
| 471 | 477 | Yet | 7 | 15.80 (f475) | -4 |
| 478 | 496 | the crashes | 19 | 15.90 (f478) | +0 |
| 497 | 511 | double. | 15 | 16.60 (f499) | -2 |
| 512 | 521 | The tow | 10 | 17.10 (f514) | -2 |
| 522 | 528 | truck | 7 | 17.40 (f523) | -1 |
| 529 | 534 | guy | 6 | 17.60 (f529) | +0 |
| 535 | 543 | starts | 9 | 17.80 (f535) | +0 |
| 544 | 555 | parking | 12 | 18.10 (f544) | +0 |
| 556 | 559 | out | 4 | 18.50 (f556) | +0 |
| 560 | 564 | there | 5 | 18.60 (f559) | +1 |
| 565 | 569 | with a | 5 | 18.80 (f565) | +0 |
| 570 | 578 | lawn | 9 | 19.00 (f571) | -1 |
| 579 | 589 | chair | 11 | 19.30 (f580) | -1 |
| 590 | 594 | and | 5 | 19.70 (f592) | -2 |
| 595 | 598 | he's | 4 | 19.80 (f595) | +0 |
| 599 | 611 | never | 13 | 20.00 (f601) | -2 |
| 612 | 617 | made | 6 | 20.40 (f613) | -1 |
| 618 | 621 | more | 4 | 20.60 (f619) | -1 |
| 622 | 630 | money | 9 | 20.70 (f622) | +0 |
| 631 | 637 | in his | 7 | 21.00 (f631) | +0 |
| 638 | 652 | life. | 15 | 21.30 (f640) | -2 |
| 653 | 672 | Eventually, | 20 | 21.80 (f655) | -2 |
| 673 | 675 | the | 3 | 22.50 (f676) | -3 |
| 676 | 685 | sheriff | 10 | 22.60 (f679) | -3 |
| 686 | 695 | drives | 10 | 22.90 (f688) | -2 |
| 696 | 699 | out | 4 | 23.20 (f697) | -1 |
| 700 | 707 | to see | 8 | 23.30 (f700) | +0 |
| 708 | 711 | what's | 4 | 23.60 (f709) | -1 |
| 712 | 720 | going | 9 | 23.70 (f712) | +0 |
Summary: 40 caption events in range (f364-720). 1-2 words each; 8 of the 40 have two words.
- Offset: mean −1.05 f; range −4 to +1. 15 events are 0 f, 2 are late (+1), and 22 are early by 1-4 f.
- Dwell: mean 8.9 f, median 9, range 3-20 f. Rate 40 / 357 f = 3.4 captions/s.
- No gaps: each caption swaps directly to the next.
- Captions stay on top at full opacity through all 3 dissolves (f364 "the town" on at mid-dissolve; "The tow" f512-521 spans the f517 join; "Eventually," f653-672 spans the f658 join).

## Visual-change log: counts summary
| shot | frames | camera | character | face | prop/FX | captions | longest run diff<2.0 | median diff |
|---|---|---|---|---|---|---|---|---|
| P (tail) | 361-369 | 0 | 0 | 0 | 0 | 1 | n/a | - |
| 1 | 362-522 | 5 | 6 | 9 | 14 | 13 | 5 f | 8.5 |
| 2 | 517-663 | 5 | 8 | 12 | 8 | 17 | 3 f | 11.4 |
| 3 | 658-687 | 1 | 1 | 3 | 1 | 3 | 1 f | 5.0 |
| 4 | 688-720 | 1 | 0 | 0 | 1 | 5 | 2 f | 5.4 |
| total | 360 f | 12 | 15 | 24 | 24 | 40 | 5 f | - |

The combined change rate is 75 non-caption events in 12.0 s = 6.3 per s. The longest stretch of nearly static frames anywhere in range is 5 f (0.17 s).

## rea-video agreement notes
There is no decompose package: /root/work/out/24_aD73kaL_PtY/ does not exist (checked at start and end). No shot ids exist to compare against. `rea-video tiles` was used on 3 windows; it confirmed that f378-388 and f564-610 are continuous moves, not joins, and that f441-460 is a relight, not a dissolve.

## NEW vs master guide (with evidence)
1. **Time-of-day change done as an in-shot relight, not across a join.** Day → dusk f441-460 (about 19 f) while the camera keeps drifting and props keep animating. Luma goes 0.50 (f400) → 0.27 (f470) → 0.22 (f505). The guide (§b "Time/mood dissolve", §a rule 15) says palette flips happen across a join. The auto detector flags this as a 16 f blend (false alarm).
2. **Night/dusk grade below guide limits.** f470 p98 0.765 and f505 p98 0.724, luma 0.22-0.27 (guide: p98 ≥ 0.84, luma 0.33-0.56). Rick lets a dusk crash beat go dark and low-key, with the marquee bulbs as the only bright source.
3. **Hard cut placed exactly on the verb.** f687/688 lands on "drives" (VO 22.90 s = f688, 0 f), same object (sheriff car) side → rear. The guide lists hard cuts only for comic snaps or bookends; here it is an action-continuity cut on the motion word.
4. **Short shot.** Shot 3 is 30 f (1.0 s), below the guide's 1.5 s minimum.
5. **Clean-CG sets are accepted by Rick in town scenes** (owner priority A). Shots 3 and 4 have no ink lines and no painted texture: perfect box buildings, tiled brick, glossy car paint with reflections (f670, f705). The "drawn" feel in this video comes only from (a) sculpted, irregular hero organics (the oak bark at f372: grooves plus painted dark ticks, #7a623c / #b4a188), (b) hand-lettered in-world signs with uneven baselines (TREE TOWING f523, HIT THIS TREE f407), and (c) the 2D characters. This contradicts guide §e "painted surfaces" for these shots.
6. **Prop gag built by staged 3D pops synced to words.** Arrow at f390 on "giant" (f388); bulbs at f401 and panel at f407 around "flashing" (f406); DON'T plank f424-445 on "to it… nobody". Pops are about 8-17 f apart. The arrow is an in-world 3D marquee, not an overlay arrow; this supports rule 16 but adds the staging cadence.
7. **One-frame pose pop.** The driver goes from standing (f600) to seated in the chair (f601) in a single frame, inside a continuous orbit, landing on "never" (f601). The guide states pose snaps of 1-4 f with anticipation; here there is no anticipation.
8. **Long orbit take.** f564-610 (47 f) arcs about 90° around the walking character with a truck-in. The diff stays 20-25 the whole time, so the camera is in fast motion for 1.6 s. The orbit reveals a 3-layer joke (tree sign, crashed car, profiteer) in one frame (f601-657).
9. **Caption timing slightly earlier than the guide.** Mean −1.05 f, with 22 of 40 captions early by 1-4 f; max early −4 ("Yet", f471 vs word f475). This is within the guide's −3…+4 range except for one −4.
10. **Head size in this video's "MS" is smaller than the guide's.** Tow driver at f585 has head width about 21-25 % W while the full body is visible (guide MS 30-39 %). Outline 8-9 px @1080 = about 3.5 % of head width (guide ≈ 2.5 %).
11. **Join count and bridges.** 3.3 joins per 10 s fits. Bridges: 1 strong shape match ("0" digit → round head, f362-369), 2 loose (board → board, head → head), 1 hard cut. That is 1/3 strong among the dissolves, below the guide's ≥ 50 %.
12. **Dissolve lengths:** 8, 6 and 6 f. All inside the guide's 4-14 f, at the short end.

## Open [uncertain] items
- The worker's (orange-helmet) face-change frames f395 and f405 come from sheet resolution only (±2 f).
- The bridge for the f658 dissolve (head → head) is a loose positional match.
- Sheriff head width (≈ 30 % W) is estimated from the crop, not a row scan.
- Night-frame vignette is not measured.
- Car body roll in shot 4 is not measured.
- f732 out-join type (after range) is noted from the context sheet only.
- All audio statements are picture-only inferences.
