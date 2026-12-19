# G151 Face life: what changes on a held face, frame by frame (Rick vs rvk4c)
Dec 7 2026, written 19:29Z. Measurer: Claude (agent face-life). Grade: GUIDANCE. All of it is one measurer, by eye on every frame, with probes as a check.

Owner (Dec 7): "His facial expressions seem to always be moving. Ours is simply changing from one facial expression to another, with no in between. For example, his character even blinks."

Builds on FACES_DYNAMICS.md, G118 and G108, and on rules 573-578. It does not redo blink rate, talk timing or the swap split. It adds what happens between and around those events on held faces.

## 1. Method
- **Shots.** 13 Rick shots in 6 videos (#06, #11, #14, #16, #21, #25), all with the body held and one face large. Plus 1 listener face (the cop in #06 0-3.4 s).
  - 1,057 face-frames in total (35.2 s).
  - Ours: 5 held shots from rvk4c.mp4 (333 face-frames, 11.1 s). A 6th shot (26-30 s, the sofa two-shot) was dropped because the tracker failed on it.
- **Tracking** (/root/g151/ftrack.py).
  - Each frame is decoded at 540x960 30 fps.
  - The head box is followed with ECC affine, frame to frame, and every frame is warped back to the frame-0 head. The face stays still in the crop, so only the drawing changes are left.
  - The same warp gives the head position, scale and x/y-scale ratio (squash) for every frame.
- **Viewing.** Zoomed face sheets of every frame (zsheet.py), read by eye. Each event is logged by frame number.
- **Probe** (fmet.py / fev.py).
  - Each crop is fitted again onto a reference frame within the face.
  - Bands for brows, eyes and mouth are hand-placed for each shot. For each band and frame the probe records the dark-ink area, the ink height and the centroid y.
  - A change is counted when the area moves more than 3.5 % (and at least 12 px), the height moves 2 px or more, or the centroid moves 0.6 px or more.
  - The probe is reliable where the tracking correlation is 0.95 or more. Under fast camera moves it gives false hits, so every count below was checked by eye. The probe was used for the lid heights, brow follow-through and talk rates.
- Caption words come from the json3 files. "Talking" means the mouth flaps: a quoted line, or narration about what the character said.

## 2. Per-shot log (Rick)
f = frame from the shot start. "closed" = lids shut, "half" = half-lid in-between frame.

| # | Video, time | Face, state | Lids / blinks | Brows | Pupils | Mouth (not talking) | Swaps and how | Longest unchanged run |
|---|---|---|---|---|---|---|---|---|
| R1 | #11 3.00-5.87 (86 f) | clerk, close; listens, then talks from f40 ("Sorry, man, not a winner") | triple-blink cluster f4-16 (closed 4-5, half 10, closed 11-12, half 13, closed 14-15); blink f24-25; blink mid-talk f66-69 (half, closed 2, half) | held | held | shock O → smirk f7; before speaking, 3 drifts f29-39 (frown, small o, line, flat) | shock → bored hidden in the blink cluster; sweat drop gone f17 | 8 f |
| R2 | #11 6.13-8.63 (75 f) | fisherman; listens, then quote f42-79 | 4 blinks in 2.5 s: f4-6, f27-30, f46-49 (mid-talk), f77-79. 3 of the 4 are half, closed, closed, half (4 f) | settle upward over f8-12 (4 f) after the first blink; dip with the f28 blink (probe: height 11→6) and ease back over f32-36 (5 f); right brow flattens f34 and stays | held | still | none | 15 f |
| R3 | #11 26.00-31.97 (180 f) | lottery lady; listens f0-108, talks f109-179 | blink f50-52; blink f63-65; squint closure in the swap f76; blink f112-114 at talk onset, then none for 65 f of talk | both brows pop up f24 (1 f); right brow changes f47 | eye shift f19-23 (INFERRED: small, before the brow pop) | smile → small mouth on the opening frame of the f51 blink | brow pop (hard); mouth swap under a blink; head turn f66-74 slides the features over 9 f; grit-teeth swap f75-77 through 3 drawn frames (grin, squint + small teeth, half) | **31 f** (f78-108, grit grin while listening) |
| R4 | #11 12.47-13.97 (46 f) | clerk, smug; not talking | flash cluster f30-44: closed 31-32, oval 33, wide 34-37, oval 38, closed 39-40, wide 41 (1 f), closed 42-43 | held | wide ring eyes in the flash | dot → grin at f30, 1 f **before** the eyes close; grin → smile f44-45 | smug → manic flash → smug + smile. 15 f round trip; ovals are the in-betweens | 16 f (f14-29), 15 f (f45-59) |
| R5 | #14 21.30-22.47 (35 f) | emperor scowl; narration is not his | half 15, closed 16-17, half 18; closed 27-28, half 29 (double, 11 f apart) | held | held | mustache held | none | 14 f |
| R6 | #14 24.13-26.80 (80 f) | emperor; laugh-cry, then lip-flap to "called it the world's most expensive toy" (narrated speech) | arcs f15-19 → lines f20 → half f21 → open f22 (the swap's closure); blink f29-31; one eye shuts first f69, both f70, then one-eye squint held f72-83 | arched (laugh) → flat at the swap | held | tears animated on every frame f4-16 and fade out over 3 f; mouth grin → in-between f14 → frown; frown → flat lip over f22-31 (3 shapes) | laugh → bored under closed arcs; bored → one-eye squint by an uneven blink | 12 f |
| R7 | #16 33.30-34.13 (26 f) | priest "screamed" | shift f2, closed f3-4, oval half f5 | flatten on closed f3, angry at half f5 | look aside f2, before the closure | wavy → gritted teeth on closed f4 | shock → rage under the blink, 1 in-between each side; skin tint ramps white → red over f6-10 (5 f) | 10 f |
| R8 | #25 38.25-39.08 (24 f) | samurai | half 3 + closed 4; closed 20-21 + half 22 | change with the swaps | coin eyes → plain | grin shrinks on half f3; new small mouth f5; smirk on half f22 | 2 swaps, both under a blink, with the mouth changing on the closed or half frame | 13 f |
| R9 | #06 40.00-42.97 (87 f) | boy pressing the button; not talking | squeezed `><` f0-33; one-eye peek f34-42; blink f64-68 (half, lower, closed 2, half) | held | side-eye after the f64 blink | dot | peek (pop); peek → bored pop f43 (1 f, no in-between); bored → side-eye smirk under a blink f69 | **34 f** (f0-33) |
| R10 | #06 26.30-27.27 (28 f) | cop, wide-eyed; not talking | half 0, closed 1-2, half 3; half 21, closed 22-23, half 24 (gap 21 f) | held | one dart f8-9 (INFERRED) | mustache held | none | 17 f |
| R11 | #06 0.00-3.37 (101 f) | two-shot. Boy = subject of the narration; cop = listener | boy: lids lower f62-63 (2 f) as part of the swap. Cop: **no blink in 3.4 s** | held | boy: eyes widen and look aside f95-101 | boy: sweat drop pops f57, 1 f before the mouth; grin shrinks over f57-62 (6 f, about 5 sizes); teeth f71 | boy: grin → worried by a 6 f mouth ramp + 2 f lids; worried → teeth (pop). Cop: none | boy **57 f**; cop **101 f** (only the head drifts) |
| R12 | #21 33.70-36.67 (89 f) | CEO, quote "Sir, this is your fifth neck injury this year." | closed f17-18 at talk onset, 1 f after the mouth starts; closed f80-81 at the end of the line. Neither has a half frame | held | held | smirk held f0-15 | none (talk only) | 16 f before talk; eyes and brows still for all 63 f of talk |
| R13 | #21 50.20-53.47 (99 f) | deadpan driver (known slow blink) | slow blink f25-35 (lids down over 3 f, closed, up over 4 f) | 0 changes | 0 | 0 changes | none | **61 f** |

## 3. Totals (Rick, 1,057 face-frames = 35.2 s)
**Lid closures: 30, or 0.85 per s.**
- About 12 of them hide a swap or are part of one. The other 18 are plain blinks: 0.51 per s, inside rule 573's 0.4-0.6.
- **24 of 30 closures (80 %) have at least one half-lid frame.** On these close faces that is more than "about half" in FACES_DYNAMICS. The usual shape is half 1, closed 2, half 1: 4 f in all.
- Doubles and clusters: R1 (triple), R4 (triple), R5 (double, 11 f apart), R2 (4 blinks in 2.5 s).
- Long gaps: the cop listener (3.4 s, none) and R3's talk (65 f, none).

**Expression swaps: about 18, or 0.5 per s per face (one every ~2 s).**
- Hidden under a closure: 10, about 55 %.
- Through drawn in-between frames: 3, about 17 %. These are R3 f75-77, R11's mouth ramp, and R6's mouth morph.
- Hard 1 f pops: 5, about 28 %.
- This sits close to rule 574, leaning toward blink-cover on close-ups.

**Parts of a swap are staggered, not changed on one frame.** In about 9 of the 18 swaps, one feature leads:
- The mouth changes 1 f before the lids close (R4 f30, R12 f16, R3 f109).
- Or the mouth or brows change on a closed frame (R7, R8 f4).
- Or they change on the half frame as the eyes open (R8 f22, R3 f53).
- Or a sweat drop pops 1 f before the mouth (R11).
- Accent features ease in over 3-6 f: tint ramp 5 f (R7), tears fade 3 f (R6), mouth shrink 6 f (R11).

**Brows.**
- They change mainly at swaps.
- Outside swaps, the only brow motion seen is follow-through on blinks: the brow dips with the lids and eases back over 4-5 f (R2, probe-measured).
- There were 2 single brow pops (R3).
- No idle brow wiggle was seen.

**Pupils.**
- Fixed inside an expression.
- Direction changes came with swaps (R7, R9, R11), plus 1-2 single darts (R10, R3; INFERRED).

**Talking (4 talk runs, 3.0 s).**
- The mouth changed on 58-89 % of frames (median about 70 %). This matches rule 575.
- Eyes and brows were still. Blinks fell at the talk onset or end (R3, R12) or mid-line (R1, R2).

**Listeners (not talking).**
- They do not cycle expressions.
- What they do: blinks (R5, R10), a rare dart, and long holds: R3 31 f, R11 cop 101 f, R13 61 f.

**Unchanged holds.**
- Typical run between events: 10-20 f (median 15 f).
- Runs of more than 1 s: 5 of 14 faces (R3, R9, R11 boy, R11 cop, R13). Together they cover 284 f, or 27 % of all face time.
- **So Rick's drawings do not "always move".** Events come in clusters, and frozen stretches of 0.5-3 s sit between them.

**Head on the card** (tracker; 540x960 px).
- Held Rick heads drift 0.1-0.65 px per frame (median of 9 clean shots about 0.4).
- The head is moving (more than 0.3 px) on 34-87 % of frames. The longest pixel-still run is 3-33 f.
- Several shots push in slowly: scale x1.05-1.9 over the shot (R1 1.31, R3 1.67, R9 1.94).
- This slow, constant drift is what keeps a frozen drawing from reading as frozen.

**Squash.**
- The sy/sx ratio changes only slowly, with perspective (sd of the frame-to-frame change 0.002-0.02).
- No squash pulse showed on any held face. The laugh pulse in FACES_DYNAMICS is the only known one (INFERRED: tracker resolution is about 1 %).

**Ghost or half-faded feature frames: 0 in 1,057.**

## 4. Ours: rvk4c, 5 held shots (333 face-frames, 11.1 s)
| # | Time | What happens |
|---|---|---|
| O1 | 4.10-4.77 (20 f) | worried face held 12 f → 4 f flick to a laughing face → pops back. No blink, no in-between |
| O2 | 12.00-16.17 (125 f) | eyepatch man. Pop f12, pop f30, turn f34. Then frozen 24 f holds broken by sibling flicks of 1 f (f58), 2 f (f84-85) and 1 f (f110). About 10 ghost or smear frames (f13, 27, 32-33, 73, 81, 101, 111, 124-125) |
| O3 | 16.33-17.83 (45 f) | about 6 pops in 1.5 s. Features fade to grey or ghost on about 18 frames (f2-4, 7-9, 14, 19-20, 23, 25, 27-29, 31-32, 35-36, 38). One 4 f "lines" squint face (f21-24) that may be meant as a blink (INFERRED) |
| O4 | 39.23-42.00 (83 f) | about 10 faces in 2.8 s; holds of 4-12 f, frozen. About 12 ghost frames (f6-7, 19, 22, 27-31, 34-35, 57-60, 64) |
| O5 | 44.70-46.67 (60 f) | about 5 pops; one frozen hold of 22 f (f13-34). About 7 faded or ghost frames (f2-3, 10-12, 48, 52) |

**Totals, ours.**
- **Swaps: about 33, or 2.7 per s.** That is 5x Rick's 0.5 per s. All are hard pops.
- **Blinks: 0 seen** (at most 1, INFERRED). Rick has 0.85 closures per s on close faces.
- **Drawn in-between frames: 0.** Instead, about 47 ghost or faded frames (14 % of face time; Rick 0 %). These are two faces mixed in one frame, or features at half opacity. G118 already flagged this as a bug against rules 574 and 578.
- **Sibling flicks of 1-4 f: 4 in about 5 s.** Rule 577 retired these (502's flicks).
- Holds between pops are pixel-frozen drawings: 12-24 f with no lid, brow or pupil change.
- Head motion on the card is 1.1-4.6 px per frame, against Rick's 0.1-0.65. The camera does the moving, and it moves faster.
- No talk run was sampled in these shots.

## 5. Gap list (Rick vs ours)
| Gap | Rick | Ours | Status |
|---|---|---|---|
| G151-1 Blinks missing | 0.85 closures per s on close faces; 0.51 per s plain blinks | 0 in 11 s | Rule 573 exists but is not in rvk4c. BUILD BUG |
| G151-2 Half-lid frames | 80 % of closures have 1 half frame in and/or out (4 f blink) | none | 573 says "on close-ups"; the number here is higher. REFINE 573 |
| G151-3 Swap churn | 0.5 swaps per s; holds of 10-35 f, sometimes 2-3 s | 2.7 per s; 1-4 f sibling flicks | 577 retired flicks; rvk4c still flicks. BUILD BUG |
| G151-4 Ghost or faded frames | 0 / 1,057 | 14 % of face frames | G118 + 574 + 578. BUILD BUG |
| G151-5 Staggered swap parts | about half of swaps: mouth leads 1 f, or features change on the closed or half frame; accents ease over 3-6 f | everything changes on one frame | NEW |
| G151-6 Brow follow-through on blinks | brows dip with the lids and ease back over 4-5 f | none | NEW |
| G151-7 Slow head drift on holds | 0.1-0.65 px per frame continuous drift, slow push-ins | frozen card, or a faster camera | NEW as a face rule (camera speed itself is 564/565) |
| G151-8 Listener stillness | listeners hold 1-3.4 s with blinks and drift only | n/a (no listener sampled) | Supports 577 |
| G151-9 Mouth-ramp in-between | swap mouths shrink or grow through 3-6 sizes (R11, R6) | pop | Partly 574 ("one in-between frame"). NEW: multi-frame mouth ramp |

## 6. Build recommendations (keyable numbers)
Numbers are at 30 fps.

**B1. Turn rule 573 on in the build (already approved; BUILD BUG).**
- Call `faces_rick.blink_plan` on every face of at least 70 px in 540 space.
- Target 0.5 plain blinks per s, plus the closures used by swaps.
- Check: the render must show at least 1 closure per 2 s of close-face time.

**B2. Blink shape (REFINES 573).**
- Close-ups (head at least 15 % of frame width): half 1 f, closed 2 f, half 1 f on 80 % of blinks. The other 20 % are closed 2 f with no half.
- Medium faces: closed 2 f with a half frame on about 50 % (573 as written).
- Half-lid drawing: the lid covers the top half of the eye at the same pupil position. For ring or wide eyes, use the eye squashed to an oval about 50 % tall (R4, R7).

**B3. Brow follow-through (NEW).**
- On each blink, lower the brow 1-2 px (in 540 space) on the closed frames.
- Return it over the next 4-5 f in 2-3 steps, on ones.
- No other idle brow motion.

**B4. Staggered swaps (NEW; adds to 574's three styles).**
- Blink-cover swap: the mouth changes 1 f before the lids close, or on the first closed frame. The brows change on a closed frame. The new eyes open through 1 half frame.
- Accents ease in rather than pop:
  - tint or blush: 5 f ramp
  - tears or sweat: fade out over 3 f
  - sweat drop: pops 1 f before the face change
- A mouth that changes size (grin to flat) shrinks over 4-6 f through 3-5 sizes. Use the talk_plan mouth sizes.

**B5. Kill sibling flicks and pops in holds (rule 577; BUILD BUG).**
- No face change shorter than 6 f, except the 1 f half frames and closures above.
- Target swap rate: 0.3-0.7 per s per featured face. Hold each expression 10-35 f at least, and up to 2-3 s for listeners or deadpan.

**B6. Swap without ghosting (574/578 + G118; BUILD BUG).**
- Every frame shows exactly one drawn face at full opacity.
- Check: in the face crop the ink stays at least 80 % as dark as the shot median on every frame. Ours fails on 14 % of frames.

**B7. Living holds (NEW face rule).**
- A held face drifts on the card 0.1-0.6 px per frame (540 space), or about 0.2-1 px per frame at 1080.
- The drift is smooth and continuous, so the head is never pixel-still for more than about 1 s.
- Use a slow push-in of about 5-30 % over the shot where the camera allows (R1, R3, R9).
- No squash pulses on held faces (the laugh pulse is the exception).

**B8. Listeners (follows 577).**
- Non-talking characters in frame get blinks (B1-B3) and drift (B7) only.
- No expression cycling. At most 1 eye-dart (2 f move) per about 3 s (INFERRED rate, 2 cases).

**B9. Talk (575, unchanged).**
- Mouth changes on about 70 % of frames; eyes and brows still.
- Put the blink at line onset or end: 1 closure in the 3 f around the first or last mouth frame, as in R3 and R12.

## 7. Files
- `g151_rick_alive.jpg`: 4 Rick strips, every frame:
  - #11 fisherman blink + brow dip
  - #11 clerk 15 f flash with oval in-betweens
  - #16 swap under a blink + tint ramp
  - #06 sweat pop + 6 f mouth ramp
- `g151_ours_pops.jpg`: rvk4c 1 f and 2 f flicks (13.93, 14.80-14.83), faded or ghost features (16.40-16.83), 4 faces in 20 f (39.23-39.87).
- Scratch and tools (not copied): /root/g151/
  - ftrack.py: ECC head stabiliser
  - zsheet.py, strip.py: sheets
  - fmet.py, fev.py: feature-band probes
  - *_m.json: per-frame metrics

## G158 test clip (Dec 7 2026, agent face-life-clip)
- **Files.** Clip: `g158_face_life_v2_vs_rick.mp4` (Rick #11 26.0-30.0 s, R3, on the left; ours on the right; 120 f, 1080x960). Strip: `g158_face_life_v2_strip.jpg` (Rick R3 f48-67; ours f60-79 and f96-115). Script: `kit/face158/face158.py`. Scratch: /root/g158/.
- **Build.** The G154 teacher cards are used as 2D composites: brows, eyes and mouth bands are cut and pasted into one card per frame state. Composites are written to a temp tex folder (symlinks over /root/cc/tex, with `L.TX` pointed there). Every frame shows exactly one full-opacity card. The clip uses 22 cards. 540x960, Cycles 12 spp, 30 fps, no motion blur.
- **Timeline** (ours). Frames are counted from 0.
  - f0-61: talk. The base face is deadpan_tick. Two phrases (f7-22, f28-57) use `faces_rick.talk_plan` on ones over 6 mouth sizes: tick, pursed, o, teeth, lens, D. Eyes and brows stay still.
  - Blink at line onset: half f3, closed f4-5, half f6.
  - f63-66: deadpan → smile under a blink. The smile mouth leads by 1 f (f63). Lids close f64-65 with the smile brows drawn already. The new eyes open through a smile half-lid frame (f66).
  - f67-119: listening. Eye dart f84-85, 2 f, then held. Blink f98-101 (half, closed 2, half; the eyes return to centre under it). Blink f112-114 (closed 2, half out, no half in).
  - Every blink: brows dip 6 card px (about 1.5-2 px at 540) on the closed frames and ease back over 4 f (6, 4, 2, 0).
- **Measured on our frames.**
  - 4 closures in 4 s (1.0 per s; 1 of them is the swap). 6 half-lid frames.
  - 1 expression swap. No change shorter than 6 f outside blinks and talk.
  - 0 ghost or sibling frames, checked by eye on all 120.
  - Head drift: median about 0.3 px per f (dark-mass centroid, rough). Slow sines on the head pivot plus a ±1.1° roll, and a camera push-in of about 14 %.
- **Not done** (G151-9 and B4 accents): no multi-frame mouth ramp, no tint or sweat ramps. Half-lid frames are generated for the smile and deadpan eyes only.

## G161 face accents (Dec 7 2026, written 23:40Z, agent face-accents; rule 633)
- **Files.** Clip: `g161_face_accents_v1_vs_rick.mp4` (1080x960, 180 f, 6 s). Rick is on the left: #14 5.0-8.0 s (emperor blush and tears), then #06 0-3.0 s (R11 sweat pop and mouth shrink). Ours is on the right. Strip: `g161_face_accents_v1_strip.jpg` (152 KB; Rick vs ours on the same frame numbers). Code: `kit/face161/facelife161.py` (helpers) and `kit/face161/face161clip.py` (clip). Half-lid and closed-lid cards: /root/g161/tex/ (84 faces x 8 angles x 2 = 1,344). Scratch: /root/g161/.
- **Half-lid drawings for every eye type.** `facelife161.EYE_TYPE` puts each of the 84 card faces in one eye class, and the planner picks the drawing from that class:
  - lid, dot, squint: the lid covers the top half of the eye, with a lid stroke across the middle. The pupil stays where it was.
  - ring, almond, arc, chevron: the eye is squashed to 50 % height about its centre and the ink is thickened again (B2).
  - closed eyes and faces with no eyes (back, cool_shades, sleepy, wince, squeeze, rage_red and others) use the face itself, so they get no blink.
  - The closed drawing is one lid curve, stroke 0.033 W. Cards are named `<face>_half@<ang>` and `<face>_shut@<ang>`.
  - Known weak drawings: angry_squint half is scrappy; on side_eye, wink_grin and innocent the stray eye or brow mark at the card edge gets a lid as well.
- **Blink planner** (`plan_face`, `blink_events`, `patch_finish(L)` for lib.py scenes).
  - Rate: 0.50-0.85 closures per s, with the swap covers counted. Each shot's rate is jittered ±15 %.
  - Timing is irregular: stratified slots, 25 % of blinks are doubles 3-11 f after the last one, and some holds get none.
  - Shape on close-ups: half 1 / closed 2 / half 1 on 80 %; the rest are closed 2 with a half out, or closed 2 alone. Medium faces get a half frame about 50 % of the time.
  - Swaps: `cover=0.5` puts half of them under a blink. On a covered swap the new mouth leads by 1 f on the frame before the lids close; the closed frames carry the new brows; the new eyes open through their own half drawing.
  - Arc, chevron and closed eyes blink only inside swaps.
  - Brows dip 6 card px on closed frames and ease back 6, 4, 2, 0.
  - `patch_finish` keys each face's own `_half` and `_shut` cards (fallback `blink<ang>`). It does not do brow dips; those need the 2D Composer.
- **Accent onsets measured on Rick** (in-shot onsets only; blushes that are already on when a cut or crossfade brings them in do not count):
  - **Blush.** One in-shot onset found: #14 emperor f176-178, at 59 / 72 / 100 % of the settled pink area. **So 3 f, ease-out, not the 5 f in B4.** The other cases arrive already on through a cut or crossfade: #05 f458-463, #14 courtier f675-678, #10 f1204-1208. G117's "on/off in 1 f" is roughly right: the first frame is already more than half.
  - **Tears.** Ease in over 3-5 f: #14 emperor f194-196 (3 f) and #14 courtier f701-706 (5 f, about 10 / 35 / 60 / 65 / 75 / 100 %). They fade out over 3 f (R6). Build value: 4 f, linear.
  - **Sweat.** Pops on in 1 f: R11 f57, 1 f before the mouth; #25 f406, on the head-turn frame. It pops off in 1 f (#25 f444). #21 f209 arrives on through a cut.
  - **Tint.** 5-6 f, ease-out (R7, G117). Unchanged.
  - Mouth shrink (R11): 5 in-between sizes, then the new mouth = 6 f. Width .98 .96 .93 .87 .72, height .95 .90 .86 .73 .50. The lids go half for 2 f as the new face lands.
- **Clip timeline** (ours; 540x960, Cycles 4 spp, which was lowered because the CPU was shared). It is planned to line up with the Rick frames:
  - f25: deadpan → laugh under a blink. The laugh mouth leads on f25; closed f26-27; arc half f28. Blush comes in on f25-27 (.56 / .89 / 1).
  - f45-48: tears ease in (.25 / .5 / .75 / 1) and stream on a 3 f loop.
  - f92: → grin under a blink. Tears fade out over f92-94, and the blush goes off on the closed frame.
  - f145: sweat pops. f146-150: the grin shrinks through 5 sizes. f151: frown, with lids half on f151-152.
  - Plain blinks fall on f10, f119 and f167 (half 1 / closed 2 / half 1).
- **Measured on our frames** (`tools/check.py` and by eye on all 180):
  - 5 closures in 6 s = 0.83 per s, all with half frames. 2 of the 3 swaps are under a blink; the third is the mouth ramp.
  - Gaps between closures: 15, 67, 27 and 48 f. The 67 f gap is the laugh, whose arc eyes do not blink.
  - 0 ghost or faded-ink frames (ink p5 is steady at 44). The only part-opacity frames are the tear ease-in and fade-out, and Rick does the same.
  - 0 sibling flicks (no expression shorter than 6 f). Expression runs: 26, 67, 58 and 29 f.
  - Every pixel change in the face matches a planned card change.
  - Head steps: median 0.21 px per f. The one 1.5 px reading at f92 is the skin-mask metric reacting to the grin mouth; by eye the head does not jump.
- **Still open.**
  - Blush n=1 in-shot (more Rick examples needed).
  - `patch_finish` has not been tried in a full lib.py scene yet.
  - ¾-angle lid cards are only partly clean. On the @L2 sheet the half drawing smears or doubles the mouth on manic_grin, oh, ouch, look_up, panic_rings and sad_tilt: at that angle the eye mask catches mouth ink. @F is clean on all 84 faces, and the clip uses @F. Fix this before using ¾ half-lids: clip the eye mask to the eye band.

## G164 fixes (Dec 8 2026, agent fix-faults)
- **Cause of the ¾ smear.** The mask was not the problem; the "no eyes" render was. `facelife161.render` stripped the eye polys and then sent the stripped trace through the faces152 turn path. There, `look()` (@L1-3 and @R1-3, every face without a `_3q` trace) re-centres the mouth under the eyes and slides the eye group. With no eyes, it read the brows as eyes, so the mouth and brows moved. On `smile`, which has a `_3q` trace, `cast._mirror_trace` re-centred the stripped trace on fewer polys. The full card minus the no-eyes card then held mouth ink, and the half/shut drawing smeared it. The shut cards were hit too.
- **Fix** (`kit/face161/facelife161.py`, `render`). Each part is tagged on the untouched trace. The FULL trace goes through brow clearance and `look()`, or is pre-mirrored for `_3q`, and only then are the tagged parts dropped. The result is drawn with the pre-patch head, so the turn is not applied twice.
- **Result.** All 84 faces x 8 angles were regenerated into /root/g164/tex/ (1,344 half and shut cards); `facelife161.TEX` now points there. Cards that change pixels in the mouth zone (rows > 690) against the base card: 221 in G161, 0 in G164. The 168 @F cards are byte-identical to G161.
- **Check sheet:** `g164_halflid_angles_check.jpg` (84 faces, half @L2 | @R2). Still weak, as in G161: angry_squint, and the stray edge marks on side_eye, wink_grin and innocent.
