# Frame log: 10_GM9UKnZ6JFw, frames 358 to 714

**Video:** 10_GM9UKnZ6JFw "What the Grave Bell Really Meant" (13,909,050 views). 1080x1920, 30 fps, 1785 f. Frame n is at t = (n-1)/30 s.
**Range:** f358 to f714 (11.90 s to 23.77 s), 357 frames. **All 357 frames viewed**, each one on the every-frame sheets. Fast stretches were also opened frame by frame in strips (listed below).
**Independence:** the older every-frame log under ../frame-logs/ was NOT read. I did not read breakdown.json. From VIDEO.md I read only video/timeline.md, and only to compare shot boundaries (section "VIDEO.md comparison").
**Definitions used:** definitions_v3_2026-11-20.md, including amendments v3.1 and v3.2, plus the v2 fields it refers to. I also read VOCABULARY.md and master guide sections top block, a to f and m.

**Sheets opened, in order (18):** sheet_f0313-0336 (context before), f0337-0360, f0361-0384, f0385-0408, f0409-0432, f0433-0456, f0457-0480, f0481-0504, f0505-0528, f0529-0552, f0553-0576, f0577-0600, f0601-0624, f0625-0648, f0649-0672, f0673-0696, f0697-0720, f0721-0744 (context after).

**Single frames and strips opened (scratch: /root/work/zoom/10_f0358_*):**
- consecutive-frame strips: f366-371 (relight), f397-430, f431-475, f476-514, f511-518 (start of join 2), f551-562, f593/601/609/617/625/640 (S4 camera), f598-633, f644-658, f664-708 (every 4th frame, drag), f650-655 at full resolution with a y grid (shovel)
- full-resolution frames with a 100 px grid: f415, f590, f690
- full-resolution crops: f663 (sign), f380 (graves and bell), f360/f388/f668/f706 (parallax)

**Tools (my own scripts, in scratch):**
- `10_f0358_blend.py`: least-squares blend weight per frame against clean frames on either side of a join, caption band masked.
- `10_f0358_moves.py`: camera moves from camA.csv by definitions §5 with amendment v3.1 (threshold 0.05 % W per frame, gaps of 2 f or less bridged, ease class by template fit). camA was used as a hint only.
- `10_f0358_track.py`: cv2 template tracker on the 540 px frames, used to confirm camera moves and to measure parallax and character travel.
- `10_f0358_head.py` and `10_f0358_runs.py`: flood-fill head measure, plus dark-run scans for outlines, limbs and set lines on the 1080 px frames.
- Caption detector: white fill with a dark outline in the caption band, change found by IoU.
- Also used: k-means palette, Laplacian and Canny on the §11 grid patches, warm-pixel counter for light-on events, PCA of gold pixels for the bell angle.

Pixel values are at 1080 px width unless marked @540.

---

## Shot table

My boundaries follow v2 and §7: a shot is the run of clean, unblended frames between joins. The blended frames belong to the join. "Mid-to-mid" counts from the middle of one join to the middle of the next.

| shot | clean frames | dur clean | mid-to-mid | content | complete in range |
|---|---|---|---|---|---|
| S1 | (from before f358) to f391 | 34 f in range | starts before range | graveyard bell post at night; camera pulls out and arcs right | no (starts f305 after the previous join) |
| S2 | f407-f514 | 108 f, 3.60 s | f399-f520 = 121 f, 4.03 s | attic: neighbour in a nightcap sits up in bed, then lies down; push-through to the window | yes |
| S3 | f526-f561 | 36 f, 1.20 s | f520-f567 = 47 f, 1.57 s | wide snowy street; porch lights come on down the street | yes |
| S4 | f573-f653 | 81 f, 2.70 s | f567-f660 = 93 f, 3.10 s | porch: mustache man, woman and a background man, "You go check / No, you go check" | yes |
| S5 | f666-f708 | 43 f, 1.43 s | f660-f715 = 55 f, 1.83 s | street by the doctor's office: woman drags the sleeping doctor | yes |
| (S6) | clean only from f721, outside range | — | — | doctor sitting up, three townsfolk with lanterns | no (only blended frames f709-714 in range) |

**Joins in range**

| # | first-last blended f (3-97 % rule) | len_f | type | bridge | auto candidate |
|---|---|---|---|---|---|
| J1 | f392-f406 | 15 | match dissolve (loose) | lit gable window of the blue house (centre 50.0 % W, 42.7 % H at f390) → neighbour's head (≈65 % W, 47 % H at f407; ≈59 % W at mid-blend f399 after taking out the incoming pan of 0.7 % W per f), so offset ≈9 % W, outside ±5 % | auto 389/len 12: CONFIRMED, retimed to 392/15 |
| J2 | f515-f525 | 11 | push-through (an 11 f dissolve at the end of the accelerating push into the window) | window panes → street; the bell post seen through the window sits in the same column | auto 520/len 4: CONFIRMED, retimed to 515/11. First frame by eye (f515 faint, f516 clear); the weight fit is disturbed by the push (f513 w = 0.12 is motion, not blend) |
| J3 | f562-f572 | 11 | dissolve | lit porch with figures at right (street) → close porch with the woman at right; [uncertain] whether the position matches | auto 565/len 4 CONFIRMED (retimed 562/11); auto 572/len 2 REJECTED as a separate join (it is the tail of J3: w = 0.91 at f572, 1.00 at f573) |
| J4 | f654-f665 | 12 | dissolve | none found (mustache man at left 20 % W → red man at the door at right 75 % W; woman right → left) | auto 656/len 6 CONFIRMED, retimed 654/12 |
| J5 | f709-f720 | 12 (only f709-714 in range) | dissolve | doctor lying centre-bottom → doctor sitting centre (S6) | auto 712/len 4 CONFIRMED, retimed 709/12 |

Blend weights per frame, incoming weight w:
- J1 (f392 to f406): .04 .07 .11 .16 .23 .30 .37 .46 .54 .62 .70 .77 .84 .90 .95
- J3 (f562 to f572): .03 .06 .11 .18 .26 .37 .48 .58 .70 .81 .91
- J4 (f654 to f665): .04 .11 .15 .23 .31 .41 .51 .61 .71 .81 .89 .95
- J5 (f709 to f720): .03 .07 .13 .21 .29 .39 .48 .58 .68 .77 .85 .93

All of these are linear cores with soft shoulders, the same as master guide b. All joins happen while the camera is moving.

**Missed joins:** none. A frame-difference spike at f369 (diff 24.3, histd 0.198, saturation 0.616 → 0.688) is NOT a join. It is an in-shot relight (S1, block 6).

**Join timing against the VO:**
- J1 mid f399 falls between "next" (f393) and "door" (f401).
- J2 mid f520 is on "whole" (f517).
- J3 mid f567 is just before "going" (f570).
- J4 mid f660 is on "drags" (f660).
- J5 mid f715 is after "goes," (f710).

**VIDEO.md comparison (video/timeline.md):**
- #02 ends at 13.2 s (f397), against my J1 mid f399: agree within 2 f.
- #03 runs 13.2 to 22.0 s (f397-661) and is labelled "transition zoom 2.8s". It **merges my S2, S3 and S4**: it misses J2 (f515-525) and J3 (f562-572). I disagree.
- #04 runs 22.0 to 23.7 s (f661-712), against my S5 (J4 mid f660 to J5 mid f715): agree within 3 f.
- #05 starts at 23.7 s (f712), against J5 start f709: agree within 3 f.

---

## S1: bell post at night (in range f358-f391; shot begins f305)

**0. Shot timing**
- In range: f358-f391, 34 f, 1.13 s. In the out-transition J1 (f392-406, 15 f).
- In-transition: dissolve before the range (auto candidate 294/12, not in my range).
- Transition out: J1 match dissolve, 15 f, lit window → head.

**1. Camera and tracking**
- One move covers the range. By §5 (gaps of 2 f or less bridged) it runs f304-f389: the dip at f353 (0.026 % W per f) is a single frame. Inside it are three beats:
  - (a) f304-f333, before the range: tilt and pan, ease-out.
  - (b) f335-f352: small tilt settle.
  - (c) **f354-f389: pull-out plus truck right.** Background travels -38.3 % W (image moves left), ty -1.3 % W, total scale 0.857.
- Beat (c) eases in and out, peaking at f373 (p = 0.53). The cosine template fits best (error 0.011). Steps at 10/50/90 % of the beat: 0.60, 1.59 and 0.48 % W per f.
- Stops at f390. Speed falls 0.336 → 0.168 → 0.026 % W per f at f388, f389 and f390.
- Fixed-camera hold: f390-f391 (2 f). The camera is still through the first half of J1.
- Locked in frame: nothing. The bell post slides left and out of frame. The house and window come toward the centre.
- Tracking: none (no character in the shot).
- Parallax [uncertain]. Template track f360 → f388 @540:
  - bell (on the near post) 270 → 140 px, which is -130 px
  - blue house window (behind) 467 → 271 px, which is -196 px
  - window corrected for scale about the frame centre: ≈ -168 px
  - So the far layer moves 1.3x the near layer, the opposite of a dolly.
  - This reads as an **arc (orbit) around the bell post with pull-out**. FG:BG ratio 0.77 [uncertain: scale and edge clipping].
- Depth layers: 3. FG post and bell; MG fence, graves and house; BG hills, trees and sky.
- Lens feel: about 28-35 mm, eye level, slightly low.
- DOF: everything sharp except large out-of-focus snow bokeh discs (FG, about 20-40 px @540).
- Haze: light blue haze on the far hills.
- Hold vs moving frames in range: 2 still, 32 moving.

**2. Characters:** none.

**3. Action table:** n/a (no characters).

**4. Face log:** n/a.

**5. Asset physics**

| object | class | start-end | easing | notes |
|---|---|---|---|---|
| bronze bell | swing | started before range (f342) → still from about f370 | damped | Bell axis by gold-pixel PCA: -25° f345, +46° f353, +41° f358, +3° f364, -8° f365-366, +9° f368. Half-periods 8 then 12-13 f. Amplitude decays ±40° → ±9° by f368. Rotation about 6.3°/f from f358 to f364. On ones. After the relight (f369) the gold saturation drops and the angle is unreadable; on the sheets it hangs nearly still from f370 to f391. [axis ±8°] |
| snow puff off the roof | particle burst | started f343 (before range) → faded by about f371 | ease-out growth | Soft volumetric cloud cards. Opacity drops sharply at the f369 relight and the cloud is gone by f372. Flat-shaded, blurred, no outline. |
| falling snow | stream/flow | throughout | linear | Two kinds: small sharp dots (2-4 px) and large soft bokeh discs (FG). Loop length [uncertain, not measured]. |
| lit window | light-on | f380-f384 (5 f ramp) | linear ramp | Warm pixel count: 0, 179, 341, 518, 1400, 1871 for f379 to f384. It lands on caption "The guy" (f383) and the word "guy" (f387). |
| **in-shot relight** | lighting change | **f369 (1 f)** | snap | The front of the bell post goes from lit cream to dark blue, the bell darkens and desaturates, and the puff cloud dims. Frame diff 24.3 against about 12 around it; mean luma 0.407 → 0.356. The camera continues (no join). |

**6. Graphic style**
- Set construction: true 3D. Low-poly post, roof, fence, houses and graves with painted textures (shingles, wood grain).
- In-world text: hand-lettered "S. HOLT 1849 - 1894" plaque, and graves "MARY ELLEN / BELOVED", "J. DOYLE ... R.I.P.".
- Set-edge lines: 2-4 px dark navy on posts and fence (for example 3 px #0a0b43 and 4 px #2c307a on row 1150 and row 700 at f375). The hero prop bell has a heavier toon outline, about 12 px #182150.
- Palette at f375, k-means 5 (with shares): #4661eb (0.27), #0f185f (0.22), #182d99 (0.22), #a2b5f1 (0.19), #595ea1 (0.09). Blue-violet night with one gold accent (bell) and one warm emitter (window from f380).
- Grade at f375: luma 0.355, p2 0.078, p98 0.827, sat 0.669.
- Lighting: cool moonlight key from upper left, a soft pool on the snow, a vignette darker at the bottom, bloom on the window after it lights.
- Surface detail (Laplacian variance, §11 grid): 474-3241 on set patches; 0 on sky patches. Canny 11-18 % on the set.
- Lettering: plaque serif. FX: soft volumetric snow puff, bokeh.
- Gloss: specular band on the bell.
- Prop count in frame: about 12.

**7. Captions** (all hard swaps, white #FEFEFE with a black outline of 4-5 px; "T" cap height 53 px; baseline y 1375-1376 = 71.6 % H)

| text | on | off | dwell | VO word f | offset |
|---|---|---|---|---|---|
| at two | f352 | f360 | 9 | "2:00" f356 | -4 |
| in | f361 | f363 | 3 | f361 | 0 |
| the morning. | f364 | f382 | 19 | "the" f363 | +1 |
| The guy | f383 | f392 | 10 | "the" f385 | -2 |
| next | f393 | f399 | 7 | f393 | 0 |

**8. Picture events for sound** [picture only]
- f358-368: bell still swinging (each swing extreme f358, f365)
- f369: relight
- f380: window light comes on
- f392: start of the dissolve

**9. Visual-change log**
- f358 camera in motion; f373 peak speed; f389-390 camera stops
- f358-368 bell swing (prop)
- f364 caption; f369 relight (FX/light); f369-372 puff fades
- f380-384 window lights (FX)
- f383 caption; f392 dissolve begins
- Longest run with nothing changing except the caption: none. The camera or snow moves in every frame up to f389; f390-391 is still except for snow.

**Vocabulary (S1)**
- T and LM: see captions.
- C: blue-violet night, complementary gold accent.
- S: soft rounded low-poly, set lines 2-4 px, bell 12 px.
- CL: bell post left third, then centre axis on the house.
- DL: moon key, contact shadows of the graves on the snow, vignette, bokeh, haze.
- CM: arc plus pull-out, ease-in-out.
- MD: damped swing, light ramp.
- CH: n/a.
- IA: 3D painted set, hand-lettered plaque.
- AV: light-on on "guy".
- EXTRA: one-frame relight.

---

## S2: attic, the "guy next door" (f407-f514)

**0. Shot timing**
- Clean f407-f514: 108 f, 3.60 s. Mid-to-mid 4.03 s.
- In: J1 match dissolve, 15 f. Out: J2 push-through dissolve, 11 f.

**1. Camera and tracking.** By §5 the whole shot is one move (no 3 still frames in a row). By eye and track it has 3 beats.

| start_f | end_f | type | size | easing (steps at 10/50/90 %) | locked / moving |
|---|---|---|---|---|---|
| (≤401, during J1) → f426 | f426 | push-in + slight pan | scale 1.557 (f401-426), tx +11.2 % W | ease-out; peak at f406, the end of the dissolve; steps 1.61 / 1.00 / 0.15 | character kept at about centre to right third |
| f427 | f438 | drift (slight pull-out) | scale 0.980 | linear, 0.08-0.13 | near-hold |
| f439 | f514 (continues into J2, peak f501) | push-in + tilt up + pan, through the window | scale 4.44 (f439-514; 5.13 to f520), tx -34.9 % W, ty +28.1 % W | ease-in (p = 0.83; template error 0.065); steps 0.28 / 0.37 / 3.00; speed peak 3.3 % W per f at f500-504, slight slowing to 1.8 at f515 under the dissolve | window locked near centre and growing to fill the frame; the character's head slides off the bottom (f499-514) |

- Fixed-camera holds: none (one frame at 0.047, f427).
- Tracking: partly. Beat 1 keeps the neighbour framed. Beat 3 tracks the window, not the character.
- Parallax: n/a (no pan or truck of 8 f or more without a strong push). 3 depth layers seen: FG quilt and bed foot; MG character, night table, candle; BG wall, window, sloped roof beams.
- Lens feel: about 35 mm, camera at bed height.
- DOF: everything sharp, except FG bed-foot posts soft at f409-420.
- Hold vs moving: 1 still, 107 moving.

**2. Character design sheet: C1 "neighbour in a nightcap" (first seen f397 in J1; measured at f415, full-res crop x600-1000, y800-1350)**
- **H = 335 px** (31.0 % W). The head fill is visible only below the cap band. Visible fill is 209 px high, so visible aspect is 0.62; the true aspect [uncertain] because the cap covers the top.
- Head shape: circle.
- Fill #f0dfd8 (cream, warmed by the candle).
- Outline #241a33 to #26152b (dark plum, not black):
  - left side 7-8 px (2.2 % H)
  - right, shaded side 26-27 px [uncertain: may include the cap's shadow or tail]
  - chin 14 px
- Hat: red and white striped nightcap with a grey band and a red star pom-pom on a long floppy tail. The tail moves rigidly with the head (no lag seen).
- Eyes:
  - f407 "O-eyes" have pupils 11 px (4 % of the H of 270 px at that frame), 76 px apart (28 % H); centre 142 px above the chin.
  - Expression eyes are dashes and arcs.
  - No highlight.
- Brows: single strokes, only in some expressions.
- Nose: none.
- Mouths: small "o", smirk, smile arc, frown.
- Ears and neck: none.
- Torso:
  - pyjama tube, cream with lavender pinstripes, 2 buttons
  - width 264 px = 0.79 H
  - visible height to the quilt 233 px = 0.70 H (hem hidden)
  - bean, widest at mid-height
- Arms: **curved noodle**, one dark plum stroke #28162a, 24-28 px across (7-8 % H; a slanted horizontal run of 29 px, corrected for angle).
- Hands: dark round mittens 45 px (13.4 % H). No fingers.
- Legs: hidden under the quilt.
- Shading: flat fill, with a soft candle-side warm gradient on the face and a darker cool side. No cel band.
- Sits in the 3D set as a flat card facing the camera. Takes the warm candle tint. No visible cast shadow (quilt). Not blurred.
- Costume cue: nightcap.

**3. Action table (C1)**

| class | start_f | end_f | antic | travel | over | settle | type | parts | notes |
|---|---|---|---|---|---|---|---|---|---|
| emote (arms) "startled, arms out" → arms down | ≤397 (in blend) | f403 | 0 | f401-403 (2) | 0 | 0 | snap | both arms (redrawn); torso rigid | f397-400 arms bent up at the sides, hands about shoulder height (elbow ≈ 90° [uncertain, blended]); f403 hands on the quilt |
| react (body) lean to his left / head tilt | f421 | f428 | 0 | 6 (f421-426) | 0 | 1 (f427-428) | tween | head + torso rotate as one piece; arms redrawn | Head moves right and tilts about 15° [±5°, from the cap band slope]. Smooth steps. Lands on "it's" (f421). |
| react (body) straighten | f439 | f442 | 0 | 3 | 0 | 0 | tween | head + torso | back upright on "the wind." (f441) |
| other (pull nightcap down over eyes) | f448 | f458 | 0 | f448-451 arm up (redraw, 3 f); f453-457 cap slides down (tween, 4 f) | 0 | 0 | redraw + tween | upper arm, forearm, hand; cap | Hand rises from the quilt to the cap side in 3 frames (f449 chest, f450 shoulder, f451 cap). Elbow at the extreme about 45° [uncertain]. Cap covers the eyes from f455. |
| other (lie down in bed) | f459 | f466 | 1 (f459, arm drops) | 5 (f460-464) | 0 | 2 (f465-466) | tween (body slides down and rotates) + arm redraw | whole body; arm | Head drops about 0.9 H and tilts about 20° onto the pillow. Lands on "Then it" (f457-458). |

Holds of 6 f or more (body still):
- f404-f420: face changes at f408, f410, f412
- f428-f438: face changes at f428 and f438
- f452-f458: only the cap moves
- f466-f514 (49 f): face changes at f484 and the eye moves about f496-498

**4. Face log (C1)**
- f397-407: wide O-eyes with pupils and a small mouth ("woken, startled")
- f408: half-lid flat eyes ("unimpressed")
- f410: one brow up, skeptical
- f412-425: narrowed skeptical eyes with brows
- f426-427: eyes closed, smug
- f428-437: furrowed and dismissive, "o" mouth
- f438-439: half-lid
- f440-441: brow-up smirk
- f442-444: dot eyes with a smile
- f445-457: ^^ happy closed eyes with a smile
- f458-483: eyes hidden under the cap, asleep with a smile, then neutral
- f484: one round eye opens under the cap with a small frown ("one-eye-open")
- f496-498: pupil turns up and right toward the window (eye direction change)

Blinks: none. Lip-sync: none (the narrator speaks). 13 face states in 108 f, about one swap every 0.4-1 s.

**5. Asset physics (S2)**

| object | class | start-end | notes |
|---|---|---|---|
| candle flame | loop cycle (flicker) | throughout | the flame tilts and changes shape (for example f429-432); loop [uncertain]; warm bloom about 40 px |
| quilt | cloth | f460-466 | the edge reshapes as he lies down (redrawn with the body); otherwise rigid |
| window snow | stream | f463-514 | falling snow seen through the window; the bell post is visible outside |

**6. Graphic style (S2)**
- Set construction: true 3D attic, a triangular roof beam frame.
- Painted vertical plank walls: plank seams 2 px #78371b and 3 px #6c3729 on row 800 at f460; beams carry 19 px dark edges #572f2d.
- Props: a framed silhouette portrait, a night table with candle, a glass with a stripe, a bed with turned posts, a hat on the bedpost, a patchwork quilt (flat colour squares), a window with frost.
- Palette at f460: #2f1a31 (0.37), #a44c40 (0.19), #673a4c (0.19), #c38159 (0.15), #e4c7be (0.09). Warm candle orange against cool blue window and violet shadows.
- Grade at f460: luma 0.348, p2 0.075, p98 0.886, sat 0.508.
- Lighting: candle key from the left (warm), cool fill from the window, vignette in the corners (dark violet), bloom on the flame.
- Laplacian 47-3110 on set patches; Canny 1.9-10.9 %.
- FX: none apart from the flame.
- Quilt: flat-colour patchwork with a slight shade gradient.
- Vignette: yes.
- In-world text: none legible.

**7. Captions**

| text | on | off | dwell | VO f | offset |
|---|---|---|---|---|---|
| door | f400 | f407 | 8 | f401 | -1 |
| decides | f408 | f421 | 14 | f408 | 0 |
| it's | f422 | f426 | 5 | f421 | +1 |
| probably | f427 | f441 | 15 | f428 | -1 |
| the wind. | f442 | f456 | 15 | f441 | +1 |
| Then it | f457 | f472 | 16 | f458 | -1 |
| rings | f473 | f480 | 8 | f474 | -1 |
| faster, | f481 | f499 | 19 | f482 | -1 |
| and | f500 | f504 | 5 | f501 | -1 |
| now the | f505 | f516 | 12 | f505 | 0 |

**8. Picture events for sound** [picture only]
- f401-403: arms drop
- f421: lean
- f450: hand to the cap
- f460-464: flop into bed (soft thump at f464)
- f484: eye opens
- f490-514: push accelerates to the window (whoosh)
- f515: push-through

**9. Visual-change log**
- camera: f401 (moving at entry), f426 slows, f427-438 drift, f439 push starts, f484 tilt joins, f501 peak
- pose: f401, f421, f439, f448, f453, f459, f464
- face: f408, f410, f412, f426, f428, f438, f440, f442, f445, f458, f484, f497
- prop/FX: flame flicker (continuous)
- text: 10 captions
- Longest run where only the caption changes: none (the camera moves in every frame).

**Vocabulary (S2)**
- C: warm-cool split.
- S: plum outlines 7-8 px on the character, set seams 2-3 px.
- CL: character centre to right third; window as the leading target.
- DL: candle key, vignette, bloom.
- CM: push-out-of-dissolve, drift, ease-in push-through.
- MD: tweened lean and lie-down, snap arms.
- CH: nightcap cue.
- IA: 3D set with painted planks.
- AV: lie-down on "Then".
- EXTRA: push-through into the window view.

---

## S3: street, the neighbours come out (f526-f561)

**0. Shot timing**
- Clean f526-f561: 36 f, 1.20 s. Mid-to-mid 1.57 s.
- In: J2 push-through, 11 f. Out: J3 dissolve, 11 f.

**1. Camera**
- One move f526-f561: **pull-out (dolly back)**, scale 0.689, ty -5.1 % W, tx +0.9 % W.
- **Linear** (template error 0.015). Steps 0.72 / 0.60 / 0.40 % W per f, so it slows slightly. It is already moving when the dissolve ends.
- Holds: none (0 still, 36 moving).
- Tracking: none. The street's vanishing point stays locked at about 50 % W, 28 % H.
- Parallax: n/a (a dolly, not a pan). Near porches stream outward faster than the far houses.
- Depth layers: 3 (near porches, row of houses, hills and sky).
- Lens: wide (about 24 mm), camera about 1.5 m high, central one-point perspective.
- DOF: sharp. Haze on the far hills.

**2. Characters:** C5 "porch neighbours", a crowd of tiny figures (about 15-20 px heads, too small to measure), first seen f551-f557.

**3. Actions:**
- C5: other (appear on porch, pop-in). Near right porch: one figure at f555-556, two at f557. Far left porch about f551. No scale-in visible at this size [uncertain].
- Hold: the figures are static after they appear.

**4. Face log:** n/a (too small).

**5. Asset physics**

| object | class | start-end | notes |
|---|---|---|---|
| porch lights and windows | light-on wave (scale pop of glow) | f531-f562 (≈31 f) | Warm pixels: 41 at f531, 1,242 at f536, 4,538 at f541, 12,104 at f548, 20,596 at f553, 28,428 at f560, 32,702 at f563. Houses light up one after another down the street; some walls turn yellow and orange from the glow. Lands on "street ... is out on their porches" (f527-554). |
| snow | stream | throughout | |

**6. Graphic style**
- Set: true 3D street of clapboard houses with porches, stairs and railings; road ruts painted on the snow; flat-painted hills with tiny graves and trees.
- Set lines: 2-3 px navy.
- Palette at f543: #8398f9 (0.34), #1a318e (0.29), #5471ea (0.26), #827180 (0.06), #c6c4e4 (0.06), turning warm orange as the lights come on.
- Grade at f543: luma 0.462, p2 0.141, p98 0.831, sat 0.592.
- Lighting: blue night ambient; warm practical lights; long soft shadows of the porches on the snow.
- Laplacian up to 15,671 on the houses; 3-6 on the snow road. Canny 20-23 % on the houses.
- In-world text: none.

**7. Captions**

| text | on | off | dwell | VO f | offset |
|---|---|---|---|---|---|
| whole | f517 | f526 | 10 | f517 | 0 |
| street | f527 | f540 | 14 | f527 | 0 |
| is out | f541 | f547 | 7 | f540 | +1 |
| on | f548 | f550 | 3 | f548 | 0 |
| their | f551 | f553 | 3 | f551 | 0 |
| porches | f554 | f569 | 16 | f554 | 0 |

**8. Picture events for sound** [picture only]
- f531-562: lights clicking on in sequence
- f555-557: figures appear

**9. Visual-change log**
- camera: continuous
- FX: f531 the light wave starts
- pose: f551, f555, f557
- text: 6 captions
- No caption-only run.

**Vocabulary (S3)**
- CL: one-point perspective with the road as the leading line.
- DL: practical lights with warm spill.
- CM: linear dolly back.
- MD: staggered light-on wave about 31 f.
- IA: 3D clapboard set.
- AV: the light wave follows the phrase.
- EXTRA: progressive street light-up as a beat device.

---

## S4: porch, "You go check / No, you go check" (f573-f653)

**0. Shot timing**
- Clean f573-f653: 81 f, 2.70 s. Mid-to-mid 3.10 s.
- In: J3 dissolve, 11 f. Out: J4 dissolve, 12 f.

**1. Camera**

| start_f | end_f | type | size | easing | how known |
|---|---|---|---|---|---|
| f569 (in blend) | f594 | push-in | scale 1.248 (camA f569-594) | ease-out (template error 0.108; steps 0.54 / 0.57 / 0.12) | camA; wall lantern track 200 → 141 px @540 by f593 (outward and up) |
| f596 | f625 | pan right + tilt up (truck) | porch beam moves down 195 → 271 px @540 (76 px = 14 % W); roof texture 498 → 428 px @540 (-13 % W); FG hanging lanterns enter from the top right at f613 | ease-in-out. Beam steps per 3 f: 4, 7, 9, 12, 12, 10, 9, 6, 4, 3, 1 (peak f604-610) | template tracks (3 patches) |
| f625 | f653 | **fixed-camera hold**, 29 f (0.97 s) | — | — | post patch constant at (460, 243) @540 from f625 to f653 |

- Disagreement: camA by the §5 rule gives one move f573-641 plus a drift f646-653 (8 still frames). The two big characters moving in the frame push its background fit over 0.05 % W per f. By eye and tracker the camera is still from f625.
- Hold vs moving: 29 hold, 52 moving (eye and tracker).
- Tracking: none. The characters are part of the set and move with it.
- Parallax: in the pan, FG out-of-focus hanging lanterns enter from off-frame (fastest), the porch beam moves 14 % W, and the street seen through the porch moves less. Ratio [uncertain]: the FG lanterns come in from outside the frame, so no common feature to measure.
- Depth layers: 4. FG blurred lanterns; MG characters and porch; far porch rail; BG street with tiny figures.
- Lens: about 35 mm, eye level.
- DOF: FG lanterns blurred about 15-25 px; BG street slightly soft; characters sharp.
- Haze: snow glow.

**2. Character design sheets** (f590, full-res crop x150-1080, y600-1920)

- **C2 "mustache man"** (first seen f565 in J3)
  - **H = 342 px** (31.7 % W). Head aspect 0.95 (fill 342 x 325). Round.
  - Fill #f9d0b9 (warm peach from lantern light).
  - Outline #231c31 to #261e34: 7 px at the right side (2.0 % H), 10-12 px at the chin. The left side is merged with dark hair.
  - Hair: dark navy-grey cap of hair on the top and left; bald crown.
  - Eyes: big round O-eyes with pupils 13-15 px. Pupils 78 px apart (23 % H). Dark navy outline.
  - Brows: none.
  - Moustache: big black handlebar.
  - Sweat drop: blue drop at the right of the head (persistent).
  - Mouth: under the moustache, seen as an open dark shape when talking.
  - Nose, ears, neck: none.
  - Torso:
    - red bean shirt #cd2228 (lit) / #94171b (shade)
    - 5 gold buttons, faint horizontal stripes
    - height ≈ 320 px = 0.94 H (chin to hem)
    - width ≈ 320 px = 0.94 H
    - outline on the shaded left side about 25 px #25162f
  - Arms: curved noodle, dark, about 22-26 px.
  - Hands: dark mittens (holding the shovel).
  - Legs: **two straight dark stick lines, 22 px each (6.4 % H)**, #583440 and #321c2c; no knee in any frame (rigid card). Length ≈ 460 px = **1.35 H**.
  - Feet: small dark ovals, about 50-60 px (15-17 % H) [uncertain, the doormat behind].
  - Total height ≈ 1130 px = **3.3 H**.
  - Clothing: flat colour block with a darker shaded side (cel-like gradient). No folds.
  - Prop: shovel.

- **C3 "woman in the braid band"** (first seen f565)
  - H ≈ 300 px [±20; head edge partly merged with her hair] (≈28 % W).
  - Fill #f6c38f (lamp-warmed).
  - Outline #483043: 18 px on the right [uncertain: blur from lamp glow].
  - Hair: brown bob with a studded braid headband.
  - Eyes: angry slanted dashes with pupils.
  - Brows: heavy, angled down.
  - Mouth: flat line or shout.
  - Torso: teal knitted top (vertical rib lines) with crossed arms, over a long salmon dress #e07a68 that reaches the floor in a straight column (legs hidden).
  - Arms: curved noodle, dark.
  - Hand: dark mitten 43 px (14 % H, f590 row 1360).
  - Total height: about 3.4 H (floor-length dress) [uncertain].
  - Prop: lantern (red top, glowing body), held low.

- **C4 "background man in a striped beanie"**: head fill 133 px (12 % W, f590). Green-striped beanie, pale blue long coat, sweat drop, frown. Stands at the back porch rail.

- Shading for all: flat fills, darker side by gradient. They take warm lantern tint. They cast soft shadows on the porch boards. Flat cards facing the camera.

**3. Action table (S4)**

| char | class | start_f | end_f | antic | travel | over | settle | type | parts / notes |
|---|---|---|---|---|---|---|---|---|---|
| C2 | push (hands the shovel to C3) | f600 | f603 | 0 | 3 | 0 | 0 | snap | Arm and shovel move to C3. Then the arm is raised palm-up at the chest, f603-612 (elbow about 60° [uncertain, noodle]). Lands on "check." (f595-607). |
| C3 | reach/grab (takes the shovel, moves the lantern to her other hand) | f601 | f604 | 0 | 3 | 0 | 0 | snap | Arms redrawn. The lantern swings to her right side, low. |
| C3 | talk-gesture (lean down toward C2, pushing the shovel back) | f613 | f619 | 0 | 7 | 0 | 0 | tween | Head track @540: (424, 437) → (392, 520); 83 px down and 32 px left in 7 f (smooth steps 1-25 px). Torso tilts toward C2, about 20° [±5°]. Hold f619-621. |
| C3 | **jump** (angry rise on "No, you") | f622 | f631 | 9 (crouch f613-621) | 3 (f622-624, rise) | 0 | 3 (f629-631, drop back to the lean) | snap/tween | Airborne hold f624-628 (5 f). Hem lifts y 1885 → 1808 = 77 px (≈0.26 H); head up to y 429 @540. Squash/stretch: none (head-to-hem 953 px at f624 vs 991 standing at f610, ratio 0.96, from the lean). Shadow left under the hem. |
| C2 | reach/grab (takes the shovel back) | f625 | f629 | 0 | 4 | 0 | 0 | snap | shovel back in C2's hand by f629 |
| C2 | react (body) flinch | f614 | f616 | 0 | 1 | 0 | 0 | snap | eyes shut; the body barely moves |
| C2 + C3 | react (body) startle | f651 | f654 | 0 | 1 | 0 | 0 | snap | Both faces swap to wide O-eyes. C2 lets go of the shovel (it falls). |

Holds of 6 f or more:
- C2 body: f573-f599 (only the face and mouth change), f604-f612, f630-f650
- C3 body: f573-f600, f632-f653 (the mouth keeps moving)
- C4: whole shot except face swaps (hidden f623-626)

**4. Face log**
- C2:
  - f573-583: worried O-eyes with sweat drop
  - lip-sync f584-f600
  - f601-611: grimace with open teeth
  - f612: closed
  - f614-616: eyes squeezed shut (flinch)
  - f617-625: O-eyes
  - f626-628: half-closed (flinch)
  - f629-648: worried O-eyes
  - f649-650: blink (2 f)
  - f651-654: wide alarmed eyes looking up and right
  - f655: worried
- C3:
  - f573-611: scowl
  - lip-sync f611-f648 (shouting at f622-626)
  - f649-650: blink (2 f)
  - f651-654: round O-eyes, flat mouth (startled)
  - f655: scowl
- C4:
  - f573-622: frown with sweat drop
  - f627-653: frown; eye change f649-651 [uncertain]
- Lip-sync runs:
  - C2 "You go check": f584-f600 (17 f, about 7 shapes, ≈2.4 f per shape, from mouth-box change peaks at f584, f588, f591, f595, f598-599)
  - C3 "No, you go check": f611-f648 (≈15 shapes, ≈2.5 f per shape) [±0.5]
- The lips move only on the quoted lines, as in master guide c.

**5. Asset physics (S4)**

| object | class | start-end | easing | notes |
|---|---|---|---|---|
| shovel hand-off and return | rigid translate | f600-603; f625-629 | snap | carried by the hands |
| **shovel falls** | fall + rigid rotate | f651-f654 (rest f655) | accelerating | Handle top y: 970 (f650), 1000 (f651), 1090 (f652), 1250 (f653), 1460 (f654), 1450 (f655) [±15 px, by eye on the y grid]. Fit y = y0 + v0 t + ½ g t²: g = 55,300 px/s² = **28.8 screen heights/s², R² = 0.9999** (linear R² 0.92) → accelerating. Tilts 0° → about 20° from f653 to f654 (≈10°/f), then leans on C3's dress. Bounces: 0 (1 px rebound, under noise). Squash: none. Blur: none. On ones. |
| C3 lantern | swing (secondary) | f603-608 | — | small sway after the hand swap [uncertain] |
| FG hanging lanterns | rigid (camera parallax only) | f613-653 | — | soft bokeh, glow |
| snow (BG) | stream | throughout | — | |

**6. Graphic style (S4)**
- Set: true 3D porch: teal clapboard wall, a lamp with a warm glow, a door, a rail, plank deck, a red doormat. The street behind has tiny figures on porches.
- Set lines: 2-4 px; plank seams.
- Palette at f613: #6b7596 (0.28), #8a4343 (0.24), #432638 (0.18), #eac1a7 (0.15), #ce7762 (0.14).
- Grade at f613: luma 0.447, p2 0.106, p98 0.871, sat 0.435.
- Lighting: warm practicals (wall lamp, lantern) with bloom; cool snow light behind.
- Laplacian 26-2349; Canny 0.5-17.8 %.
- FX: sweat drops (flat 2D shapes, persistent).
- Vignette: slight.

**7. Captions**

| text | on | off | dwell | VO f | offset |
|---|---|---|---|---|---|
| going. | f570 | f580 | 11 | f570 | 0 |
| You go | f581 | f594 | 14 | f583 | -2 |
| check. | f595 | f607 | 13 | f595 | 0 |
| No, you | f608 | f628 | 21 | f611 | -3 |
| go | f629 | f634 | 6 | f629 | 0 |
| check. | f635 | f648 | 14 | f635 | 0 |
| Somebody | f649 | f659 | 11 | f650 | -1 |

**8. Picture events for sound** [picture only]
- f600-604: shovel hand-off
- f622-624: jump up
- f629-631: landing (thud at about f629)
- f625-629: shovel returned
- **f654: shovel hits the porch boards**
- f651: startle

**9. Visual-change log**
- camera: f569 push, f594 end, f596 pan start, f625 stop
- pose: f600, f601, f613, f619, f622, f624, f629, f631, f651
- face: about 30 swaps, plus 2 lip-sync runs
- prop: f600, f625, f651-655
- text: 7 captions
- Longest caption-only run: none. During the camera hold f625-653 the mouths change every 2-3 f.

**Vocabulary (S4)**
- CL: two-shot, the characters on the thirds, the background man centred.
- DL: lantern bloom, FG bokeh.
- CM: push-in ease-out, then a pan and tilt ease-in-out, then a 29 f hold.
- MD: snaps, a tweened lean, a jump with a 5 f air hold.
- CH: sweat-drop cue, moustache, braid band.
- AV: the shovel drop sits under "Somebody".
- EXTRA: argument blocking by passing a prop back and forth.

---

## S5: doctor's street (f666-f708)

**0. Shot timing**
- Clean f666-f708: 43 f, 1.43 s. Mid-to-mid 1.83 s.
- In: J4 dissolve, 12 f. Out: J5 dissolve, 12 f.

**1. Camera**
- One move f663 (in blend) to f708, carrying on into J5: **pan left + push-in**.
  - Background image travels +17.2 % W, ty +1.9 % W, scale 1.158.
  - **Linear** (template error 0.039; peak position 0.52). Steps 0.31 / 0.65 / 0.29 % W per f.
- Holds: none (43 moving).
- **Tracking shot:** the camera follows the woman (C3).
  - Her head @540 goes 110 → 142 px while the far house goes 140 → 195 px (f666-708).
  - She is held at 20-26 % W, 27 % H, and lags the pan by about 0.3 H of world travel.
- **Parallax** (f668 → f704, template track @540):
  - far purple house +53 px
  - porch post (MG) +86 px
  - doctor's porch roof (FG) +217 px
  - **FG:BG = 4.1, MG:BG = 1.6. 3 layers**; the FG layer is fastest.
- Lens: about 28 mm, eye level, slightly low.
- DOF: sharp. Slight haze on the hills.

**2. Characters**
- C3 again ("same as C3"): night-blue tint, dress now reads purple, top teal.
  - H = 126 px (11.7 % W, f690).
  - Fill takes the scene tint, #9ba2fa.
  - **Outline 7-8 px (6 % H)**, #10103b.
  - Total height ≈ 3.0-3.4 H [uncertain].
- C2 again ("same as C2"): at the lit doorway, right, holding a lantern. Leaves the frame by the pan at about f690.
- **C6 "doctor"** (first seen f658 in J4, measured f690):
  - head fill 147 px (lying, seen tilted), fill tinted #7480ec
  - outline 10-13 px #050d34
  - glasses (round), eyes as 3 sleep dashes
  - striped pyjamas, light blue
  - lies rigid
  - arm and leg construction hidden or curved noodle [uncertain]

**3. Action table**

| char | class | start_f | end_f | antic | travel | over | settle | type | notes |
|---|---|---|---|---|---|---|---|---|---|
| C3 | pull (drags the doctor by the ankle, backing up) | ≤663 | f708+ | 0 | 45+ | 0 | 0 | tween (glide) | Body translates about 0.33 H against the world. No leg cycle: the dress hides the legs; one stick foot shows at the hem at f668/700. Arm is one straight noodle from shoulder to the doctor's foot and re-angles each frame. No bob. Lean 0°. |
| C6 | other (dragged, slides down the porch steps) | ≤664 | f690 | 0 | ≈26 | 0 | 0 | tween (rigid card translate + rotate) | Same drawing throughout. Slides about 1.1 H toward C3 against her (gap 215 → 150 display px). Tilts from head-down-the-steps to flat on the snow (about 25° change). Steps not animated per stair (smooth). |
| C2 | hold | f666 | f690 (out of frame) | — | — | — | — | none | |

Holds of 6 f or more:
- C3 body drawing unchanged f666-f708 (translation only)
- C6 drawing unchanged throughout

**4. Face log**
- C3: scowl throughout (f666-708)
- C6: asleep, 3 dashes behind glasses, throughout
- C2: worried
- Blinks: none. Lip-sync: none.

**5. Asset physics**
- Doctor body slide: see actions; class drive/ride-like rigid translate.
- Snow: stream.
- Door light spill: static.

**6. Graphic style**
- Set: true 3D street: purple Victorian house with a bay window and a sign; doctor's office with an awning, lit door, porch steps.
- In-world sign: **"A. HALE / PHYSICIAN & C[...] / TEETH PUL[...]"**. Serif, dark ink on a cream board with a navy frame, 1 rule line; hand-lettered period style (f663 crop).
- Set lines 2-4 px navy; heavier dark edges on the steps.
- Palette at f687: #122b8e (0.29), #3953d6 (0.27), #8c96ef (0.21), #472c4f (0.14), #c18278 (0.08).
- Grade at f687: luma 0.360, p2 0.082, p98 0.800, sat 0.660.
- Lighting: cool moon ambient; one warm emitter (doorway) with orange spill on the steps and snow; soft long shadows.
- Laplacian 701-6491 on set patches; Canny 4-28 %.
- Bunting / icicle trim on the awning.

**7. Captions**

| text | on | off | dwell | VO f | offset |
|---|---|---|---|---|---|
| drags | f660 | f672 | 13 | f660 | 0 |
| the doctor | f673 | f685 | 13 | "the" f673 | 0 |
| out of bed | f686 | f702 | 17 | "out" f686 | 0 |
| and he | f703 | f710 | 8 | "and" f705 | -2 |
| goes, | f711 | f722 | 12 | f710 | +1 |

**8. Picture events for sound** [picture only]
- f664-690: body sliding down the steps (bumps about f672, f680)
- f660: drag starts

**9. Visual-change log**
- camera: continuous
- pose: continuous slide
- text: 5 captions
- No caption-only run.

**Vocabulary (S5)**
- CL: woman on the left third, doctor centre-bottom, door as the light source on the right.
- DL: one warm emitter.
- CM: linear pan + push following the subject.
- MD: rigid-card slide.
- IA: hand-lettered physician sign (a joke detail: "TEETH PULLED").
- AV: drag on "drags".

---

## Counts summary (range f358-714)
- Shots: 5 (S1 partial, S2-S5 complete), plus an incoming S6 seen only as blend frames.
- Joins: 5 (J5 only partly in range). All dissolve-family: 4 dissolves (J1 a loose match), 1 push-through dissolve. Length 11-15 f, median 12 f. Hard cuts 0.
- Camera moves: 9 rows (S1 beats b and c; S2 three beats; S3 one; S4 two; S5 one). By the strict §5 rule: 6 runs.
- Camera holds: 2 (S1 f390-391, 2 f; S4 f625-653, 29 f).
- Characters: 6 distinct (C1 neighbour, C2 mustache man, C3 woman, C4 background beanie man, C5 porch crowd, C6 doctor).
- Actions: 16 rows (C1 5, C5 1, S4 8 with the startle split per character, S5 2); plus holds listed per shot.
- Assets: 15 rows (S1 5, S2 3, S3 2, S4 4, S5 1).
- Caption events: 33 (32 begin in range, plus "at two" carried in).
- Face states logged: about 55 (C1 13, C2 about 14, C3 about 8, plus others).
- Lip-sync runs: 2.

## NEW vs master guide (with evidence)
1. **One-frame in-shot relight** at f369 (S1): the post front goes lit → dark, the bell desaturates, and the puff dims. The camera continues. Diff spike 24.3, saturation 0.616 → 0.688. The guide has only an 18 f in-shot ramp.
2. **Outline does not scale with head size.** About 7-8 px on a 335-342 px head (C1, C2: 2.0-2.2 % H) and the same 7-8 px on a 126 px head (C3 at f690: 6 % H). Guide m.6 says it scales at 2-3.5 % of H. [uncertain: blur from the encode]
3. **Joins are longer**: 11-15 f, median 12. The guide default is 6-12. J2 is a push-through with an **11 f dissolve**, where the guide says a 2 f micro-mix.
4. **Light-on as a beat device**:
   - window light-on ramp of 5 f at f380-384, on "The guy"
   - a street-wide porch light wave of about 31 f (f531-562), on "is out on their porches"
   - not in the guide's FX list
5. **Tweened body moves, not only snaps**: C1 lean (6 f travel), lie-down (5 f), C3 lean (7 f), the doctor's rigid slide (about 26 f). The guide says snaps of 1-4 f.
6. **Jump with an air hold**: C3 crouches 9 f, rises 3 f, hangs 5 f, drops 3 f. Lift 0.26 H, no squash or stretch.
7. **Prop gravity**: the shovel falls with g ≈ 28.8 screen heights/s² (R² 0.9999), tips about 10°/f, and has no bounce.
8. **S1 arc**: the background moves faster than the foreground post (ratio 1.3), so the camera orbits the hero prop while pulling out (an arc, not a straight dolly). [uncertain]
9. **Caption shows "at two"** (words) for the VO "2:00" (f352-360). Guide d says numerals are written as digits ("2:00"). Different here.
10. **Limb and hand sizes run thick**: arms 7-8 % H (C1); legs 6.4 % H (C2). Hands 13-14 % H, the top of or just above the guide's 7-13 %.
11. **C2 proportions**: torso 0.94 x 0.94 H (heavy bean), legs 1.35 H, total 3.3 H. This sits within guide m.2 for a "heavy" character. C3's legs are hidden by a floor-length column dress, so costume can hide the legs entirely.
12. **Tracking shot with lag**: S5 holds the woman at 20-26 % W while panning 17 % W in 43 f, linear.
13. **Outline colour**: dark plum or navy (#241a33, #10103b), never black, and tinted to the scene.
14. **VIDEO.md** merges S2-S4 and misses J2 and J3.

## CLONE SPEC (most codable parameters from this range)
1. dissolve_length = 11-15 f (median 12), linear core with soft shoulders (J1 w: .04 .07 .11 .16 .23 .30 .37 .46 .54 .62 .70 .77 .84 .90 .95). Evidence: J1-J5.
2. push_through = ease-in push, scale ×4.4 over 76 f (peak 3.3 % W per f at about 85 % of the move), then an 11 f dissolve into the scene seen through the window. Evidence: S2 f439-525.
3. arc_pullout = scale 0.857 + 38 % W truck over 37 f, cosine ease-in-out. Evidence: S1 f354-389.
4. dolly_back_wide = scale 0.69 over 36 f, linear. Evidence: S3.
5. tracking_pan = 17 % W + scale 1.16 over 43 f, linear, subject held at 20-26 % W. Evidence: S5.
6. parallax_FG:MG:BG = 4.1 : 1.6 : 1. Evidence: S5 f668-704.
7. camera_hold_in_dialogue = 29 f after an ease-in-out pan of 14 % W over 30 f. Evidence: S4 f596-653.
8. head_fill_MS = 31-32 % W (335-342 px); wide = 11.7 % W. Evidence: f415, f590, f690.
9. outline = 7-8 px, colour = darkest scene-tinted plum or navy, constant across head sizes. Evidence: f415, f590, f690 [uncertain].
10. limbs = curved noodle arms 7-8 % H, stick legs 6.4 % H (no knee), hands 13-14 % H dark mittens. Evidence: f415, f590.
11. body = torso 0.94 H x 0.94 H, legs 1.35 H, total 3.3 H (C2). Evidence: f590.
12. lip_sync = 2.4-2.5 f per mouth shape, only on quoted lines. Evidence: f584-600, f611-648.
13. caption = cap 53 px, baseline 71.6 % H, outline 4-5 px, hard swap, offset -3…+1 f (median 0; early by 1-3 f on 11 of 33). Evidence: section 7 tables.
14. jump = crouch 9 f / rise 3 f / air hold 5 f / drop 3 f, lift 0.26 H, no squash. Evidence: f613-631.
15. tween_lean = 6-7 f smooth rotation of head and torso as one rigid piece, about 15-20°. Evidence: f421-427, f613-619.
16. prop_fall = g ≈ 29 screen heights/s², tilt about 10°/f, 0 bounces. Evidence: f650-655.
17. light_on = 5 f ramp (single window) / 31 f staggered wave (street), on the noun phrase. Evidence: f380-384, f531-562.
18. relight = 1 f hard key change inside a moving shot. Evidence: f369.

## Open [uncertain] items
- S1 parallax and arc reading (scale plus edge clipping)
- S4 parallax ratio
- Bell angle after f369
- Snow loop period
- C1 head aspect (cap covers the top)
- C3 head width (±20 px)
- Right-side outline widths (18-27 px, may include shadow or hair)
- Elbow angles on curved noodle arms
- C5 crowd pop-in style
- Shovel samples (±15 px)
- S4 camA vs eye hold disagreement (camA 8 still frames, eye 29)
- J2 first blend frame (f515 ±1)
- Feet size of C2
