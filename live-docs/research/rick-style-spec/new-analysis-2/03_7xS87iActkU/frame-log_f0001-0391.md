# Frame log: 03_7xS87iActkU "Why Perfect Railroads Don't Work" (30,365,777 views), frames 1-391 (0.000-13.000 s)

Analysis only. No footage, characters, lines or music were copied anywhere. Definitions: `definitions_v3_2026-11-20.md`; vocabulary: `VOCABULARY.md`; compared with `rick-master-guide.md` (top block, a-f, m).

## Header
- Video 1080x1920, 30 fps, 1955 f. Range f1-f391 = 391 frames. **All 391 frames viewed** (every-frame sheets, plus single-frame strips through every fast-motion stretch).
- Sheets opened, in order (17 overlap the range, plus 1 after; there is no sheet before f1): sheet_f0001-0024, f0025-0048, f0049-0072, f0073-0096, f0097-0120, f0121-0144, f0145-0168, f0169-0192, f0193-0216, f0217-0240, f0241-0264, f0265-0288, f0289-0312, f0313-0336, f0337-0360, f0361-0384, f0385-0408, f0409-0432.
- Single-frame strips/crops opened (full-res 1080 frames, written under /root/work/zoom/): 03_s050 (f50-65 orbit/stand-up), 03_s104 (f104-119 train pass), 03_s111 (f111-114 at 400 px: smoke pass, no cut), 03_s244 (f244-275 tilt/crane), 03_s274 (f274-281 rim crossing), 03_s293 (f293-304 ghost blur), 03_face01/01b (f1-48 C1 face), 03_face37 (f37-72), 03_face73 (f73-108), 03_saw01/01b (f1-60 hands/sparks), 03_w1a/b/c (f205-252 worker W1), 03_hammer (f224-241 hammer with 100 px grid), 03_c3s/03_c3f (f324-349 tycoon), 03_s2eng/03_s2grp/03_s2faces (f352-391 shot 2), 03_c1_f30, 03_c1_f70, 03_c1_f70_legs, 03_c3_f345, 03_c3_f345_body, 03_s2_f380 (design crops).
- Tools: python cv2/numpy (frame difference, blend fit, caption-band detector, LK+RANSAC similarity tracker = my own "camB" since /root/work/03_7xS87iActkU/camA.csv does not exist, white-fill head measure with radial outline scans, k-means palette, Laplacian/Canny patches). rea-video tiles was available; my own strip script was used instead (same purpose, full-res). /root/work/out/03_7xS87iActkU/VIDEO.md does not exist, so there was no shot timeline to agree or disagree with.
- Camera track file: /root/work/zoom/03_camB_0001-0409.csv (per frame tx, ty in % W, scale, rotation). On fly-through stretches the 2D similarity fit is not a valid model of 3D motion; those scale values are marked [uncertain].

## Shot table
| shot | first f | last f | frames | s | in | out | complete |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 352 (pure to f348; dissolve midpoint w=0.54 at f352) | 352 | 11.73 | video start (spoken from f1) | dissolve f349-f356, 8 f | yes |
| 2 | 353 (pure from f357) | beyond f391 (next auto candidate f402, outside range) | 39 in range | 1.30 in range | dissolve | (outside range) | no |

Join check against /root/work/joins/03_7xS87iActkU.auto.csv:
- f249 (len 20): **rejected**. f244-252 the camera tilts up fast from a top-down view of worker W1 (he slides down and out of frame f249-252), f253-269 it cranes up the far canyon wall to the rim. Wall strata continuous across f252/f253, no blended frame (strip 03_s244).
- f272 (len 16): **rejected**. Camera crests the rim, the rim edge drops out of the bottom f274 (y 62 % H), f275 (67 %), f276 (78 %), gone f277; horizon, mesas and clouds identical in f276 and f277 (strip 03_s274).
- f349 (len 4): **confirmed as a dissolve, length corrected to 8 f**. Blend fit A=f348, B=f357, incoming weight f349 .09, f350 .24, f351 .39, f352 .54, f353 .69, f354 .80, f355 .90, f356 .97 (3-97 % rule: f349-f356 = 8 f).
- Missed by the detector: none. Checked and NOT joins: f112/f113 (diff spike 46.4; the camera clears the locomotive smoke and the stack drops below frame, its shadow bump stays at frame bottom f113-f117; strip 03_s111); f297-f301 and f309-f317 (ghost copies = stepped multi-sample motion blur of a very fast fly-through, not a dissolve).

---

## SHOT 1: f1-f352 (11.73 s). One continuous take, 12 chained camera moves.
Content: crouched young engineer C1 saws gaps into a rail (CU), train in the tunnel behind; camera orbits as he stands; the locomotive passes camera-left, the camera rides up through the smoke and flies along a canyon ledge, out over a bottomless blue gorge to a trestle under construction, orbits worker W1 who drops a hammer into the haze, tilts up and cranes up the far wall, crests the rim, flies at high speed over desert and factories into a domed station and lands on a tycoon (C3) on a gold pile under a banner.

### 0. Shot timing
first f1, last f352 (pure to f348), 352 f = 11.73 s. In: video start. Out: dissolve, first blended f349, last blended f356, 8 f; bridge: colour/area match only (red carpet over the lower ~45 % H dissolves into red canyon strata; lavender banner band into strata). No shape-matched object at the same x,y: tycoon head centre (61 % W, 53 % H at f348) vs nearest incoming head (bearded S2c ~41 % W, 46 % H at f357) [uncertain whether intended].

### 1. Camera and tracking
Speed from camB (% W per frame equivalent, definitions s.5). Speed is >= 0.10 on 347 of 348 frame pairs: **the camera never stops in 11.7 s**. Only f344 is still (0.09); f341-f349 is a near-hold settle (0.09-0.15).

| # | start_f | end_f | type | size | easing (steps at 25/50/75 %) | locked / moving | follows |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 23 | push-in (dolly) | C1 head fill 184 -> 321 px (x1.74); tracker x2.11 | ease-out: move is at speed on f1 (1.35), peak f7-f13 (3.0-5.3), 1.10 at f18, 0.17 at f24 | C1 held in the left third (head centre x 37-41 % W); train headlight locked near centre-right | C1 |
| 2 | 24 | 50 | slow push-in (drift) | head 321 -> 356 px (x1.11) | ease-in-out: 0.35 / 0.64 (peak f40, 0.75) / 0.60 | same framing, train BG drifts right | C1 |
| 3 | 51 | 95 | orbit right around C1 (about 90 deg: from looking down the track to the train, to looking along the cliff ledge), with slight pull-out | scale 0.89, pan 22.8 % W (tracker) | ease-in: 1.97 / 1.45 / 4.30, peak f84 (4.3), hard settle f86-f95 (0.9 -> 0.13) | C1 stays centred (x 45-55 % W) while wall, ground and sky sweep; C1 stands up inside the move | C1 |
| 4 | 96 | 112 | object-follow / rising truck | scale 1.09 | ease-in: 0.13 (f95-96) -> 0.6 (f100) -> 1.84 (f112) | locomotive enters camera-left FG f94 and fills the left half; camera rides forward and up with it, C1 drops out of the frame bottom f106-f108 | locomotive |
| 5 | 113 | 175 | crane up + forward flight over the gorge, with a slow roll of the wall to a diagonal | tracker pan 46.6 % W, tilt 34 % W, scale invalid (3D) [uncertain] | ease-in-out: 2.07 / 2.28 / 0.61 | nothing locked: ledge and wall run to a vanishing point, trestle bridge on the horizon | none |
| 6 | 176 | 198 | push-in toward the trestle construction deck | scale 1.24 | ease-in-out: 0.74 / 0.18 / 0.58 | deck centre-low | deck |
| 7 | 199 | 231 | orbit/arc past the crane toward W1 on a plank, with tilt down | scale 1.38, pan 58 % W | ease-in: 0.78 / 0.92 / 3.27, peak f230 (6.9) | W1 kept 35-55 % W | W1 |
| 8 | 232 | 243 | tilt down to top-down over the plank + pull back | scale 0.71, tilt -20 % W | ease-in-out: 2.01 / 2.85 / 3.39 | plank runs bottom-right to W1 top-centre; hammer falls away into the haze | hammer / W1 |
| 9 | 244 | 268 | fast tilt up (whip-like, no blur smear) to the far wall | tracker lost lock f252-f254 (75+ % W per frame) | ease-out: peak f249-f254, 6.6 -> 3.6 by f265 | W1 exits frame bottom f249-f252 | none |
| 10 | 262 | 277 | crane up the wall and over the rim | rim edge crosses 62 -> 100 % H in f274-f277 | ease-in-out | horizon locked at ~26 % H f269-f300 | none |
| 11 | 278 | 318 | high-speed flight forward over desert, past factories, into the station | tracker scale per f 1.02 (f278) -> 1.23 (f309) | ease-in: 4.38 / 8.33 / 3.89, peak f309 | horizon locked ~26 % H; ghost motion blur f297-f301, f309-f317 | none |
| 12 | 319 | 347 | decelerating push-in onto C3 and the gold pile | scale x2.05 | ease-out: 3.20 / 2.02 / 0.72; settles 0.09-0.14 f341-f349 | banner and C3 centred | C3 |

Fixed-camera holds: none (definitions s.5). Near-hold f341-f349 on C3 (speed 0.09-0.15, micro push x1.011 over f341-f348).
Hold vs moving frames: 1 still / 351 moving.
Parallax: 3 depth layers in most beats (FG character/train/plank, MG ledge/wall, BG sky/clouds/far mesas). FG:BG ratio could not be measured reliably: during the orbit (move 3) the "wall top" region moved 5-37 % W per 4 f against ground 0.2-2.6 % W per 4 f, but the wall carries moving sun patches and the tracker mixes layers. parallax_ratio = null [uncertain].
Lens: wide, about 24-28 mm feel (strong convergence of rails f1-f50, ledge f113-f175) [estimate]. Camera height: about crouching-head height at the start (rails converge from the bottom-left corner), aerial from f113. DOF: f1-f50 the far train/tunnel is soft, C1 sharp; f320-f335 the FG red carpet edge is blurred. Haze: deep blue atmospheric fog fills the gorge (f113-f260); the canyon floor is never shown.

### 2. Character design sheets (first seen in this shot)
**C1 young engineer** (measure frame f70, full body, standing; face metrics f30 crop x0-800 y300-1200; body crop x350-850 y1050-1560).
- H (head fill width) = 234 px at f70 (21.7 % W); 313 px at f30 (29 % W); 356 px at f50 (33 % W).
- Head: round, white fill #fcf7f5. Top hidden by the cap, so head aspect not measurable (visible fill below the cap 0.73 H) [uncertain].
- Outline #3c2833 (dark plum-brown), **variable weight**: at f70 left side 6 px (2.6 % H), right side 17 px, chin 18 px (7.3-7.7 % H); radial scan 3-8 px over angles 135-210 deg, 16-20 px over 0-60 deg. At f30 13-26 px on the thick side.
- Hair: brown side tuft (hair hex sampled #ac9b86 is a light pixel [uncertain]) at the back of the head under the cap.
- Cap: railroad cap with blue/white vertical stripes (#536491 / #dee7f9), a navy brim and a top button.
- Eyes: half-lid smug lines with dark pupils. Each eye about 40 x 14 px at f30 (13 % H wide, 4.5 % H tall); centre-to-centre 82 px = 26 % H; eye centre about 52 % of the visible fill height above the chin.
- Brows: one thick raised stroke (about 8 px). No nose, no ears, no neck. Mouth: smirk curve about 11 % H; other mouths seen are o (whistle), toothy grin, gritted teeth.
- Torso: rounded bean vest, height from chin to shorts hem 918 -> 1140 = 0.95 H, width 0.68 H. Teal vest #298a79 with a pocket, dashed stitch lines, two buttons, dark suspenders #3d2c31 with brass buckles, red polka-dot bandana #b8243b. Shorts dark #3c292d, rounded bottom.
- Arms: one dark line, about 13 px (5.6 % H), curved noodle with a soft elbow. Hands on hips at f70, elbow about 120 deg. Hands: dark round mittens about 30 px (13 % H). No fingers.
- Legs: curved noodles, about 14 px (6 % H), hem to sole about 1140 -> 1490 = **1.50 H**. Feet hidden behind the rail [n/a].
- Total height: fill top about 735 to sole 1490 = **3.2 H** (cap not counted).
- Shading: flat fills, no cel band or gradient on the body. Contact shadow on the ground (dark cast shadow f1-f56). Takes the red-wall tint at the edges [uncertain]. Flat card that faces the camera and is redrawn mirrored when the camera orbits past 90 deg (f80).
- Costume cue: striped engineer cap + bandana.

**W1 old worker** (f185-f252; tiny, H not measurable): brown bowler hat with a wide brim, grey beard whose top edge reads as a wavy line, red plaid shirt #49262a/red with suspenders. Same design as S2c in shot 2 (bowler, plaid, beard). Plaid is a textured costume.

**Crowd**: 5-6 tiny workers on the trestle deck f185-f215 (about 2-3 % W heads), static or barely moving [uncertain].

**C3 tycoon** (measure f345; crops x150-1000 y150-1500 and x300-1000 y1050-1920).
- H = 263 px (24.4 % W). Fill #fcf7f7. Head top hidden by the top hat.
- Outline #3b2934: 3-7 px upper-left, about 10 px at the sides, 15-18 px lower-right (1.1-6.8 % H).
- Black top hat with a gold band, gold-trimmed brim, grey side hair. Face: wink and grin (see the face log).
- Torso: black frock coat (#2c2836) as a rounded bean, chin 1172 to hem 1440 = 1.03 H, width 0.86 H. Red-white-blue sash, red bow tie, gold buttons and watch chain.
- Arms: thin curved noodles about 10 px (3.8 % H). Hands are small dark balls about 22 px (8.4 % H) with a light rim.
- Legs: long thin noodles about 14 px, 1440 -> 1820 = 1.44 H. Tiny feet that turn outward, about 0.10 H. Total height about 2.46 H from chin to sole, plus a head of about 1 H, so about 3.4 H [uncertain].
- Pose: arms spread and presenting.

### 3. Action table (shot 1)
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| C1 | other (sawing) | 1 | 27 | 0 | 27 | 0 | 0 | tween [uncertain] | crouched, knees deep (bent under the body); hacksaw on the rail; strokes could not be timed from the hands (small motion, camera push); 2 spark bursts f4-8, f17-27 |
| C1 | stand-up | 57 | 63 | 0 | 6 | 0 | 0 | snap/short tween | crouch -> upright, hands on hips (elbow about 120 deg); happens inside orbit move 3, so pose-only timing is +/-2 f [uncertain] |
| C1 | turn | 80 | 80 | 0 | 1 | 0 | 0 | snap | drawing mirrored (hair jumps to the right side, body to 3/4 back) in 1 f while the camera passes 90 deg of orbit |
| C1 | recoil | 94 | 108 | 0 | 3 | 0 | 0 | snap | face snaps f94-95; the cap tips back f97-f101 (secondary, lag 3 f after the face swap) and returns f102; exits frame f106-108 |
| W1 | other (lean, peer down) | 213 | 219 | 0 | 7 | 0 | 0 | tween | torso tilt about 30 deg forward [uncertain]; small figure |
| W1 | drop | 224 | 226 | 0 | 2 | 0 | 0 | snap | the hammer leaves the hand f225 |
| C3 | none (hold) | 324 | 352 | | | | | none | arms spread; only the face changes |
Holds (6+ f, body unchanged): C1 f28-f56 (face swaps f40, f42, f50, f52; saw-hand micro motion [uncertain]); C1 f64-f93 (face swaps f63/65; body redrawn at f80 = turn); W1 f205-f212; W1 f226-f235 (face only); W1 f236-f249; C3 f324-f352 (4 face swaps). Locomotion: none in range.

### 4. Face log (shot 1)
C1: f1 focused with an "o" whistle mouth; f16 eyes closed + whistle; f19 ^^ happy + whistle; f24 flat eyes; f25 smug smirk; f40-41 eyes-closed smile (2 f); f42 sly toothy grin; f50-51 eyes-closed grin (2 f); f52 smug; f63-64 eyes-closed smirk (2 f); f65 smug (held 28 f to f92); f93 open smile; f94 wide eyes + "o"; f95-f108 >< squeeze + gritted teeth. That is 13 swaps in 108 f = 3.6 swaps/s; holds between swaps 1-28 f (median 3 f).
W1: f216 looks down (eyes under the brim); f223 nervous wavy line [uncertain].
C3: f319 big toothy grin; f337 wink + grin; f341 laugh with both eyes closed (2 f); f343 wink + grin; f344 wink + closed smirk.
Blinks: the 2-frame eyes-closed swaps f40, f50, f63 act as blinks inside expressions.
Lip-sync: none (no quoted line in the range; the "o" whistle mouth stays static f1-f23).

### 5. Asset physics (shot 1)
| object | class | start | end | easing | notes |
|---|---|---|---|---|---|
| steam locomotive | drive/ride | 1 | 112 | ease-in (accelerating apparent size) | f1-f56 in the tunnel BG with its headlight on (headlight glow with bloom), slowly growing; passes camera-left f94-f112 at close range; number plate "7" |
| black smoke column | stream/flow | 1 | 112 | linear | soft volumetric black column above the stack; a violet-lit puff rises f37-f46 (on ones); dense black smoke f108-f112 |
| sparks + glints | particle burst | 4-8, 17-27 | | snap | flat 2D white 4-point stars with bloom plus thin orange streaks, on ones, no motion blur |
| C1 cap | cloth flap (rigid tip) | 97 | 102 | snap | tips back about 30 deg and returns |
| crane boom + hanging beam | swing | 190 | 220 | [uncertain] | camera arc dominates; cannot separate |
| hammer | fall | 225 | 240 | screen-decelerating | screen y (px @1080): f224 1150, f225 1200, f226 1262, f227 1325, f228 1437, f229 1512, f230 1592, f231 1650, f232 1692, f233 1717, f234 1730. It decelerates on screen because it recedes into depth and the camera tilts with it, so **gravity cannot be fitted from screen y** [uncertain]. Rotation about -45 deg over f225-f229 (about 11 deg/f), then flat; shrinks into the haze; no bounce, no impact shown |
| red fleck | fall | 231 | 241 | linear | tiny red chip falls beside the hammer [uncertain identity] |
| factory chimney smoke | float/bob | 290 | 300 | | grey puffs |
| fly-through blur | (camera FX) | 297 | 317 | | stepped multi-sample ghost blur (3-6 translucent copies) on near buildings and railcars |
Scale pops: none.

### 6. Graphic style (shot 1)
- Set: true 3D (the camera flies through; real occlusion, cast shadows, perspective). Canyon walls are sculpted strata with painted bands (orange #e57738, red #ce361b, maroon #5e1922). Painted marks: dark wavy crack lines about 4-6 px on the near wall (f30 crop), thin white streak marks on the shaded red wall.
- Set-edge lines: none as ink hulls; only painted crack strokes. Rails, sleepers and the trestle have no outline.
- Surface detail (Laplacian variance, median of 9 grid patches): f30 176, f90 271, f150 1152 (strata); flat areas f70 3, f200 16, f230 20, f290 1 (motion blur), f345 2221 (banner/station). Canny share 0-8.6 %.
- Grade (mean luma / sat / p2 / p98): f30 0.29/0.49/0.076/0.96; f70 0.37/0.66/0.098/0.75; f90 0.47/0.47/0.112/0.80; f150 0.42/0.60/0.155/0.74; f230 0.29/0.64/0.132/0.64; f290 0.66/0.41/0.390/0.81; f345 0.29/0.59/0.059/0.92.
- Palette (k-means, 5 hex): hook f30 #2e1f38 #681a30 #85575d #a49094 #ece9ee; gorge f150 #4875c8 #1e359b #88ade1 #4b3a74 #b84d73; station f345 #2b1a2f #6a5a84 #c9ab29 #c3052f #bac5df.
- Lighting: warm low sun, with hard sun patches and cast shadows on the wall f62-f80. Headlight bloom on the locomotive. The station has a glass-dome skylight. Strong blue volumetric haze in the gorge.
- DOF: f1-f50 BG soft and C1 sharp; f320-f335 FG carpet blurred.
- Layers: FG/MG/BG in every beat. Props: dense. Desert with mesas, factories, railyards with many railcars, a domed station with a clock tower, an American flag, a gold-bar pile, about 6 "$" money bags labelled "U.S. GOLD", treasure chests, a red carpet riser.
- In-world lettering: banner "FIRST LINE IN" (heavy navy slab serif, all caps) / "GETS IT ALL!" (red Tuscan/western spur serif) on a lavender banner with a red and blue stripe border and star ornaments; carved dark serif caps "...SA UNION T..." above (station name); the same banner repeated small in the far hall; "$" and "U.S. GOLD" on the bags; "7" on the locomotive.
- FX: flat 2D star glints with bloom. Gloss/specular on the rails, locomotive boiler (orange rim band highlights) and gold bars. Vignette: none obvious.

### 7. Captions / text (shot 1 + shot 2, all in range)
Heavy rounded sans, white with a black outline and shadow; cap height 1323-1376 px = **54 px**; baseline y 1376 = **71.7 % H**; centred (x centre 49.8-50.0 % W). Every change is a **hard swap** on one frame (no pop or scale). The caption sits above the dissolve f349-f356 at full opacity ("He's" spans the join).
| on | off | dwell f | text | VO word start (f) | offset f |
|---|---|---|---|---|---|
| 1 | 14 | 14 | He sawed | He 3.4 | -2.4 |
| 15 | 27 | 13 | gaps | 20.2 | -5.2 |
| 28 | 36 | 9 | into a | 29.8 | -1.8 |
| 37 | 54 | 18 | railroad | 44.2 | -7.2 |
| 55 | 84 | 30 | every 39 | 61.0 | -6.0 |
| 85 | 98 | 14 | feet. | ft. 87.4 | -2.4 |
| 99 | 101 | 3 | You | 101.8 | -2.8 |
| 102 | 109 | 8 | see, | 106.6 | -4.6 |
| 110 | 117 | 8 | two | 116.2 | -6.2 |
| 118 | 132 | 15 | companies | 123.4 | -5.4 |
| 133 | 136 | 4 | are | 135.4 | -2.4 |
| 137 | 152 | 16 | racing | 142.6 | -5.6 |
| 153 | 154 | 2 | to | 152.2 | +0.8 |
| 155 | 161 | 7 | build | 159.4 | -4.4 |
| 162 | 162 | 1 | a | 164.2 | -2.2 |
| 163 | 178 | 16 | railroad | 169.0 | -6.0 |
| 179 | 185 | 7 | along | 181.0 | -2.0 |
| 186 | 199 | 14 | a canyon | 188.2 | -2.2 |
| 200 | 222 | 23 | so deep | 207.4 | -7.4 |
| 223 | 225 | 3 | you | 226.6 | -3.6 |
| 226 | 234 | 9 | can't | 233.8 | -7.8 |
| 235 | 243 | 9 | see the | 238.6 | -3.6 |
| 244 | 254 | 11 | bottom. | 248.2 | -4.2 |
| 255 | 259 | 5 | And | 260.2 | -5.2 |
| 260 | 269 | 10 | whoever | 262.6 | -2.6 |
| 270 | 281 | 12 | finishes | 274.6 | -4.6 |
| 282 | 294 | 13 | first | 286.6 | -4.6 |
| 295 | 302 | 8 | gets | 298.6 | -3.6 |
| 303 | 306 | 4 | the | 308.2 | -5.2 |
| 307 | 315 | 9 | whole | 315.4 | -8.4 |
| 316 | 330 | 15 | country's | 322.6 | -6.6 |
| 331 | 347 | 17 | business. | 337.0 | -6.0 |
| 348 | 354 | 7 | He's | 351.4 | -3.4 |
| 355 | 370 | 16 | the youngest | 358.6 | -3.6 |
| 371 | 381 | 11 | engineer | 375.4 | -4.4 |
| 382 | 400 | 19 | on the job. | 385.0 | -3.0 |
36 events. Dwell 1-30 f, mean 10.9, median 10 (35 complete events). On-offset to the transcript word start: median **-4.4 f**, mean -4.3, range -8.4 to +0.8 (the caption leads). The word times are ASR estimates and may run late, so the true lead is [uncertain]. No gaps between captions. Caption text differs from the transcript: "He sawed" (transcript "He saw") and "feet." (transcript "ft."). Other text: the in-world banner f312-f352 (about 40 f; it fills the top third f331-f352).

### 8. Picture events for sound [picture only]
f1 hacksaw on rail (continuous); f4, f17 spark bursts; f37 smoke puff; f57 orbit + stand-up swish; f81-85 fast orbit swing; f94 startle; f97 locomotive passes camera close (rumble, steam, cap blows back); f112 burst through the smoke into open air; f199 construction site; f224 hammer slips; f226 hammer falls into the haze (no impact); f248 fast tilt up; f273 rim crest (wind opens); f297 factory pass at speed; f309 peak speed into the station, arrival f318; f320 station interior (ambience change); f337 tycoon wink; f349 dissolve to the canyon.

### 9. Visual-change log (shot 1)
Camera: 12 move starts/changes (f1, 24, 51, 96, 113, 176, 199, 232, 244, 262, 278, 319). Character pose: 5 (f1 saw, f57 stand-up, f80 turn, f94 recoil, f213 lean, f224 drop; W1 hold changes not counted). Face swaps: 13 (C1) + 2 (W1) + 5 (C3) = 20. Prop/FX: 8 (sparks x2, smoke puff, train pass, cap, hammer, fleck, factory smoke). Text: 33 caption swaps + banner. Longest run where only the caption changes: **none of 6+ f**. The camera moves on every frame pair but f344; the best is f344-f348 (5 f: camera 0.09-0.14, C3 face held).

### Vocabulary groups, shot 1 (one line each)
T: as section 7 (in-world: slab serif + Tuscan western serif banner, carved serif caps). LM: hard swap, 0 f entry/exit, no easing, leads the VO by about 4 f, centred 50 % / 71.7 %. C: warm red-maroon hook to saturated blue/orange gorge to high-key desert (luma 0.66) to purple/gold/red station; complementary blue vs orange. S: round heads, bean torsos, noodle limbs, variable-weight outline 3-20 px; set without ink hulls. CL: subject on the left third (f1-50), then centred; leading lines from the rails, ledge and trestle; caption band kept clear except over C1's body f37-54. DL: low warm sun, headlight bloom, blue volumetric haze, DOF on the FG/BG ends, stepped motion blur. CM: 12 chained moves, wide lens, push, orbit, object-follow, crane, tilt, flight; nothing handheld. MD: pose holds with snaps, 2-frame closed-eye swaps, cap secondary lag 3 f, no squash/stretch on characters. CH: see the sheets; head 17-33 % W. IA: 3D sets, painted strata, in-world banner and props. AV: see section 8. EXTRA: the camera passes through smoke without a cut; a 2D card is redrawn mirrored during an orbit.

---

## SHOT 2: f353-f391 in range (continues past the range)
### 0. Shot timing
first f353 (pure from f357), last frame beyond the range. In: dissolve f349-f356 (8 f). Out: outside the range (auto candidate f402).
### 1. Camera
| start | end | type | size | easing | locked/moving |
|---|---|---|---|---|---|
| 353 | 391+ | slow orbit/truck left around the seated group | BG (canyon wall, top 400 px of the 540 frame) +3.2 % W f357-362, +5.7 f362-375, +5.9 f375-391 = +11.9 % W f362-391, scale 1.013 | ease-out from the dissolve (0.43-0.56 at f355-358), then roughly linear 0.15-0.25 (CV 0.40) | **characters stay locked in frame** (C1 head centre about x 915 at f362 and f391) while the canyon slides behind them |
Hold frames: 2 still (f387, f390) / 37 moving. Layers: 3 (FG bench + characters, MG canyon wall with strata, BG sky). Parallax: the FG is locked and only the BG moves, so it is an orbit around the subject; ratio not defined (null). Lens: normal-wide. Camera height: level with the bench, which hangs over the gorge (blue haze below).
### 2. Characters
C1: same as shot 1 (H 182 px = 16.9 % W at f380; outline 4-6 px right, 13-20 px left: the thick side follows the drawing, now mirrored). S2c = W1 (bearded, bowler #83685b, beard #ccc7c4 with stipple texture, plaid shirt, holds a sandwich). S2a new: brown cowboy hat #896641, grey hair, brown jacket #803726, partly off frame-left. S2b new: dark flat cap #625e56, olive shirt #818f44 with a breast pocket, buttons and belt; hand at the mouth (holds a small stick/cigarette) [uncertain]. H = 144 px (13.3 % W), outline 5-16 px. All seated on a wooden beam (#94664f) with legs dangling as long noodles; tin cups on the beam.
### 3. Actions
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| C1 | reach/grab (hand to back of head) | 370 | 372 | 0 | 2 | 0 | 0 | snap | lands on the smug face swap f370; elbow about 60 deg [uncertain] |
| C1 | talk-gesture (arm off head, out, down) | 382 | 386 | 0 | 4 | 0 | 0 | tween | |
| S2c | lift (sandwich to mouth) | 381 | 383 | 0 | 2 | 0 | 0 | snap | bite held f383-388, lowering from f389 |
Holds: C1 f353-369, f373-381, f386-391; S2c f353-380; S2a f353-391; S2b f353-391 (face only).
### 4. Face log
C1: f353 dot-eye toothy grin; f360-361 blink (2 f); f362 OO goggle eyes + grin (8 f); f370 smug brow-raise grin (16 f); f386 dot-eye grin. S2c: ^^ throughout, eating face f382. S2a: sleepy half-lids throughout. S2b: side-eye; mouth swaps around f361-364 [uncertain]. Lip-sync: none.
### 5. Assets
Sandwich (prop in hand) f381-391, snap lift. A bird silhouette in the sky top-centre at f380 [uncertain motion]. Clouds static.
### 6. Graphic style
True 3D canyon wall in very saturated stratified bands (#a62448 #c27267 #4681d3 #322875 #c8cce1 at f375); luma 0.39, sat 0.63, p2 0.129, p98 0.90; Laplacian 970, Canny 13.2 % (dense painted strata). Wall fades to magenta/violet haze at the far end; the gorge fills with blue haze. No set ink lines. Sunny key from the upper left.
### 7. Captions
"the youngest" 355-370, "engineer" 371-381, "on the job." 382-400 (see the table above).
### 8. Picture events
f349-356 ambience change (station -> canyon wind); f362 OO eyes pop; f370 head scratch; f382 sandwich bite.
### 9. Visual-change log
Camera: 1. Pose: 3. Face: 4 (C1) + 1 (S2c) = 5. Prop: 1. Text: 3. Longest run where only the caption changes: none (camera drift continues).
Vocabulary: same as shot 1 for T, LM, S, CH, IA. C: red/magenta strata vs blue sky. CL: group as a line of 4 heads across 40 % H, C1 isolated at the right. DL: haze gradient. CM: slow orbit with the subject locked. MD: snap gestures on face swaps.

---

## Counts summary (f1-f391)
Shots 2 (1 complete). Joins 1 (dissolve, 8 f). Camera moves 13. Characters 5 (C1, W1 = S2c, C3, S2a, S2b) plus 1 tiny crowd. Actions 9. Holds 12. Face swaps 25 logged. Lip-sync 0. Assets 9. Caption events 36. Picture/sound events 22.

## NEW or DIFFERENT vs the master guide
1. **Hook = one 352-frame (11.7 s) take with 12 chained, eased camera moves** (push, orbit, follow, crane, tilt, flight, landing push). Guide a5 says shots are 1.5-8.5 s; this one is 11.7 s and carries 8 story beats with no join. The "takes, not cuts" idea is pushed to the extreme. Evidence: diff and blend checks f1-f348; auto joins f249 and f272 rejected.
2. **The camera never holds**: 347 of 348 frame pairs move at >= 0.10 % W/f; the only near-hold (5 f) is the landing on C3, f344-f348. That is stricter than guide a7 ("no static hold > 1.5 s").
3. **Stepped multi-sample motion blur** (3-6 ghost copies) on the high-speed flight, f297-f301 and f309-f317. The guide says "no zoom-blur"; this is render motion blur on camera moves of 4-11 % W/f, not a transition.
4. **Character orbit = mirrored redraw**: C1's drawing flips sides (hair moves left -> right) in 1 f at f80 while the camera orbits about 90 deg. The 2D card is swapped for a new view, not rotated.
5. **Outline weight is not monoline**: on the same head the stroke is thin on one side (3-6 px) and thick on the other (13-20 px), about 3x. Evidence: C1 f70 6 vs 17-18 px, C3 f345 3-7 vs 15-18 px, S2 C1 f380 4-6 vs 13-20 px. It contradicts guide c "monoline, no taper" and supports the weak m.6 note "thicker on the shaded side".
6. **Long legs confirmed**: C1 legs 1.50 H, total 3.2 H; C3 legs 1.44 H. Torsos 0.95 / 1.03 H. Upper end of m.2 (legs 0.9-1.5 H).
7. **Captions lead the VO by a median 4.4 f** (range -8.4 to +0.8, n = 36) against the transcript word times, vs guide a12 "0-3 f before" [uncertain: ASR timing]. Dwell 1-30 f (mean 10.9), close to the guide's 9.4-12.4 mean. A 1-frame caption "a" at f162.
8. **Dissolve curve matches the guide exactly**: .09 .24 .39 .54 .69 .80 .90 .97 (8 f), at a phrase onset ("He's", f348).
9. **A depth gag with no bottom**: the gorge floor is replaced by saturated blue volumetric haze (luma 0.29-0.42); a dropped hammer shrinks into it with no impact shown (f225-f240).
10. **High-key flight beat**: f290 luma 0.66, p2 0.39 (blacks lifted far above the guide's 0.05-0.19), sat 0.41. It sits next to a hook at luma 0.29.
11. **The facts are carried by an in-world banner** ("FIRST LINE IN / GETS IT ALL!") in two period typefaces, a navy slab serif over a red Tuscan, during "whole country's business" f307-f347. This confirms guide a16 / d (in-world text).
12. Camera-through-smoke pass (f112/f113, diff spike 46) is **not a hidden cut**: the stack's shadow stays at the frame bottom.
13. Flat 2D star glints with bloom + orange spark streaks for the sawing (f4-f27), an FX type not listed in m.5.

## CLONE SPEC (most codable parameters from this range)
1. hook_take_length = 352 f (11.7 s), one take, 12 moves | shot 1.
2. camera_moving_share = 0.997 (347/348 frame pairs >= 0.10 % W/f) | camB.
3. move_length = 12-63 f, median about 23 f (12 moves) | shot 1 table.
4. opening_push = head 184 -> 321 px in 23 f (x1.74), ease-out, already moving on f1 | head fill f1, f23.
5. landing_push = x2.05 over f319-f347, ease-out, settles at 0.09-0.15 % W/f for 8 f before the join | camB.
6. orbit_with_subject_locked: BG slides 0.4 % W/f (11.9 % W over 29 f), subject fixed | shot 2 f362-391.
7. flight_peak_speed = about 11 % W/f-equiv with 3-6-copy stepped motion blur | f309.
8. dissolve = 8 f, weights .09 .24 .39 .54 .69 .80 .90 .97, placed on a phrase onset | f349-356.
9. caption: cap 54 px, baseline 1376 px (71.7 % H), centre 50 % W, hard swap, dwell mean 10.9 f (1-30), leads the VO about 4 f [uncertain] | 36 events.
10. head_fill_width = 17-33 % W for the main character (CU 29-33 %, MS 21.7 %, group 13-17 %) | f30, f50, f70, f380.
11. outline = 3-6 px thin side, 13-20 px thick side, colour #3b2934-#3c2833 | f70, f345, f380.
12. torso_height = 0.95-1.03 H; torso_width = 0.68-0.86 H; leg_length = 1.44-1.50 H; total = 3.2 H | f70, f345.
13. limb thickness = arms 10-13 px (3.8-5.6 % H), legs 14 px (5.3-6 % H), curved noodles, no fingers | f70, f345.
14. hands = dark round mittens 8.4-13 % H | f70, f345.
15. face_swap_rate = 3.6 swaps/s in the hook (13 in 108 f); 2-frame closed-eye swaps as blinks; snapped gestures land on a face swap (f370) | C1.
16. body_holds = 17-30 f while the face swaps (C1 f28-56, f64-93; C3 f324-352, 29 f with 4 swaps) | holds.
17. secondary_lag = cap reacts 3 f after the face swap, 5 f out-and-back | f94-f102.
18. gorge_haze = saturated blue (#13258e-#2d4aae) filling depth; grade luma 0.29-0.66 across beats in one take | f150, f230, f290.

## Open [uncertain] items
- Saw stroke timing f1-f27 (hand motion too small against the push).
- Exact C1 stand-up frames (inside the orbit), W1 lean angle, C1 elbow at f370.
- Scale values on the 3D flight moves (5, 9-11): the 2D similarity fit is invalid; types are eye-based.
- Parallax FG:BG ratio for both shots (not measurable reliably).
- Caption-to-VO offset depends on the ASR word times.
- Bridge object of the f349 dissolve (colour/area only?).
- S2b face swaps; S2a/S2b exact costume hex (sampled pixels may include background); the bird motion in shot 2.
- Head aspect for every character (tops hidden by hats/caps).
- Identity W1 = S2c inferred from the bowler, plaid, suspenders and beard edge, not from a clear face view.
