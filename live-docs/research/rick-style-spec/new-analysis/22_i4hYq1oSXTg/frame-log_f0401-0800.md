# Frame log: 22_i4hYq1oSXTg, "How One Cart Stopped an Entire Army" (9,235,908 views), frames 401-800
Range: f401-f800 = t 13.333-26.633 s (400 frames, 13.3 s). 1080x1920, 30 fps, 2005 frames total.
Method: all 400 frames viewed on contact sheets sheet_f0385-0408 … sheet_f0793-0816 (17 sheets overlapping the range), plus sheet_f0385-0408 (also before-context, f385-400) and sheet_f0817-0840 (after-context). Singles and full-res grabs used for measures.
Tools: contact sheets; ffmpeg full-res grabs (/root/work/zoom/22_i4hYq1oSXTg_{410,440,520,560,600,640,690,720,760,778,800}.png); python PIL/numpy (frame-difference metric on 135x240 luma for f380-829 = "diff"; caption-band white-mask IoU swap detector = "capdet"; FFT phase-correlation of the top 330 px for camera shift = "phase"; median-cut palette; getpixel hex; luma/sat percentiles); `rea-video tiles` at 1/30 s steps for 14.0-14.8 s, 16.1-16.4 s, 19.0-19.4 s, 25.7-26.1 s (/root/work/zoom/22_i4hYq1oSXTg_tiles_a420_*, _a484_*, _a571_*, _a772_*); words.tsv; joins auto.csv.
rea-video decompose package: no VIDEO.md at the start or at the final check. The folder appeared late with only shots/ stills and stems/, so no rea-video shot agreement is possible (see section "rea-video agreement").

## Verdict on the "no join 440-1104" question
**It really is one long take.** Inside f401-800 there is exactly ONE join: a cross-dissolve f424-434 (11 f) from the "soldier inspects the board" shot into the cart shot. From f435 to f800 (366 frames, 12.2 s, and per the detector continuing to ~f1103) there is no hard cut, no whip, no jump, no flash frame and no dissolve. Evidence:
- diff metric has no isolated spike anywhere 435-800: every high value sits inside a smooth ramp (e.g. 501-552 rises 10.6 → 31.3 and falls back over 50 f = camera acceleration; 586-636 = 20-31 sustained = fast camera move). The only short spikes are 549-550 (31.3, a foreground bolt crossing the lens, luma 118), 775 and 778-779 (19-20, slap FX + screen shake) — all checked frame by frame and all inside continuous action.
- Object continuity across every candidate: the board hole grid and the in-flight bolts carry through 541-553 (FG bolt wipe, sheet 529-552 / 553-576); the inventor's head and the board edge carry through 566-577 (tiles_a571); bolt position carries through the lighting pop at 488/489 (tiles_a484); the soldier, inventor, rope coil and tower carry through the slap 774-782 (tiles_a772).
- What looks like editing is done INSIDE the take by the camera: 8 camera beats (hold → push into the board → under the board → tilt down the sticks → pull back to the inventor → pull out/arc to the soldiers → orbit to the lilac-sky side → shake + crane-up wide). This is the guide's "in-shot move transition" stretched to a whole sequence: the scene changes from MS cart → macro board → macro strings → MS inventor → group → wide fort without a single join.

## Shot table
| shot | frames (visible in range) | t start-end (s) | dur | in | out | camera | complete |
|---|---|---|---|---|---|---|---|
| S1 | (≈394)-434; in range 401-434 | 13.333-14.433 | 34 f in range (≈41 f total incl. dissolves) | dissolve f390-393 (outside range; auto 391/4 f) | dissolve f424-434, 11 f | near-static MS, slow ease-in tilt/pedestal accelerating into the join | no (starts before 401) |
| S2 | 424 (first blended) / 435 (first clean)-800+ | 14.100 / 14.467-26.633 | 377 f from first blend (366 clean) in range; detector says it runs to ≈f1103 (≈22.3 s) | dissolve f424-434 | beyond range (auto candidate f1104, not verified here) | ONE continuous take, 14 camera beats (table in S2 §5) | no (ends after 800) |

Joins with first blended frame in range: 1 (f424, 11 f, cross-dissolve, auto-detected).

---
## S1 — "it gets weirder / He bolts": officer inspects the board, inventor lifts it (f401-434 in range)
### 0. Timing
- First frame ≈394 (first clean frame after the f390-393 dissolve, sheet 385-408), last full frame 423, out-dissolve 424-434. In range: 401 (13.333 s) – 434 (14.433 s).
- Transition in: dissolve, f390-393 (4 f per auto.csv start 391/len 4; sheet shows ghosting f390-393) — outside my range, recorded as context only.
- Transition out: **cross-dissolve f424-434, 11 f** (measured: mean blue of the top-right block 300-520 x 20-90 @540 falls 181 → 78; incoming weight per frame 424 .05, 425 .12, 426 .21, 427 .33, 428 .44, 429 .55, 430 .66, 431 .79, 432 .87, 433 .93, 434 .98, 435 1.0 — the guide's soft-shoulder curve). Phrase onset: "bolts" VO 14.10 s = f424 = first blended frame exactly. Bridge object: the board itself — outgoing board (thrown up toward the cart, centre-right) dissolves into the incoming board on the cart (centre-left, gold glow outline), same object, ~25 % W apart [sheet 409-432 f427-432]. Both shots moving (outgoing tilt still accelerating; incoming has a 1-2 px/5 f drift).
### 1. Typography
Captions "weirder." (f399-417), "He" (418-422), "bolts" (423-432 → continues to 432 over the dissolve, caption at full opacity above the blend). Heavy rounded sans (Montserrat-Black/Arial-Black class), white fill, black outer stroke ≈3-5 px, soft dark shadow below; sentence case with punctuation ("weirder."); one line, centred; baseline y≈1376 @1920 (71.7 % H) [measured f640: white rows 1324-1376]. Cap height ≈52-54 px @1920 (2.8 % H). Tracking ≈0 % (default), kerning default, leading n/a, no ligatures/widows. Hard-swap reveal, 1 f in/1 f out. No in-world text in S1 (banner pictogram only, outside S1's framing).
### 2. Color (full-res f410)
Palette (median-cut f410): #2f3529 31 % (shadow grass/fence), #5e4534 20 % (brown fence boards), #9298a3 20 % (stone/sky mix), #5f705a 12 %, #cdc6bd 10 % (white heads/clouds), #867d78 7 %. Point samples: sky #7a83c4 (blue), red tower roof warm red (sheet), officer tunic navy with gold studs. Luma 0.411, p2 0.061, p98 0.980, mean sat 0.444 → inside guide grade. Temperature: neutral-warm sunlight, cool blue sky; harmony complementary (blue sky/navy vs orange roof/gold board). No gradients except sky; no grade ramp.
### 3. Composition
Two-shot MS: officer left third (head centre x≈20 % W, y≈33 % H), inventor right of centre (head x≈62 % W) behind the gold board; board is the focal point (brightest, most saturated, gold #cfa040-ish highlights). Depth: FG grass + small wooden trestle (bottom), MG two characters + board + cart, BG wooden palisade, red-roofed round tower centred on the vertical axis, stone wall right, sky. Headroom ≈25 % (tower occupies it). Lower 30 % = grass + caption, calm. Density ≈12 props (tower, palisade, wall, banners, trestle, board, cart, wheel, helmet, plume, bush, grass). Leading lines: trestle diagonal and palisade top line converge to the board.
### 4. Illustration and character
- Characters: flat 2D cards — white round heads, black monoline outline (≈10-14 px @1080 at this MS; inventor head at f640 measured 12-17 px), dot/oval eyes, single-stroke brows, small "o" mouths. Officer: silver dome helmet with red crest plume and gold ribbon, navy studded brigandine (gold dot pattern), red skirt hem, brown fur collar; inventor: brown hair with white headband, magenta quilted tunic.
- Head width: officer ≈27 % W, inventor ≈21 % W [sheet 409-432 @540: officer head ≈145 px, inventor ≈115 px].
- Faces: officer suspicious half-lid + small "o" mouth throughout (f401-424); inventor half-lid smirk f401-412, glance aside f413-414, head turns to camera with smug "o" f421-424.
- OWNER PRIORITY A (set surfaces), f410 full-res: palisade = brown boards with visible dark plank seams (straight, 3-5 px, near-black) and a painted vertical gradient (darker at top under the rail); the tower = cylindrical CG mesh, plank texture painted in, dark ink line around the roof rim and roof base (≈4 px), roof flat red with soft painted shading; stone wall right = blocks with dark mortar ink lines. Grass = photoreal-ish dense 3D grass blades (the least "drawn" element). Board = flat ochre with ink frame edges and simple holes. Shading from real 3D sun (contact shadows of trestle on grass), gloss: none except metal helmet highlight.
- OWNER PRIORITY B (bodies): officer = bean/tube body, shoulder ≈110 % of head width, hem ≈115 % with a flared red skirt; body leans forward ≈20° from vertical f399-411 (line of action = forward-bent C), straightens f412-416 (1 pose change). Limbs: black stick/noodle lines ≈10-12 px, legs straight with slight knee kink. Inventor: body mostly hidden by board; arms lift board f418-426. Distinct poses: officer 2 (lean, upright), inventor 2 (hold board, lift). Overlap: gold helmet ribbon trails the head turn (secondary motion) f412-416.
### 5. Lighting, 3D, camera
Sun key from upper left (shadows fall right/back), soft sky fill; contact shadows under trestle; mild bloom on the board's gold rim during the dissolve. No vignette (daylight). DOF: none visible (tower sharp). Lens ≈28-35 mm feel, eye level slightly low. Camera: near-static f401-405, then an ease-in vertical move: phase shift (top 300 px @540) 401→406 −1 px, 406→411 −3, 411→416 −5, 416→421 −7, 421→424 −4/3 f — an accelerating tilt/pedestal into the dissolve (guide rule "start the outgoing move 10-30 f before the join": here ≈18 f).
### 6. Motion
Pose-to-pose: officer straightens in ≈4 f (412-416); board rotation 418-426 (≈8 f, eased); character animation on ones for the board, poses held otherwise. No squash/stretch on bodies, no motion blur.
### 7. Tracking
None (captions screen-locked).
### 8. Cuts
In: dissolve f390-393 (context). Out: dissolve 424-434 (11 f) on "bolts".
### 9. Overlays
Caption only. No grain, no CA, no logos.
### 10. Audio
VO: "…it gets weirder. He bolts" (13.00-14.10 s). Words file has a "[music]" token at 14.42 s (f434) → a music event right at the end of the dissolve [uncertain: picture only]. SFX implied: board lift whoosh f418-426 [uncertain: picture only].
### 11. Visual-change log (S1, in range 401-434)
| f | class | event |
|---|---|---|
| 406 | camera-move start | slow tilt/pedestal begins (ease-in) |
| 412-416 | character pose | officer straightens from forward lean |
| 413 | face | inventor glances aside |
| 418-426 | character pose + prop | inventor lifts/rotates the board up toward the cart |
| 418 | text pop | "He" |
| 421 | face | inventor head turns to camera, smug "o" |
| 421 | camera-move change | tilt at its fastest (7 px/5 f) into the join |
| 423 | text pop | "bolts" |
| 424-434 | (join) | cross-dissolve |
Counts: camera 2, character 2, face 2, prop/FX 1 (board flight), text pops 2 in range (+ "weirder." on 399). Longest run with nothing changing but the caption: f401-411 = 11 f (camera drifting ≤0.2 px/f, no pose/face change).

---
## S2 — "the wood onto a cart … slaps his hand so hard": the cart take (f424/435-800+)
### 0. Timing
- First blended frame 424, first clean frame 435 (14.467 s), still running at f800 (26.633 s) and through the after-context sheet (f817-840 = crane-up wide on the cracked fort). In range: 366 clean frames (12.2 s); 377 f incl. the in-dissolve.
- Transition in: cross-dissolve f424-434 (11 f, see S1). Transition out: not in range (auto candidate f1104).
- Takes (camera beats) inside the one shot — boundaries ±2 f from phase/diff:
| take | frames | dur | move | evidence |
|---|---|---|---|---|
| T1 | 435-458 | 24 f | near-hold MS with a 0.2-0.4 px/f drift | phase 435→460 ≤2 px/5 f; diff 2-6 |
| T2 | 459-552 | 94 f | push-in dolly toward the board + descend/tilt down, accelerating (ease-in); arcs right first (459-468, 29 px/5 f lateral) | diff ramps 9 → 31; board grows from 40 % W (f459) to >100 % W (f541) |
| T3 | 553-576 | 24 f | under the board looking up at the bolt tails; slow drift, then tilt up 566-576 to reveal the inventor's headband over the board edge | diff 11-14 then 18-20 |
| T4 | 577-605 | 29 f | tilt down along the sticks following a glowing string loop to the ground | diff 17-25 sustained; the gold loop stays near frame centre-bottom f584-601 (camera follows the object) |
| T5 | 606-640 | 35 f | pull back + truck right along the cart; inventor enters frame right at the crank (f618) | diff 18-31 |
| T6 | 641-707 | 67 f | continued pull-out + arc left revealing the soldiers (f643 →); inventor walks toward camera 668-700 | diff 14-29 |
| T7 | 708-773 | 66 f | low-angle orbit left with a faster lateral burst 708-719 (≈12 px/f @540), tilt/descend 734-745, move 748-757, near-hold 758-773 (≤1 px/f) during the rage FX | phase list (700-773) |
| T8 | 774-800+ | 27+ f | screen shake 776-781 (alternating ±19 px per 2 f), then steady crane-up + pull-out to a wide of the fort (8-9 px/f lateral, continuing past f840) | phase 774-798 |
### 1. Typography
Same caption system as S1 (measured f600 "with a string.": white box x 297-779 = 44.6 % W, centre x 538 = 49.8 %, y 1322-1389 incl. descender; outer black stroke ≈3-5 px; shadow below baseline: luma column under the glyph 39 → 84 → 18 i.e. a dark shadow ≈6-8 px below the stroke). 1-3 words per caption (3 words only for "with a string."). Mean width ≈24-45 % W. Sentence case with punctuation kept ("thin.", "paper,", "touch."); "Wrapped" capitalised although mid-sentence in the transcript ("…thin. Wrapped in paper") — the caption follows sentence starts. Tracking ≈0 %, no animation of tracking, no emphasis colour.
- In-world text / graphics: stylised tiger/dragon banners (blue with white beast + gold chevron) on the gate wall, legible as pictograms only; red maker's mark (characters/"ロ"-like glyph) on each paper-wrapped bolt (f541-575, ≈2 mm-scale detail, unreadable). No signs or documents.
### 2. Color
| frame | content | median-cut palette (share) | luma | p2 | p98 | sat |
|---|---|---|---|---|---|---|
| 440 | MS cart at gate | #2c312e 23, #1a2820 20, #44493c 20, #675d47 16, #9a8d5f 11, #413638 10 | 0.274 | 0.031 | 0.782 | 0.392 |
| 520 | board CU with bolts | #675131 21, #272220 20, #37352c 18, #7b6d45 15, #533c2d 15, #9f915f 11 | 0.301 | 0.055 | 0.775 | 0.439 |
| 560 | under board | — | 0.412 | 0.114 | 0.840 | 0.499 |
| 600 | strings to ground | #5e4a41 23, #342b21 22, #433d2c 20, #3d4b2b 17, #8a7b63 11, #57583c 8 | 0.283 | 0.068 | 0.680 | 0.417 |
| 640 | inventor MS | #3b3634 23, #222c26 22, #56523d 21, #837441 17, #b9aa75 10, #5d3a3b 7 | 0.321 | 0.061 | 0.973 | 0.433 |
| 690 | inventor + soldiers | #344326 22, #1b2e17 21, #7e7c4f 21, #606345 19, #5e433e 9, #b3ae85 8 | 0.346 | 0.042 | 0.978 | 0.473 |
| 760 | rage FX, lilac sky | #262a1c 28, #553e32 21, #ab98ae 19, #64635a 13, #d6c6cd 10, #927c86 8 | 0.396 | 0.038 | 0.974 | 0.348 |
| 800 | crane-up wide | #354a33 28, #606859 17, #9d9694 16, #747e6a 15, #c4b5bc 14, #60514e 9 | 0.445 | 0.084 | 0.880 | 0.337 |
Point samples: board ochre #69451c / #7d4f1c (f520), sky lilac #a892b7 (f760) and #b19ab4 (f800) vs blue #7a83c4 in S1 (f410), grass #31491b.
- The cart/board/strings section (f440-600) is DARK for Rick: luma 0.27-0.30, p98 0.68-0.78 (guide: luma ≥0.33, p98 ≥0.84). The archway behind the cart is the warm emitter (glowing amber interior), the wall is cool grey-violet → complementary warm-gold board vs cool wall.
- In-take palette shift without a join: as the camera orbits (T6-T8) the sky goes from blue (seen in S1 and context) to lilac/pink dusk (#a892b7, first visible f703) and the grade desaturates (sat 0.47 → 0.34) and brightens (luma 0.35 → 0.45). Whether this is a different side of the sky dome or an animated time-of-day ramp cannot be separated from picture alone [uncertain].
- Accents: gold glow on attached props (board rim f429-443, wheel f451-458, string loop f579-601), red rage scribbles (f754-777), magenta shockwave ring (f779-782).
### 3. Composition
- T1 (f440): cart + board at left-centre (board centre x≈30 % W, y≈30 % H), inventor right third leaning on the board; gate archway (warm glow) behind the inventor = frame-within-frame; banner top centre-left. Lower 40 % = grass + cart shafts as leading lines pointing to bottom right.
- T2-T4: the board's hole grid fills the frame (repetition ≈ 10x10 = ~100 holes, f487-500); bolts form converging diagonal lines (vanishing toward the top-left board), extreme low-angle macro. Caption sits on the stick texture (busy background, still readable thanks to stroke + shadow).
- T5-T6: inventor MS right third (head x≈60-70 % W) with the cart's string bundle as left-third FG; then a group composition: inventor centre, 4-7 soldiers in a row behind at mid-height (heads at y≈30-35 % H), rope coil FG bottom right, dirt trail as a leading S-curve from the cart to the inventor.
- T7-T8: low camera with tall FG grass (bottom 35 % of frame), characters in the middle band, wall diagonal leading from top-left to the red tower; final wide puts the inventor tiny on a raised grass disc at frame centre (symmetry), fort fills the top half.
- Density: f690 ≈18 visible props/characters; f800 ≈25 (wall, tower, banners ×3, pagoda gatehouse, 7 soldiers, inventor, cart, rope, slabs, rocks, helmet, mountains).
### 4. Illustration and character
- Characters (flat 2D cards in a 3D set): inventor — white round head with brown hair + white headband (knot tails flick), magenta/crimson quilted tunic (diamond hatch pattern drawn into the fill), brown belt with pouch; soldiers — blue tunic, green tunic with brim helmet (kettle hat), white tunic with turban, navy studded officer with red crest (from S1).
- Measured inventor f640 (MS): head width ≈340 px = 31.5 % W (in the guide's MS band 30-39 %); outline 12 px (left edge, y=800) to 17 px (right edge) dark #2e2d32-ish; face: two thick angled brow strokes, almond eyes with lids, small "o" mouth.
- Head widths: T1 inventor ≈20 % W (f440); T5 ≈31 % W (f640); T6 group ≈17-20 % W (f690); T8 wide ≈5-7 % W (f800).
- Faces (every change seen, inventor = I, soldiers = S): I 433-438 side-glance smug; 439-441 turns front, neutral; 442 smug half-lid; 451-456 looks down at wheel; 457-458 eyes closed (2 f blink/contentment); 459 open half-lid; 468 eyes look right; 469-479 back of head (turns away); 532-546 eyes peeking over board edge (half-lid); 566-576 headband/hair only (head dropping behind the board); 620-622 frown with "o"; 623 squint (effort); 624-631 back of head (cranking); 632-640 determined frown "o"; 641-651 squint; 652-657 neutral half-lid; 673-684 smug, one brow up; 685-688 squint; 689-712 angry brows, gritted "o"; 715-720 angry profile; 721-750 smug profile half-lid; 751-754 angry; 755-777 furious (veins) with snarl; 778 slap face; 793-796 eyes closed smug; 797-800 one eye open; S 648 blue soldier O-eyes; 657 green soldier "o"; 660-672 row of round O-eyes (stagger as they enter); 717-720 green soldier neutral, blue O-eyes; 741 green soldier looks at rope; 753 "o"; 757-764 shocked wide eyes; 765-777 scared; 779-782 open-mouth yell/grin; 783-792 dazed O-eyes; 795-800 grin. ≈37 face states in 366 f = 3.0 swaps/s (top of guide band 0.5-3.4).
- OWNER PRIORITY A (set surfaces):
  - Gate wall (f440 full-res, column x=150 y 0-600): mortar joints are drawn as near-black ink lines 4-7 px wide (luma min 0-11) around blocks of uneven size (block heights 57-97 px), block faces filled with mid-grey (luma 53-83) with painted blotches and lighter top edges — irregular, hand-laid look, not a tiling brick map. At the wide (f800, x=500) the same joints are 2-3 px. Lines are continuous and straight-ish but with slight per-block offsets.
  - Archway: ink outline on the voussoirs, interior painted amber gradient (bright centre → dark rim), acts as the light source.
  - Board (f520 crop): flat ochre fill #69451c-#7d4f1c with a soft painted dark vignette toward the top-left corner, ink frame lines 6-10 px at CU, holes = simple dark ellipses with a single light rim — reads as drawn. No specular.
  - Cart: dark brown beams with near-flat fill and darker edge lines; perfectly straight CG geometry (the most "CG" object after the grass); slight AO at joints.
  - Bolts/sticks: CG cylinders with a bamboo-node texture; paper rocket heads have specular glints (star flashes f479, 514, 517, 518, 522, 523, 528, 573) — real 3D gloss used deliberately as sparkle accents.
  - Grass: dense 3D blades, near photoreal; at the slap (f780+) the ground is replaced by flat-shaded green low-poly slabs with no texture (a stylised "fractured ground" mesh), visibly cruder than the grass.
  - Shading: comes from 3D lighting (sun shadows on grass, AO under cart, cast shadow of the inventor on grass f655-680) plus painted texture gradients on walls/board.
  - Render artifact kept: f488→489 the grass under the cart and the cart bed switch from shadowed dark green to sunlit yellow-green in one frame (shadow-cascade/LOD pop; diff 11.6 → 14.1, mean luma 66 → 71) — not a cut (bolt and board continuous, tiles_a484).
- OWNER PRIORITY B (bodies):
  - Inventor: tunic = leaning bean/teardrop with a pointed hem flap, shoulder ≈60-65 % of head width, widest at mid-belly ≈68 %, hem ≈55-60 % (f640 crop, outline-to-outline 210-230 px vs head 340 px); corners fully rounded except the pointed hem tip. Body leans ≈15-25° (forward C-curve) while cranking (f620-640) and while walking (f670-700). Limbs = black noodle lines ≈12-16 px @1080 in MS; arm bent ≈90-110° at the elbow holding the crank (f640); legs bend at knees in walk (f670-700, stride poses every ≈6-10 f). Hands = round nubs/line ends; feet = small dark ovals. Distinct body poses in range ≈10 (lean on board, bend to wheel, upright, walk-off, crank, turn, walk ×3, slap wind-up, slap, stand on disc), ≈20-40 f per pose. Headband tails = secondary motion (flick on turns f624-632).
  - Green soldier: tube body with brim helmet, ≈90 % of head width at shoulders, straight sides, rounded bottom; crouch pose 742-753 bends the whole body ≈35° forward (line of action = arc), arms reach down; startled straighten 757; recoil with arms thrown up 779-792; helmet flies off as a separate prop (follow-through) 779-806.
  - Background soldiers: rigid tubes, idle, arms raised in a stagger after the slap (f784-800).
### 5. Lighting, 3D, camera
- Key: sun from upper left/back (long cast shadows of characters on grass toward camera-left f655-700), warm emitter in the archway, sky fill. AO under cart and at wall base. Bloom: on the gold glows and the bolt glints. Vignette: subtle in the dark macro section (f520-600, corners darker by eye) [uncertain: not measured]. DOF: shallow in the macro T2-T4 (FG sticks soft, holes sharp), deep in wides. Haze: light aerial haze on the mountains f703-800.
- Lens: macro/wide (≈18-24 mm feel) in T2-T4 with strong perspective convergence; ≈28-35 mm in T5-T8.
- Camera moves: see the take table (§0). Easing: ease-in pushes (T2 accelerates over 94 f), continuous ease-through between beats (no full stops except the 15 f near-hold at 758-773), screen shake 776-781 (≈6 f, ±19 px @540 alternating — guide says Rick never uses shake), crane-up/pull-out 782-840 (wide reveal ≥5×).
### 6. Motion
- Bolts fly in on eased arcs, staggered: 1st at f479-498 (≈20 f, slow), 2nd f499, then a stream accelerating to ≈2-3 new bolts per 6 f by f520-550 (stagger). Each insertion has a glint.
- Gold string loop descends f579-601 (≈22 f, eased).
- Rope coil + dirt trail appear (pop-on growth) f659-672.
- Rage FX f754-777: red scribble "veins" around the inventor (re-drawn every 2 f = boil on twos), dark smoky aura behind him, pebbles levitate and drift (secondary motion), grass under him scorches brown.
- Slap f778: one-frame red swipe arc (smear) + magenta shockwave ring expanding over 4 f (779-782) + helmet tumbling (783-806, arc up-and-over) + ground slabs breaking (780+).
- Characters animated on twos/threes for walks, faces hard-swapped; no squash/stretch on bodies; motion blur only on fast camera (T5) and the FG bolt (f549).
### 7. Tracking
No graphic tracking; captions screen-locked. The camera follows objects (bolt into the hole T2, string loop T4) instead.
### 8. Cuts and transitions
In: dissolve 424-434 (11 f). Inside: none (in-shot camera transitions only, see verdict). Out: beyond range.
### 9. Overlays
Captions only. No arrows, maps, counters, logos, grain or CA. All FX (glows, veins, shockwave) are in-world, composited in 3D space (behind the caption).
### 10. Audio (picture only)
VO f435-800: "the wood onto a cart and into every hole goes something long and thin, wrapped in paper, each with a string. Then he twists all the strings into one rope nobody's allowed to touch. One soldier reaches for it and he slaps his hand so hard" (14.40-26.80 s). 49 words in 12.2 s = 4.0 w/s. Implied SFX [uncertain: picture only]: bolt whooshes + clinks (479-560), crank creak (620-640), rumble/growl under the rage FX (754-777), slap crack + boom (778), debris (780-800). "[music]" token at 14.42 s (f434).
### 11. Visual-change log (S2, f435-800)
| f | class | event |
|---|---|---|
| 435 | camera | T1 near-hold drift begins |
| 433-443 | prop/FX | board's gold attach-glow (pulse peak 442-443) |
| 439-441 | character | inventor straightens from leaning on board |
| 439 / 441 / 442 | face | turn front / neutral / smug half-lid |
| 444 | text | onto |
| 451 | character | inventor bends to the wheel |
| 451-458 | prop/FX | wheel appears with gold glow, bolted on (glow off 459) |
| 451 / 457 / 459 | face | look down / eyes closed / open |
| 452 | text | a cart |
| 459 | camera | T2 push-in starts (arc right 459-468) |
| 466 / 471 / 478 | text | and / into / every |
| 468 | face | eyes right |
| 469-479 | character | inventor turns and walks out of frame right |
| 479 | prop/FX | first bolt enters with a glint |
| 489 | prop/FX | lighting pop (grass/cart bed lit) |
| 491 / 500 / 506 / 516 | text | hole / goes / something / long |
| 499 | prop/FX | second bolt |
| 502 | prop/FX | bolt stream begins (staggered) |
| 514, 517, 518, 522, 523, 528 | prop/FX | glints (6) |
| 530 / 534 | text | and / thin. |
| 532 | face | inventor peeks over board (half-lid) |
| 541 | camera | push accelerates under the board top |
| 548 | text | Wrapped |
| 549 | prop/FX | FG bolt sweeps across lens (wipe-like, 2 f) |
| 553 | camera | T3 under-board drift |
| 558 / 561 | text | in / paper, |
| 566 | camera | tilt up (head reveal) |
| 566-576 | character | inventor head drops behind board |
| 573 | prop/FX | glint |
| 576 | text | each |
| 577 | camera | T4 tilt down the sticks |
| 579-601 | prop/FX | gold string loop descends |
| 585 | text | with a string. |
| 606 | camera | T5 pull back + truck right |
| 606 / 617 | text | Then / he twists |
| 618 | character | inventor enters at crank |
| 620 / 623 / 624 / 632 | face | frown / squint / back of head / determined |
| 624-631 | character | head turns away while cranking |
| 634 / 642 | text | all / the strings |
| 641 | camera | T6 pull-out + arc left |
| 641 / 652 / 657 | face | squint / neutral / neutral |
| 643-672 | character | soldiers revealed one by one (stagger) |
| 648 / 657 / 660 | face (S) | blue O-eyes / green "o" / row O-eyes |
| 658 / 664 / 674 / 683 | text | into / one / rope / nobody's |
| 659 | prop/FX | dirt trail appears on grass |
| 665 | prop/FX | rope coil appears FG |
| 668-700 | character | inventor walks toward camera (3 stride poses) |
| 673 / 685 / 689 | face | smug / squint / angry |
| 693 | prop/FX | scorch hole at inventor's foot |
| 701 / 709 / 712 | text | allowed / to / touch. |
| 708 | camera | T7 orbit burst (708-719) |
| 715 | character | inventor turns to profile |
| 717 / 719 | face (S) | green neutral / blue O-eyes |
| 721 | face | inventor smug profile |
| 724 / 732 / 742 | text | One / soldier / reaches |
| 733 | character | green soldier steps forward |
| 734 | camera | tilt/descend 734-745 |
| 741 / 753 | face (S) | looks at rope / "o" |
| 742-753 | character | green soldier crouches and reaches |
| 748 | camera | move 748-757 |
| 751 / 755 | face | angry / furious |
| 754 | prop/FX | red rage veins start |
| 755 | text | for it |
| 757 | prop/FX | dark aura + levitating rocks + scorch |
| 757 | character | soldier straightens, startled |
| 757 / 765 | face (S) | shocked / scared |
| 758 | camera | near-hold 758-773 |
| 760 | prop/FX | white quill/feather pops up from inventor's head |
| 765 | text | and he |
| 765-777 | character | inventor slap wind-up |
| 770 | text | slaps |
| 776 | camera | screen shake 776-781 |
| 778 | character + FX | slap: red swipe smear |
| 779 | prop/FX | magenta shockwave ring (779-782) |
| 779 | prop/FX | helmet flies off (779-806) |
| 779 / 783 | face (S) | yell/grin / dazed |
| 779-792 | character | soldier recoils, arms up |
| 780 | prop/FX | ground fractures into flat slabs |
| 782 | camera | crane-up + pull-out begins |
| 784 / 787 / 794 | text | his / hand / so hard |
| 784-800 | character | background soldiers raise arms (stagger) |
| 793 / 797 | face | eyes closed smug / one eye open |
| 795 | face (S) | grin |
Counts S2 (f435-800): camera beats/changes 14; character move/pose 17; face changes ≈37 (inventor 24, soldiers 13); prop/FX events 26; text pops 39. Longest run with nothing changing except the caption: **8 f** (f443-450: camera ≤0.3 px/f, no pose/face/FX change) — the camera is otherwise always moving and the 15 f near-hold at 758-773 is filled with boiling rage FX.

## Caption event list (in range; VO word frame = round(t·30)+1)
| on | off | text | dwell f | VO word t (s) | word f | offset f |
|---|---|---|---|---|---|---|
| 399 | 417 | weirder. | 19 | 13.30 | 400 | −1 |
| 418 | 422 | He | 5 | 14.00 | 421 | −3 |
| 423 | 432 | bolts | 10 | 14.10 | 424 | −1 |
| 433 | 443 | the wood | 11 | 14.40 | 433 | 0 |
| 444 | 451 | onto | 8 | 14.80 | 445 | −1 |
| 452 | 465 | a cart | 14 | 15.10 | 454 | −2 |
| 466 | 470 | and | 5 | 15.60 | 469 | −3 |
| 471 | 477 | into | 7 | 15.70 | 472 | −1 |
| 478 | 490 | every | 13 | 16.00 | 481 | −3 |
| 491 | 499 | hole | 9 | 16.40 | 493 | −2 |
| 500 | 505 | goes | 6 | 16.60 | 499 | +1 |
| 506 | 515 | something | 10 | 16.80 | 505 | +1 |
| 516 | 529 | long | 14 | 17.20 | 517 | −1 |
| 530 | 533 | and | 4 | 17.70 | 532 | −2 |
| 534 | 547 | thin. | 14 | 17.90 | 538 | −4 |
| 548 | 557 | Wrapped | 10 | 18.40 | 553 | −5 |
| 558 | 560 | in | 3 | 18.60 | 559 | −1 |
| 561 | 575 | paper, | 15 | 18.70 | 562 | −1 |
| 576 | 584 | each | 9 | 19.30 | 580 | −4 |
| 585 | 605 | with a string. | 21 | 19.50 | 586 | −1 |
| 606 | 616 | Then | 11 | 20.30 | 610 | −4 |
| 617 | 633 | he twists | 17 | 20.60 | 619 | −2 |
| 634 | 641 | all | 8 | 21.20 | 637 | −3 |
| 642 | 657 | the strings | 16 | 21.40 | 643 | −1 |
| 658 | 663 | into | 6 | 21.90 | 658 | 0 |
| 664 | 673 | one | 10 | 22.20 | 667 | −3 |
| 674 | 682 | rope | 9 | 22.50 | 676 | −2 |
| 683 | 700 | nobody's | 18 | 22.80 | 685 | −2 |
| 701 | 708 | allowed | 8 | 23.30 | 700 | +1 |
| 709 | 711 | to | 3 | 23.60 | 709 | 0 |
| 712 | 723 | touch. | 12 | 23.70 | 712 | 0 |
| 724 | 731 | One | 8 | 24.20 | 727 | −3 |
| 732 | 741 | soldier | 10 | 24.40 | 733 | −1 |
| 742 | 754 | reaches | 13 | 24.80 | 745 | −3 |
| 755 | 764 | for it | 10 | 25.10 | 754 | +1 |
| 765 | 769 | and he | 5 | 25.50 | 766 | −1 |
| 770 | 783 | slaps | 14 | 25.70 | 772 | −2 |
| 784 | 786 | his | 3 | 26.10 | 784 | 0 |
| 787 | 793 | hand | 7 | 26.20 | 787 | 0 |
| 794 | 813 | so hard | 20 | 26.60 | 799 | −5 |
Swap frames from capdet (white-mask IoU < 0.5 in band y 655-720 @540) and confirmed on the sheets; capdet missed 471 ("and"→"into") and 664 ("into"→"one"), added by eye. 40 captions (incl. "weirder." starting at 399): dwell 3-21 f, mean 10.4 f; offset −5…+1 f, mean −1.6 f (caption leads the word); 3.0 captions/s; no gaps; captions span the dissolve at full opacity (bolts 423-432). After range: "the whole" 814, "fort" 827, "hears" 840.

## rea-video agreement
/root/work/out/22_i4hYq1oSXTg/VIDEO.md does not exist. At the start the folder was absent; at the final check it had appeared but held only shots/ (first/last stills for shot_001-010) and stems/, with no VIDEO.md, timeline.md or shots/*.md, so the decompose run was still going. No agreement statement is possible (breakdown.json was not read, per brief); `rea-video tiles` was used directly for the boundary checks listed in the header.

## Auto join candidates in range
- f426 len 14 → **CONFIRMED** as a cross-dissolve, corrected to first blended frame 424, 11 f (424-434) by the colour-weight measure (S1 §0). Start within ±2 f of auto.
- Added: none (no missed join in 401-800). Checked and rejected as joins (not in the csv, but suspicious on the diff metric): 488/489 lighting pop; 549-550 FG bolt across lens; 566-577 tilt over the board edge; 775-782 slap FX + screen shake. All are inside the single continuous take.
- Context: f391 len 4 (before range) looks like a real dissolve f390-393 on the sheet.

## Counts summary (f401-800)
- Shots touching range: 2 (S1 partial, S2 partial). Joins with first blended frame in range: 1 (dissolve, 11 f). Joins per 10 s in range: 0.75 (guide 2-4.5).
- S2 = one take, ≥366 clean frames in range (≥12.2 s), ≈670 f / 22.3 s if it runs to the f1104 candidate, with 8 camera takes (T1-T8) averaging 46 f each.
- Change events in range: camera 16, character 19, face ≈39, prop/FX 27, text pops 41 (S1+S2). Change events excluding text ≈101 in 400 f = one visible change every ≈4 f.
- Longest static run: S1 11 f; S2 8 f.
- Captions 40, mean dwell 10.4 f, mean offset −1.6 f.
- Grade: luma 0.27-0.45 across 11 grabs; p98 0.68-0.98; the macro section f440-600 is below the guide's luma/p98 floor.

## NEW vs master guide
1. **One 12-22 s take with no joins** (f435-800+, detector ≈to f1103). Guide: shots 1.5-8.5 s, 2-4.5 joins/10 s. Here the whole "build the cart" beat (9 VO phrases) plays as one camera path, using 8 camera beats as the edit (hold → push-in → under → tilt down → pull back → arc → orbit → shake/crane). The guide's "in-shot move transition 10-35 f" is extended to a whole sequence.
2. **Screen shake** f776-781 (≈6 f, ±19 px @540 alternating) on the slap. Guide: "no handheld … no roll", shake not listed.
3. **Stylised FX layer**: red scribble "rage veins" boiling on twos (f754-777), dark smoky aura, levitating pebbles, scorched ground, white quill pop (f760), red smear arc on the slap (f778), magenta shockwave ring 4 f (f779-782), ground breaking into flat green slabs (f780+), helmet knocked off on a long arc (f779-806). Guide has only dust/snow secondary motion.
4. **Gold "attach" glow** on each newly added part (board 429-443, wheel 451-458, string loop 579-601) — a recurring visual cue for "he adds X" lines.
5. **Specular star glints** on the bolt heads as sparkle accents (8 in 479-573).
6. **Darker macro section**: luma 0.27-0.30, p98 0.68-0.78 in f440-600 (guide luma ≥0.33, p98 ≥0.84). Brighter again in the group/wide (p98 0.97).
7. **Palette shift inside one take**: sky blue #7a83c4 (S1) → lilac #a892b7/#b19ab4 (f703-800) while the camera orbits; saturation drops 0.47 → 0.34. Guide: palette flips happen across joins or as an in-shot dawn ramp.
8. **Render artifact left in**: one-frame shadow/LOD pop at f488→489.
9. **Character locomotion toward camera** (f668-700) and a staggered reveal of a row of soldiers (643-672) inside the move.
10. **Face-swap rate ≈3.0/s** across the take (top of the guide band) while the camera never stops.
11. Caption lead slightly earlier than the guide's typical (mean −1.6 f, two at −5 f: "Wrapped", "so hard"); otherwise the caption system matches the guide exactly (71.7 % baseline, centred, 1-3 words, hard swap).
12. Mixed set language: painted/inked walls (4-7 px ink joints at MS) and drawn board vs near-photoreal 3D grass vs untextured low-poly slabs after the blast — three surface styles in one frame (f780-800).

## Vocabulary coverage (terms not covered above; S1 = S2 unless stated)
- T: typeface heavy rounded sans; classification sans; weight 800-900; width normal; italic none; case sentence; size cap ≈54 px @1920, one level; tracking ≈0 %, not animated; kerning default; leading n/a; word spacing ≈25-30 px [estimate from "with a string."]; baseline 71.7 %, no shift; alignment centre; line length 1-3 words, 24-45 % W; rag n/a; orphans/widows none; ligatures none; glyph variants none; stroke ≈3-5 px black; fill #FFFFFF; gradient fill none; glow none; drop shadow dark, ≈+3…+6 px down, soft; bevel none; extrusion none; text on path none; warp none; mask none; emphasis none.
- LM: hard swap; entrance/exit 1 f; easing none; overshoot none; stagger none; hold 3-21 f; VO sync −5…+1 f (mean −1.6); placement x 50 %, y 71.7 %; reading time ≈0.25 s/word (4.0 w/s).
- C: see §2 tables; dominant/secondary/accent ≈ 45 % green-brown / 35 % grey-ochre / 5-10 % gold-magenta-red; harmony complementary (gold/amber vs cool grey-violet; magenta tunic vs green grass); grade clean toon with lifted blacks except the macro section (p2 0.03-0.07); highlight roll-off soft; tint shifts to lilac late; vibrance moderate; gradients: sky, archway glow.
- S: shape language round (heads, holes, rope coil, wheel) + rectangular (board, cart, wall blocks); line weight consistent per scale (12-17 px MS heads, 4-7 px set ink at MS, 2-3 px in wide); outline colour near-black; outline variation scales with distance; taper none; corner radius rounded on characters, sharp on cart; silhouettes clear; negative space small; texture: quilted hatch on tunic, painted blotches on stone, bamboo nodes on sticks, no grain/halftone.
- CL: 9:16; thirds + centre axis (final wide symmetric); margins: caption band kept clear of faces except f690-700 where the rope coil and caption overlap; golden ratio not used; repetition (≈100 holes, ≈60 bolts, row of soldiers); rhythm: a visible change every ≈4 f; cropping: inventor cut at frame edge on entries/exits (f469-480, f618-622); bleed: sets bleed off all edges; look-room toward the action (inventor faces the soldiers).
- DL: sun key upper-left/back, amber archway practical, sky fill; falloff in the archway; soft shadows; contact shadows yes; AO yes; specular glints on bolts/helmets; bloom on glows; vignette subtle in macro [uncertain]; DOF shallow in macro; blur gaussian + camera motion blur; haze on mountains; parallax FG grass ≫ BG wall in T7/T8; grain none.
- CM: listed in the take table; push-in yes (T2), pull-out yes (T5, T6, T8), pan/tilt yes (T3/T4), truck yes (T5), crane yes (T8), orbit yes (T7), handheld no, shake YES (776-781), roll none visible, tracking shot yes (follows bolt, string), graphic tracking none, speed ramp: ease-in acceleration in T2 and a lateral burst in T7, zoom none (dolly), punch-in none.
- MD: keyframe spacing 6-12 f pose holds; easing ease-in/ease-out camera; anticipation: slap wind-up 765-777 (≈12 f); follow-through: helmet flight, headband tails, settling rocks; overshoot none seen; squash/stretch none; secondary motion grass sway, pebbles, banner; smear: red slap arc 1 f (778); hold ≤8 f; loop none; stagger: bolts, soldiers, raised arms; mask reveal none; wipe: FG bolt 549-550 (not used as a join); match cut none; morph none; dissolve 11 f; whip none; shape-matched transition: board→board (S1→S2).
- CH: head:body ≈1:1.5-2 in MS (inventor), 1:2 for soldiers; face shape round; eyes dots/almonds ≈1 eye-width apart; brows thick angled strokes; mouth small "o"/snarl, no lip-sync (narrator only); face-swap ≈3.0/s; blink f457-458 (2 f); pose language pose-to-pose; outline 12-17 px MS; costume colour-blocking one dominant colour per character (magenta, blue, green, white, navy); prop scale: board ≈1.5× head, rope coil ≈ head size.
- IA: 3D sets + 2D characters; painted backdrops: mountains and sky; texture maps painted (stone, board), procedural-looking grass; icons/pictograms: banner beasts, bolt maker's marks; maps none; documents none; logos none; poster none; mockup none.
- AV: join on the phrase onset "bolts" (f424); hit point: slap on "slaps"+6 f (f778 vs word f772) and shockwave on f779; FX onset rage veins f754 on "for" (f754); music swell/ducking not measurable from picture; silence none [uncertain: picture only].
- EXTRA: gold attach-glow cue; 1-frame lighting pop; three surface styles in one frame; sky colour change during an orbit.

## Open [uncertain] items
- Whether the blue → lilac sky change (f660s-703) is a different side of the sky dome or an animated time-of-day ramp.
- Exact screen-shake amplitude at 1080 (estimated ±38 px @1080 from ±19 px @540 per 2 f, phase correlation is noisy during FX).
- Vignette in the macro section not measured.
- Audio/SFX claims are picture-only.
- S2's end (auto candidate f1104) not verified (outside range).
- Word spacing and shadow offset are estimates (no single-word sample measured at pixel level for spacing).
