# Frame log — 24_aD73kaL_PtY "The Instinct That Makes You Crash" (10,076,969 views) — frames 1-360 (0.000-11.967 s)

- Video: 1080x1920, 30 fps, 1783 frames. Range f1-f360 (frame n = (n-1)/30 s).
- Method: all 360 frames viewed on contact sheets sheet_f0001-0024 … sheet_f0337-0360 (15 sheets) plus sheet_f0361-0384 for context (no sheet exists before f1). Single 540x960 frames montaged/cropped for faces (f1-26, f24-38, f40-104, f108-155), joins (f283-288, f361-362).
- Tools: PIL crops + getpixel hex on full-res PNGs (ffmpeg -ss, f5, f20, f70, f125, f150, f200, f270, f290, f315, f345, f356); numpy consecutive-frame mean-abs-diff (caption band masked) f1-390; phase-correlation translation per 3-4 f (camera trace); least-squares blend-weight fit across joins; caption-band white-pixel XOR to find caption swaps; `rea-video tiles` at 9.3-9.7 s (every 0.033 s), 11.9-12.4 s, 6.0-8.0 s; words.tsv for VO times; auto join list /root/work/joins/24_aD73kaL_PtY.auto.csv.
- rea-video decompose package /root/work/out/24_aD73kaL_PtY/VIDEO.md: **not present** (checked at start; at the end the folder existed but held only shots/ (empty) and stems/original.wav — still generating, no VIDEO.md/timeline.md/shot files) → no shot-agreement possible; see §rea-video notes.

---
## Shot table

| shot | frames | time (s) | dur | class / camera | in | out |
|---|---|---|---|---|---|---|
| 1 | f1-f283 (+ outgoing in blend f284-286) | 0.000-9.400 | 283 f / 9.43 s | one continuous 3D take, 9 camera beats (crane-down drift → pull-out tilt-up → slow truck → fast push-in → drift → crane-up to aerial → near-hold → descend → drift) | video start (hard, frame 1) | dissolve f284-286 (3 f) |
| 2 | f287-f361 (incoming visible from f284) | 9.567-12.000 | 75 f / 2.50 s clean (78 f incl. blend) | one take, 4 beats (pull-back+tilt-down reveal → hold w/ impact bump → push-in+tilt-up → static hold) | dissolve f284-286 | dissolve f362-369 (8 f, first blend frame 362 = OUTSIDE this range) — complete_in_range = false |

Joins with first blended frame inside f1-360: **1** (f284). The next join begins at f362 (logged here only for context).

---
## Shot 1 — f1-f283 (0.000-9.400 s), "If you plant a tree … is this one tree. But"

### 0. Timing / transitions
- First f1 (0.000), last clean f283 (9.400); 283 f = 9.43 s. Outgoing image still present at weight ≈0.73-0.16 in f284-285 (blend fit: f283 w=0.05, f284 w=0.27, f285 w=0.65, f286 w≈0.84-1.0 vs f283/f286-287 endpoints).
- In: start of video (no transition). Out: cross-dissolve f284-f286, 3 f (first blended f284, last f286) — a fast join; auto candidate said start 279/len 8 (see auto list). Visual: f283 clean "somehow" frame, f284 sign ghost over tree (rea-video tiles 9.399 clean / 9.432 blended).
- Bridge: same tree/location: far full tree (crown centre x≈45 %, y≈25-45 % H) → incoming low-angle view of the same tree's overhead branch + "DAYS SINCE LAST CRASH" sign; the sign's red panel appears inside the old crown's screen area (f284 sign at x≈31-70 % W, y≈26-35 % H) — loose position match, not a strict shape match. Outgoing camera is in slow drift (0.3 px/f @540) — no ease-in into the join; incoming camera is moving fast (pull-back starts at once, f287-311).
- Join lands on VO "somehow" (9.50 s = f286) right after "But" (9.30) — phrase onset ±2 f.

### 1. Typography (captions, same system for whole range)
- Typeface: heavy rounded/geometric sans, Montserrat-Black / Arial-Black class (single-storey 'y', round 'o'); weight 800-900; normal width; roman; sentence case as spoken, punctuation kept ("road,", "it.", "miles,", "tree.", "every week.").
- Size (full-res f5 "If you", column scan x=445): cap height I = 1323→1375 = **53 px @1920 (2.76 % H)**; baseline y=1375 (**71.6 % H**); x-height ≈ 32-36 px [uncertain ±3 px, column through 'o' counter]; descender of 'y' to 1389.
- Stroke: black outside stroke ≈5 px (top 1318→1323, left 434→438); drop shadow down-right: bottom black 9 px (1375→1384), right side of 'I' black 10 px (456-465) → shadow offset ≈ +4-5 px x, +4 px y, hard/low blur, black. No glow, no gradient, fill #FFFFFF.
- Tracking ≈0 % (default sidebearings; letter gaps 1 px between stroke-merged glyphs in row scan f5); kerning default; word space ≈ 25-30 px [measured visually on cap24_5 crop]; single line, leading n/a; centred x=539.5 (f5 box 439-640 = 202 px = 18.7 % W); multi-word captions up to 3 words ("the only thing" ≈ 48 % W from sheet f208 [estimate from 540 tile]).
- Hierarchy one level; no emphasis colour; no ligatures/glyph variants; no widows/orphans (single line); no text-on-path/warp/bevel.
- Reveal: hard swap on one frame, no pop/scale/fade (XOR detector shows single-frame swaps, e.g. f10, f19, f35).
- Caption events: see consolidated list below (#1-#30 belong to shot 1).
- In-world text in shot 1: none legible (fence, road markings only).

### 2. Color (full-res samples)
- f70: asphalt #737078, edge line #dacfcf, verge grass #b6e174, sky #9eb8dc, leaf shadow #334112, far field #e2e0dc (hazy). f200 (aerial): wheat field #c4a95d, sky #749cd1, asphalt #3a3d51, grass strip #5a7826, tree #948b70. f5: grass #8db165, sky haze #cfd3d7, character teal #1ea69f, face #fbf6f1.
- Grade (full frame): f5 luma mean 0.534, p2 0.216, p98 0.878, HSV-sat mean 0.319; f70 0.464 / 0.145 / 0.878 / 0.337; f200 0.545 / 0.188 / 0.882 / 0.288. Lifted blacks (p2 ≥ 0.145), highlights ≥0.878 → in guide window for luma/blacks/whites; saturation by this measure 0.29-0.34 is below the guide's 0.37-0.66 [uncertain: the guide's sat metric may differ].
- Temperature: neutral-warm day; hazy pale sky at horizon (f1-48 sky near-white #cfd3d7-#dddddd), bluer sky after the crane-up (f160+ #749cd1). Harmony: analogous yellow-green (grass, wheat, foliage) + complementary blue sky; accent = teal jacket + red cap (f1-150), white car.
- Gradients: sky vertical gradient (white haze at horizon → blue at top, f169-231); grass blades tip-to-root light→dark gradient.
- Blend modes/opacity: none except the dissolve.

### 3. Composition
- f1-24: MS-ish full figure, character left third (head centre x≈29 % W, y≈36 % H), hole at lower-middle, road + car at upper right; leading line = fence and road converging to upper right; FG grass blurred bottom 30 % (caption sits on calm grass).
- f37-101: tree centred-left (trunk x≈40 % W) occupying top 70 %; road vanishing point near x≈75-85 % at horizon y≈66 % H; character tiny lower-left (head ≈5 % W).
- f102-150: low ground-level angle, trunk centre (x≈50-60 %), character left third, wheel right of trunk, grass FG fills bottom 40 % (blurred).
- f169-231: aerial, road centre axis (symmetric), tree left of axis at x≈38 % y≈52 % H, long tree shadow across the road to the right; horizon at ≈36 % H; fields fill bottom 60 %; very high negative space (sky ~35 %).
- f240-283: eye-level road-centre symmetric, tree centred upper half (crown 15-55 % H), car + character tiny at tree base.
- Depth: FG grass / MG tree+character+car / BG fence, fields, clouds; z-order tree in front of road-side car; density: low-moderate (≈8-12 distinct props: tree, road, fence, fields, car, wheel, debris, hole, flowers, clouds) — far below the guide's 20-30 for wide sets.
- Headroom: character head at 36 % H in f1 (lots of sky headroom, room for the falling tree).

### 4. Illustration and character
- Character "planter" (cap man): flat 2D cut-out, white round head (#fbf6f1), dark warm outline #372831 / limb #312d1d; head outline ≈7-9 px @1080 (row y=760 f5: left run 9 px) → guide 6-10 px ✓; brown hair side patch; red/white trucker cap (cap red ~#c8343c [uncertain, sample landed on highlight #ffcfc8]); teal jacket #1ea69f with button dots and a pocket.
- Head width: f5 = 274→483 ≈ **209 px = 19.4 % W** (full figure, medium-wide); f120-150 ≈ 11 % W [estimate from 540 crops]; f40-104 ≈ 5-6 % W; f240-283 ≈ 1.5 % W.
- Proportion: head (cap top y=613 to chin ≈850, 240 px) vs whole figure (613→≈1200 feet) → head ≈ 41 % of height, head:body ≈ 1:1.45.
- Faces (every change): f1-16 smug half-lid smirk; f17 smirk with teeth; f18 eyes-closed ^^ grin; f19 eyes-closed, small open mouth; f20 O-eyes (pupils up) small o mouth; f21 O-eyes open mouth (looking up at falling tree) — **5 swaps in 5 frames**; f21-58 O-eyes open mouth; f60 blink (1 f, eyes shut); f62-90 O-eyes looking up; f92 O-eyes turned toward car; f95 eyes squeezed shut (wince); f97 shut + frown; f98 dot eyes, flat frown; f99 angry brows; f110-116 deadpan half-lid; f117 dot eyes small frown; f118 blink (1 f); f119-151 deadpan half-lid "unimpressed" (leaf drifts past face f139-142); f152-153 eyes closed; f154-155 smug half-lid smirk (then figure too small to read). 18 face events / 9.4 s = 1.9/s ✓ guide.
- Asset type: hand-drawn vector-style 2D character composited into a full 3D game-engine-style set (grass blades, leaf cards, car model).
- **OWNER PRIORITY A (sets):** this set is NOT inked: no ink line on any set edge (road edges, fence, field borders are defined only by tone/texture; f70 crop asphalt→verge edge is a soft tonal boundary, 0 px line). Painted/stylised cues: (a) tree bark is a 3D trunk with **painted dark crevice strokes**: f290 row y=700, x 930-1080: dark runs 8, 5, 4, 9, 9 px of #27221d/#2a2520 on mid-grey-brown #948681-#aba599, strokes wobbly and broken (applies to the same tree in shot 1, f102-150 view); (b) leaves are flat two-tone leaf cards (light #b6e174-ish lime vs dark #334112) — cel-like, no gloss; (c) clouds are posterised puffy volumes with soft painted edges (f169-231), not photographic; (d) grass blades have lime tip → dark base gradient painted into texture. CG cues that remain: realistic asphalt grain + gravel shoulder (f70, f108), perfectly straight lane paint, 3D cast leaf-dapple shadows on road (f57-95), white SUV with real 3D shading and specular, hubcap specular flash f134 (white glint). Geometry is perfect CG (straight road to a true vanishing point, f169-231). Shading comes from 3D lighting (sun shadow of the tree across the road, f169-231), not painted. This video is a clear case of a "clean 3D landscape + stylised foliage/bark" look rather than inked painted sets.
- **OWNER PRIORITY B (body):** silhouette = upright capsule/bean (fully rounded top and bottom, no corners); torso fill width at f5 rows y=920-960: x 322-411 = 90 px fill (≈105 px with outline) = **≈50 % of head width** at shoulder and hip alike (no taper; hem = hip); torso height ≈160 px (≈0.67 head height). Limbs: stick/monoline 12-13 px (arm col x=250: rows 835-847) dark brown #312d1d, straight segments with hard elbow/knee angles; elbow bent ≈90-120° holding sapling f1-8; knees bent ≈100-120° in the planting crouch f9-16; sitting pose f33-150 legs splayed straight with ≈150° knee; hands = small dark round dots (~20 px), feet = small dark ovals. Line of action: whole capsule tilts as a rigid unit ≈40-45° forward when bending (f9-16) and leans back ≈20° when sitting (f40-120) — the body does not curve. Distinct body poses in shot 1: 8 (stand holding sapling f1-7; bend/throw f8-11; crouch-plant f12-19; lean back looking up f20-27; falling back f28-33; sitting legs out f34-142; rising f143-148; standing hands-on-hips f149-283). Frames per pose 4-109. Overlap/follow-through: cap stays on, no secondary limb drag observed; pose changes snap in 2-4 f.

### 5. Lighting / 3D / camera
- Sun key high, from left-back (tree shadow falls toward camera-right across road f169-231); soft-edged cast shadows with leaf dapple on asphalt (f57-95); character has no clear contact shadow in f1-24 [uncertain], dust/grass occlude feet; haze toward horizon (f1-48, f169-231); bloom on bright sky; no vignette visible (daylight); DOF: FG grass blurred f1-24 and f102-150 (shallow, ≈macro feel), aerial f169-231 deep focus.
- Lens: ~28-35 mm feel at ground; aerial wide; perspective (true 3D).
- Camera beats (phase-correlation trace, px @540 per 4 f, ground band):
  - T1a f1-24 slow crane-down/drift: FG +5 x / -10…-17 y per 4 f (≈1.3/-3 px per f), linear.
  - T1b f25-56 fast pull-out + tilt-up reveal of the whole tree and the road; frame-diff ramps 16→31 (peak f36) → 6.6 (f55), ease-in-out, ≈32 f.
  - T1c f57-101 slow truck (≈1 px/f @540 x), constant — the car approaches (f57-85), swerves (f86-96) and hits (f97-107) inside this beat.
  - T1d f102-123 fast push-in / swing down to ground level beside the trunk; diff peak 32.6 at f110; ease-in-out 22 f; arrives on "it." (f117-118).
  - T1e f124-150 slow push (≈1.5 px/f).
  - T1f f151-184 big crane-up + pull-back to aerial (diff ≈29 peak f155-159, ease-out tail f164-184), 34 f, arrives on "straight" (f169) / settles at "miles," (f185).
  - T1g f185-231 near-static aerial hold: 0 px per 4 f on ground band; whole-frame f185→f231 drift ≈3 x / 5 y px @540; frame diff 0.8-1.1 (noise floor) — **47 f = 1.57 s effectively static** (only caption swaps f203, f208, f222).
  - T1h f232-261 descend/push from aerial to road-level on the tree (two-step: f232-244 and f248-258), diff peak 11.3 at f251; ease-in-out 30 f; lands on "tree." (f261-262).
  - T1i f262-283 slow drift (≈0.3 px/f), until the dissolve.
- Shake/roll: none.

### 6. Motion
- Character animated pose-to-pose with 2-4 f snaps (crouch f8→f12; fall f28→f34; stand-up f143→f149), held drawings in between (character limbs on ones during transitions, holds otherwise).
- FX/props physical/3D: tree drops in from top of frame trunk-first (f17-24, 8 f, linear fall), lands with dust burst f24-34; car approach linear, swerve f86-96 with dust trail, impact f97-107 (debris, wheel flies off); wheel rolls, wobbles and falls flat f124-138 (wobble ≈4 half-turns, settles f138); leaf drifts f139-142; flying leaf/debris particles throughout f104-160.
- Squash/stretch on character: none. Motion blur: [uncertain] slight on car at impact f103-106. Speed ramp: camera beats are eased; no frame-rate ramp. Freeze frame: none.
- Frame rate: camera and 3D props on ones; character faces swap per frame (f17-21 on ones).

### 7. Tracking
- None for graphics (captions screen-locked). Camera follows the action (car → tree) by framing, not by tracking a graphic.

### 8. Cuts in/around shot
- In: video start. Out: 3-f dissolve f284-286 (fast join). No hard cuts.

### 9. Overlays
- Captions only. No lower thirds, arrows, maps, icons, counters, logos, film grain or chromatic aberration.

### 10. Audio (picture only) [uncertain: picture only]
- VO f1-f282: "If you plant a tree beside an empty road, cars will steer right into it. You see, the road runs dead straight for miles, and the only thing beside it is this one tree. But" (41 words, 0.00-9.30 s). Transcript marks "[music]" at 7.22 s. Implied SFX: dig/thud at tree landing (f22-25), skid (f86-96), crash (f97-107), wheel rattle (f124-138).

### 11. Visual-change log (shot 1)
| frame | class | event |
|---|---|---|
| f1 | camera-move start | T1a slow crane-down drift |
| f1 | character move | holds sapling, arm swing |
| f8 | character pose | bends forward to plant |
| f12 | character pose | crouch, places root ball |
| f14 | prop/FX | soil puff from hole |
| f17 | face swap | smirk → teeth smirk |
| f17 | prop/FX | tree drops in from top edge |
| f18 | face swap | ^^ grin |
| f19 | face swap | eyes closed, mouth open |
| f20 | face swap | O-eyes |
| f20 | character pose | leans back, looks up |
| f21 | face swap | O-eyes open mouth |
| f24 | prop/FX | tree lands, dust burst f24-34 |
| f25 | camera-move change | T1b fast pull-out + tilt-up |
| f28 | character pose | knocked back, falling |
| f34 | character pose | sits, legs out |
| f57 | camera-move change | T1c slow truck |
| f57 | prop/FX | car approaching from horizon |
| f60 | face swap | blink |
| f62 | face swap | O-eyes again |
| f86 | prop/FX | car swerves toward tree |
| f92 | face swap | head/eyes turn to car |
| f92 | prop/FX | dust trail |
| f95 | face swap | wince eyes shut |
| f97 | prop/FX | car hits tree (impact) |
| f97 | face swap | eyes shut + frown |
| f98 | face swap | flat frown |
| f99 | face swap | angry brows |
| f102 | camera-move change | T1d fast push-in to ground level |
| f104 | prop/FX | wheel detaches, debris/leaves fly |
| f110 | face swap | deadpan half-lid (first readable at this scale) |
| f117 | face swap | dot eyes, small frown |
| f118 | face swap | blink |
| f119 | face swap | deadpan half-lid |
| f124 | camera-move change | T1e slow push |
| f124 | prop/FX | wheel rolls/wobbles |
| f134 | prop/FX | hubcap specular flash; wheel falls flat f136-138 |
| f139 | prop/FX | leaf drifts across face f139-142 |
| f143 | character pose | stands up |
| f149 | character pose | hands on hips |
| f151 | camera-move change | T1f crane-up to aerial |
| f152 | face swap | eyes closed |
| f154 | face swap | smug smirk |
| f185 | camera-move change | T1g near-static aerial hold |
| f232 | camera-move change | T1h descend/push to road level |
| f262 | camera-move change | T1i slow drift |
- Counts: camera 9 (start + 8 changes); character pose/move 8; face 18; prop/FX 11; text pops 30 caption swaps (#1-#30).
- Longest run with nothing changing except the caption: **f185-f231 = 47 f (1.57 s)** (aerial hold; captions "miles,"→"and"→"the only thing"→"beside").

### Vocabulary extras (shot 1)
- T/LM: see §1 + caption list. Word emphasis method: none. Reading time ≈ 0.3 s/word set by VO.
- C: dominant green/yellow (≈60 %), sky blue/white (≈30 %), accent teal+red+white car (≈5-10 %); contrast moderate; tint none; vibrance moderate.
- S: shape language soft/round (tree crowns, clouds, capsule body) vs straight road; set line weight 0 px ink; bark strokes 4-9 px; texture: grass blades, asphalt noise, bark grooves; no paper/halftone/grain.
- CL: 9:16; centred/thirds as listed; caption safe area on calm grass/road band at 71.6 % H.
- DL: as §5; film grain none.
- CM: as §5; no zoom (dolly/crane), no handheld, no roll.
- MD: dissolve 3 f at out; stagger none; loop none.
- CH: as §4; lip-sync none (narrator not lip-synced; mouth shapes change only with expressions).
- IA: 3D landscape + 2D cut-out character; props 3D (car, wheel, tree); no documents.
- AV: tree landing f22-25 on "tree" (0.60 s = f19 → +3-6 f after the word); car impact f97 on "right" (3.30 s = f100, −3 f) / "into" f109; camera arrivals on "it." (f117), "straight" (f169), "tree." (f261).
- EXTRA: the opening gag (tree dropped from the sky onto the planter) is a visual pun on "plant a tree" — the world-rule demo happens literally inside the first 4 s.

---
## Shot 2 — f287-f361 (9.567-12.000 s), "somehow somebody hits it every week. So" (complete_in_range = false: ends f361, the next dissolve starts f362)

### 0. Timing / transitions
- Incoming visible from f284 (blend), clean from f287 (9.567 s); last clean frame f361 (12.000 s) — beyond the range end f360; in-range part f284-f360. Clean duration 75 f = 2.50 s.
- In: dissolve f284-286 (see shot 1). Out (outside range, context only): cross-dissolve, blend weights f361 0.03, f362 0.12, f363 0.20, f364 0.33, f365 0.47, f366 0.60, f367 0.73, f368 0.87, f369 0.96 → first blended frame f362, last f369, 8 f, smooth linear core; bridge = sign/trunk region → tree trunk with a worker on a ladder (next agent's range). Auto candidate 360 (len 10) therefore starts 2 f late of its listed start; it is real but not in this range.

### 1. Typography
- Captions: same system (#30-#34 below).
- In-world text: road sign "DAYS SINCE / LAST CRASH" — condensed sans caps (Bebas/Oswald-like DIN-condensed class), white on red panel #f64549, two lines; f356 full-res: panel x 386-685 (300 px = 27.8 % W), y 540-699; text line 1 rows 565-612, line 2 rows 632-679 (≈47 px tall incl. AA, leading 67 px), text x 409-672, centred; tracking ≈0. Flip-card numeral "7" (white heavy condensed on near-black card, dark ≈6 px border), flips to "0" over f340-342 (3 f split-flap: f340 half-flipped "7", f341 "9"-like mid-flip, f342 "0"). Sign on screen f284-361 (78 f in range incl. blend); readable at full size f286-292 and f343-361.

### 2. Color
- f290: sky #83acd3, grass #6a872a, leaf highlight #588dc8 [sample hit sky through leaves], bark #27221d (grooves) / #948681-#aba599 (ridges). f356: sign red #f64549, tire grey #868694. Car: saturated blue (≈#3f6fd0 [uncertain, not sampled]).
- Grade: f290 luma 0.463, p2 0.114, p98 0.941, sat 0.300; f356 0.538 / 0.122 / 0.933 / 0.231. Lifted blacks, bright whites ✓.
- Harmony: complementary red sign vs green grass/foliage + blue sky; accent red sign and blue car.

### 3. Composition
- f287-292: sign CU centred-left (x≈20-45 % W at f289, panel ≈ 27 % W), tree trunk right edge, overhead branch frames the top (framing device), fence line at ≈32 % H.
- f311-326: wide side-on, trunk at x≈35 %, sign small lower-left (x≈8 %), road band across the bottom third, car enters from right (f309), FG grass blurred strip at bottom (≈10 %).
- f343-361: sign centred (x 36-63 %), trunk right third, tire base centred under the sign — symmetric, calm; caption sits on the tire/road band.
- Depth layers FG blurred grass (f305-336) / MG sign, trunk, car / BG fence, wheat field, sky. Density low (sign, tree, fence, road, car, tire, debris ≈7).

### 4. Illustration / sets
- No character in shot 2 (driver not visible) [uncertain: a figure may be inside the van f313-320].
- **Priority A:** trunk has the painted groove texture (dark strokes 4-9 px #27221d, wobbly, broken; f290 row y=700); overhead branch also striped with painted grooves; leaves flat two-tone cards; sign has a dark border ≈6 px (sign edge row scan f290 all-dark run across x 0-120 at y 620 = border/post shadow [uncertain]); car = clean glossy 3D (specular, reflections) — the most "CG" element; road = flat grey asphalt with clean straight lane paint (f337-360) — perfect CG geometry; fence wire thin dark lines (2-3 px). Shading from 3D sun (hard trunk shadow on grass f289), not painted.
- **Priority B:** n/a (no body on screen).

### 5. Lighting / camera
- Sun from right/back (trunk lit right side f289-300), contact shadows under sign posts; DOF: FG grass blurred, BG field soft; no vignette.
- Camera beats (phase-correlation on top-left region, px @540 per 3 f):
  - T2a f287-311 pull-back + tilt-down reveal (content moves up 20→94 px/3f, peak f293-299, ease-out to 0 at f311), 25 f.
  - T2b f311-326 near-hold with a small impact bump (±4-12 px/3f, f314-326) while the van hits the tree.
  - T2c f326-353 push-in + tilt-up back onto the sign (content moves down 19→122 px/3f, peak f338, ease-out to 0 at f353), 27 f; arrives as the digit flips to 0 (f342) and the tire lands (f353), on "So" (f353 caption, VO 11.90 = f358).
  - T2d f353-361 static hold (0 px shift f353-360), 9 f.

### 6. Motion
- Van: enters f309, hits trunk f315, rear lifts f316-326 (nose-down pivot), drops f327-329; sparks/smoke puff f329-336; tire detaches f320, rolls toward the sign f333-347, wobbles and falls flat f347-353 → lands as the sign's base (gag). Digit flip f340-342 (split-flap, 3 f). Physical 3D animation on ones. No squash/stretch.

### 7. Tracking
- None (captions screen-locked; sign is in-world).

### 8. Cuts
- In: 3-f dissolve f284-286. Out: 8-f dissolve f362-369 (outside range).

### 9. Overlays
- Captions only.

### 10. Audio (picture only) [uncertain: picture only]
- VO: "somehow somebody hits it every week. So" (9.50-11.90 s). Implied SFX: crash f315, metal/tyre bounce f327-353, flip-card clack f340-342.

### 11. Visual-change log (shot 2)
| frame | class | event |
|---|---|---|
| f287 | camera-move start | T2a pull-back + tilt-down |
| f309 | prop/FX | van enters frame right |
| f311 | camera-move change | T2b hold |
| f314 | camera-move change | impact bump/shake f314-326 |
| f315 | prop/FX | van hits trunk |
| f320 | prop/FX | tire detaches |
| f326 | camera-move change | T2c push-in + tilt-up |
| f329 | prop/FX | smoke/sparks puff |
| f333 | prop/FX | tire rolls toward sign |
| f340 | prop/FX | sign digit flips 7→0 (f340-342) |
| f347 | prop/FX | tire tips over |
| f353 | prop/FX | tire lands flat as sign base |
| f353 | camera-move change | T2d static hold |
- Counts: camera 5; character 0; face 0; prop/FX 8; caption swaps in shot 2 (in range) 5 (f283 "somehow" carried over from shot 1, f301, f316, f329, f353).
- Longest run with nothing changing except the caption: f354-f361 = 8 f (in range f354-360 = 7 f). (f311-313 near-hold is 3 f before the van impact.)

### Vocabulary extras (shot 2)
- Same as shot 1 for T, LM, CL, CM conventions; C: red/green complementary accent; IA: in-world counter sign carries the fact ("every week") — consistent with guide rule 16 (facts as props, not overlays); AV: impact f315 on "hits" (10.50 s = f316, −1 f) ✓ guide rule 8; digit flip f340-342 just after "every week." onset (f331).

---
## Caption event list (f1-f360)
VO frame = words.tsv time ×30 + 1; offset = caption on − VO frame (negative = early).

| # | on | off | dwell f | text | VO word (s) | VO frame | offset f |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 9 | 9 | If you | If 0.00 | 1 | 0 |
| 2 | 10 | 18 | 9 | plant | 0.30 | 10 | 0 |
| 3 | 19 | 34 | 16 | a tree | a 0.60 | 19 | 0 |
| 4 | 35 | 45 | 11 | beside | 1.10 | 34 | +1 |
| 5 | 46 | 48 | 3 | an | 1.50 | 46 | 0 |
| 6 | 49 | 56 | 8 | empty | 1.60 | 49 | 0 |
| 7 | 57 | 70 | 14 | road, | 1.90 | 58 | −1 |
| 8 | 71 | 81 | 11 | cars | 2.40 | 73 | −2 |
| 9 | 82 | 85 | 4 | will | 2.80 | 85 | −3 |
| 10 | 86 | 96 | 11 | steer | 2.90 | 88 | −2 |
| 11 | 97 | 107 | 11 | right | 3.30 | 100 | −3 |
| 12 | 108 | 116 | 9 | into | 3.60 | 109 | −1 |
| 13 | 117 | 123 | 7 | it. | 3.90 | 118 | −1 |
| 14 | 124 | 126 | 3 | You | 4.20 | 127 | −3 |
| 15 | 127 | 135 | 9 | see, | 4.20 | 127 | 0 |
| 16 | 136 | 148 | 13 | the road | the 4.60 | 139 | −3 |
| 17 | 149 | 157 | 9 | runs | 5.00 | 151 | −2 |
| 18 | 158 | 168 | 11 | dead | 5.30 | 160 | −2 |
| 19 | 169 | 179 | 11 | straight | 5.60 | 169 | 0 |
| 20 | 180 | 184 | 5 | for | 6.00 | 181 | −1 |
| 21 | 185 | 202 | 18 | miles, | 6.20 | 187 | −2 |
| 22 | 203 | 207 | 5 | and | 6.80 | 205 | −2 |
| 23 | 208 | 221 | 14 | the only thing | the 6.90 | 208 | 0 |
| 24 | 222 | 234 | 13 | beside | 7.40 | 223 | −1 |
| 25 | 235 | 239 | 5 | it | 7.90 | 238 | −3 |
| 26 | 240 | 250 | 11 | is this | is 8.00 | 241 | −1 |
| 27 | 251 | 260 | 10 | one | 8.40 | 253 | −2 |
| 28 | 261 | 274 | 14 | tree. | 8.70 | 262 | −1 |
| 29 | 275 | 282 | 8 | But | 9.30 | 280 | −5 |
| 30 | 283 | 300 | 18 | somehow | 9.50 | 286 | −3 |
| 31 | 301 | 315 | 15 | somebody | 10.00 | 301 | 0 |
| 32 | 316 | 328 | 13 | hits it | hits 10.50 | 316 | 0 |
| 33 | 329 | 352 | 24 | every week. | every 11.00 | 331 | −2 |
| 34 | 353 | (363, beyond range) | ≥8 in range | So | 11.90 | 358 | −5 |
- 34 events in 12.0 s = 2.83 captions/s; dwell 3-24 f, mean of complete events (#1-33) = 10.5 f; 1-3 words; offsets −5…+1 f, median −1 f; no gaps between captions; caption #30 spans the dissolve f284-286 at full opacity (on top of the blend).
- Detection: caption-band white-pixel XOR (>350 px change) fired at every on-frame listed; confirmed on sheets.

## Visual-change log summary (whole range)
- Camera: 14 events (shot 1: 9; shot 2: 5). Character pose/move: 8 (all shot 1). Face: 18 (all shot 1). Prop/FX: 19 (11 + 8). Caption pops: 34.
- Longest caption-only run: f185-231, 47 f (1.57 s). Next longest: f354-361, 8 f.
- Visual events (non-caption) total 59 in 360 f → 4.9 per second.

## rea-video agreement notes
- /root/work/out/24_aD73kaL_PtY/ (VIDEO.md, video/timeline.md, video/shots/*.md) did not exist at the start nor at the end of this work, so no rea-video shot boundaries/classes could be compared. `rea-video tiles` was used: 9.300-9.696 s tiles show 9.399 s (f283) clean and 9.432 s (f284) blended → confirms join start f284; 6.0-7.9 s tiles show the aerial near-hold with only caption change; 11.9-12.3 s tiles show the next dissolve starting after 12.0 s (f361 clean).

## Auto join candidates in range
| auto start | len | verdict |
|---|---|---|
| 279 | 8 | **confirmed as a real dissolve but corrected**: first blended frame f284 (not 279; f279-283 are clean, frame diff 1.9 and blend w ≤0.05), length 3 f (f284-286), not 8. |
| 360 | 10 | **real dissolve, but outside this range**: first blended frame f362 (w 0.12; f361 w 0.03 = clean), last f369, 8 f. Not listed in this range's joins. |
- Missed joins: none (frame-diff peaks at f25-56, f102-123, f151-170, f287-311, f327-347 are camera moves, verified as continuous on sheets; no blend signature).

## Counts summary
- Shots touching range: 2 (1 complete, 1 ending at f361 just past the range). Joins with first blend in range: 1 (dissolve 3 f). Hard cuts: 0.
- Shot lengths: 9.43 s, 2.50 s (+ blends).
- Camera never stops except: f185-231 (47 f near-hold) and f353-361 (9 f hold).
- Narration: 42 words in 0-11.9 s ≈ 3.5 words/s; first word at 0.00 s.
- Face events 18 in 9.4 s (1.9/s); face burst f17-21 (5 swaps in 5 f).
- Captions 34; cap height 53 px @1920; baseline 71.6 % H.

## NEW vs master guide
1. **Very long opening take**: shot 1 is 283 f = 9.43 s with 9 camera beats and no join (guide: shots 1.5-8.5 s; 2-4.5 joins per 10 s). In 12 s this range has only 1 join (+1 at f362) ≈ 1.7 joins/10 s. Evidence: frame diff f1-283 has no blend signature; camera trace continuous.
2. **Static aerial hold of 1.57 s** f185-231 (guide rule 7: no static hold > 1.5 s). Ground-band phase correlation 0 px per 4 f across f185-229; total drift ≈6 px @540.
3. **Fast 3-f dissolve as the first join** (f284-286), while guide default is 6-12 f; the second join (f362-369, 8 f) is in the default window.
4. **Sets are clean 3D landscape** (true-3D grass blades, CG asphalt, straight lane paint, glossy cars with specular, hubcap glint f134) with only bark grooves, two-tone leaf cards and posterised clouds as "painted" cues; no ink lines on set edges (0 px) — differs from the guide's "3D boxes with painted/drawn textures" and is closer to our own "clean CG" look, yet the video still has 10 M views.
5. **Head size small in the opening MS**: 19.4 % W at f5 (guide MS 30-39 %); the character is mostly a tiny figure (5-11 % W) in wides — the tree is the hero, not the character.
6. **Saturation lower** by HSV-mean metric (0.23-0.34) than the guide's 0.37-0.66 [uncertain: metric mismatch]; luma/black/white levels within the guide.
7. **Prop-gag transitions inside shots**: the planted sapling turns into a full tree dropped from the sky (f17-24) and the crash wheel becomes the sign's tyre base (f333-353) — in-shot visual punchlines rather than joins.
8. **In-world counter sign with split-flap flip 7→0 in 3 f** (f340-342) carries the "every week" fact — new concrete example for rule 16 (facts as in-world props).
9. **Caption timing slightly earlier than the guide** in places: offsets to −5 f ("But" f275 vs VO f280; "So" f353 vs f358); guide range −3…+4.
10. Character body is a rigid capsule ≈50 % of head width with 12-13 px stick limbs; body tilts as a unit (no curve) — confirms guide "bean/stick" but adds that the torso is narrow (half head width) and does not bend.

## Open [uncertain] items
- x-height of caption font (32-36 px), exact word spacing.
- Cap red hex (sample hit highlight #ffcfc8), van blue hex, flip-card black hex — not cleanly sampled.
- Whether a driver figure is visible in the van f313-320.
- Character contact shadow in f1-24.
- Motion blur on the SUV at impact f103-106.
- Saturation metric vs the guide's.
- rea-video decompose package unavailable → no shot/class agreement.
