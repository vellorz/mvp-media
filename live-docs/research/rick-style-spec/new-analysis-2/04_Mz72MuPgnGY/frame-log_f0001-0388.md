# Frame log: #04 Mz72MuPgnGY "Why Sailors Carried Storm Oil" (16,853,441 views), frames 1-388

- Video: 1080x1920, 30 fps, 1937 f. Range f1-f388 (0.000-12.900 s). **All 388 frames viewed** (every frame on the every-frame sheets; fast-motion stretches also as full-res consecutive-frame strips).
- Sheets opened, in order (17 overlapping + 1 after; no sheet exists before f1): sheet_f0001-0024, 0025-0048, 0049-0072, 0073-0096, 0097-0120, 0121-0144, 0145-0168, 0169-0192, 0193-0216, 0217-0240, 0241-0264, 0265-0288, 0289-0312, 0313-0336, 0337-0360, 0361-0384, 0385-0408, 0409-0432 (context after).
- Single frames / strips opened (full res 1080x1920): f0001 whole frame; crops f0188, f0195, f0200, f0250; consecutive-frame strips f145-180 (pirate crew laugh), f184-207 (captain walk + grab), f224-299 (captain face / lip-sync), f338-357 (chef point, captain turn). rea-video tiles generated for both joins (/root/work/zoom/04_Mz72MuPgnGY_tiles_176_*.jpg, _381_*.jpg); the joins were timed numerically (blend weight, below) rather than from the tiles.
- Tools: python PIL / numpy / scipy (blob fill for head width, dark-run scans for outline/limb px, k-means palette, luma/sat), camA.csv (camera track, definitions section 5 + amendment v3.1 rules applied by my script /root/work/zoom/04_scr/cam.py), my blend-weight fit (/root/work/zoom/04_scr/blend.py: per-patch projection of frame k onto the outgoing→incoming colour difference, median of 25-37 patches, caption band excluded), cv2 phase correlation (tried for parallax; low response, rejected).
- rea-video VIDEO.md: /root/work/out/04_Mz72MuPgnGY/ **does not exist**, so there are no rea-video shot boundaries to compare with.
- Shot-boundary convention used here: a shot runs from the first frame it appears in (first blended frame of its incoming dissolve) to the last frame it appears in (last blended frame of its outgoing dissolve). "Clean" range = frames with no blend.

## Shot table

| shot | first f | last f | clean range | duration (first-last) | in | out | complete in range |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 186 | 1-176 | 186 f / 6.20 s (clean 176 f / 5.87 s) | video start (first frame, already moving) | dissolve 177-186 (10 f) | yes |
| 2 | 177 | 391 | 187-381 | 215 f / 7.17 s (clean 195 f / 6.50 s) | dissolve 177-186 | dissolve 382-391 (10 f) | no (ends at f391, after the range) |
| 3 | 382 | (next range) | — | — | dissolve 382-391 | — | no (only 7 blended frames, f382-388, are in range) |

Join midpoints: f181/182 and f386/387. Shot 1 by midpoint ≈ 181 f (6.0 s); shot 2 by midpoint ≈ 205 f (6.8 s).

### Joins (blend weight of the incoming shot, median over patches; 3 %-97 % rule)
- **Join 1, f177-f186, dissolve, 10 f.** Weights: f176 0.03, f177 0.05, f178 0.10, f179 0.18, f180 0.28, f181 0.36, f182 0.47, f183 0.57, f184 0.68, f185 0.84, f186 0.91, f187 0.98, f188 0.99. Near-linear core (≈+0.10/f), soft shoulders. Auto candidate (start 177, len 6): **start confirmed, length too short** (measured 10 f; first/last frame ±1 f because the incoming shot pans during the dissolve, so the reference frame f190 is approximate). Bridge object: weak/positional. The pirate crew's red-coat captain (screen centre, x ≈ 50 %, y ≈ 40 %) dissolves into our naval captain who walks in at the same height (x ≈ 45-55 %, y ≈ 38-45 %) (f179-f184: both captains visible at once). It reads as "captain → captain": a role match at about the same screen spot, not a shape match. Type: match dissolve (role match) [uncertain whether this is intended].
- **Join 2, f382-f391, dissolve, 10 f.** Weights: f381 0.00, f382 0.03, f383 0.10, f384 0.18, f385 0.32, f386 0.44, f387 0.57, f388 0.70, f389 0.82, f390 0.88, f391 0.94, f392 0.98, f393 1.00. Auto candidate (start 387, len 4): **join confirmed, but the start is wrong**. The ghost of the incoming close two-shot is already visible at f383 on the sheet (chef hat and captain bicorne over the sail), so the first blended frame is f382/383 and the length is 10 f, not 4. Bridge object: the same two characters (captain + chef). They are tiny at the bottom of the outgoing wide shot (x ≈ 25-45 %, y ≈ 85-90 %) and large in the incoming shot (x ≈ 0-60 %, y ≈ 35-60 %), so it is a scale jump (wide → medium close-up on the same pair), not a position match. Type: dissolve (cut-in by dissolve). The outgoing shot is still craning up/pulling out (speed 1.0-1.2 % W/f) during the dissolve, and the incoming shot is static (camA ≈ 0.08).
- Joins missed by the auto list: **none**. Every sheet f1-f408 was checked; there is no hard cut and no other blend.

---

## SHOT 1 (f1-f186): the pour, crane down to the sea, swing round to the pirate ship, push in to the laughing crew

### 0. Shot timing
f1-f186, 186 f / 6.20 s (clean f1-176). In: video start (camera already moving on f2). Out: dissolve f177-186 (10 f), role-match bridge as above.

### 1. Camera and tracking
camA per-frame speed (definitions 5, threshold 0.05 % W/f). The whole shot is one continuous take. The tool moves above threshold from f2 to f134 with no still run, so under the "gaps ≤ 2 f bridged" rule f2-134 is ONE automatic move. It has clear speed minima, so it is logged here as 5 beats (moves):

| # | start_f | end_f | type | size | easing (fit template; steps at 25/50/75 %) | locked / moving | follows |
|---|---|---|---|---|---|---|---|
| 1a | 2 | 15 | drift (pan + slight pull) | pan +3.4 % W, tilt −1.2 % W, scale 0.974 | linear (err 0.022; 0.24/0.28/0.27 % W/f) | chef + pot fixed mid-frame, set slides | chef |
| 1b | 16 | 50 | crane down / tilt down along the oil stream (compound; rot −9.5°) | tilt 132 % W total, pan 52 % W, scale 0.595 [size uncertain: FG hull and stream dominate the tracker] | ease-in-out (p 0.41, err 0.059; 5.63/6.80/3.30 % W/f; peak 8.0 % W/f at f30-31) | oil stream held near x 35-50 % W the whole way down; hull, portholes and sea scroll up | **object-follow: the oil stream**, from the pot lip down to the impact point. The impact point arrives at y ≈ 70 % H at f45, on the word "sea" (VO f40). Lag ≈ 0. |
| — | 51 | 56 | settle (micro drift, 0.2-0.38 % W/f) | scale 1.018 | — | splash centred | splash |
| 1c | 57 | 88 | swing-round pan + rising push (compound: pan / orbit left with push starting at f67) | pan 87.6 % W, tilt 46.9 % W, scale 1.75 | 57-70 ease-in (p 0.85); 71-88 decelerating (p 0.12): ease-in-out overall | own hull slides right and out of frame (gone by f85); pirate ship moves from the left edge (f69) to dead centre (f89) | reveals and then frames the pirate ship |
| 1d | 89 | 134 | push-in (pure scale, pan ≈ 0) | **scale 7.95x** in 46 f | ease-out (p 0.22, err 0.021; 4.05/2.60/0.80 % W/f; peak scale step 1.081/f at f100) | pirate ship centre locked on the frame axis; ends on the crew at y ≈ 25-30 % H with the figurehead in FG right | targets the crew (subject held at x 15-45 %, y 22-30 %) |
| 1e | 148 | 171 | creep push (slow) | scale 1.043 in 24 f (1.0015-1.0033/f) | linear | crew framing unchanged | — |

- Fixed-camera holds: f135-147 (13 f, speed 0.03-0.06; tool longest still run 9 f, f139-147) on the crew; f172-176 near-still. Hold frames (speed < 0.05) = 13 of 176 clean frames (7 %); moving 163 (93 %). Longest true hold 9 f (0.3 s).
- Parallax, during 1c (f73-84, sheet measure, 4 px/sheet px): FG own hull bow edge travels ≈ 560 px in 11 f (≈ 51 px/f, 4.7 % W/f). Pirate ship (MG) ≈ 140 px in 11 f (≈ 13 px/f). Far cliffs/sky roughly with the pirate ship or slower. FG:MG ≈ 4:1 [uncertain; cv2 phase correlation gave a response < 0.2 and was rejected]. Depth layers seen: 4 (own hull + rigging FG; sea surface; pirate ship MG; purple sea stacks + painted clouds BG).
- Lens feel: wide (≈ 20-24 mm) during the crane down the hull (strong convergence of hull planks, f30-50); longer (≈ 50 mm+) at the end of the push (flat crew, f120-170). Camera height: chef eye level (f1), then down to ≈ 1 m above the water (f45-70). DOF: none in f1-60; during the push the FG figurehead is sharp-ish (3D fur texture readable), the crew is sharp, and the sail is slightly soft. Haze: strong aerial haze on the far horizon and sea stacks (f79-100: pale blue band, low contrast).

### 2. Character design (first seen in this shot)
**A = Chef** (f1-40, then in shot 2). Measured on f0001 (CU) and f0200 (MS):
- Head: round-bean, flat white fill **#fffcfb**. H = **441 px at f1** (40.8 % W, CU; blob fill x357-797). H = **208 px at f200** (19.3 % W). Visible head below the hat brim: h 157 / w 208 = 0.75 (top hidden by the hat; true aspect [uncertain]). Widest at about the eye line, narrowing to a rounded chin that sits directly on the body (no neck).
- Outline: dark warm near-black **#241617** (f200 eye blob #251616). Left side at f1 = 9 px (2.0 % H; row y880). At f200: left 7 px (3.4 % H), right 16 px (7.7 % H; shaded side; partly rigging/background) [uncertain per guide m.6].
- Hat: tall chef toque, white fill with 7-8 thin grey vertical pleat lines (≈ 2-3 px). Puffy top with 2 grey crease strokes and a band line. Hat height ≈ 1.15 H.
- Eyes: dark half-lid ovals (flat top = lid line). Height 53-56 px at f1 = **12.5 % H** and 27 px at f200 = 13 % H. Centre spacing 107 px at f1 = **24 % H** and 55 px at f200 = 26 % H. Eye centre ≈ 60 % of the visible head height above the chin. No pupil highlight.
- Brows: short flat dark bars, 75-81 x 21-24 px at f1 (≈ 18 % H wide, 5 % H thick), slightly raised outer ends (smug).
- Nose: none. Mouth: small dark tilted dash/oval, 41 x 19 px at f1 (9 % H wide). Ears: none.
- Torso: white apron over a white body, bean. Height ≈ 0.87 H, width ≈ 0.72 H (f200 crop, eye measure ±5 px). Small red triangle (neckerchief) at the collar. Apron = outlined rectangle with a pocket rectangle and a waist-tie line.
- Arms: single dark lines **13-15 px (6.5-7 % H at f200)**, straight in every frame of the range = **rigid card** (straight line limbs). Hands: dark round mittens ≈ 25 px (≈ 12 % H). No fingers.
- Legs: thin dark sticks, mostly hidden by the deck rail in this range; length [uncertain].
- Shading: flat (no cel band on head or body). Contact shadow [uncertain]: feet are always occluded by the rail. Takes scene tint: yes (the head fill drops to grey-blue in the storm wide, f360-380).
- Costume cue: chef toque + apron. Prop: oversized 3D copper pot (#ec9136, gold rim with dark toon outline), ≈ 1.3 H wide.

**Pirate crew (shot 1 only, f100-186; seen small, H ≈ 110-135 px by eye on the 1080 crop strip, ±15 px)**:
- C = black-haired sailor: black hair cap, **eyepatch**, black suit with white collar.
- D = orange-shirt sailor: blue bandana with white stars.
- E = pirate captain: red coat with gold vertical bands and gold epaulettes, black tricorn with a skull badge and a white plume.
- All three have the same construction as A: white round heads, dark monoline outline, flat colour-block costumes, stick limbs.

**F = figurehead/mascot: 3D plush hyena/dalmatian** (f97-186, FG right). Fully textured 3D creature: cream felt fur with brown spots (#b19554 sample), green cat-eyes, a gold spiked mane, a studded gold collar, open fanged mouth. **No ink outline**, photoreal fabric texture, the sharpest-detailed object in frame. This is NEW (see the NEW list).

**Sail emblem**: flat 2D drawn hyena skull + crossbones on the orange sail (#ee631d with darker orange polka-dot texture). Heavy black outline ≈ 10-14 px at f110 [estimate]. Pink gums, white fangs.

### 3. Action table (shot 1)
| char | class | start_f | end_f | antic | travel | over | settle | type | parts moving / rigid | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| A chef | hold (pouring) | 1 | 40 | 0 | 0 | 0 | 0 | none | whole body and pot rigid; only the oil moves | chef leaves the top of frame ≈ f40 as the camera cranes down |
| D bandana | react (body) laugh | 151 | 176+ | 0 | — | 0 | 0 | snap then cycle | face swap + head/shoulders bob | face swap f151 |
| C eyepatch | react (body) laugh | 153 | 176+ | 0 | — | 0 | 0 | snap then cycle | head drops/tilts f153-156, then bobs | |
| E pirate capt. | react (body) laugh | 157 | 176+ | 0 | — | 0 | 0 | snap then cycle | whole body tilts left/right (≈ 5-8°), head rigid on the body | stagger D→C→E = 2 f, 4 f |
- Laugh-cycle period ≈ 4-6 f per bob [uncertain; counted on the 0.45x strip].
- Holds (6+ f): A f1-40 (face also constant: no blink). Crew C/D/E f100-150 (bodies and faces unchanged; small pose differences at f145-150 [uncertain]). F figurehead: f97-186, static (only the camera moves).
- No squash/stretch, no smear on any character.

### 4. Face log (shot 1)
- A: deadpan half-lid "smug" (one brow raised) f1-40. No blink. Mouth unchanged.
- Crew: neutral grins f100-150. **D → closed-eye laugh at f151**, **C → closed-eye open-mouth laugh at f153**, **E → squint teeth-grin at f157**. All hold to the dissolve.
- Sail emblem and figurehead: static expressions (snarl).
- Lip-sync: none (narration only).

### 5. Asset physics (shot 1)
| object | class | start_f | end_f | easing | overshoot | bounces | rot | squash | blur | ones/twos | loop | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oil stream (flat 2D, #fdf148, no outline) | stream/flow | 1 | 72 | linear | no | 0 | — | lens bulges | no | ones | — | Lens-shaped bulges travel down the stream (f31-44, ≈ 1 bulge visible at a time, ≈ 40-60 px/f on screen). The stream thins to ≈ 6-8 px by f45-60. |
| splash crown (flat 2D white with grey/blue inner lines and a dark outline) | particle burst + scale pop | 45 | 72 | ease-out (grows fast, then holds) | no | 0 | — | — | no | ones/twos [uncertain] | — | crown appears f45, peak height f48-52 |
| splash droplets (white + yellow dots, 6-20 px) | particle burst | 46 | 70 | rise then fall | no | 0 | — | no | no | ones | — | ≈ 25-40 dots spread up and outward f47-55, drift down f55-70. Fall samples not tracked: no droplet holds identity for 5+ f [uncertain]. |
| foam ring (flat white "cookie-cutter" ring with dark outline) | scale pop (spreading) | 47 | 90 | ease-out | no | 0 | — | — | no | ones | — | grows from ≈ 0.3 to ≈ 0.9 W wide; still spreading as the camera leaves |
| sea surface (cel-banded foam pattern) | stream/flow (animated texture) | 1 | 186 | linear | — | — | — | — | no | ones | [uncertain] | — |
| pirate ship | drive/ride [uncertain] | 61 | 186 | — | — | — | — | — | no | — | — | Growth is almost all camera push; own motion not separable. |
| clouds | none (static cards) | — | — | — | — | — | — | — | — | — | — | — |

### 6. Graphic style (shot 1)
- Set construction: true 3D set (ship hull, deck, masts, rigging, pirate ship) with toon shading. Painted cloud cards (purple-lilac puffs with white rim strokes), purple stylised sea stacks with a green grass ring, cel-banded water with flat white foam shapes.
- Set-edge lines: yes, dark brown/near-black lines on the hull plank seams and rail tops (≈ 3-5 px, f40), dark rigging lines (≈ 6-8 px at f1, f1 rigging = black monolines). Portholes are gold rings with a 4-6 px dark outline. Lines are more present here than in guide m.1 (newest 5).
- Painted detail: plank seams every ≈ 60-100 px on the hull, mottled wood grain on the deck (f1-24), polka-dot texture on the sail.
- Palette (k-means, caption band excluded): f1 #f0f1ea 24 %, #185deb 21 %, #be4622 17 %, #271e21 16 %, #79a6ec 13 %. f40 #b1321b, #4ab1fa, #2f1513, #efeeca, #2674ef. f100 #ee6a2a, #cdedfa, #271119, #d65214, #76c4f2. Sampled: sky #155cec, sail #ee631d, oil #fdf148, pot #ec9136.
- Grade (whole frame minus caption band): f1 luma 0.52 / p2 0.05 / p98 1.00 / sat 0.67; f40 0.44 / 0.05 / 0.99 / 0.75; f75 0.45 / 0.03 / 0.98 / 0.78; f100 0.50 / 0.04 / 0.99 / 0.67; f150 0.33 / 0.02 / 0.99 / 0.67. Very saturated midday look (sat 0.67-0.78, above the newest-5 set median 0.39).
- Lighting: high sun from upper left, soft toon shading on the hull, cast shadows of the rigging on the deck (f1), specular on the pot interior (f1). Bloom: none. Rim: none. Volumetrics: none.
- DOF/blur: none until the push; the end of the push has soft BG sail creases. Haze: strong on the horizon.
- FX: flat 2D liquid + splash + droplets (flat stepped colour, outlined), as in guide m.5.
- In-world lettering: none. Gloss: pot rim gold specular; hull gloss weak. Vignette: none.

### 7. Captions (shot 1 part)
Every caption: hard swap on one frame, no pop, no scale, no fade. White fill, black outline, single line, centred at x 50 %. Baseline band y ≈ 71-72 % H (bbox y 1257-1429 at 1080x1920 includes the outline). Caption events (on / off / text / dwell / VO word frame / offset = on − word):
f1-4 "He" 4 f, VO f1, 0 · f5-12 "poured" 8, f7, −2 · f13-25 "cooking" 13, f16, −3 · f26-32 "oil" 7, f27, −1 · f33-37 "into" 5, f34, −1 · f38-53 "the sea" 16, f40, −2 · f54-59 "with" 6, f56, −2 · f60-72 "a pirate" 13, f61, −1 · f73-80 "ship" 8, f75, −2 · f81-90 "so" 10, f82, −1 · f91-99 "close" 9, f91, 0 · f100-110 "behind" 11, f100, 0 · f111-115 "them" 5, f112, −1 · f116-123 "he could" 8, f117, −1 · f124-130 "hear" 7, f125, −1 · f131-133 "the" 3, f131, 0 · f134-145 "pirates" 12, f135, −1 · f146-165 "laughing." 20, f148, −2 · f166-170 "His" 5, f166, 0 · f171-180 "captain" 10, f171, 0 · f181-190 "grabs" 10, f183, −2 (spans the join).
No other text cards.

### 8. Picture events for sound [picture only]
f1-45 continuous oil pour (stream) · f16-50 fast crane down (whoosh) · **f45 oil hits the sea (splash)** · f46-60 droplets/foam · f57-88 swing-round pan (whoosh) · f89-110 fast push to the pirate ship (whoosh) · f151-176 pirates laughing (crowd laugh) · ambience: open sea, waves.

### 9. Visual-change log (shot 1)
camera start f2; camera changes f16 (crane), f51 (settle), f57 (swing), f67 (push begins), f89 (pure push), f134 (stop), f148 (creep) · FX/prop events: f31 stream bulge, f45 splash, f47 droplets, f47 foam ring, f61 pirate ship enters · character pose: f151, f153, f157 laugh onsets (+ cycle) · face swaps: f151, f153, f157 · text: 22 caption swaps.
Counts: camera start 1, camera change 7, character pose 3 (+ cycles), face swap 3, prop/FX 5, text 21. Longest run where nothing changes but the caption: **f135-f150 (16 f)** (camera speed < 0.06 and crew static; the "pirates" caption swaps at f134/146).

### Vocabulary groups, shot 1
- T / LM: as section 7 (heavy rounded sans, white, black outline, hard swap 0-3 f early; one +1 f late in shot 2).
- C: saturated primaries: blue sky #155cec vs red hull #b1321b vs orange sail #ee631d (complementary blue/orange). Warm/cool split. No grade shift in the shot.
- S: monoline dark outlines on characters and props. Thinner dark seam lines on the set. Flat FX with outlines. No paper/grain texture except the sail dots and wood grain.
- CL: centre-axis composition for the hero object in every beat (pot f1, stream x 40-50 %, pirate ship centred f89-134). Lower third kept for the caption; the splash sits under the caption (f45-60 the caption overlaps the splash crown).
- DL: high sun, soft shadows, aerial haze, no vignette, no bloom.
- CM: one-take, 5 beats: object-follow crane, swing-round, 8x push. No hard stop longer than 0.3 s.
- MD: eased camera; FX on ones; character changes are snaps.
- CH: as section 2.
- IA: 3D set + flat 2D characters + 3D textured plush figurehead + flat 2D sail emblem.
- AV: the impact on the word "sea" (f45 vs VO f40, +5 f after the word onset); the push lands on "pirates".
- EXTRA: the camera itself tells the first sentence. Pour (He poured) → follow the oil to the sea → swing to the pirate ship ("with a pirate ship") → push in ("so close behind them") → hold on laughing pirates ("laughing"). One move per clause.

---

## SHOT 2 (f177-f391): captain walks to the chef, grabs his collar, shouts; the chef points; crane up / orbit reveals the storm

### 0. Shot timing
First f177 (blend), clean f187-381, last f391 (blend). 215 f / 7.17 s (clean 195 f). In: dissolve f177-186 (10 f). Out: dissolve f382-391 (10 f, ends after the range).

### 1. Camera and tracking
| # | start_f | end_f | type | size | easing | locked / moving | follows |
|---|---|---|---|---|---|---|---|
| 2a | 184 | 228 | **tracking pan right** (truck) + slight push | pan −45.4 % W (BG moves left), scale 1.21, rot +1.9° | ease-out (p 0.18, err 0.044; 2.28/0.83/0.27 % W/f; peak 2.5 % W/f at f190) | captain held at x ≈ 45-55 % W, y ≈ 38-45 % H while the deck slides; the chef enters from the right f185 | **follows the captain** walking, lag ≈ 0. The camera eases out as he stops (f199) and settles on the two-shot. |
| 2b | 229 | 289 | drift / near-hold | tool: scale 1.029, pan 1.1 % W over 61 f (mean speed 0.09, probably partly the moving captain); by eye: static | linear | two-shot locked | — |
| 2c | 290 | 327 | push-in + pan right + tilt (compound) | scale 1.52, pan −14.4 % W, tilt +9.9 % W | ease-in-out (p 0.62, err 0.050; 0.58/1.18/0.80) | chef head moves toward the frame centre (x 50 %, y 30 %) | targets the chef as he "doesn't even look up" (starts on "But", f298) |
| — | 328 | 332 | slow (0.18-0.22 % W/f) | — | — | — | — |
| 2d | 333 | 387 | **crane up + pull-out + orbit right** (compound, rot −8.5°) | scale 0.364, tilt +80.7 % W, pan −19.3 % W | ease-in-out (p 0.35, err 0.028; 2.12/2.64/1.48 % W/f) | characters shrink to the bottom quarter. The mast and bow swing in from the right; dark storm clouds over the horizon are revealed (f349 on). | follows the chef's pointing arm up to the sky ("points at the black clouds"). It reaches the widest framing on "clouds" (f366-380) and is still moving into the dissolve. |
- Tool still frames (speed < 0.05): 13 of 195 clean (7 %), longest 3 f. By eye, f229-289 (61 f, 2.0 s) reads as a hold: the mast stays at the same x on the sheets. **This conflicts with the guide's "no static hold > 1.5 s" (a7) if the eye is right** [uncertain: the tool says a 2.9 % creep push].
- Parallax: 2a pan, deck boards under the captain vs far sea: the sea moves much less (sheet: the horizon band shifts ≈ 10-20 % W while the deck shifts ≈ 45 % W over f184-228). FG:BG ≈ 2-4 [uncertain]. 2d orbit: the mast/bow (MG) sweeps across the frame while the far sea stacks move slowly. 3 layers (deck/characters, rail/mast, sea + sky + stacks).
- Lens: normal (≈ 35 mm) on the two-shot. Height: just above character head height, looking slightly down at the deck (f200). DOF: far sea and island soft and hazy (f200 sea #6a77ab low contrast); characters sharp. Haze: yes.

### 2. Character design (new in this shot)
**B = Naval captain** (f179-391). Measured on f0188 (walk) and f0200:
- Head: round, flat white fill #fffafb. **H = 150 px at f188** (13.9 % W) and **176 px at f200** (16.3 % W). Visible head below the hat brim h 115 / w 150 = 0.77 (top hidden by the hat).
- Outline: ≈ 11 px both sides at f200 (row y790-800; 6.3 % H) [uncertain; m.6].
- Hat: wide navy bicorne/fore-and-aft hat (#141b71) with a thin gold edge line and a red-white-red cockade (bullseye). ≈ 1.3 H wide.
- Eyes: round white sclera with dark pupils inside a dark ring ("O-eyes"), under heavy angry brows that slope inward. Eyes + brows + moustache merge into one dark mass, so eye size/spacing could not be split automatically. Eye area ≈ 30-35 % H wide each [uncertain].
- Moustache: big brown handlebar (#592918, dark outline) under a dark brow pair. Mouth: shows under the moustache when he talks (open dark oval with tongue).
- Neck: none (head sits on the gold-fringed collar).
- Torso: navy coat (#1c3eab) bean. **Height ≈ 1.05 H, width ≈ 0.93 H** (f188, neck y842 → hem ≈ y1000). Gold epaulette fringe on the collar, two rows of gold buttons, red horizontal stripe (#ec1527) near the hem, thin white highlight stroke down the front edge (one rim-like highlight line).
- Arms: dark lines, 12 px (6.8 % H at f200). **Jointed 2-segment** (elbow visible at ≈ 90-120° when the hand is on the hip, f194-196). Hands: dark round mitten ≈ 22 px (12.5 % H). No fingers.
- Legs: dark lines 9-11 px (6-7 % H). **Jointed 2-segment** (knee bend during the walk, f187 and f194). Length **≈ 1.05 H** (hem y1000 → sole ≈ y1158 at f188). Feet: no feet drawn, just the line end (foot ≤ 5 % H).
- Total height ≈ 2.9 H (hat line to sole, f188).
- Shading: flat colour blocks + one white highlight stroke on the coat. Takes scene tint: yes (darker, bluer in f360-380). Contact shadow: [uncertain], soft shadow on the deck in f188 (light falls from left).
- Costume cue: bicorne with cockade + moustache + epaulettes.

### 3. Action table (shot 2)
| char | class | start_f | end_f | antic | travel | over | settle | type | parts | joint angles | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| B captain | walk | ≤181 (enters in the dissolve) | 199 | 0 | 18 | 0 | 0 | cycle (redrawn legs, on ones) | thighs + shins, one arm; torso and head rigid, no bob visible | knee ≈ 130-150° at passing [estimate] | cadence ≈ **3.3 f per step** (contacts ≈ f187, f190/191, f194, f197) [uncertain ±1]. ≈ 3 leg drawings per step. Character locked in frame, deck slides ≈ 25 px/f, so stride ≈ 0.55 H [uncertain]. Lean ≈ 0-5° forward. Bob < 3 % H. Feet slide: no visible feet. |
| B captain | reach/grab | 199 | 202 | 0 | 2 | 0 | 0 | snap | upper arm + forearm to the chef collar, mitten closes on the collar | elbow ≈ 150° | grab lands on "collar" (caption f201, VO f202) |
| B captain | talk-gesture (head/body shake) | 227 | 295 | 0 | — | 0 | 0 | redraw/shift [uncertain] | head and torso shift ± ≈ 5-10 px between frames during the shout | — | the body otherwise holds the grab pose |
| A chef | hold | 187 | 341 | — | — | — | — | none | completely still body (pot held out in both straight arms) | elbow 180° | face only (one blink) |
| A chef | other: pot re-tilt (pour) | 342 | 349 | 0 | 7 | 0 | 0 | tween | pot rotates ≈ 30-40° toward the sea, the oil stream resumes (visible from f349) | — | — |
| A chef | point | 343 | 344 | 0 | 1 | 0 | 0 | snap (1 f, no in-between) | one arm becomes a straight vertical line from the shoulder, mitten up | elbow 180° | lands on "points" (caption f342, VO f344). Held to the end of the range. |
| B captain | turn | 349 | 350 | 0 | 1 | 0 | 0 | snap (1 f) | whole figure swapped to a back view (no face, cockade still visible) | — | turns to look at the clouds |
- Holds (6+ f): A f187-341 (155 f; blink f296-297). B f203-226 (grab pose; face swaps f224, f226). B f296-348 (body in the grab pose, faces change). B f351-388 (back view). A f345-388 (point pose).
- No squash/stretch, no smear, no motion blur on any character.

### 4. Face log (shot 2)
- B: f179-223 angry frown with wide O-eyes, mouth hidden. **f224-225 squeezed-shut eyes** (anticipation of the shout). f226 angry wide eyes. **Lip-sync f227-292** on the quoted line "We're about to get boarded, and you're making soup?" (VO f227-280+). The mouth under the moustache changes about every **3-4 f** [uncertain; counted on the 0.6x strip]. **f281-282 eyes shut (blink/squint, 2 f)**; f283 one eye open; f284-298 round worried O-eyes (pleading). f299-316 angry squint "> <" brows; f317-320 squint; f321-338 wide O-eyes; f339-349 angry brows; f350 back view.
- A: deadpan half-lid (smug) throughout. **Blink f296-297 (2 f)** [±1 f].
- Swap rate B: about 8 face states in 6.5 s ≈ 1.2 swaps/s, inside guide c (0.5-3.4/s).

### 5. Asset physics (shot 2)
| object | class | start_f | end_f | easing | notes |
|---|---|---|---|---|---|
| copper pot (3D, gold rim with dark toon outline, dark handle dots) | rigid rotate | 342 | 349 | tween, ease-in-out [uncertain] | ≈ 30-40° tilt, about 5 °/f |
| oil stream (flat yellow) | stream/flow | 349 | 388+ | linear | thin stream over the rail into the sea |
| sea (animated texture) | stream/flow | 177 | 391 | linear | — |
| storm clouds / sky | none (revealed by the camera) | 337 | 391 | — | — |

### 6. Graphic style (shot 2)
- Set: true 3D ship deck (planks with dark seam lines ≈ 2-3 px and painted grain), teal rail panels (#114344) with dark posts, wooden mast (#764e1f) with dark iron bands. Far sea + a painted island/tower with palms (soft, hazy). Storm wall: dark navy sky (#25316d) with a misty band at the horizon (f340-391).
- Palette: f200 #25181a, #d59445, #4363ac, #e6f3f3, #67301b. f250 #331b1b, #e4f6fb, #d2a73e, #cfc2aa, #6a77aa. f370 #2a3565, #bedaf0, #291419, #2e64cb, #c7914f.
- Grade: f200 luma 0.45 / p2 0.02 / p98 0.99 / sat 0.62; f250 0.51 / 0.03 / 1.00 / 0.58; f320 0.51 / 0.06 / 1.00 / 0.61; **f370 0.36 / 0.04 / 0.96 / 0.65**. In-shot palette/mood shift by camera reveal: a bright warm deck → a dark blue storm (luma −0.15 between f320 and f370), with no join.
- Lighting: sun from the left; soft cast shadows of the characters on the deck (f188). Haze on the far sea. No bloom, no vignette.
- DOF: BG soft, characters sharp. FX: none in this shot. Lettering: none.

### 7. Captions (shot 2 part)
f191-198 "him by" 8 f, VO f191, 0 · f199-200 "the" 2, f199, 0 · f201-211 "collar" 11, f202, −1 · f212-214 "and" 3, f213, −1 · f215-225 "goes," 11, f215, 0 · f226-231 "We're" 6, f227, −1 · f232-237 "about" 6, f232, 0 · f238-245 "to get" 8, f239, −1 · f246-260 "boarded" 15, f248, −2 · f261-265 "and" 5, f263, −2 · f266-270 "you're" 5, f267, −1 · f271-295 "making soup?" 25, f271, 0 · f296-300 "But" 5, f298, −2 · f301-311 "he doesn't" 11, f301, 0 · f312-316 "even" 5, f311, **+1** · f317-323 "look" 7, f317, 0 · f324-331 "up." 8, f325, −1 · f332-341 "He just" 10, f334, −2 · f342-352 "points" 11, f344, −2 · f353-358 "at the" 6, f353, 0 · f359-365 "black" 7, f358, **+1** · f366-382 "clouds" 17, f367, −1 · f383-396 "steer" 14, f386, −3 (off after the range).
- Note: the caption omits the quote marks the transcript has ('"We're', 'soup?"'). The caption "boarded" drops the comma; "goes," keeps it.

### 8. Picture events for sound [picture only]
f184-198 footsteps (≈ 4 steps: f187, f190, f194, f197) · **f201 collar grab** · f224-226 anger squeeze → shout · f227-295 shouted quote (in narrator's character voice) · f344 arm snap (point) · f342-349 pot tilt, pour resumes · f350 turn · f333-387 crane up to the storm (whoosh + wind/thunder ambience change from f340) · f382-391 dissolve.

### 9. Visual-change log (shot 2)
camera: f184 start, f199 ease-out end, f229 drift, f290 push, f333 crane/orbit · character pose: f187-197 walk (10 drawings), f199 grab, f342 pot tilt, f344 point, f350 turn · face swaps: f224, f226, f227-292 lip run, f281, f283, f284, f296 (A blink), f298 (A reopen), f299, f317, f321, f339 · text: 23 caption swaps.
Counts: camera start 1, camera change 4, character pose 5 (+ walk drawings), face swap ≈ 12 (+ lip run), prop/FX 2, text 23. Longest run with nothing changing but the caption (by eye): **f229-f236 [uncertain]**. During the 2b near-hold the captain's mouth changes every 3-4 f, so no long dead run; the nearest is a few frames.

### Vocabulary groups, shot 2
T/LM same as shot 1 · C: warm wood/orange + navy + white; mood flips to dark navy storm inside the shot · S: same line language · CL: two-shot on the left-of-centre third, the oversized pot as FG frame on the right, the deck rail as a leading diagonal, the caption under the characters' feet · DL: as above + a storm reveal · CM: tracking truck → hold → push → crane-up/orbit reveal · MD: walk on ones, snaps of 1-3 f, eased camera · CH: lip-sync only on the quoted line · IA: 3D set, flat 2D characters · AV: grab on "collar", point on "points", widest storm on "clouds" · EXTRA: **the camera follows the pointing direction** (arm up at f344 → crane up starts f333-340 and accelerates through "black clouds").

## SHOT 3 (stub, f382-388 in range)
Only the blended frames of the incoming medium close two-shot (captain left with sweat drop, chef right, pot right, storm sky). Starts static (camA 0.06-0.09 at f388-392). Complete analysis belongs to the next range.

---

## Counts summary (range f1-388)
- Shots 3 (1 complete, 1 ending after the range, 1 stub) · joins 2 (both dissolves, 10 f each) · camera moves 9 (1a, 1b, 1c, 1d, 1e, 2a, 2b, 2c, 2d) · characters 6 labelled (A chef, B naval captain, C eyepatch sailor, D bandana sailor, E pirate captain, F 3D plush figurehead) + the sail emblem graphic · actions 11 · assets 10 · caption events 44 (21 in shot 1 incl. "grabs" spanning the join, 23 in shot 2 incl. "steer").
- Caption dwell: 2-25 f, median 8 f. Offset (on − VO word): −3 to +1 f, median −1 f.
- Shot length: 6.0-6.2 s and 6.8-7.2 s, longer than most of guide l.1. Each is a multi-beat one-take.

## NEW vs master guide (with evidence)
1. **Auto join list misses dissolve length**: both joins are 10 f (guide default 6-12 OK). The auto list said 6 f and 4 f, and its start for join 2 was 5 f late (f387 vs f382/383).
2. **Object-follow crane down a falling liquid stream** (f16-50, 132 % W tilt, ease-in-out, peak 8 % W/f), landing the impact on the spoken noun "sea". Guide e lists "camera follows objects (oil stream)" generically; this gives the numbers.
3. **8x push-in in 46 f, ease-out** (f89-134, scale 7.95, peak 1.081/f at f100). This is the mirror of the guide's "pull-out reveal up to 10x in 32 f".
4. **Opening one-take of 6 s with 5 beats, one per clause of the hook sentence** (f1-176). The first sentence (22 words) is carried by one take, with no join until 6.0 s.
5. **Fully textured 3D plush creature (figurehead) with no outline**, next to flat 2D characters (f97-186). Guide m.5 mentions textured costumes; a photo-textured fur creature as a set dressing hero is new.
6. **Tracking truck on a walking character, character locked at x ≈ 50 %, camera eases out exactly as he stops** (f184-199, pan 45 % W, p = 0.18).
7. **Walk cadence ≈ 3.3 f per step, on ones, no head bob, no feet** (f184-199) [uncertain]. The guide has no walk numbers.
8. **Camera follows the pointing gesture**: crane up/orbit f333-387 reveals storm clouds, and the palette darkens inside the shot (luma 0.51 → 0.36) with no join. The guide says the palette flips across a join; here it flips by camera reveal.
9. **Saturation 0.58-0.78** whole-frame median in day shots, higher than the guide's 0.37-0.66 band (f40 0.75, f75 0.78).
10. **p2 drops to 0.02-0.03** in day shots (f150, f200, f250: dark hull/deck shadows), below the v1.0 floor of 0.05.
11. **Captions sit over the splash FX** (f45-60) and over the deck at the characters' feet. The caption band is not kept clear when the hero action is there.
12. Pose snaps of **1 f with no in-between** (point f343→344, turn f349→350): the fast end of guide c's 1-4 f.
13. **Role-match dissolve** (pirate captain → naval captain at the same screen spot, f177-186): a semantic bridge instead of a shape bridge [uncertain].
14. Monoline character outline at f1 CU = 9 px on a 441 px head (2.0 %), inside the guide's 2-3.5 % band. Set lines (rigging, hull seams) are present and dark here, more than in the newest-5 description.

## CLONE SPEC (most codable parameters from this range)
1. join_dissolve_len = 10 f, near-linear core ≈ +0.10 weight/f (f177-186, f382-391)
2. opening_take = one continuous camera take for the whole hook sentence: 176 f / 5.9 s, 5 beats (f1-176)
3. object_follow_crane = tilt ≈ 130 % W in 35 f, ease-in-out, peak 8 % W/f, impact framed at y 70 % H on the noun (f16-50, f45 "sea")
4. push_in_reveal = scale 7.9x in 46 f, ease-out (peak at 22 % of the move) (f89-134)
5. swing_pan_reveal = 88 % W pan over 32 f, ease-in then decelerate, while the push starts mid-way (f57-88)
6. tracking_truck_on_walker = 45 % W over 45 f, ease-out, subject locked at x 50 %, ends when the walker stops (f184-228)
7. crane_up_reveal = tilt 81 % W + pull-out 0.36x + roll −8.5° in 55 f, ease-in-out, following the point direction (f333-387)
8. pose_snap = 1-3 f, no in-between (grab 199-202, point 343-344, turn 349-350)
9. walk_cadence ≈ 3.3 f/step on ones, ≈ 3 drawings/step, no head bob [uncertain] (f184-199)
10. reaction_stagger = 2 f then 4 f between three laughing characters (f151, f153, f157)
11. limb_px = 12-15 px at H 176-208 = 6.5-7 % H; mitten hand ≈ 12 % H (f200)
12. eye_size = 12.5-13 % H, eye_spacing = 24-26 % H (chef f1 and f200, agree within 2 %)
13. body (captain) torso 1.05 H, width 0.93 H, legs 1.05 H, total ≈ 2.9 H (f188)
14. head_width = 41 % W CU (f1), 14-19 % W MS two-shot (f188-200)
15. caption on = −3 to +1 f vs the VO word (median −1), dwell median 8 f, hard swap (44 events)
16. lip-sync only on the quoted line, mouth change ≈ 3-4 f (f227-292) [uncertain]
17. blink = 2 f (chef f296-297; captain f281-282)
18. day grade: luma 0.44-0.52, sat 0.58-0.78, p2 0.02-0.05, p98 0.98-1.00 (f1-f320)
19. in-shot mood shift by camera reveal: luma 0.51 → 0.36 over ≈ 50 f (f320 → f370)
20. flat 2D FX: yellow stream with travelling bulges + white outlined splash crown + 25-40 dot droplets + an expanding foam ring (f31-90)

## Open [uncertain] items
- Join 1 first/last blend frame ±1 f (the incoming shot pans during the dissolve). Join 2 first frame f382 (w 0.03) vs f383 (0.10).
- Magnitude of move 1b (FG stream and hull dominate the tracker); parallax ratios (sheet estimates only; phase correlation failed).
- Whether f229-289 is a true hold (eye) or a 2.9 % creep push (tool).
- Walk cadence, stride and drawings per step (single 0.33x strip; no feet visible).
- Lip-sync frames per shape; laugh-cycle period of the crew.
- Outline widths (shaded-side widening, rigging contamination at f1 right side).
- Captain eye size/spacing (merged with the brows and moustache in the dark mask).
- Chef leg length (always occluded by the rail in this range); contact shadows.
- Pirate ship's own motion vs camera push.
- Droplet fall samples: no droplet tracked for 5+ frames, so gravity is not fitted.
