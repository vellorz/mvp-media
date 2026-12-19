# Frame log v3: 10_GM9UKnZ6JFw ("What the Grave Bell Really Meant", 13,909,050 views), frames 1-357

- Video folder: the assignment named 10_4iZqBgDlwVw. `ls /root/work/ | grep ^10_` returned **10_GM9UKnZ6JFw**, which has 1785 frames (it matches the stated NF and title), so 10_GM9UKnZ6JFw is used throughout.
- Range 1-357 (t = 0.000-11.867 s). **All 357 frames were viewed** on every-frame sheets, and fast passages were also checked on single frames or strips.
- Sheets opened, in order: sheet_f0001-0024, 0025-0048, 0049-0072, 0073-0096, 0097-0120, 0121-0144, 0145-0168, 0169-0192, 0193-0216, 0217-0240, 0241-0264, 0265-0288, 0289-0312, 0313-0336, 0337-0360, plus 0361-0384 as context after the range. There is no sheet before frame 1.
- Single-frame montages and crops (scratch, /root/work/zoom/10_f0001_*):
  - f1-12 full frames; f1-8 arm region at 1080; f9-32 and f30-77 for A's face; f104-141 pull-out; f142-241 C's face (every frame); f205-228 C's arm; f212-247 bell in shot 2; f216-229 D's cap; f242-298 push-in faces; f296-311 ghost region of join 2; f338-357 bell and snow in shot 3.
  - Full-res crops f1, f145 and f290 (character sheets).
  - rea-video tiles at 3.0-3.5 s and 9.8-10.35 s.
- Tools:
  - python PIL/cv2: flood-fill head widths, pixel run scans for widths and hex values, Laplacian sharpness, colour-mask centroids (bell, string, cap).
  - Blend fit X = (1-w)A + wB on 135x240 frames with the caption band masked.
  - camA.csv with the definitions s5 rule: med3 smoothing, speed threshold 0.05, ease template fit.
  - A caption-band white-mask IoU detector for caption swaps.
- /root/work/out/10_GM9UKnZ6JFw/VIDEO.md does **not exist**, so the shot-boundary comparison with it was skipped.
- The older frame log under ../frame-logs/ was not read.

## Shot table
| shot | first f | last f | dur f / s | in | out | content |
|---|---|---|---|---|---|---|
| 1 | 1 | 94 | 94 / 3.13 | video start (picture and VO from f1) | match dissolve, blend f95-104 (10 f) | Sunset graveyard. Gravedigger B beside the grave, man A standing in the open coffin. The camera dives into the grave (5.2x), then rises up the bell string to the bell. |
| 2 | 105 | 298 | 194 / 6.47 | match dissolve | match dissolve, blend f299-309 (11 f) | Cutaway cross-section diagram (grass, soil layers, coffin) with a row of bell posts and a window. Neighbour D watches from the window. C wakes and rings the bell. The camera pushes in on the finger knot. |
| 3 | 310 | 357+ (continues to the join auto-listed at 389) | 48+ in range | match dissolve | n/a (out of range) | Snowy night graveyard. Crane up the "S. HOLT 1849-1894" post to the bell. The bell swings and snow slides off its roof. |

Joins in range: 2. Both are auto candidates, confirmed by eye and by blend fit, with corrected frames. No joins were missed. In particular, f72/73 (tracker spike ty 7.7 %W) and f128/129 (spike) are tracker noise, not cuts: the sheets show continuous motion.

---
## Shot 1 (f1-94)

### 0. Shot timing
- f1-94 = 94 f, 3.13 s. In: first frame of the video. A is already on screen and the VO "They" starts at 0.00 s.
- Out: **match dissolve**. Blend fit against A = f93 and B = f105, incoming weight per frame:
  - f94 0.019, f95 0.056, f96 0.12, f97 0.21, f98 0.29, f99 0.40, f100 0.52, f101 0.63, f102 0.76, f103 0.83, f104 0.94.
  - By the 3-97 % rule: first blended frame f95, last f104, **10 f**.
- Bridge: the bell post and the red-white string stay at the same screen spot (string median x 20.6 %W at f93 vs 19.1 %W at f105). The bell sits at the same place, as seen on the sheets at f91 and f105.
- The outgoing camera has eased almost to a stop at the blend (speed 0.25 at f93). The incoming camera creeps at about 0.1 %W/f.

### 1. Camera and tracking
| start_f | end_f | type | size | easing (step speeds %W/f at 10/50/90 %) | follows |
|---|---|---|---|---|---|
| 2 | 47 | compound: push-in + crane/tilt down = dive into the grave, ending top-down on the coffin | scale 5.21x, pan 12.5 %W, tilt -54.2 %W | ease-in-out (template err 0.064; 0.83 / 4.40 / 0.68; peak f21) | A in the coffin (A held near the centre, about 40-50 %H, from f16 on) |
| 48 | 93 | compound: tilt-up/crane-up with pull-out (object-follow) | scale 0.71x, pan -17.5 %W, tilt 168.4 %W | ease-in-out (err 0.032; 1.72 / 4.53 / 2.13; peak f74) | the string, from A's hand up the grave wall and post to the bell; the string is held at about 20-50 %W, no lag visible |

- Per definition s5 these two moves are one moving run (f2-93): speed never falls below 0.05, and the minimum is 0.265 %W/f at f47. By eye it is two moves with a direction reversal: scale stops growing and ty flips sign at f47/48.
- Hold frames: 1 (f1, no estimate). Moving frames: 93. There is no fixed-camera hold.
- Locked in frame: A during the dive (f16-47); the string during the rise. Everything else moves.
- Parallax: 3 layers by eye (characters and grave FG, house and fence MG, treeline and sky BG; DOF blur on the house at f1-8). The ratio was not measured: the camera move is mainly scale and crane, not a pan, so section 6 does not apply.
- Lens: wide (about 24-28 mm feel) at f1, with strong perspective on the grave walls at f20-30. Camera height starts at eye level and goes overhead (top-down) at f30-47.
- DOF: the BG house is soft at f1-8 while the characters are sharp.
- Haze: none. The sky gradient runs violet to pink.

### 2. Character design: see the sheets below (A and B first seen f1).

### 3. Action table
| char | class | start | end | ant | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| B | other (withdraw arm from A's shoulder) | 4 | 8 | 0 | 4 | 0 | 0 | snap | arm only (noodle, no elbow); torso, head and legs rigid | f3->f4 retract to mid (1 f), hold f4-6, f6->f7 lowered, f8 arm hidden at side. No squash, no smear. The cigarette stays rigid. |

- Holds:
  - A f1-62: body unchanged while the camera moves. The face swaps at f34; A is mostly out of view after f62.
  - B f8-17, until the camera carries him out of frame right (about f18).
- Locomotion: none.

### 4. Face log
- A, smug half-lid eyes under a ginger handlebar mustache, f1-33.
- A, **wink** (one eye open, the other half-lid) at f34, held to about f62.
- A, half-lid smug again by f67. The swap falls in f63-66 behind the caption and the frame edge [uncertain].
- B, deadpan half-lid with a cigarette, f1-17. No swap.
- Blinks: none. Lip-sync: none.

### 5. Asset physics
- Bell string: static. It is the camera's tracking target, not a moving asset.
- Bell (day): at rest.
- Smoke: no smoke from the cigarette.

### 6. Graphic style
- Set construction: true 3D. The grave is a 3D box with perspective walls; the dirt mound is low-poly faceted (visible facets f1-24); the coffin is a 3D box with a separate lid card.
- Set edge lines: the coffin rim has a dark plum outline of **27-30 px** at the close-up scale (f40 row 1500: 384-410 and 517-546, #2c1422). The grave rim has a thin dark line.
- Painted detail:
  - Soil walls are speckled with pebbles (ovals about 10-25 px) and painted root strokes.
  - The grass is a blade texture of painted leaf marks.
  - Grid-patch Laplacian at f47 (patches not screened for props): 19-3478; set-wall patches 950-1011, Canny 6-7 %.
- Palette: #ffe5b8 (head), #df5413 (hair/soil orange), #2c1823 (suit), #c19d61 to #cc9725 (gold grass), violet sky #9b6b6b to #b06fd0. Grade at f47: luma 0.437, sat 0.573, p2 0.098, p98 0.898.
- Lighting: low warm sunset key from the left, soft shadows inside the grave, no hard cast shadows seen.
- FX, gloss and vignette: no FX; soft gloss on the suit; no vignette.
- In-world lettering: a small post plaque "S. HOLT 1849-1894" in serif (f77-91).

### 7. Captions
See the caption table at the end; events f2-91 belong to this shot.

### 8. Picture events
- f2 dive whoosh. f4 shoulder release. f48 rise whoosh. f95 dissolve and ambience change. All [picture only].

### 9. Visual-change log
- Camera start f2; camera change f48.
- Pose change f4 and f7.
- Face swaps f34 and about f64.
- Caption swaps: 10.
- Longest run with only the caption changing: none. The camera moves on every frame from f2 to f93.

Vocabulary, shot 1:
- **T/LM**: see Captions.
- **C**: warm sunset palette, complementary violet sky against gold ground.
- **S**: round heads, monoline 6-10 px outlines, noodle arms.
- **CL**: two characters at the thirds, then a centred top-down shot.
- **DL**: warm key, DOF on BG, no vignette.
- **CM**: crane dive plus a rising object-follow.
- **MD**: ease-in-out moves, 1-frame snaps.
- **CH**: as the sheets.
- **IA**: 3D sets with painted textures, low-poly mound.
- **AV**: VO from f1.
- **EXTRA**: one-take with a direction reversal.

---
## Shot 2 (f105-298)

### 0. Shot timing
- f105-298 = 194 f, 6.47 s. In: match dissolve f95-104.
- Out: **match dissolve**. Blend fit against A = f296 and B = f310, weights:
  - f297 0.011, f298 0.028, f299 0.076, f300 0.13, f301 0.22, f302 0.32, f303 0.41, f304 0.52, f305 0.62, f306 0.71, f307 0.80, f308 0.87, f309 0.93.
  - First blended f299, last f309, **11 f**.
  - The B side has a moving camera, so the residual is high: ±1 f [uncertain].
  - Checked by eye on the ghost crop: C's head ghost is visible f306-309 and gone at f311.
- Bridge: the vertical string tube (about 50 %W) becomes the vertical post with its string (about 44-50 %W). The palette flips from warm orange underground to blue night snow.

### 1. Camera and tracking
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 104 | 110 | drift (slow push-in carried from inside the dissolve) | scale 1.013 | ease-out | none |
| 111 | 141 | compound: pull-out + tilt, revealing the whole diagram | scale 0.278x (3.6x out), pan -5.8 %W, tilt -65.0 %W | ease-in-out (err 0.031; 2.26 / 4.37 / 1.65; peak f127) | none; the post/string stays near the centre column |
| 142 | 241 | creep push-in, **under the threshold** (95 of 100 frames < 0.05) | scale 1.068 over 100 f (0.0009/f) | ease-in-out shape | none: a hold by definition, visible as a slow creep |
| 242 | 284 | compound: push-in + pan + tilt to the finger knot | scale 2.05x, pan 17.7 %W, tilt -40.5 %W | ease-in-out (err 0.018; 0.75 / 2.02 / 0.74; peak f263, p = 0.50) | the string down to C's hand |
| 285 | 298 | drift (creep push into the dissolve) | scale 1.016 | linear | none |

- Hold frames 100, moving frames 94, longest still run 50 f.
- Fixed-camera hold: f142-241, framed on the whole diagram (post centre, window top, coffin bottom).
- Parallax: 4 layers by eye (diagram front plane, row of bell posts, sunset backdrop card, window/room with D). The ratio was not measured: there is no pan of 8 f or more with separable layers.
- **Snap defocus**: D's head sharpness (Laplacian, 1080 crop) goes 354 (f152), 85 (f153), 34 (f154), then stays at about 26-42. C's head is unchanged (3500-4600). The background blurs in 2 f with no camera move, a rack-focus-like snap on "waking".
- Lens: orthographic-feel cutaway. Camera height: level with the coffin. Haze: none.

### 2. Characters
C (first seen f121) and D (first seen f122): see the sheets below.

### 3. Action table
| char | class | start | end | ant | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| D | other (pop up into window) | 122 | 126 | 0 | 4 | 0 | 0 | tween | [uncertain]: measured during a fast pull-out |
| C | other (head tilt redraw) | 196 | 198 | 0 | 2 | 0 | 0 | snap | head re-angled together with a face swap |
| C | other (head tilt redraw) | 214 | 216 | 0 | 2 | 0 | 0 | snap | into the grin pose |
| C | pull (string) | 218 | 250 | 0 | 33 | 0 | 0 | cycle | hand jerks about every 8 f in step with the bell; arm is a noodle line; the body is rigid |
| D | other (duck out of window) | 221 | 226 | 2 | 4 | 0 | 0 | tween | see below |
| C | turn (head) | 257 | 257 | 0 | 1 | 0 | 0 | snap | 1-frame head redraw |
| C | turn (head) | 265 | 265 | 0 | 1 | 0 | 0 | snap | face to camera |

- D's duck in detail: cap top y 280, then 277 at f221 (3 px anticipation up), then 292, 326, 386 and 428 (gone behind the sill at f226). Steps of 14, 34, 60 and 42+ px make it an ease-in drop.
- No squash, stretch or smear on any character.
- Holds:
  - C f142-195, f199-213, f241-256 and f266-298. In all of them the face keeps swapping.
  - D f126-220 (face swaps f148-151, then blurred).

### 4. Face log, C
- f121 asleep (dash eyes). A blue sweat drop is on from about f143 to about f170.
- f149 startle, wide O eyes.
- f157 one eye squints; f158 eyes squeezed shut; f159 shut with gritted teeth.
- f160 wide eyes with gritted teeth; f163 squint with teeth.
- f164-181 wince eyes with a wavy mouth.
- f182 dash eyes; f183 half-lid dots.
- Blink f196-197; f198 wide O.
- Blink f201-202; f203 dots; f204 wide O.
- Blink f210-211; f212 half-lid with a small smile; f214 closed with a smile; f216 one-eye-open grin.
- **f217-240 wide O eyes with a big toothy grin** (manic joy, held 24 f).
- f241 closed and relaxed; f257 half-lid.
- f265 dots with a small smile; f279 squint with a grin; f281-298 dots with an open toothy grin.
- Totals: 28 swaps in 177 f, which is **4.7 swaps/s** (the guide says 0.5-3.4/s). Blinks are 2 f each (f196, f201, f210).

### 4. Face log, D
- f122 wide O eyes, gritted teeth, sweat drop.
- f148 eyes narrowed.
- f149-150 blink (2 f).
- f151 wide eyes with an open o mouth.
- About f220, a change before the duck [blurred, uncertain].

Lip-sync: none.

### 5. Asset physics
- Bell (diagram):
  - Class: swing. f218 to about f250, then out of view as the camera pushes in.
  - It is lever-driven and swings to one side only. Bell centroid x: rest 463, peaks 490 (f221), 491 (f228), 491 (f236-238), 499 (f246-247; push-in under way); returns 472 (f225), 471 (f233), 460 (f242).
  - **Loop about 8 f.** Angle about 30° by eye [uncertain].
  - On ones, no blur, no squash.
- String: wobble/spring, slanting with each pull, loop 8 f.
- Sweat drops: FX, on and off.

### 6. Graphic style
- Set construction: a flat painted cross-section diagram in 3D space: soil bands (grass #a0b64a, dark soil #754032, orange soil #d9612c, sand band, blue water/rock #716e9d).
- Props:
  - Pebbles are outlined ovals (about 10-20 px) with white chips; a pink worm.
  - The coffin is an outlined box; the string tube is a brass pipe.
  - About 8 bell posts in rows, plus the window frame, wall pattern and sunset backdrop card (orange mountains).
- Edge lines: every diagram object has a dark outline.
- Palette: #a0b64a, #d9612c, #754032, #5b62e7 (window sky), #0c3c52 (room wall).
- Grade at f201: luma 0.398, sat 0.537, p2 0.078, p98 0.871.
- Lighting: flat, with a soft vignette (dark corners and frame edges, f141-241).
- In-world lettering: the plaque on the post.

### 7-9. Captions, events and changes
- Captions f92-300: see the table.
- Picture events:
  - f111 pull-out whoosh; f149 wake startle; f153 defocus.
  - Bell strikes about f221, f228, f236 and f246.
  - f223 duck; f242 push whoosh; f299 night ambience.
- Changes:
  - Camera starts at f104, f111, f242 and f285.
  - Poses: 7 rows.
  - Faces: 33 swaps (C 28, D 4, plus the sweat drop).
  - FX/prop: defocus, bell, sweat drop.
  - Text: 22 caption swaps.
- **Longest run where only the caption changes: 18 f**, at f164-181 (C wince held, D blurred, camera under the threshold) and at f281-298.

Vocabulary, shot 2:
- **C**: earthy diagram bands against blue window.
- **S**: outlined flat diagram shapes.
- **CL**: centre-axis column (post, string, coffin) for the explanation.
- **DL**: vignette, snap DOF on BG.
- **CM**: pull-out reveal, creep hold, push to detail.
- **MD**: ease-in-out, 8 f bell loop.
- **CH**: high face-swap rate.
- **IA**: illustrated infographic inside the world, with no overlays or arrows.
- **AV**: bell strikes on "bell" (caption f218 = swing start f218).
- **EXTRA**: diagram-as-set.

---
## Shot 3 (f310-357, continues)

### 0. Shot timing
- In: match dissolve f299-309. The shot continues beyond the range: the auto join candidate at 389 lies outside it.

### 1. Camera and tracking
| start_f | end_f | type | size | easing | follows |
|---|---|---|---|---|---|
| 304 (inside the blend) | 334 | compound: crane/tilt up the post to the bell, with slight orbit | scale 0.972, pan 24.9 %W (tracker sign), tilt 61.5 %W | ease-out (err 0.097; 2.64 / 3.96 / 0.57; peak f320) | the post and string up to the bell |
| 335 | 353 | drift / settle | tilt -4.1 %W, scale 0.978 | ease-out | none |
| 354 | 357+ | pan; the content moves left (bell 44 to 30 %W by f384) | -6.0 %W over f354-362 | ease-in start | none |

- The bell is held centre-left after f330.
- **Parallax**, f322-334:
  - Bell (FG) moves dx -127, dy +250 px.
  - Background (camA) moves +87, +219 px.
  - FG:BG = **1.14** (vertical, 250/219). The opposite x directions show an orbit component.
  - 3 layers: post and bell FG, fence and graves MG, house and sky BG.
- Hold frames 1, moving 47.
- Lens: about 35 mm feel; camera low, looking up at the bell. Snowfall is soft-blurred.

### 3. Action table and holds
- No characters in this shot.

### 4. Face log
- n/a.

### 5. Asset physics
- **Bell (night, 3D): swing.**
  - Rest at x 549 (f336-341). The swing starts at f342, when the string jerks.
  - Left peak x 473 at f345-346, back through centre at f349-350, right peak x 601 at f355, returning at f357.
  - Half-period about 9-10 f, full loop about 19 f.
  - Amplitude about 45° left and 35° right by eye [uncertain].
  - On ones, no blur.
- **Snow on the roof: particle burst plus a soft cloud puff.**
  - The slab breaks at f342-343 and bursts into dots and a blurred cloud at f345-357.
  - The cloud keeps expanding and stays past the range.
  - Soft and blurred: a 2D-looking puff with round particles.
- **Falling snowflakes: float.** They are continuous f304-357, soft and blurred, with some large bokeh flakes.

### 6. Graphic style
- Set construction: true 3D night set. The post has a heavy navy toon outline of **12 px** (f333 row 900, x 70-81, #1c173f). Snow roof, picket fence, gravestones and a cyan clapboard house.
- Palette: #071660-ish navy sky, #5b62e7 to #8a8ff0 snow blue, cyan house, gold bell, #cf588e accents.
- Grade at f333: luma 0.372, sat 0.629, p2 0.086, p98 0.863.
- Lighting: cool moonlight with a bright pool on the snow; the gold bell reads as the warm accent.
- Vignette: strong (dark corners).

### 7-9. Captions, events and changes
- Captions f301-360.
- Picture events: f342 string jerk and clang; f343 snow slide thump; f352 second clang. Snow ambience throughout.
- Changes: camera f304, f335, f354; FX f342; text swaps 7.

Vocabulary, shot 3:
- **C**: night blue against one gold accent.
- **DL**: moon key, vignette, bokeh snow.
- **CM**: crane up an object, then a pan.
- **MD**: pendulum swing about 19 f.
- **IA**: 3D props with toon outline.
- **AV**: clang on "ringing" (caption f343 = swing peak f345).

---
## Character design sheets (measured on full-res frames; H = head fill width)

**A: buried man** (measure f1, crop x300-1080, y560-1800; scans at x=520 and rows 820, 1000-1180)
- **Head and outline**
  - Head is a round circle, fill W 220 px (row 820: fill 405-623), height incl. hair about 225 px, aspect 1.02.
  - Fill #ffe5b8 with a darker side band #f6ceaa.
  - Outline #2f1514, 6 px at the top (hair), 10 px at the chin (4.5 % H), 17 px on the shaded right side.
- **Hair and face**
  - Hair is a cap of alternating ginger stripes, #df5413 and #f79858, each about 6 px.
  - Eyes are half-lid lines about 6 px thick (2.7 % H), centres 47 px apart (21 % H), at 53 % of head height above the chin.
  - Ginger handlebar mustache; no nose, no brows; no ears or neck.
- **Torso and limbs**
  - Black suit torso, bean shape #2c1823, 0.97 H tall (y 927-1140) and 0.72 H wide (about 160 px). White shirt collar #fff7d5 and tie.
  - Arms are noodle lines about 13 px (6 % H) with a dark round mitten hand (about 10 % H [estimate]); no fingers. He holds the red string with its ball.
  - Legs are straight stick lines, 13-14 px (6 % H), rigid card class, about 1.5 H long. Feet are small dark ovals.
- **Overall**
  - Total height about 3.6 H.
  - Shading: flat with a soft side band.
  - Stands in the 3D set as a flat card. Takes the warm sunset tint; sharp while the background has DOF.
  - Costume cue: mustache and suit.

**B: gravedigger** (f1, column x=860, rows 870-1400)
- **Head and outline**
  - Head fill 735-964, W about 230 px, #fdd29d. Aspect not measurable: the hat hides the top.
  - Outline #301411: 6 px on the lit left, 18-20 px on the shaded right and chin.
- **Hat and face**
  - Brown brimmed hat #9e5719, 665-796.
  - Half-lid deadpan eyes and a cigarette.
- **Torso and limbs**
  - Torso is a blue-grey plaid coat bean, #5e6a7a with orange stripes #7b3414. It is 1.02 H tall (967-1202) and 0.80 H wide (183 px).
  - Arm is a noodle about 13 px (5.7 % H) with a mitten hand; no elbow in any frame.
  - Legs are stick lines, 13-15 px, 1.37 H.
- **Overall**
  - Total height about 3.4 H [uncertain: hat].
  - Shading as A.

**C: man in coffin** (f145 wide, H about 125 px; f290 close, head incl. hair about 370 px [rotated head, uncertain])
- Round head #fbe3cb with dark brown striped hair (#593738 and #402b32) and outline #332131.
- Beige striped shroud bean (#ceb1a9 / #fad9b0) with 3 button dots; torso about 1.0 H at f290.
- Noodle arm with a dark mitten hand; the knot of the string is tied at the hand. Stick legs, lying flat.
- Eyes are swap-drawn: dash, O with pupil, dots, half-lid, wince.
- Mouths: gritted grid, wavy, toothy crescent grin, small smile.
- Sweat drop FX.
- Other body fields are n/a or [uncertain]: the caption covers the body at f170.

**D: neighbour at window** (f145, row 450)
- Head fill about 255 px, cool white #edeffb (window light tint).
- Outline #444476, about 17 px at row 450. **The outline takes the scene tint** (blue-grey, not brown).
- Red and white striped nightcap with a bobble.
- O eyes with pupils, gritted-teeth grid mouth, blue sweat drop.
- Body hidden below the sill.
- DOF-blurred from f154.

---
## Counts summary
| item | count |
|---|---|
| Frames viewed | 357 / 357 |
| Shots | 3 (2 complete in range) |
| Joins | 2 (both match dissolves, 10 f and 11 f) |
| Camera moves | 9 (plus the sub-threshold creep f142-241) |
| Characters | 4 |
| Actions | 8 |
| Holds | 7 |
| Face swaps logged | 34 |
| Assets | 5 |
| Caption events | 38 |
| Picture/sound events | 14 |

Captions:
- Dwell mean 9.4 f, median 9.5, range 2-16.
- Offset of caption-on to the VO word frame (round(t·30)+1): mean -0.4 f, median 0, range -3 to +1.
- f1 has no caption; "They" appears at f2.

## Caption table (on-off frames, from the caption-band IoU detector and the sheets)
| on-off | text | word t (s) | offset |
|---|---|---|---|
| 2-7 | They | 0.00 | +1 |
| 8-19 | buried | 0.24 | 0 |
| 20-27 | a man | 0.64 | 0 |
| 28-43 | alive | 0.92 | -1 |
| 44-47 | with | 1.44 | 0 |
| 48-63 | a bell | 1.60 | -1 |
| 64-74 | tied to | 2.08 | +1 |
| 75-77 | his | 2.44 | +1 |
| 78-91 | finger. | 2.60 | -1 |
| 92-95 | You | 3.12 | -3 |
| 96-105 | see, | 3.20 | -1 |
| 106-115 | people | 3.48 | +1 |
| 116-131 | were so | 3.84 | 0 |
| 132-143 | scared | 4.32 | +1 |
| 144-145 | of | 4.76 | 0 |
| 146-155 | waking | 4.88 | -1 |
| 156-163 | up in a | 5.20 | -1 |
| 164-179 | coffin | 5.44 | 0 |
| 180-184 | that | 6.00 | -1 |
| 185-199 | Graves | 6.20 | -2 |
| 200-205 | came | 6.60 | +1 |
| 206-211 | with a | 6.84 | 0 |
| 212-217 | little | 7.00 | +1 |
| 218-226 | bell | 7.28 | -1 |
| 227-242 | on top, | 7.56 | -1 |
| 243-256 | tied by | 8.16 | -3 |
| 257-258 | a | 8.52 | 0 |
| 259-270 | string | 8.60 | 0 |
| 271-273 | to | 9.00 | 0 |
| 274-286 | the bodies | 9.08 | +1 |
| 287-300 | finger. | 9.56 | -1 |
| 301-314 | Except | 10.04 | -1 |
| 315-320 | when | 10.52 | -2 |
| 321-324 | his | 10.64 | +1 |
| 325-332 | bell | 10.80 | 0 |
| 333-342 | starts | 11.08 | 0 |
| 343-351 | ringing | 11.44 | -1 |
| 352-360 | at two | 11.72 | -1 |

Caption style:
- Hard swaps throughout: no pop, slide or scale, and no gap between captions.
- Captions stay at full opacity across both dissolves.
- White heavy rounded sans with a black outline, centred, in the caption band.

---
## NEW or DIFFERENT vs the master guide
1. **One-take opening with a direction reversal.** f2-93 is a single moving run: a 5.2x dive (ease-in-out) followed at once by a 168 %W rise that follows the string. The camera never stops (min 0.265 %W/f at f47). The guide's #10 examples cite other frames.
2. **A 100 f near-hold.** f142-241 (3.3 s) creeps 6.8 % in, below the 0.05 threshold (95 of 100 frames "still"). By the v3 definition this breaks guide rule 7 ("no static hold > 1.5 s"), but by eye the camera is creeping. Builds need a creep of about 0.0009 scale per frame.
3. **Snap defocus.** D's head sharpness drops 354 to 85 to 34 over f152-154, a 2 f background blur with no camera move. The guide speaks only of a rack focus to the clue.
4. **Heavy outlines on props.** The post has a 12 px navy outline (f333) and the coffin rim 27-30 px plum (f40 close). Guide m.1 says 2-6 px set lines. Here props and hero sets carry thick toon outlines in their own dark colour, never black.
5. **Character outlines take the scene tint.** D's outline is #444476 in blue light; A's is #2f1514 in sunset light. The outline is thicker on the shaded side: A 17 px vs 6-10, B 18-20 px vs 6.
6. **Proportions.** A is 3.6 H tall with legs 1.5 H, and B 3.4 H with legs 1.37 H. Guide m.2 gives 2.4-3.2 H overall and 0.9-1.5 H legs, so these figures are taller than the guide and at the top of the leg range. Torso 0.97-1.02 H and width 0.72-0.80 H agree with the guide.
7. **Face-swap rate.** C swaps 4.7 times per second over f121-298, above the guide's 0.5-3.4/s. One manic grin is held 24 f (f217-240).
8. **Caption wording.** "2:00" is spoken but captioned "at two", and "graves" appears as "Graves" (capitalised mid-sentence). Guide d says numerals are shown as digits.
9. **First caption at f2.** It comes 1 f after the VO starts; f1 has no caption.
10. **Bell swing loops.** The lever bell in the diagram loops every 8 f (one-sided swing). The 3D night bell loops in about 19 f (pendulum). The swing start lands on the caption "bell" at f218 (frame-exact) and the clang on "ringing" (f343 caption vs swing peak f345).
11. **Both joins are match dissolves at 10-11 f with a palette flip.** Join 2 (warm diagram to blue night) agrees with guide rule 15. The join-1 bridge sits within 1.5 %W (string x 20.6 to 19.1 %W).

Comparison with the auto join list:
- 94/10 is confirmed, but the 3 % rule puts the start at f95.
- 294/12 is confirmed as a join, but the blend really starts at f299 and lasts 11 f: the auto start is 5 f early.

## CLONE SPEC (most codable parameters from f1-357)
- opening_take = dive push-in 5.2x over 46 f, ease-in-out, peak at 42 % (f2-47), then a reverse tilt-up following the string, 168 %W over 46 f, ease-in-out, with no still frame between (camA f2-93).
- reveal_pull_out = scale 0.28 (3.6x out) over 31 f, ease-in-out, peak at 53 % (f111-141).
- detail_push_in = scale 2.05x over 43 f, ease-in-out, peak at 50 % (f242-284).
- diagram_hold_creep = +0.09 % scale per frame for 100 f (f142-241).
- crane_to_prop = 61 %W tilt over 31 f, ease-out, starting inside the dissolve (f304-334).
- dissolve_len = 10-11 f, match dissolves, bridge within 1.5-6 %W; the incoming camera already moving (f95-104, f299-309).
- head_fill_width = 220-230 px in MS (20-21 %W), 255 px for the window character, about 125 px in the diagram wide (f1, f145).
- char_outline = 6-10 px lit side, 17-20 px shaded side, tinted by the scene (f1, f145).
- prop_outline = 12 px navy on posts at about 1 m scale, 27-30 px on CU coffin (f333, f40).
- body = torso 0.97-1.02 H, width 0.72-0.80 H, legs 1.37-1.5 H (stick lines 6 % H), total 3.4-3.6 H (f1 scans).
- limbs = noodle arm 13 px (6 % H) with a mitten hand of about 10 % H; no elbow or knee drawn; straight stick legs (f1).
- pose_change = 1-frame snaps, holds of 3-62 f, face swaps continuing during holds (B f3-f8; A hold f1-62).
- face_swap_rate = about 4.7/s in a reaction beat; blinks 2 f; a held grin 24 f (f121-298).
- character_exit = 2 f anticipation (3 px up) plus a 4 f ease-in drop (D, f221-226).
- bg_defocus_snap = 2 f, Laplacian 354 to 34 (f152-154).
- bell_loop = 8 f (lever bell), about 19 f (pendulum bell, ±35-45°) (f218-250, f342-357).
- snow_slide_fx = slab break at the clang frame, a burst of round particles plus a soft cloud puff growing over 15+ f (f342-357).
- captions = hard swap; offset median 0 f (range -3 to +1); dwell 9.4 f mean (2-16) (38 events).
- grade = luma 0.37-0.44, sat 0.54-0.63, p2 0.08-0.10, p98 0.86-0.90 (metrics f47, f201, f333).

## Open [uncertain] items
- A's face swap inside f63-66, hidden by the caption.
- D's pop-up f122-126, measured during a fast pull-out.
- D's expression about f220 (blurred).
- C's body proportions: the caption overlaps the body in the wide frames.
- C's and D's head aspect and outline.
- Bell swing angles, estimated by eye or by a PCA of a gold blob.
- Join-2 end frame ±1: the incoming camera is moving.
- The camA pan sign in shot 3: FG and BG move in opposite x.
- Hand and foot sizes (estimates).
- Patch Laplacian values (grid patches not screened for props).
- Shot 3 is incomplete in range.
- The auto camstats file merges the f2-47 and f48-93 moves into one move, as definition s5 requires; both readings are recorded here.
