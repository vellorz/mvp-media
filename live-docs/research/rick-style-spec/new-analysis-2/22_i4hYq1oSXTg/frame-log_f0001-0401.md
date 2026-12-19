# Frame log: 22_i4hYq1oSXTg, "How One Cart Stopped an Entire Army" (9,235,908 views), frames 1-401 (0.000-13.333 s)

Analysis only. No footage, characters, lines or music are copied anywhere. Scratch files: /root/work/zoom/ only.

## Header
- Video: 22_i4hYq1oSXTg, 1080x1920, 30 fps, 2005 frames. Range f1-f401 (frame n = (n-1)/30 s). This is guide video #22 (the "cart" video).
- **All 401 frames viewed** (401/401) on the every-frame contact sheets, plus single-frame strips at the joins and fast moves.
- Sheets opened, in order (17 in range + 1 after; there is no sheet before f1): sheet_f0001-0024, f0025-0048, f0049-0072, f0073-0096, f0097-0120, f0121-0144, f0145-0168, f0169-0192, f0193-0216, f0217-0240, f0241-0264, f0265-0288, f0289-0312, f0313-0336, f0337-0360, f0361-0384, f0385-0408, plus f0409-0432 for context.
- Strips and single frames opened (made with PIL from f/ and frames-1080/; all in /root/work/zoom/): s_d1 (f136-153), s_d2 (f172-189), s_d2a (f169-177 zoom on the dust cloud), s_d2b (f182-190 zoom), s_d3 (f230-247), s_d3z (f234-242 zoom), s_d4 (f383-400), s_d4z (f387-396 zoom), s_army (f112-140 ground), s_legs / s_legs2 (f106-140 front soldier legs at 1080), s_walk2 (f151-175 walking bearer), s_crank (f1-24 brace crank at 1080), s_smear (f55-62 auger), s_whip (f58-80 fly-over), s_s3a / s_s3b (f186-235). Full-res crops: c_drill1 / c_drill_legs (f1), c_cmdA (f110), c_cmdF (f300), q230 (f230).
- Tools: python PIL / numpy / scipy / cv2 (head fill flood-fill bbox, feature blobs = holes in the head fill, luma profiles for outline and limb widths, getpixel hex), blend-weight least-squares fit (blend22.py), caption-band white-pixel change detector, camA.csv analysed to the v3 section 5 rules (threshold 0.05, gaps of 2 or fewer bridged, moves of 4 f or more, ease = best template fit), metrics.csv for grade, k-means (k=5) palettes, Laplacian/Canny grid patches.
- rea-video: /root/work/out/22_i4hYq1oSXTg/VIDEO.md **does not exist** (directory missing), so I could not compare against its shot boundaries. I did not use `rea-video tiles`; I made the same consecutive-frame strips with PIL.
- Camera sign convention (checked by eye on the banner in f241-290 and f186-229): positive camA tx means the background moves RIGHT on screen, so the camera trucks or pans LEFT. Positive ty means the background moves DOWN, so the camera tilts or cranes UP. scale > 1 means push-in.

## Shot table
| shot | first f (first blend in) | last f (last blend out) | clean frames | duration | in | out |
|---|---|---|---|---|---|---|
| S1 | 1 | 150 | 1-140 | 150 f, 5.00 s | video start | dissolve f141-150 (10 f) |
| S2 | 141 | 185 | 151-174 | 45 f, 1.50 s | dissolve | dissolve f175-185 (11 f), shape-matched dust cloud -> head |
| S3 | 175 | 240 | 186-235 | 66 f, 2.20 s | dissolve | dissolve f236-240 (5 f), banner -> banner |
| S4 | 236 | 394 | 241-389 | 159 f, 5.30 s | dissolve | match dissolve f390-394 (5 f), same two characters in the same places |
| S5 | 390 | ~426 (outside range) | 395-401 in range | 12 f in range | match dissolve | n/a (dissolve about f427-432, seen on the context sheet only) |

Joins in range: 4, all dissolves (one of them a match dissolve). There are no hard cuts.

Auto join candidates (/root/work/joins/22_i4hYq1oSXTg.auto.csv):
- 141/10: **confirmed** (fit weights f140 0.08, f141 0.15 … f150 0.94, f151 0.97; by eye the blend is first clear at f142 and last traceable at f148).
- 171/12: **start corrected to 175, length 11 (f175-185)**. By eye the ghost face in the dust cloud appears at f175 (faint) and is clear at f176, and the background through the arch is still double at f184-185. Blendfit weights were 0.017 at f173 and 0.043 at f174, which is at the 3 % noise floor with both shots moving. The start is [uncertain ±2 f].
- 238/2: **corrected to f236-240, length 5**. Ghost banners show at f236; the last faint banner ghost is at f240; f241 is clean. The auto start (238) is 2 f late and its length is too short.
- 391/4: **confirmed within 1 f**, read as f390-394, 5 f. The red cone roof is first visible at f390 and the last face ghost is at f394.
- Missed joins: none found in f1-401.

---
## S1: f1-150, "He drilled 82 holes into the wood because down the hill an army is marching straight"
### 0. Shot timing
f1-150, 150 f (5.00 s); clean frames f1-140. In: video start. Out: dissolve, first blended frame f141, last f150, 10 f, cross-dissolve during motion. Bridge: no clear matched shape. The parasol is round in both shots but about 25 % W apart (S1 parasol at x ≈ 58 % W, S2 at x ≈ 10 % W) [uncertain].
This is one take with six camera beats (b's "takes, not cuts").

### 1. Camera and tracking
| start_f | end_f | type | size | easing (speed in % W per frame at 10/50/90 % of the move) | locked / follows |
|---|---|---|---|---|---|
| 2 | 23 | push-in (slow drift) | scale 1.040, tilt 1.4 % W | ease-out (0.16 / 0.13 / 0.07) | driller and board held in frame |
| 25 | 48 | **crash push-in onto the drill bit** | scale 1.77, tilt 14.9 % W (camera down), pan 2.5 % W | ease-in-out, peak at f36-38 (scale 1.053 per frame) (0.30 / 3.02 / 0.18) | target = brace bit; the driller's head leaves frame top-left f35-39; peak lands on "holes" (word f37) |
| 47 | 58 | near hold (6 of 12 f still, mean 0.049) | n/a | n/a | the auger and board; the auger pulls out f57-61 |
| 59 | 73 | **crane-up fly-over**: pan off the board (f59-62), tilt up the wall (f62-66), rise over the parapet (f67-72), over the pavilion roof (f73) | camA total pan 58 % W, tilt 70 % W, scale 0.47 (tracker unreliable at up to 19 % W per frame) | ease-in-out by eye; the rise peaks f68-72 | nothing locked; reveal move; **no motion blur** on any frame |
| 74 | 96 | orbit / fly past the pavilion out to the landscape | pan 29 % W, tilt -11 % W, scale 0.735 | linear (steady 1.2-1.3 % W per frame from f74 to f94) | the pavilion slides out of frame right; the army road becomes centred |
| 97 | 111 | push-in onto the army | scale 1.33 | ease-out (scale step 1.072 at f97, 1.016 at f99-102, 1.003 at f109) | army column centred; lands on "army" (word f109) |
| 112 | 140 | slow push | scale 1.05, mean 0.115 % W per frame | linear | army column locked in frame; the soldiers march in place on still ground (pebbles static in s_army) |

- Hold frames: 10 of 139 still (still share 0.07); the longest still run is 6 f (f50-55).
- Parallax: during f74-96 the pavilion (FG) passes faster than the far hills. It was not measured: n/a [uncertain].
- Lens: wide (about 24 mm feel) at the wall; deeper telephoto-like compression on the army at f112-140 [uncertain].
- Camera height: knee height at the start (grass blades fill the bottom 30 %), then about 15 m up over the wall, then down to eye level of the army.
- DOF: f1-34 near grass blades blurred; the far landscape gets aerial haze plus dust smoke trails.

### 2. Characters first seen: driller (C1), army commander (C2), yellow foot soldier (C3). See the design sheets below.

### 3. Action table
| character | class | start-end | phases (ant / trav / over / settle) | type | notes |
|---|---|---|---|---|---|
| C1 driller | other: crank brace drill | f1-34 (until he leaves frame) | 0/34/0/0 | cycle, on ones | One crank turn ≈ 16 f (the handle is at the same down-right spot at f3 and f19-20; s_crank) [uncertain ±2 f]. Both noodle arms bend every frame to follow the handle (redraw/deform). Torso is a rigid bean tilted about 22° forward; legs are static noodles; the head does not bob measurably. |
| C3 front soldier (and all soldiers) | walk (marching in place) | f97-140 | n/a | cycle, legs on ones | Body locked in frame, ground static, so **the feet slide**. Legs are curved noodles; arms are folded/static (one hand on the chest). Cadence [uncertain]: the leg-region autocorrelation shows no clear period (s_legs2). |
| C2 army commander | hold (sword raised) | f97-140 | n/a | none | Body hold 44 f; the sword arm stays up; no face change is visible at this size. |
Holds of 6 f or more: C2 f97-140 (body), C3 upper bodies f97-140 (only the legs change). C1 has no hold (the crank never stops).

### 4. Face log
C1: smug half-lid eyes, brows angled, small "o" mouth, f1-39; no blink and no swap. Soldiers C3: angry brows plus a frown in every visible frame f97-140; no swap. Lip-sync: none (narration only).

### 5. Asset physics
| object | class | frames | notes |
|---|---|---|---|
| brace drill crank | loop cycle (rigid rotate) | f1-56 | about 16 f per turn, on ones, no blur |
| wood chips | particle burst / stream | f37-60 | Small flat pale chips fall from the bit, on ones, no blur. Fall samples not tracked [uncertain]. |
| auger bit pull-out | rigid translate with a **multi-image smear** | f57-61 | f57 the bit backs out; **f58 shows 5 to 6 copies of the auger in a row (1-frame multiple-image smear)**; f59 has 3 copies and leaves frame left; f60-61 a trailing tip. Snap, 4 f. |
| dust trail behind the army | stream/flow (smoke) | f75-140 | Soft painted volumetric dust, drifting slowly. |
| parasol over the commander | rigid, carried | f97-140 | Slight bob [uncertain]. |
| flags on poles | static | f74-96 | No visible flap. |

### 6. Graphic style
- Set: true 3D (stone fort, pavilion, terraced landscape, 3D grass cards).
- Masonry: dark joints plus lit lips (guide m.1 recipe confirmed f1-30). Thin coloured joint lines; no black hull lines.
- Palette (k-means f20): #aba596 stone 30 %, #98c24a grass 27 %, #81735a path 26 %, #333834 shadow 12 %, #e8e2d9 light 4 %. Landscape (f90): #7eb545, #577445, #9eaed6, #4e81d4 sky, #cfd1a2.
- Grade (median f1-140): luma 0.548, saturation 0.385, p2 0.100, p98 0.886, Lab b +13.5 (warm).
- Lighting: sun key from top right with soft cast shadows; bloom only on the sky.
- Haze: strong aerial haze on the far hills. DOF: FG grass blurred, characters sharp.
- Depth layers: FG grass / MG driller and board / BG wall.
- Prop count: more than 6 (board, brace, banner, pavilion, flags, army of about 60 or more).
- In-world lettering: none (the tiger banner is a pictogram).
- FX: flat chips, dust smoke.
- Gloss: specular on the brace's black metal.
- Vignette: none.
- Grid patches f70 (Laplacian var / Canny %): 2 to 1036 / 0 to 10.7 on the 9 grid patches (sky and grass included, [uncertain] as a set-detail value).

### 7. Captions
Hard swaps, no pop, white heavy rounded sans with a black stroke. The "82" glyphs are 61 px tall with their bottom at y 1383 (72.0 % H), f20.
| on | off | text | dwell f | VO word f | offset f |
|---|---|---|---|---|---|
| 1 | 4 | He | 4 | 1 | 0 |
| 5 | 14 | drilled | 10 | 4 | +1 |
| 15 | 34 | 82 | 20 | 16 | -1 |
| 35 | 47 | holes | 13 | 37 | -2 |
| 48 | 53 | into | 6 | 49 | -1 |
| 54 | 55 | the | 2 | 55 | -1 |
| 56 | 68 | wood | 13 | 58 | -2 |
| 69 | 77 | because | 9 | 70 | -1 |
| 78 | 86 | down | 9 | 79 | -1 |
| 87 | 89 | the | 3 | 88 | -1 |
| 90 | 100 | hill | 11 | 91 | -1 |
| 101 | 119 | an army | 19 | 103 | -2 |
| 120 | 123 | is | 4 | 121 | -1 |
| 124 | 134 | marching | 11 | 124 | 0 |
| 135 | 146 | straight | 12 | 136 | -1 |

### 8. Picture events for sound [picture only]
- f1-56 drill crank and creak loop.
- f37 bit bites, chips start.
- f57-59 auger rips out (smear).
- f59-73 whoosh on the fly-over.
- f74 wind and open-air ambience change.
- f97 army march, crowd footsteps (to f185).

### 9. Visual-change log (S1)
- Camera start: 6 (f2, f25, f59, f74, f97, f112).
- Camera change: 5.
- Character pose: 2 (C1 crank cycle continuous; march cycle from f97).
- Face swap: 0.
- Prop/FX: 4 (chips f37, auger f57, smear f58, dust f75).
- Text: 15.
- Longest run with only the caption changing: none (the crank or the marching legs always move).

---
## S2: f141-185, "for his fort. And while"
### 0. Timing
f141-185, 45 f (1.50 s); clean frames f151-174. In: dissolve f141-150. Out: dissolve f175-185, 11 f, **shape-matched**: the round grey dust cloud at right (x ≈ 75 % W, y ≈ 25 % H) becomes the round head of the white-striped turban soldier of S3 at the same spot (s_d2a, f175-177).
### 1. Camera
| start-end | type | size | easing | notes |
|---|---|---|---|---|
| f152-174 | drift (slow push plus pan) | scale 1.026, pan -1.7 % W (camera right), tilt 0.7 % W | linear (0.12 / 0.09 / 0.12) | Side-on medium-wide on the procession; the commander on the palanquin is held at about x 25 % W. |
Hold frames: 1 of 23. Parallax: n/a (move under 2 % W). Lens: normal (about 35 mm feel). DOF: the fort in the BG is slightly soft, with haze.
### 2. Characters
- C2 commander (same as S1, now side three-quarter).
- C3 bearers (same as C3, side view). They carry the palanquin poles at hip height with straight stick arms.
### 3. Actions
| character | class | frames | type | notes |
|---|---|---|---|---|
| C3 front bearer | walk | f147-174 | cycle, on ones | Wide-stride drawings at about f152-153, 156-157, 164-165, 172, so a step ≈ 4 f [uncertain ±1, visual only]. Noodle legs bend at the knee. The body translates left smoothly. |
| C2 commander | ride (hold with sword raised) | f147-174 | none | Body hold 28 f; rides the palanquin. |
### 4. Faces
- C2: stern, mustache, mouth flat; no swap.
- Bearer: half-lid stern; no swap.
### 5. Assets
| object | class | frames | notes |
|---|---|---|---|
| palanquin | drive/ride | f147-174 | translates with the bearers |
| dust cloud at right | float | f147-176 | slow drift; used as the dissolve bridge |
### 6. Graphic style
- Palette (f160): #716d4b path 36 %, #c1c6c9 fort stone 24 %, #4c81d2 sky 15 %, #87ab62 grass 13 %, #424032 shadow 12 %.
- Grade: luma 0.506, sat 0.384, p2 0.129, p98 0.925.
- Set: 3D fort wall with crenellations and a gate tower, plus flat painted cloud sky.
- Grid patch Laplacian var 1 to 3956 (character armour patterns included) [uncertain].
### 7. Captions
| on | off | text | dwell | VO f | offset |
|---|---|---|---|---|---|
| 147 | 167 | for his fort. | 21 | 148 | -1 |
| 168 | 171 | And | 4 | 172 | -4 |
| 172 | 178 | while | 7 | 172 | 0 |
### 8. Sound [picture only]
- Footsteps, palanquin creak, f147-174.
### 9. Visual changes
- Camera start: 1.
- Pose: walk cycle, continuous.
- Text: 3.
- Longest caption-only run: none.

---
## S3: f175-240, "everyone else sharpens swords, he's in"
### 0. Timing
f175-240, 66 f (2.20 s); clean frames f186-235. In: dissolve f175-185. Out: dissolve f236-240, 5 f. Bridge: the blue tiger banner on the wall sits in the same upper-third area in both shots (outgoing x ≈ 62 % W, incoming x ≈ 52 % W at f238) [uncertain]. The hatted head ends up close to the driller's head.
### 1. Camera
| start-end | type | size | easing | follows |
|---|---|---|---|---|
| f187-235 (already moving at the end of the dissolve, f185 1.7 % W per frame) | **truck left plus push-in** (compound) | background pan 122 % W, scale 1.58, tilt 16.6 % W | ease-in-out, peak p = 0.65 (2.11 / 4.36 / 1.41 % W per frame; the BG pan peaks at 4.3 % W per frame around f206-219) | Passes along a line of soldiers: grindstone pair, ginger soldier, blond, kettle-hat. Ends close on the kettle-hat and blond pair (heads 34 % W). |
- Hold frames: 0 of 49.
- Parallax: FG characters move faster than the arch BG; the ginger soldier crosses out of frame at right f186-194 while the BG moves right more slowly. A ratio was not measured (null) [uncertain]. A second ginger-bearded figure enters at left f194-196 (a duplicate design, or the same one re-placed) [uncertain].
- Lens: normal to long. The background landscape seen through the arch is soft.
### 2. Characters (new)
- C5: two chainmail-coif soldiers at the grindstone.
- C6: ginger beard, flat navy cap, green tunic.
- C7: white-striped turban soldier.
- C8: blond, blue tunic.
- C9: kettle-hat, green tunic.
Design sheets below (C8 and C9 measured at f230).
### 3. Actions
| character | class | frames | type | notes |
|---|---|---|---|---|
| C5 left | other: sharpen (sword on wheel) | f186-208 | cycle | Arm/sword slides on the stone; sparks. |
| C6 | turn (head to profile) | f191-193 | snap 2 f | Then exits frame right. |
| C6 (second) | hold (sword held across body) | f199-225 | none | Smile face. |
| C8 | talk-gesture / hold, hand raised behind | f207-235 | none | Body hold 29 f; face changes only. |
| C9 | hold (hand on hip, sword) | f212-235 | none | Body hold 24 f. |
Holds of 6 f or more: C8 f207-235, C9 f212-235, C6 f199-225 (the camera moves throughout; faces keep changing).
### 4. Face log
- C6: smile open, f186-190; profile mouth open at f192-193 (turn).
- C8: neutral half-lid f209-218; smirk f219; closed-eye smile f220-221; open grin f222-227; half-lid grin f228-235.
- C9: neutral raised brow f216-227; eyes closed (blink or squint) f228-229, 2 f; half-lid f230-235.
- C5: angry and grin, held.
- Lip-sync: none.
### 5. Assets
| object | class | frames | notes |
|---|---|---|---|
| grindstone wheel | rigid rotate | f186-210 | rotation not measurable [uncertain] |
| sparks | particle burst / stream | f185-205 | Thin bright orange streak particles arcing up from the wheel (at the top of the arch f185-190, at right f202-204); flat with a glow, on ones. |
### 6. Graphic style
- Palette (f210): #4b4642 stone 37 %, #64696e 26 %, #2a2c39 shadow 19 %, #969086 14 %, #e3e3eb 4 %.
- Grade: luma 0.354, sat 0.26 (desaturated grey stone interior court), p2 0.09, p98 0.929.
- Masonry: dark joint lines and painted mottling; the gate has a wooden door, and a bright painted landscape shows through the arch.
- Chainmail: textured costume (halftone dot pattern) next to flat colour-block tunics (guide m.5 "textured costumes" confirmed).
- Grid patch Laplacian 170 to 4319 (characters included) [uncertain].
### 7. Captions
| on | off | text | dwell | VO f | offset |
|---|---|---|---|---|---|
| 179 | 190 | everyone | 12 | 178 | +1 |
| 191 | 195 | else | 5 | 190 | +1 |
| 196 | 207 | sharpens | 12 | 196 | 0 |
| 208 | 225 | swords, | 18 | 211 | -3 |
| 226 | 235 | he's in | 10 | 229 | -3 |
### 8. Sound [picture only]
- Grindstone scrape plus sparks f186-208.
- Crowd murmur.
### 9. Visual changes
- Camera: 1 move, continuous.
- Pose: 4.
- Face swaps: about 7.
- FX: 2 (sparks).
- Text: 5.

---
## S4: f236-394, "the corner, still drilling. His commander asks, 'Are we fighting them or grating cheese?' But"
### 0. Timing
f236-394, 159 f (5.30 s); clean frames f241-389. In: dissolve f236-240. Out: **match dissolve** f390-394, 5 f. The commander (left, x ≈ 25 % W) and the driller with his board (right, x ≈ 65 % W) keep their screen places while the set flips to the opposite side (wooden palisade, red cone tower).
### 1. Camera
| start-end | type | size | easing | follows / locked |
|---|---|---|---|---|
| f242-314 | truck left plus slight crane up, small pull-out | pan 24.2 % W, tilt 10.1 % W, scale 0.964 | ease-in-out, peak p = 0.53 (0.22 / 0.85 / 0.06) | Re-frames from the driller alone to a two-shot. The fort commander slides in from the left f280-290 (FG, faster than the BG = parallax). |
| f315-358 | near hold (still f315-318, f320-341, f346-358; brief 0.05 bumps) | n/a | n/a | Two-shot locked during the quoted line. Hold 44 f = 1.47 s (longest strict still run 22 f, f320-341). |
| f359-389 (into the join) | pan right plus tilt down plus pull-out | pan -15.6 % W, tilt -10.0 % W, scale 0.804 | **ease-in**, peak p = 0.80 (0.10 / 0.76 / 1.40), still accelerating at the join | Follows the driller as he lifts the board and walks right f376-389; speed ramps into the dissolve. |
- Hold frames: 42 of 148 (still share 0.28).
- Parallax: in f242-314 the FG commander enters faster than the wall. The ratio was not measured (null) [uncertain].
- Camera: low, at about shoulder height of a seated person, in grass.
- DOF: FG grass soft, wall sharp. Warm sunlight beam through the arch (bloom).
### 2. Characters
- C1 driller (same as S1).
- C9 (same) in the BG at the arch.
- **C10 fort commander** (new, design sheet below).
### 3. Action table
| character | class | start-end | ant/trav/over/settle | type | notes |
|---|---|---|---|---|---|
| C1 | other: crank drill | f241-375 | n/a | cycle on ones | Crank turn about 16 f [uncertain]. Torso bean tilted about 20° forward, legs bent. |
| C10 | other: enters frame (carried by the camera) | f280-290 | n/a | none | No walk drawn; he enters on camera motion. |
| C10 | talk-gesture (head bob and lean while speaking) | f313-363 | 0/50/0/0 | tween | Head fill width swings 294-320 px (f313-327), i.e. the head moves toward the camera and back by up to 8 %; the body stays rigid. |
| C10 | recoil (flinch from flying shavings) | f364-372 | 1/6/1/1 [uncertain] | tween | Head width 305 -> 339 px at f368 -> 285 px at f371 (lean in, then back). |
| C1 | lift / carry board and walk right | f376-389 | 0/13/0/0 | tween (board) plus walk | Board lifted f376 (snap, about 2 f: f375 drilling, f376 board up and turned). Walks right, still in the walk at the join. Cadence [uncertain]. |
| C10 | turn/lean (head rotation) | f379-389 | n/a | tween | Head width 268-302 px. |
Holds of 6 f or more:
- C10 body f286-312 (27 f; the face changes at f301-302).
- C10 body f313-363 (the head bobs and the mouth changes; the torso and legs are still).
- C1 has no body hold (constant crank), but his face is held for long stretches.
### 4. Face log
- **C10**:
  - angry brows, flat mouth: f281-300;
  - neutral / raised brow: f301;
  - smug half-lid smile: f302-312;
  - talk shapes f313-363;
  - squint "= =": f323 and f348 (1 f each, blink-like);
  - angry grit-teeth f356-375, with the shaving stuck at his ear/nose f349-389;
  - eyes closed f384 (1 f).
- **Lip-sync run: C10 f313-363** (quoted line "Are we fighting them or grating cheese?", VO words f316-f361). Per-frame mouth crop detector (head-normalised 60x40): mouth change over 10 grey levels on 39 of 51 frames; from the sheets, about 15 distinct mouth shapes in f313-336. So about **1.6 f per mouth shape** (shapes: closed smug, small open, open teeth plus tongue, wide open, small "o", grit teeth, flat). [uncertain: the detector is contaminated by the head bob.]
- **C1**:
  - smug half-lid, small "o" mouth: held f241-389;
  - eyes rolled up / glance: f303-304 [uncertain];
  - eyes closed (blink): f369, 1 f;
  - **no lip-sync**.
### 5. Asset physics
| object | class | frames | notes |
|---|---|---|---|
| brace crank | loop cycle | f241-375 | about 16 f per turn |
| golden wood shavings (curled ribbons) | stream/flow plus float | f337-389 | Thin yellow spiral curls spit from the drill toward C10's face. One curl floats up to the banner at f370-373, then lands on the helmet at f375-377. On ones, no blur. Drift path not fitted [uncertain]. |
| perforated board | lift / carry (rigid rotate plus translate) | f376-389 | snap lift, then carried right |
### 6. Graphic style
- Palette (f300): #2c2f2f shadowed grass and wall 47 %, #5e544c 32 %, #7f8dc0 sky 9 %, #ae9a6d sunlit board 7 %, #eae6e5 heads 5 %.
- Grade: luma 0.322 (darker, backlit court), sat 0.36, p2 0.063, p98 0.969.
- Lighting: strong warm god-ray beam through the arch (volumetric, bloom), rim light on the board edge.
- Masonry: dark-grey blocks with dark joints.
- Wooden palisade and siege-cart wheels in the MG.
- Grid patch Laplacian 1 to 1672 [uncertain].
### 7. Captions
| on | off | text | dwell | VO f | offset |
|---|---|---|---|---|---|
| 236 | 252 | the corner, | 17 | 235 | +1 |
| 253 | 265 | still | 13 | 256 | -3 |
| 266 | 280 | drilling. | 15 | 265 | +1 |
| 281 | 285 | His | 5 | 283 | -2 |
| 286 | 298 | commander | 13 | 286 | 0 |
| 299 | 312 | asks, | 14 | 301 | -2 |
| 313 | 320 | Are we | 8 | 316 | -3 |
| 321 | 333 | fighting | 13 | 322 | -1 |
| 334 | 347 | them or | 14 | 337 | -3 |
| 348 | 360 | grating | 13 | 349 | -1 |
| 361 | 379 | cheese? | 19 | 361 | 0 |
| 380 | 388 | But | 9 | 385 | -5 |
Note: the quoted line is in the same caption style; there are no quote marks and "Are" is capitalised.
### 8. Sound [picture only]
- Drill crank loop.
- Shavings spit f337-345.
- Flinch f364-368.
- Board lift / clatter f376.
- Footsteps f378-389.
- Camera whoosh into the join f380-389.
### 9. Visual changes
- Camera: 3 moves plus 1 hold.
- Poses: 6.
- Face swaps: about 12, plus a lip-sync run.
- FX: 2.
- Text: 12.
- Longest caption-only run: none; C1's crank never stops, even in the camera hold f315-358.

---
## S5: f390-401 (continues to about f426), "it gets weirder."
### 0. Timing
In: match dissolve f390-394. Clean frames in range f395-401 (7 f). Incomplete in range.
### 1. Camera
f396-401: slow push-in, scale 1.023 over 6 f (0.17-0.20 % W per frame), linear so far (continues past f401).
### 2-4. Characters, actions, faces
- C10 (same): body tilted about 15° (lean), smug half-lid, mouth "o", f395-401.
- C1 (same): holding the board at chest height, face half-lid stern, f395-401.
- Body holds: f395-401 (7 f) for both.
### 5. Assets
The board is held, static.
### 6. Graphic style
- Palette (f400): #373729 shadow grass 39 %, #6e6c3b palisade 27 %, #878ec0 sky 22 %, #c5a160 board 6 %, #e1dddf 6 %.
- Grade: luma 0.401, sat 0.435, p2 0.098, p98 0.973.
- Set: wooden palisade plus red cone-roof round tower plus flat painted clouds.
### 7. Captions
| on | off | text | dwell | VO f | offset |
|---|---|---|---|---|---|
| 389 | 398 | it gets | 10 | 391 | -2 |
| 399 | (beyond range, ~417) | weirder. | n/a | 400 | -1 |
### 8. Sound
None new.

---
## Character design sheets (all px at 1080 W; H = head fill width)
**C1 Driller** (first f1; measured f1, crop (140,600)-(620,1600), file c_drill1.jpg)
- Head: wide bean/oval, fill W **H = 312 px** (28.9 % W), fill height 254 px. The hair covers the top, so the fill aspect of 0.81 is not the skull aspect. Fill #f6f1ed.
- Outline: ink #2d2227. Luma profiles on clean sides give 12-13 px (y 820/860, left) and 16 px (y 900, both sides), i.e. **4.0-5.1 % of H**. The automatic scans give a median of 16 px but are hair-contaminated [uncertain].
- Hair: curly brown cap #82644c, sitting above the head with a jagged edge.
- Headband: white #fffef8, an outlined band tilted across the forehead (costume cue).
- Eyes: black ovals merged with the upper lid (half-lid), about 59x51 px = 18.9 % x 16.3 % H, no highlight. Spacing 81 px = 26 % H (head tilted). Eye centres 48-64 % of head height above the chin.
- Brows: thick black angled wedges, 49x44 and 57x24 px.
- Nose: none. Ears: none. Neck: none.
- Mouth: small "o" with a pink tongue, 33x48 px (10.6 % x 15.4 % H), #4f1926.
- Torso: rounded bean tilted about 22° forward. About 1.0 H tall (head bottom y979 to hem y≈1290) and about 0.82 H wide. Quilted diamond-pattern magenta tunic #b82e5f / #c02859 with fine pink hatch lines and a brown belt with dashed stitching.
- Arms: curved noodle, black, 16-17 px (5.3 % H). Hands: dark round mittens holding the brace, about 40 px (≈ 13 % H).
- Legs: curved noodle, black, 20-21 px (6.5 % H), bent, visible about 0.85 H (soles hidden in FG grass). Feet hidden.
- Total height about 2.95 H (hair top y≈640 to about y1560).
- Fingers: none.
- Shading: flat colour blocks plus a hatch texture on the tunic; no cel band; takes scene light (darker in S4); casts a soft contact shadow.
- Placement: flat 2D card that turns (front three-quarter in S1 and S4, back/three-quarter while carrying f376-389).

**C2 Army commander** (first readable f97; measured f110, crop c_cmdA.jpg)
- H = 131 px (12 % W, wide shot). Fill #faf8f9.
- Outline 6-7 px (≈ 5 % H) by luma profile at y 950.
- Costume: black samurai kabuto with gold horns (cue).
- Face: an angry merged brow/eye blob and a black mustache.
- Torso: black lamellar armour with a white dash pattern and a red sash, flaring to a wide trapezoid skirt. About 1.49 H tall (to the skirt hem); the hem is about 1.45 H wide (the widest point is at the hem, unlike the guide's bean).
- Legs: black sticks about 0.76 H. Arm: noodle, raised, holding a katana.
- Total about 2.9 H.
- Rides a red palanquin under a red and yellow parasol.
- Shading: flat.

**C3 Yellow foot soldier** (first f95; measured f110 front soldier)
- H = 134 px (12.4 % W). The steel kettle helmet covers the top (fill height 98 px). Fill #faf8f9.
- Outline about 12 px by scan (helmet/collar contamination [uncertain]); a side soldier at f110 gives H 105 px with outline 7 px (6.7 %).
- Eyes: dots with angry brows; brows 20 % H wide each.
- Torso: tall yellow tabard tube #c9a12a-ish [uncertain hex] with a grey skirt and a black sun crest, about 1.4 H.
- Arms: folded noodle. Legs: curved noodle sticks.
- Duplicated about 60 or more times as a crowd (crowd cycle).

**C5-C9 courtyard soldiers** (first f177-212; C8 and C9 measured f230)
- C9 kettle-hat: H = 363 px (33.6 % W). Eyes half-lid 74x37 px = 20 % x 10 % H, spacing 95 px = 26 % H, at 79-81 % of the fill height above the chin (helmet cuts the top). Green tunic #889c80 with vertical pleats.
- C8 blond: H = 365 px. Eyes 20 % x 9 % H, spacing 101 px = 28 % H. Wide grin mouth 144x55 px = 39 % x 15 % H, #481d2e. Blue tunic #4f759c with a brown baldric.
- Legs: straight dark sticks #393b38, 23-24 px (6.5 % H).
- Hands: dark mittens.
- C5: chainmail coif rendered as a halftone dot texture, blue skirt.
- C6: ginger beard #c06a3a-ish [uncertain], navy flat cap.
- C7: white turban with blue stripes.

**C10 Fort commander** (first f280; measured f300, crop c_cmdF.jpg)
- H = 299 px (27.7 % W). Fill height 201 px (helmet covers the top). Fill #fdfcf9.
- Outline about 9-10 px on the clean right lower side (3.2 % H) [uncertain]; left side merges with the hair.
- Helmet: steel dome #9eaaba with a gold rivet band and a red crescent plume #c21533 (cue).
- Brows: merged angry bar 132x36 px.
- Eyes: 61x39 and 56x35 px (≈ 20 % x 13 % H), spacing 71 px = 23.7 % H, 54 % of the fill height above the chin.
- Mouth: 46x16 px (15 % H).
- Beard: brown bib #5c4035.
- Torso: blue scale armour with gold studs, brown belt, red pleated skirt #761423. About 1.3 H to the hem [uncertain]; bean-to-bell shape.
- Legs: dark sticks #232520 about 0.75 H. Arms: noodle, hands on hips.
- Shading: flat with a soft contact shadow; takes the dim court light.

## Counts summary (f1-401)
- Shots: 5 (4 complete, S5 incomplete).
- Joins: 4 dissolves (10, 11, 5, 5 f), including 1 match dissolve and 1 shape-matched dissolve; 0 hard cuts.
- Camera moves: 11 (S1 6; S2 1; S3 1; S4 2; S5 1), plus 2 near holds (S1 f47-58, S4 f315-358).
- Characters: 9 design entries (C1, C2, C3, C5 (a pair), C6, C7, C8, C9, C10; the bearers are C3; there is no C4).
- Actions logged: 17.
- Asset items: 12.
- Caption events: 37 (36 complete, 1 running past f401).
- Mean caption dwell 11.0 f; offset to the word -1 f median (range -5 to +1).

## NEW vs master guide (with evidence)
1. **Multiple-image smear on a prop**: the auger shows 5 to 6 copies on a single frame (f58), then 3 (f59). The guide lists only a 1-frame slap smear on characters (#22 f778).
2. **Crash push without a join used as an insert**: f25-48 scale 1.77 in 24 f, cosine ease-in-out, peak on "holes" (f37). The guide's crash push is 9 f; this one is slower, and the character's head is pushed out of frame (f35-39).
3. **Crane fly-over reveal inside the opening take**: f59-96 rises over the wall and orbits the pavilion to reveal the army 2 s into the video; one take of 140 f with 6 beats.
4. **Static camera hold of 44 f (1.47 s, f315-358)** during the quoted line, right at the guide's "no static hold over 1.5 s" limit. The C1 crank keeps moving, so the picture is never still.
5. **Crowd marches in place with sliding feet** while the camera is nearly locked (f112-140): a treadmill cycle, not a true advance.
6. **Lip-sync faster than the guide**: about 1.6 f per mouth shape on the quoted line (f313-363) vs the guide's 2-4 f [uncertain, see the face log]. The quoted character also bobs his head (head width ±8 %).
7. **Head outline**: on the driller (H 312 px, 29 % W) the outline is 12-16 px = 4-5 % of H, above m.6's clean range of 2-3.5 % and 7-12 px. The commander with a 131 px head is 6-7 px (5 %). Supports a "thick group" [uncertain].
8. **Bodies**: armoured commanders use a trapezoid/bell torso widest at the hem (C2 hem ≈ 1.45 H wide, torso ≈ 1.5 H tall), against m.2's "bean, widest in the middle". The driller (C1) matches m.2 (bean 1.0 H tall, legs ≈ 0.85 H or more, noodle limbs 5-6.5 % H, tilted torso 22°).
9. **Shape-matched dissolve with an FX bridge**: dust cloud -> soldier's head (f175-185).
10. **Match dissolve that flips the set but keeps the characters' screen positions** (f390-394, about 180° reverse angle).
11. **Speed ramp into a join** (f359-389, ease-in, peak p = 0.80) confirms guide b (1). The incoming S3 truck is already moving at 1.7 % W per frame at its first clean frame (f185).
12. **Caption timing**: hard swap; median offset -1 f; "But" -5 f and "And" -4 f are earlier than the guide's 0-3 f.
13. Grade: S4 luma 0.32 and S3 0.35 sit under v1.0's 0.33 floor in daylight backlit courts, with faces keeping p98 0.93-0.97 (supports the m.4 rule).

## CLONE SPEC (most codable parameters from f1-401)
1. shot_len_f = 150, 45, 66, 159 (complete shots); joins are all dissolves of 5-11 f (median 8) (shot table).
2. dissolve_len_f = 10 / 11 / 5 / 5 (blendfit plus by eye; f141, f175, f236, f390).
3. opening_take: push-in 1.04 over 22 f (ease-out), then crash push 1.77 over 24 f (cosine, peak on the noun), then 12 f near hold, then crane fly-over about 38 f, then push 1.33 over 15 f (ease-out) (S1 camera table).
4. truck_speed_peak = 4.3 % W per frame with a push of 1.58 over 49 f (S3, f206-219).
5. outgoing_ramp = ease-in, peak at p 0.80, pull-out 0.80 over 31 f into the dissolve (S4 f359-389).
6. hold_share_per_shot = 0.07 / 0.04 / 0.00 / 0.28; max camera hold 44 f (camA).
7. head_fill_W_pct = 29 % W (C1 MS), 28 % (C10 MS), 34 % (C8/C9 MS), 12 % (C2/C3 wide) (flood-fill bbox).
8. head_outline = 12-16 px at H 312 (4-5 % H); 6-7 px at H 131 (luma profiles) [uncertain].
9. limb_thickness = arms 16-17 px (5.3 % H), legs 20-24 px (6.5 % H); noodle class (f1, f230 profiles).
10. eye_size = about 20 % H wide x 9-16 % H tall; eye_spacing 24-28 % H; brows thick black wedges (face22 blobs on f1, f230, f300).
11. crank_cycle = about 16 f per turn, on ones (s_crank) [uncertain ±2].
12. walk_step ≈ 4 f per step, legs on ones (S2 bearer) [uncertain].
13. lipsync_frames_per_shape ≈ 1.6 on quoted lines; head bob ±8 % width during talk (f313-363) [uncertain].
14. face_blink = 1-2 f (C9 f228-229, C1 f369, C10 f384).
15. caption_offset_f median -1 (range -5 to +1); dwell 2-21 f, mean 11.0 f; hard swap; glyph bottom 72.0 % H.
16. smear = 1-frame multi-copy (5-6 copies) on fast props (f58).
17. grade: day exterior luma 0.51-0.55, p2 0.10-0.13; backlit court luma 0.32-0.35 with p98 0.93-0.97 (metrics.csv).

## Open [uncertain] items
- The S2 dissolve start (f174 vs f175).
- Parallax ratios (S1 f74-96, S3, S4 f242-314) were not measured.
- Walk cadences for C3 (march) and the C1 carry walk.
- The exact crank period.
- Lip-sync rate: the detector is contaminated by head motion.
- Outline widths (hair/helmet contamination, as m.6 warns).
- Wood-chip and shaving fall/drift samples were not tracked (no gravity fit).
- Grid-patch Laplacian values include characters and grass, so they are not clean set patches.
- Whether the second ginger soldier at f194 is a duplicate design.
- The rea-video VIDEO.md comparison was not possible (file missing).

## VOCABULARY groups (one line per shot)
- T/LM: same as guide d in all shots. Heavy rounded sans, white with a black stroke and shadow, 1-3 words, hard swap, glyph bottom 72 % H, offset -5 to +1 f, no tracking animation.
- C: S1 warm day (b +13); S2 neutral day; S3 grey desaturated (sat 0.26); S4 dark backlit warm beam; S5 day blue sky. A palette flip at each join (S2 -> S3 day -> grey court; S4 -> S5 grey stone -> brown palisade with blue sky).
- S: round heads, bean/bell torsos, noodle limbs, dark warm ink #2d2227, no taper. Hatch on the quilted tunic, halftone on the chainmail, dot studs on armour.
- CL: S1 driller left-third, board right; S2 commander left-third, dust right; S3 a row of heads along the upper middle; S4 two-shot (commander left, driller right) with the lower 30 % kept for the caption; S5 same two-shot.
- DL: sun key and soft shadows in all shots; S4 volumetric god-ray plus bloom; haze in S1/S2; FG grass DOF in S1/S4/S5; no vignette; no grain.
- CM: see the camera tables. Push, crash push, crane fly-over, orbit, truck plus push, hold, ramped pan into the join; no handheld, no roll.
- MD: cosine and ease curves as logged; 1-frame multi-image smear; dissolves 5-11 f; one match dissolve; one shape-matched dissolve.
- CH: as the design sheets; face swaps hard; blinks 1-2 f; lip-sync only on the quoted line.
- IA: true 3D sets with painted textures; 2D card characters; pictogram banners; no documents or text props in range.
- AV: camera hits on nouns ("holes" f37 peak, "army" f109 landing); see section 8 lists.
- EXTRA: crowd duplication of one soldier design (about 60 or more); treadmill marching; in-shot reveal by crane instead of a join.
