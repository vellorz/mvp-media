# Frame log: 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views), frames 1-357

- Video: 1080x1920, 30 fps, 1783 f. Range f1-f357 (t 0.000-11.867 s). **All 357 frames viewed** (16 contact sheets cover every frame; fast-motion stretches reopened as full-res single-frame strips).
- Sheets opened, in order: sheet_f0001-0024, f0025-0048, f0049-0072, f0073-0096, f0097-0120, f0121-0144, f0145-0168, f0169-0192, f0193-0216, f0217-0240, f0241-0264, f0265-0288, f0289-0312, f0313-0336, f0337-0360, f0361-0384 (context after). No sheet exists before f1.
- Single-frame strips opened (full-res 1080 crops, every frame, scratch /root/work/zoom/24s/): f1-24 (character), f7-10 (zoom, leg cross-fade), f19-42 (tree drop, fall), f84-111 (car crash), f104-151 (face), f112-147 (wheel), f136-159 (stand-up), f313-330 (minivan crash), f337-353 (sign flip, wheel). Single full-res crops: f1 (two crops), f142, f150, f289.
- Tools: python PIL / numpy / scipy / OpenCV (head-fill mask, radial outline scan, blob measures, principal-axis tilt, Farneback flow, Laplacian/Canny patches, k-means palette, dissolve weight fit), camA.csv (camera track, def. 5 + amendment v3.1 ease templates), metrics.csv (grade, cut spikes), words.tsv. rea-video tiles not needed (own every-frame strips used instead).
- rea-video output: **/root/work/out/24_aD73kaL_PtY/VIDEO.md does not exist** (no out/ folder for this video), so there are no rea-video shot boundaries to compare against.
- Word times in words.tsv are quantised to 0.1 s (3 f), so caption offsets carry +/-3 f uncertainty.

## Shot table

| shot | first f | last f | dur | in | out | complete |
|---|---|---|---|---|---|---|
| 1 | 1 | 284 (clean to f282; join midpoint f284.5) | 284 f / 9.47 s | video start (no join) | dissolve f283-286 (4 f) | yes |
| 2 | 285 (clean from f287) | >= 357 (continues; next dissolve first blend f362, outside range) | >= 73 f in range (about 77 f to the next join midpoint, [uncertain]) | dissolve f283-286 | dissolve starting f362 [context only] | no |

Joins in range: 1. Auto candidates in range: 279 (len 8) **confirmed as a join but corrected**: blend-weight fit (A=f282, B=f287, caption band masked) gives w = 0.04 (f283), 0.26 (f284), 0.57 (f285), 0.85 (f286), about 0.96-1.0 (f287, confounded by camera start at f288) -> first blended frame **f283**, length **4 f** (5 f if f287 counts) and a near-linear ramp of about 0.29 per frame, not the soft-shoulder curve of guide b. Auto 360 (len 10) starts after f357 (f361 still clean, f362 first visibly blended): outside range. **No missed joins**: metrics.csv histd never exceeds 0.15 in f1-357 and the camera track stays continuous through every fast move (inliers fall to 49-75 only inside fast moves, f31-38, f105-112, f156-160).

---

## SHOT 1 (f1-284, 284 f, 9.47 s): one continuous take. Planting, tree drops in, car crash, wheel, man stands, two crane-ups, push in on the tree

### 0. Shot timing
first f1, last f284 (midpoint of join; last clean frame f282). 284 f = 9.47 s. In: video start, the first frame is already mid-action and the camera already moving. Out: dissolve f283-286 (4 f), bridge = same tree: wide tree crown at centre -> close-up of the "DAYS SINCE LAST CRASH" sign and branch; sign header lands at the screen centre where the crown sat. Type: dissolve (same subject, closer framing; not a strict shape match).

### 1. Camera and tracking
camA speed (def. 5, threshold 0.05 % W/f): only 4 still frames in 284 (f1, f212, f214, f230, all 0.05 borderline). By the strict definition the whole shot is ONE moving run. Segmented below by speed regime (fast >= 0.3 % W/f vs slow drift), with v3.1 ease-template fits:

| # | start_f | end_f | type | size | ease (fit err) | steps at 10/50/90 % (% W/f) | locked / moving | follows |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 25 | push-in (slow) | scale 1.162, pan +2.1 % W | linear (0.020) | 0.33 / 0.39 / 0.37 | man held left of centre, hole lower right | no |
| 2 | 26 | 57 | crane-up + pull-out (compound) | scale 0.266, pan -20.6 % W, tilt +59.5 % W, peak 6.6 % W/f at f34 | ease-out, p 0.26 (0.036) | 4.47 / 3.29 / 0.28 | tree trunk kept at centre-right while the crown enters top | reveals the tree; man shrinks to bottom left |
| 3 | 58 | 95 | slow drift (pan -2.3 % W, push 1.022) | | linear (0.022) | 0.07 constant | tree at x 40 %, road vanishing point right | no ("camera never stops": 0.07 % W/f constant) |
| 4 | 96 | 101 | impact jolt (shake) | 2 f spike ty -0.88/-0.97 % W at f96-97, scale +1.9 % | snap | 0.92 / 0.39 / 0.31 | all | no |
| 5 | 102 | 123 | push-in + crane-down (compound) | scale 1.937, pan +19.9 % W, tilt -39.1 % W, peak 5.3 % W/f f110 | ease-out, p 0.38 (0.085) | 2.15 / 3.45 / 0.51 | dives to ground level; ends with man left third, wheel right of trunk | follows the torn-off wheel down to the man |
| 6 | 124 | 150 | push-in (slow) | scale 1.093 | linear (0.022) | 0.19 / 0.21 / 0.21 | man and wheel | no |
| 7 | 151 | 186 | crane-up + pull-out (compound) | scale 0.076 (tracker; 3D crane, magnitude [uncertain]), pan -22.4, tilt +30.4 % W, peak 7.9 % W/f f160 | ease-out, p 0.29 (0.104) | 2.69 / 5.21 / 0.52 | ends top-down-ish aerial: tree at x 35 %, road to horizon | no |
| 8 | 187 | 231 | slow pull-out drift | scale 0.935 | linear (0.040) | 0.08 / 0.07 / 0.10 | aerial, horizon at y 35 % | no |
| 9 | 232 | 261 | push-in + crane-down (compound) | scale 3.607, pan +19.6, tilt -18.4 % W, peak 4.5 % W/f f242 | ease-in-out, p 0.34 (0.105; ease-out 0.122) | 2.06 / 3.67 / 0.32 | tree kept near centre, grows from 25 % to 60 % W | lands on "tree." (caption f261, word f262) |
| 10 | 262 | 284 | slow push drift | scale 1.034 | linear (0.034) | 0.08 constant | tree centred, man + car at its foot | carries into the dissolve |

Fixed-camera holds: none longer than 1 f. Hold frames 4 / moving 280. Fast frames (>= 0.3 % W/f) 136 of 284 (48 %). Fast moves end on caption swaps: move 2 ends f57 = "road," on; move 7 ends f186 ~ "miles," on f185; move 9 ends f261 = "tree." on.
Parallax: 3 layers (FG grass + man, MG tree/road/car, BG fields + sky). Region-median Farneback flow f36-46: FG grass 353 px vs BG fence/field 146 px -> FG:BG about 2.4 [uncertain: region medians, not the def. 6 cluster method; crane mixes tilt and dolly]. Lens feel: wide (about 24 mm feel) at ground level, high aerial at f187-231 (camera height est. 30-60 m, horizon at y 35 %). DOF: mild, far fields soft; FG grass at the bottom slightly soft in f110-150. Haze: aerial haze on the horizon (p98 sky band #d3d4d4 to #cccfd8).

### 2. Character design sheets (first seen in this shot)
**A, farmer** (f1, measured f1 full-res crop 150,560-650,1300; cross-check f150):
- Head: round, fill width **H = 187 px** (17.3 % W) at f1; 131 px at f150. Aspect about **0.93** (circle fit to lower arc R 86 vs half-width 92.5; top hidden by cap) [uncertain]. Fill #fbf7f3 (mean 248,243,242). No head shading.
- Outline (radial scan, 10-degree steps, angles clear of hair): median **6.5 px = 3.5 % H** at f1 (range 4-8, chin 8); f150 **5 px = 3.8 % H**. Colour #24211c-#2a2722 (warm near-black). Hair sides read 11-26 px (brown hair #362630, not ink).
- Hair/hat: brown hair blocks on both sides of the head under a red/white trucker cap (white crown with centre seam, red brim band and red side panels), cap is a separate shape above the fill.
- Eyes: dark filled ovals with a flat lid (half-lid smirk default), 37x22 px at f1 = **11.8 % H tall**, centre spacing 53 px = **28 % H** (f150: 13 % and 28 %). Eye centre 92 px above the chin = about 49 % of head height. No pupils/highlights. Brows: short flat strokes in some faces (f1 brow merged with lid line).
- Nose: none. Mouth: small curved stroke (smirk), others listed in the face log. Ears: none. Neck: none (head sits on the collar).
- Torso: teal bean with collar, 4 white buttons, chest pocket with 2 pens, one red patch at the hem. Height **0.96 H** (f1 chin 817 -> hem 997; f150 0.96 H), width fill **0.66 H** (123 px), widest at 2/3 down; bounding-box fill 0.79; round bottom.
- Arms: one dark line per segment, **jointed 2-segment** (elbow visible f7 and akimbo f150: elbows 128 and 141 deg), thickness **11 px = 5.9 % H** (f1), hands = dark round mitten **24-25 px = 13 % H**, no fingers.
- Legs: dark lines, jointed (knees bent in crouch f9-18, about 120 deg [estimated]; 134/146 deg in the akimbo stand at f150), thickness **11-12 px = 6.2 % H** (f1) / 8 px = 6.1 % H (f150), length **1.26 H** standing straight (f1), 0.99 H with bent knees (f150). Feet: short dark strokes, 30-40 px = **16-21 % H** (larger than guide m.2's 0.12 H).
- Total height **3.15 H** (f1, head top estimated from circle fit), 2.9 H (f150).
- Clothing: flat colour blocks + one cel shade band (lit #30bca2, mid #27b59c, shade #1c7669), buttons as white dots with dark rings, no folds, no texture. Smear-like dark motion marks on shirt at f1 [uncertain].
- In the 3D set: flat card facing camera, never turns in 3D; takes no scene tint visibly; small contact shadow on grass when seated (f112-150) [weak]; gets smaller with the crane like a world object (it is placed in the 3D world, not composited on screen).
- Costume cue: trucker cap.
**B, driver of the white SUV** (f84-91): white round head with dot eyes seen through the windscreen, H about 35 px (3.2 % W) at f86; nothing else measurable [uncertain].

### 3. Action table
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| A | other (show seed: arm lift, knee shift) | 1 | 7 | 0 | 6 | 0 | 0 | redraw | opens mid-motion; torso tilt 6 deg |
| A | other (plant: crouch, place seed) | 7 | 13 | 0 | 5 | 0 | 1 | snap | f7->f9 torso bean rotates 6 -> **59 deg** (principal axis, f13) in 2 f; **f8-f9 old and new leg drawings shown cross-faded (ghost leg at partial opacity)**; seed motion-blurred f8; hand lowers seed f9-12, release f12; knees about 120 deg [est.]; no squash |
| A | react (body) | 19 | 25 | 0 | 3 | 0 | 0 | snap | crouch -> upright f19-22, lean back about 15 deg looking up f22-24 |
| A | fall (knocked to sit) | 29 | 35 | 1 | 4 | 0 | 1 | redraw | legs up f31, seated f33; +/-2 f (head about 5 % W, fast crane) |
| A | stand-up | 139 | 150 | 2 | 8 | 0 | 1 | tween | rocks forward f139-140 from 16 deg back-lean (f124), body rises smoothly f141-148, arms to hips; ends akimbo (elbows 128/141, knees 134/146 deg) |
Rigid vs moving: the head and torso drawings never change shape (rigid card), limbs are re-drawn per pose; hat rides rigidly on the head. Squash/stretch: none. Smear: no drawn smear; motion blur on the seed f8 and a limb cross-fade f8-9. Secondary motion: none on clothing/hair. No locomotion in range.
Holds (6+ f, body unchanged): f13-18 (face changes f17, f18); f36-111 (seated, head 3-5 % W, face unreadable) [uncertain]; f112-138 (27 f; blink/close f117-118, swap to half-lid f119, leaf hits face f138-140); f150-160 (akimbo; blink f151-153); f161-282 (standing tiny at the tree foot, head < 15 px) [uncertain].

### 4. Face log (A)
f1 smug half-lid smirk; f17 toothy grin; f18 laugh, closed eyes ^^; f19 eyes closed neutral; **f20 startle O-eyes + small o mouth** (on the tree drop, 3 f before it lands); f22 O-eyes looking up, mouth open; f112 neutral dot eyes; f117 eyes closing; f118 closed; f119 unimpressed half-lid; f151-153 eyes closed (3-f blink); f154 half-lid side glance. Swaps: 4 in f17-20 (4 swaps in 4 f, a burst), then 1 per 1-2 s. Blinks: f117-118 (2 f, opens into a new face), f151-153 (3 f). Lip-sync: none (no quoted line). Eye direction: up f20-30, front f112-150, side f154.

### 5. Asset physics
| object | class | start | end | easing | overshoot | bounces | rot | blur | notes |
|---|---|---|---|---|---|---|---|---|---|
| seed | fall | 9 | 12 | linear | no | 0 | - | yes f8 | dropped into a pre-dug hole |
| dirt clumps | particle burst | 13 | 18 | [uncertain] | no | 0 | - | no | hole fills with popping clods before the tree arrives |
| full-grown tree dropped from the sky | **fall** | 17 | 24 | accelerating | no | 0 | 0 | no | bottom edge y (px @1080): f17 39, f18 146, f19 264, f20 392, f21 532, f22 703, f23 922; quadratic fit **g = 9.5 screen heights/s^2, v0 = 83 px/f, R^2 0.999** (linear R^2 0.984) -> accelerating; lands f24, no bounce, no squash |
| landing dust | particle burst | 25 | 40 | ease-out | no | 0 | - | soft | ring of tan dust spreading on the ground |
| white SUV approach | drive/ride | 1 | 86 | linear | no | 0 | - | no | far on the road from f1, grows slowly |
| white SUV swerve + side-slide | drive/ride | 86 | 96 | linear | no | 0 | - | no | dust trail from f84; turns toward the tree on "steer" (caption f86) |
| white SUV impact | wobble/spring | 96 | 110 | ease-out | yes | 1 | - | no | front crumples (soft-body deformation), rear lifts f97-103 and drops; impact on "right" caption f97 |
| debris + leaves | particle burst | 103 | 160 | ease-out | no | 0 | - | yes | fragments and dark leaf flecks drift through f160 |
| wheel 1 | roll | 104 | 133 | ease-out | no | 0 | - | no | tears off f104-108, rolls/rocks toward camera-left past the trunk |
| wheel 1 topple | fall | 133 | 140 | ease-in | yes (coin wobble f137-139) | 0 | about 30 deg/f | no | lands flat f136 (bright hub flash f134) |
| yellow leaf | float/bob | 136 | 150 | linear | no | 0 | - | no | lands on the man's face f138-140, slides down torso, rests on grass |
No scale pops in shot 1. Everything on ones (new position every frame).

### 6. Graphic style
- Set: true 3D (terrain, grass blades, fence posts, road with lane paint and cracks, 3D tree with leaf cards, 3D realistic cars). Sky: painted/rendered flat with soft cartoon cloud cards.
- Set-edge lines: **none** on the shot 1 set (f142 trunk/road/fence crop: no ink line; consistent with guide m.1 "#24 0 of 4").
- Surface detail: Laplacian variance on grid patches at mid frame f142: foliage/grass 1508-5055, trunk/road 269-651; Canny 0.7-23.7 %. Sky patches 0-11 (aerial f210, 8 of 9 patches flat sky/field: 0-11). Painted feel comes from leaf-card clusters, grass blades, bark grooves.
- Palette (k-means f142): #577f2d 27 %, #31362b 27 %, #d5d6d7 19 %, #80a152 14 %, #afda5f 12 %. Aerial f210: #3c4738, #cccfd8, #7d7f5c, #86a5ce, #b5a96b (wheat fields).
- Grade (metrics mean f1-282): luma 0.509, sat 0.317, p2 0.161, p98 0.881 (inside guide a14).
- Lighting: high sun, key from upper right/back, crisp cast shadows (tree shadow across the road f169-280), sky light; no bloom, no vignette, no volumetrics; soft haze at the horizon.
- DOF: mild; foreground grass soft in low shots; far fields soft.
- Layers: FG grass, MG man/tree/car, BG fields/fence/sky. Props: tree, fence (about 20 posts), road, 2 cars, wheel, seed, hole, leaves.
- In-world lettering: none in shot 1.
- FX: rendered 3D dust and debris (not flat 2D), no glow.
- Gloss: car paint and glass have real specular; wheel hub flash f134.
- Vignette: none.

### 7. Captions (both shots; offset = caption on minus word frame, word frame = round(t*30)+1)
| on | off | text | dwell f | word t | offset f |
|---|---|---|---|---|---|
| 1 | 9 | If you | 9 | 0.00 | 0 |
| 10 | 18 | plant | 9 | 0.30 | 0 |
| 19 | 34 | a tree | 16 | 0.60 | 0 |
| 35 | 45 | beside | 11 | 1.10 | +1 |
| 46 | 48 | an | 3 | 1.50 | 0 |
| 49 | 56 | empty | 8 | 1.60 | 0 |
| 57 | 70 | road, | 14 | 1.90 | -1 |
| 71 | 81 | cars | 11 | 2.40 | -2 |
| 82 | 85 | will | 4 | 2.80 | -3 |
| 86 | 96 | steer | 11 | 2.90 | -2 |
| 97 | 107 | right | 11 | 3.30 | -3 |
| 108 | 116 | into | 9 | 3.60 | -1 |
| 117 | 123 | it. | 7 | 3.90 | -1 |
| 124 | 126 | You | 3 | 4.20 | -3 |
| 127 | 135 | see, | 9 | 4.20 | 0 |
| 136 | 148 | the road | 13 | 4.60 | -3 |
| 149 | 157 | runs | 9 | 5.00 | -2 |
| 158 | 168 | dead | 11 | 5.30 | -2 |
| 169 | 179 | straight | 11 | 5.60 | 0 |
| 180 | 184 | for | 5 | 6.00 | -1 |
| 185 | 202 | miles, | 18 | 6.20 | -2 |
| 203 | 207 | and | 5 | 6.80 | -2 |
| 208 | 221 | the only thing | 14 | 6.90 | 0 |
| 222 | 234 | beside | 13 | 7.40 | -1 |
| 235 | 239 | it | 5 | 7.90 | -3 |
| 240 | 250 | is this | 11 | 8.00 | -1 |
| 251 | 260 | one | 10 | 8.40 | -2 |
| 261 | 274 | tree. | 14 | 8.70 | -1 |
| 275 | 282 | But | 8 | 9.30 | -5 |
| 283 | 300 | somehow | 18 | 9.50 | -3 |
| 301 | 315 | somebody | 15 | 10.00 | 0 |
| 316 | 328 | hits it | 13 | 10.50 | 0 |
| 329 | 352 | every week. | 24 | 11.00 | -2 |
| 353 | (363) | So | 11 | 11.90 | -5 |
34 events (33 complete in range). Median dwell 11 f, mean 10.6 f; offsets median -1 f, range -5 to +1 (words.tsv quantised 0.1 s). Entry/exit: hard swap on one frame, no pop/scale/fade; caption stays at full opacity over the dissolve (somehow f283-300). Geometry: cap height 53 px (f30 "a tree"), baseline y 1376 = 71.7 % H, centred x 50.0 %, white fill, black outline, 1-3 words. No other text card in range.

### 8. Picture events for sound [picture only]
f12 seed into hole; f14 dirt pops; f17 tree drops in (whoosh); f24 tree lands (heavy thud + dust); f26 crane whoosh; f33 man lands on his bottom; f84 tyre skid; f96 car hits tree + camera jolt; f103 debris/glass; f108 wheel tears off; f113 wheel rolling; f136 wheel slaps flat, wobble to f139; f139 leaf on face; f141 stand-up; f151 crane whoosh; f232 push-in whoosh.

### 9. Visual-change log (shot 1)
camera starts/changes: 10 (f2, f26, f58, f96, f102, f124, f151, f187, f232, f262); character pose: 5 actions (f1, f7, f19, f29, f139); face swaps: 11 (incl. 2 blinks); prop/FX events: 11 (f12, f13, f17, f24, f25, f86, f96, f103, f104, f133, f136); text: 29 caption swaps. Longest run where only the caption changes: f58-95 (38 f: camera drift 0.07 % W/f, man seated tiny, only the distant car grows) [car motion counts as a change, so strictly f187-231 (45 f aerial drift, nothing moves but captions)].

### Vocabulary (shot 1)
T/LM: as guide d (hard swap, 53 px cap, 71.7 % baseline). C: green/wheat/sky-blue analogous day palette, sat 0.32. S: characters monoline 5-8 px; set has no ink lines. CL: man in left third, tree on centre axis, road as leading line to vanishing point. DL: sun key, hard cast shadows, horizon haze, no vignette/bloom. CM: one-take crane/dolly with 10 regimes, never still. MD: snap poses with one cross-faded in-between, accelerating fall, coin-wobble settle. CH: listed above. IA: true 3D set, realistic soft-body cars, 2D cartoon characters. AV: impacts on "right" (f96-97) and drop landing on "a tree" (f24). EXTRA: the whole first sentence (hook) is one 9.5 s take.

---

## SHOT 2 (f285-357+, in range 73 f): close on sign "DAYS SINCE LAST CRASH 7", pull out, blue minivan hits the tree, push in, counter flips to 0

### 0. Shot timing
first f285 (join midpoint; first clean f287), last in range f357; the shot continues to the next dissolve (first blended f362, outside range). In: dissolve f283-286 (4 f). Out: dissolve from f362 [outside range, not measured].

### 1. Camera and tracking
| # | start_f | end_f | type | size | ease (fit err) | steps 10/50/90 % | notes |
|---|---|---|---|---|---|---|---|
| 11 | 288 | 311 | pull-out + truck left/up (compound) | scale 0.287, pan -49.9 % W, tilt +57.4 % W, peak 6.7 % W/f f299 | ease-in-out, p 0.48 (0.072) | 3.60 / 6.67 / 1.17 | sign shrinks from 40 % W to 6 % W, tree trunk passes as FG; ends side-on wide of tree, road and sign |
| hold | 312 | 314 | fixed | 3 f | | 0.02-0.05 | car enters on the hold |
| 12 | 315 | 326 | impact jolt / shake | ty -0.93 % W f316, rot -0.77 deg f318-319, scale 1.02 | snap | 1.13 / 0.25 / 0.46 | on the minivan impact f316 |
| 13 | 327 | 353 | push-in + truck (compound) | scale 3.025, pan +47.7 % W, tilt -64.1 % W, peak 6.7 % W/f f337 | ease-out, p 0.38 (0.089) | 3.18 / 6.11 / 0.39 | follows the rolling wheel back to the sign; arrives f353 = "So" caption on |
| hold | 354 | 357+ | fixed | | 0.02-0.04 | sign + tyre centred, to the dissolve |
Hold 8 f / moving 65 f in range. The pull-out (11) and push-in (13) are mirror moves of the same size (0.29x out, 3.0x in) bracketing the crash. Parallax (f292-300, region-median flow): FG trunk 597 px, MG sign 277 px, BG field band 237 px -> FG:BG about **2.5**, 3 layers [uncertain, region method]. Lens: normal-wide, camera at about 1.5 m, side-on; no strong DOF.

### 2. Characters
No character body visible in f285-357 (the minivan has a figure in the window f313-316 [uncertain]). Worker in orange helmet appears only after the next dissolve (f364+, outside range).

### 3. Action table / holds
n/a (no character). 

### 4. Face log
n/a.

### 5. Asset physics
| object | class | start | end | easing | overshoot | bounces | rot | notes |
|---|---|---|---|---|---|---|---|---|
| blue minivan drive-in | drive/ride | 309 | 316 | linear | no | 0 | - | from frame right, during the hold |
| minivan impact | rigid rotate | 316 | 328 | ease-out up, ease-in down | no | 0 | about 4 deg/f | rear tips up to about 20-25 deg by f320-321 [estimated by eye], drops f326-327, rests f328; front deforms, orange-red glow on the crushed nose f319-330 [uncertain what it is] |
| wheel 2 | roll then fall | 316 | 353 | ease-out | no | 0 | - | pops at impact by the bumper, rolls left f331-346, tips f347-352, lands flat at the sign's foot f353 (reads as the start of a tyre pile) |
| counter numeral | rigid rotate (split-flap) | 340 | 342 | snap | no | 0 | about 60 deg/f | 7 -> half flap f340 -> 9-like flap f341 -> 0 f342, while the camera is still pushing |

### 6. Graphic style
- Set: same 3D world, closer. **Set-edge lines present on the sign**: dark line about 2 px (luma 79 vs sky 183) outside a 5 px white border (f289 scan at y 760); tree branch has dark bark grooves (painted). Trunk bark strongly carved (Laplacian 1767-9669 at f324).
- In-world lettering: sign "DAYS SINCE / LAST CRASH" in white condensed bold sans, all caps, on a red header (#e6324b / #e94254), black panel with a large white numeral (7 -> 0), white rim, grey posts. This is the fact-carrying in-world prop (guide a16 confirmed).
- Palette (k-means f324): #253221 39 %, #8795a8 19 %, #738740 15 %, #abca54 15 %, #bfcdd5 11 %; f355: #887d86, #c5ceda, #283125, #5d6446, #bfce77.
- Grade (mean f287-357): luma 0.463, sat 0.297, p2 0.116, p98 0.863.
- Lighting: same sun; cartoon cloud cards brighter/more stylised than shot 1 (higher-contrast cumulus on blue). No vignette, no bloom.
- FX: 3D tyre/glass debris; no 2D FX.

### 7. Captions
In table above (somehow f283-300 spans the join; somebody f301; hits it f316 = impact frame; every week. f329; So f353 = camera arrival).

### 8. Picture events for sound [picture only]
f288 pull-out whoosh; f309 minivan engine; f316 crash + camera jolt; f316 wheel pops; f327 rear drops (thud) + push-in whoosh; f340 flap click; f353 tyre falls flat (thud).

### 9. Visual-change log (shot 2, in range)
camera starts/changes 5 (f288, f312, f315, f327, f354); character pose 0; face 0; prop/FX events 5 (f309, f316, f327, f340, f353); text 4 swaps (f301, f316, f329, f353). Longest run with only caption change: f354-357 (4 f, to range end; continues to f361).

### Vocabulary (shot 2)
T: in-world sign lettering condensed bold sans caps, white on red. LM: captions as shot 1. C: same family, slightly darker (luma 0.46). S: thin 2 px dark line on the sign edge only. CL: sign on centre axis in close-up, rule-of-thirds wide during the crash. DL: as shot 1. CM: mirror pull-out/push-in pair around the gag. MD: split-flap 3 f. CH: none. IA: hero prop sign. AV: impact on "hits" (f316, caption and word on the same frame). EXTRA: the counter reset is the punchline beat, timed on "every week."

---

## Counts summary (f1-357)
shots 2 (1 complete); joins 1 (dissolve 4 f); camera moves 13 (10 in shot 1, 3 in shot 2; plus 2 short holds in shot 2); characters 2 (A farmer, B driver head only); actions 5; holds 5; face entries 12; lip-sync runs 0; assets 15; caption events 34 (33 inside range + "So" running past f357); picture/sound events 22. Hold share: shot 1 0.014, shot 2 (in range) 0.11.

## NEW vs master guide
1. **A 284-f (9.47 s) single take opens the video** and carries the whole hook sentence (f1-284): longer than guide b's "shots 1.5-8.5 s" and the a5 range. The take contains 10 camera regimes (2 crane-up pull-outs, 2 push-in dives, 1 jolt, 5 slow drifts). Evidence: camA continuous, histd <= 0.15, sheets f1-288.
2. **The camera never fully stops in shot 1**: slow drifts run at a constant 0.07-0.21 % W/f (linear fit errors 0.02-0.04) between fast moves; only 4 of 284 frames are below 0.05 % W/f. Guide a7 says "no static hold > 1.5 s"; here even the "holds" drift linearly (f58-95, f124-150, f187-231, f262-284).
3. **Dissolve shape**: 4 f with a near-linear ramp (0.04, 0.26, 0.57, 0.85), not the 9-f soft-shoulder curve (guide b). Auto detector start (f279) was 4 f early.
4. **Limb cross-fade in-between**: f8-f9 the new and old leg drawings are both visible, one at partial opacity, during a 2-f snap (with motion blur on the seed f8). Guide c says "no smear"; this is a dissolve between limb drawings, not a smear.
5. **Physical props among cartoon characters**: realistic soft-body cars that crumple, lose wheels and tip (f96-110, f316-328), a full-grown tree that falls from the sky with true gravity (g = 9.5 screen heights/s^2, R^2 0.999, f17-23), and a wheel with a coin-wobble settle (f133-140). Physics-sim style motion next to snap-posed 2D characters.
6. **Mirror camera pair around a gag**: pull-out 0.29x (f288-311) then push-in 3.0x (f327-353) of equal size, with a 3-f hold for the event and an impact jolt between.
7. **Impact jolts** in this video are 2 f (f96-97) and about 4 f (f315-319, with a -0.77 deg roll), on the impact frame (matches m.5 "1-frame jolt" class but with roll).
8. **Feet are larger** than guide m.2: 16-21 % H strokes (f1) vs "0.12 H or less". Limb thickness 5.9-6.2 % H and hands 13 % H agree with m.2.
9. **Outline 3.5-3.8 % H** (6.5 px at H 187; 5 px at H 131): at the top of m.6's 2-3.5 % band.
10. Captions offsets this range are mostly early (median -1 f, two at -5 f on "But" and "So"), inside a12's "0-3 f before" except those two (words.tsv 0.1 s quantisation).
11. Set-edge ink: none in shot 1, a thin 2 px dark line only on the hero sign in shot 2 (supports m.1: #24 sets are clean CG with lines only on signs/props).

## CLONE SPEC (most codable parameters from f1-357)
1. opening_take_length = 284 f (9.47 s) single take covering the hook sentence (shot 1).
2. slow_drift_speed = 0.07-0.21 % W per frame, linear, between fast moves; never 0 (camA f58-95, f124-150, f187-231, f262-284).
3. fast_move_peak_speed = 4.5-7.9 % W per frame (camA f34, f110, f160, f242, f299, f337).
4. fast_move_length = 22-36 f; ease = ease-out (4 of 6, peak at 0.26-0.38 of the move) or ease-in-out (2 of 6) (moves 2, 5, 7, 9, 11, 13).
5. crane_pullout_scale = 0.27x in 32 f (f26-57); push-in dive = 1.9-3.6x in 22-30 f (f102-123, f232-261, f327-353).
6. impact_jolt = 2-4 f, ty about 1 % W per frame, roll up to 0.8 deg, on the impact frame (f96-97, f315-319).
7. dissolve = 4 f, linear ramp about 0.29 weight/f (f283-286), caption stays on top.
8. character H in MS = 187 px (17 % W); outline 6.5 px = 3.5 % H; limbs 11 px = 6 % H; mitten 13 % H; feet 16-21 % H; eyes 12 % H tall, 28 % H apart (f1).
9. body = torso 0.96 H x 0.66 H bean, legs 1.26 H, total 3.15 H (f1).
10. pose snap = 2 f body rotation with a cross-faded limb drawing on the in-between frames (f7-9); torso tilt in a crouch 59 deg (f13).
11. stand-up = 2 f forward rock + 8 f smooth rise + 1 f settle, ending akimbo (elbows 128-141 deg) (f139-150).
12. face burst = 4 swaps in 4 f at the surprise (f17-20); blinks 2-3 f (f117-118, f151-153).
13. object_drop_gravity = 9.5 screen heights/s^2, entering at 83 px/f, no bounce (tree f17-24).
14. wheel_topple = 3 f tip + 3 f coin wobble to rest (f133-140; f347-353).
15. split-flap counter flip = 3 f (f340-342).
16. caption = hard swap, cap 53 px, baseline 71.7 % H, 1-3 words, median dwell 11 f, median offset -1 f.
17. shot-1 grade: luma 0.51, sat 0.32, p2 0.16, p98 0.88; shot 2 luma 0.46, sat 0.30.
18. parallax FG:BG = 2.4-2.5 in fast moves, 3 layers [uncertain method].

## Open [uncertain] items
- Head aspect 0.93 (cap hides the top of the head).
- Exact length of the dissolve tail (f287 weight 0.96-1.0; camera starts f288).
- Crane 2 scale 0.076 (tracker on a 3D crane; true magnitude not reliable).
- Parallax ratios (region-median flow, not the def. 6 cluster method).
- Character timing in wides f29-35 and holds f36-111, f161-282 (head 3-5 % W).
- Knee angle in the crouch (about 120 deg, by eye); minivan tip angle (20-25 deg, by eye); orange glow on the minivan nose.
- Driver B and the minivan figure: too small to measure.
- Caption offsets carry +/-3 f from the 0.1 s word-time quantisation.
- SFX: per v3.2 amendment, no audio measurement attempted here; section 8 is picture only.
