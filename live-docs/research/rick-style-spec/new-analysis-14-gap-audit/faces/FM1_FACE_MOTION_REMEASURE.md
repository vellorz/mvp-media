# FM1 Face motion re-measure: what actually moves on Rick's faces, frame by frame
Dec 8 2026. Measurer: Claude (agent FM1). Grade: GUIDANCE. This is an independent second pass. G151 was read only after the first pass was done.

Owner complaint: "we jump from static facial expressions from one to another... his character faces and facial expressions basically constantly move."

**Short answer.** The owner is right about what he sees on screen, and G151 is right that the face *drawing* often holds still. Both are true at once:
- On **84 % of face-frames, something about the face changes on screen** (the drawing, the head's position/size/tilt, or both). Only 16 % of face-frames are fully still.
- The drawing itself changes on about **1 frame in 3** (33 %). The other two-thirds of the motion comes from the **head moving in the frame**: the camera drifts or pushes in on 70 % of face-frames, and the head moves against its background (bob, tilt, lean, nod) on about 61 %.
- When the drawing does change, it changes in **bursts of 2-8 frames drawn on ones** (median 4 f), about **2 bursts per second**, not in single-frame pops. A swap is usually a short sequence: blink or squint, a drawn in-between, then the new face, with mouth/brows/eyes arriving on different frames.
- Swap rate in these 25 shots is about **1.1 per second** (G151: 0.5), and lid closures about **0.95 per second** (G151: 0.85).

The single biggest thing we are missing: **our faces are pasted on a still head in a still frame, and changes arrive as one-frame pops.** Rick's head almost never sits still on screen (camera drift + head bob/tilt), and each expression change is a 3-8 frame drawn burst.

---

## 1. Method
- **Videos** (none overlap G151): #01, #02, #04, #07, #09, #12, #15, #17, #22. (#24 was copied and cut-detected but not used for face logs.) Videos copied to /root/fm/, all frames extracted at full 1080x1920 (30 fps). Nothing was copied to any git repo.
- **Shots.** 27 shots tracked automatically (1,703 face-frames, 56.8 s); 25 of them also logged by eye, every frame (1,633 face-frames, 54.4 s). Mix: 9 close-ups (head >= 35 % of frame width), 12 medium (20-35 %), 4 wide/two-shot (< 20 %). 8 talking shots, 17 not talking (listening, reacting, narrated-about).
- **Head tracker** (/root/fm/scripts/face.py). Template-matches the head frame to frame with a search over shift, scale (±3 %) and rotation (±2 deg per frame). Each frame is warped back to a fixed 200 px head width, so the face stays still in the crop and only drawing changes are left. It records head centre, width (scale) and tilt per frame.
- **Drawing-change probe.** Dark-ink mask inside the head (85 % radius), compared with the previous frame with a 1-px tolerance. A frame counts as a drawing change when 60 or more ink pixels (at 200 px head width) appear or disappear. Calibrated by eye: identical drawings score 0-50 (JPEG noise), the smallest real change (a lid going to half) scores 200+. The probe was checked against the eye log on every shot; one shot (s04b2) was hand-corrected because the neighbour character's face leaked into the crop.
- **Camera vs character.** Background shift per frame measured by phase correlation on the frame with the character masked out. "Camera moving" = background shifts > 0.75 px or the head scale changes > 0.3 % between frames. "Head moves vs background" = the head's move minus the background's move > 2 px, or a tilt change >= 1 deg.
- **Viewing.** Every-frame zoomed strips (head-stabilised) and fixed-crop strips with a grid (to see head motion against the body) were read by eye for each shot.
- Dissolve frames at shot ends were cut out of all counts.

## 2. Per-shot log
Size: C = close (head >= 35 % frame width), M = medium, W = wide. "Draw %" = frames where the drawing changes. "Head %" = frames where the head moves on screen (camera or character). "Any %" = either. Swaps and closures counted by eye.

| Shot | Video, time | Face | Size | Talk? | Draw % | Head % | Any % | Swaps | Closures | What happens (frames are video frame numbers) |
|---|---|---|---|---|---|---|---|---|---|---|
| s01b | #01 8.0-9.8 s | rival in field | M | no | 15 | 20 | 22 | 1 | 0 | f243-252: smirk -> evil grin as a **10-frame drawn morph on ones**: mouth opens (243), widens (245-246), teeth drawn in (249-251), brows lower and eyes narrow at the same time. Then frozen 43 f; camera still too. |
| s01c | #01 14.2-16.0 s | farmer | M | no | 41 | 93 | 94 | 2 | 2 | Blink half/closed/closed/half (427-430); the mouth swaps to a smaller drawing inside the blink. Second closure 440-444 is a swap to angry; sweat drop removed on 443. Slow push-in all shot. |
| s01d | #01 20.0-21.0 s | farmer | C | yes | 45 | 31 | 52 | 1 | 2 | "What are you doing?": head turn drawn as the **whole feature group sliding across the head**, ~0.05 hw sideways and ~0.10 hw down over f601-609, with two lid closures (603-604, 607) on the way, then 3 talk mouths. |
| s01g | #01 15.0-16.0 s | farmer | C | no | ~35 | ~60 | - | 2 | 1 | 454-457: brows and mouth shift to a smug look over 4 f. 464-469: squint (465-466) -> wink-grin (467) -> eye opens wide (468-469): a 6 f swap with 2 drawn in-betweens. |
| s02a | #02 9.9-11.2 s | clerk | C | no | 26 | 32 | 55 | 1 | 2 | Push-in settles, then blink 311-314 (half, closed, half, open) and a second closure 317-320 that leaves the right brow raised. 15 f frozen holds either side. |
| s02b1 | #02 12.0-13.8 s | guard (eating) | M | no | 43 | 93 | 94 | ~7 | 2 | Restless: chewing mouth changes 361-364, grin pulses 371-372, 377-378; blink-swap 384-390 via closed lines and a half frame; laugh arcs from 399. |
| s02b2 | #02 12.0-14.0 s | guard (moustache) | M | yes | 51 | 59 | 73 | ~4 | 3 | Talk: mouth bursts on ones (375-379, 394-408), 2-6 f holds between, brows re-drawn twice inside the line (371, 378). |
| s02d | #02 20.7-21.9 s | clerk | C | no | 25 | 94 | 94 | 1 | 2 | Right brow raises 1 f before a 4 f blink (635 brow, 638-641 blink); second blink 653-656. Camera drifts every frame. |
| s02e | #02 62.0-64.1 s | knitter | C | no | 19 | 84 | 94 | 2 | 1 | 34 f frozen smile (1860-1893) while the camera drifts. Blink-swap to bored 1899-1901. Then **8 f escalation on ones** 1916-1923: squint, squeeze, wavy mouth, teeth, wide ring eyes. |
| s04a | #04 0.0-0.7 s | chef | C | no | 0 | 100 | 100 | 0 | 0 | Drawing frozen; the camera pans and pushes every frame. |
| s04b1 | #04 8.0-11.3 s | captain | M | yes | 63 | 99 | 99 | 4 | 4 | Talking: mouth on ones/twos; head bobs; turn 280-283 (feature slide), blink-swap to squint 297-300, swap via closed 316-320, swap 331-334. |
| s04b2 | #04 8.0-11.3 s | chef (listener) | M | no | 4 | 98 | 98 | 0 | 1 | Same shot. Drawing frozen 100 f except **one blink** (295-298: half, closed, half). Camera drift + head sway keep it moving on screen. |
| s04c1 | #04 13.3-16.0 s | captain | M | yes | 59 | 54 | 76 | 1 | 2 | Blink 414-417 (half, closed 2, half). Then blink-swap into a yell 423-429: wavy mouth, lines, angry brows, open yell. Yell mouths alternate every 1-2 f. |
| s04d | #04 46.2-48.0 s | chef | M | no | 35 | 100 | 100 | 3 | 2 | Blink 1386-1387 then blush appears; head turn 1410-1419 drawn as a feature slide with a closed frame (1413). |
| s07a | #07 10.0-13.6 s | cowboy | M | yes | 22 | 74 | 78 | 0 | 3 | "he just nods": **head tilts ~10 deg and the face group drops ~0.07 hw over 4-7 f, holds 8 f, returns over 7 f** (fixed-crop measured). Talk 384-402: 4-5 mouth drawings, each held 2-4 f. Eyes still apart from 2 closures. |
| s07b1 | #07 35.4-36.7 s | photographer | M | no | 24 | 68 | 68 | 1 | 1 | Swap through a blink with a squashed-oval in-between (1066-1068), sweat drop, camera recoils. Then 28 f frozen. |
| s09a | #09 0.2-3.3 s | narrator kid | M | no | 14 | 63 | 66 | 2 | 3 | Blinks 24-27, 36-41; blink-swap 60-64 into ring eyes; wink-swap 88-94. 20-30 f holds with constant slow camera drift. |
| s09b | #09 14.2-16.6 s | kid | C | no | 31 | 49 | 59 | 3 | 3 | Blink-swap to wide grin 427-431 (half lid, line, oval, ring); swap back 447-451; **"gets suspicious": 7-frame progressive squint 488-497**, brows tilt and lids narrow a little each frame. |
| s09c | #09 24.2-27.6 s | kid at ATM | M | no | 37 | 88 | 91 | 5 | 4 | Chain of swaps every 10-20 f, almost all through a closed or squint frame (737-740, 747-750, 765-767, 792-798). Sweat drop pops in at 788. |
| s12a | #12 3.5-4.5 s | old king | C | no | 0 | 87 | 87 | 0 | 0 | Drawing frozen 31 f (laughing grin). The camera pushes in 40 %. |
| s12b | #12 14.2-16.0 s | old man | M | yes | 28 | 74 | 80 | 3 | 0 | Laugh: mouth swaps 427-428, 456-457, 464-469 (open laugh -> grin over 5 f). Eyes held as arcs. Camera moves all shot. |
| s15b | #15 39.5-43.3 s | pirate | M | no | 23 | 100 | 100 | 4 | 3 | 30 f smirk hold, swap to shocked 1215-1218 (closed 2 f + oval in-between), 26 f hold, swap back 1247-1250, blink 1259-1262, squeeze `><` 1281, mouth to wavy 1286-1287. Camera never still. |
| s17a | #17 0.0-2.7 s | guard (moustache) | M | no | 21 | 99 | 99 | 6 | 5 | Most restless face: swaps every 10-15 f, each through a closed-lid or squint frame; sweat drop 61-82. |
| s22a1 | #22 10.2-12.9 s | helmet commander | C | yes | 75 | 80 | 95 | 3 | 3 | Talk: new mouth drawing on 3 of 4 frames (ones and twos); **brows and eyes re-drawn on stressed words** ("fighting" 321-327: brows go angry over 4 f); blink 322-324. |
| s22b1 | #22 34.8-36.7 s | sailor | M | yes | 55 | 55 | 75 | 2 | 2 | Talk mouths on ones/twos; blink-swap to wide eyes 1080-1082 on a stressed word; arm gestures. |

Automatic-only shots (tracked, not logged frame by frame): s01a (#01 5.2 s, push-in; any 91 %), s01e (#01 21.1 s; any 97 %), s01f (#01 34.3 s; any 94 %).

## 3. Totals
All numbers MEASURED unless marked. Weighted by frames.

| Measure | All (n = 27 shots, 1,703 f) | Talking (8 shots) | Not talking (19 shots) |
|---|---|---|---|
| Face drawing changes this frame | **33 %** | 50 % | 24 % |
| Head moves on screen this frame (camera or character) | **78 %** | 71 % | 82 % |
| **Anything on the face/head changes** | **84 %** | 82 % | 85 % |
| Fully still (same drawing, same place) | **16 %** | 18 % | 15 % |
| Only the head moves (drawing held) | 51 % | 32 % | 61 % |
| Only the drawing changes (head still) | 6 % | 11 % | 3 % |

- Camera moving (background shifts or scale changes): **70 %** of face-frames.
- Head moving against its background, or tilting: **61 %** of face-frames. (Includes parallax under camera moves, so it overstates pure character motion a little. INFERRED: true head bob/sway alone is roughly 30-40 %; the body-band check gives 0-38 % per shot.)
- Drawing-change bursts (changes with gaps of at most 1 f): **1.7 per s** when not talking, **2.3 per s** when talking. Burst length median **4 f**; 25 % are 1 f (mostly half-lid frames), 50 % are 3-8 f, 10 % are 10+ f (talk runs, morphs).
- Unchanged-drawing runs between changes: median **2 f**, 75th percentile 6 f, 90th percentile 14 f, max 54 f. Time spent inside holds of 15 f or more: **36 %**; holds of 30 f or more: **19 %**.
- Swaps (by eye, 25 shots, 54.4 s): **58, about 1.07 per s per face**. About 70 % go through a closed or squinted lid frame, about 20 % are multi-frame drawn morphs (mouth or brows change over 3-10 f), about 10 % are single-frame pops (mostly on talk stresses).
- Lid closures (by eye): **51, about 0.94 per s**. Shape on close and medium faces: half 1 f, closed 1-2 f, half 1 f (4 f total) on most; 2 of 3 come with a swap or a brow change.
- **Line boil: none.** Between two identical drawings the ink is pixel-identical within 1 px (probe 0-50 px of 40,000). Rick does not jitter lines.
- Ghost or half-transparent feature frames: 0 (agrees with G151). In-betweens are always real drawings.

### What makes a face-frame "move" (share of all face-frames)
| Source | Share | Notes |
|---|---|---|
| Camera drift / push-in / pan only | ~35-40 % | Constant slow drift (median 1-3 px/f at 1080) or push-ins of 5-95 % scale over a shot. INFERRED split from the 51 % "head-only" frames. |
| Character head bob, sway, tilt, nod, lean | ~15-20 % | Measured nod 10 deg; feature-group slides 0.05-0.10 hw on turns. |
| Talk mouth | ~15 % of all frames (50 % of talk frames) | Ones and twos. |
| Swap bursts (with in-betweens, blink-swaps) | ~12 % | 1.07 swaps/s x ~4-6 f each. |
| Plain blinks (no swap) | ~3 % | ~0.3/s x 4 f. |
| Accents (sweat drop, blush, tears) | < 2 % | Pop on with a swap, or one frame before it. |
| Nothing | 16 % | |

## 4. What moves, part by part
1. **Expression swaps.** About 1 per second per featured face (MEASURED n = 58). The usual form is a 3-6 f burst: one feature leads (a brow, or the mouth) by 1-2 f, the lids close or squint for 1-2 f, a drawn in-between (half lid, squashed oval eye, half-open mouth, wavy mouth) for 1 f, then the new face. Some swaps are pure morphs with no closure: #01 smirk -> grin over 10 f on ones; #09 squint progression over 7 f; #12 laugh-to-grin mouth over 5 f.
2. **Mouth during talk.** New mouth drawing on 50 % of talk frames overall, 55-75 % on the most animated talkers (s22a1, s22b1, s04b1). Mostly ones and twos, with 2-6 f holds at phrase ends. Shapes cycle through about 4-6 drawings per line: closed/line, small o, teeth row, open oval with tongue, wide grin. The mouth stays in the same place; size changes with the shape. It closes to a line or small mouth between phrases, not between every word. The cowboy (s07a) is slower: 4-5 drawings held 2-4 f each.
3. **Brows.** Change at almost every swap. During talk they are **re-drawn on stressed words** (s22a1 "fighting", s02b2 twice per line, s04b1): from flat to angled over 1-4 f, about 0.03-0.06 hw of rise or tilt. A single brow raise often comes 1 f before a blink (s02d 635). (This differs from G151, which saw eyes and brows still during talk.)
4. **Eyes/pupils.** Pupils mostly fixed inside an expression. Looks change by swap (ring eyes, side-eye). Squint changes are drawn as progressive narrowing over 4-7 f (s09b).
5. **Feature-group slides.** On head turns the whole face group slides across the head: 0.05-0.10 hw over 4-9 f, usually with 1-2 lid closures on the way (s01d, s04b1 280-283, s04d 1410-1419). On the nod (s07a) the group drops 0.07 hw while the head tilts 10 deg.
6. **Head motion.** Talkers bob and sway with gestures (s04b1, s22b1). The nod in s07a: tilt to 10 deg over 4-7 f, hold 8 f, back over 7 f. Listeners (s04b2) sway only a little; their screen motion is mostly camera.
7. **Line boil.** None (see totals).
8. **Accents.** Sweat drops pop on with a swap and disappear in one frame (s01c 443, s09c 788, s07b1). Blush appears right after a blink (s04d 1388). No motion lines on faces in this sample.

## 5. Comparison with G151
| G151 finding | FM1 | Why |
|---|---|---|
| Blinks/closures ~0.85 per s | **Agree** (0.94 per s) | Same shape: half, closed 1-2, half. |
| Swaps ~0.5 per s | **Disagree: ~1.1 per s** | G151 picked held, one-face shots. FM1 sampled any face shot, including reacting and talking faces, where swaps come every 10-20 f (s09c, s17a, s04b1). |
| Mouth leads by 1 f; staggered parts | **Agree** | Also seen: a brow leads by 1 f (s02d), and a sweat drop goes in the same frame as a swap. |
| Eyes and brows still during talk | **Disagree** | Brows and eyes are re-drawn on stressed words in 3 of 8 talk shots. |
| Holds of 0.5-3 s; "drawings do not always move" | **Partly agree** | The drawing holds 15 f or more for 36 % of face-time, and 30 f or more for 19 %. But the median gap between drawing changes is only 2 f, and the face moves on screen on 84 % of frames. |
| Slow head drift 0.1-0.65 px/f (540 space) | **Disagree on size** | Here median head speed is 1-8 px/f at 1080 (0.5-4 px/f at 540) and the camera moves on 70 % of frames. Push-ins of 20-95 % within a shot are common. G151 picked "body held" shots, which filtered out the motion the owner is seeing. |
| No ghost frames, no squash pulses | **Agree** | Also no line boil. |
| Multi-frame mouth ramp | **Agree and extend** | Whole-face morphs over 5-10 f drawn on ones (s01b, s09b, s02e). |

**Why the owner sees constant motion:** in his view a "face" includes where it sits and how it is framed. Rick's face drawing holds for whole seconds sometimes, but during those holds the head is nearly always drifting, pushing in, swaying or tilting, and the holds are broken by 3-8 f bursts rather than 1 f pops. G151 measured the drawing on stabilised, body-held shots, so it removed most of this motion before counting.

## 6. BUILD RECIPE (30 fps; distances as a fraction of head width, hw)
**R1. Never park a face (most important).** MEASURED (n = 27 shots).
- Something must change on the face on at least 80 % of face-frames.
- The head is never fully still for more than 15 f (fully-still share 16 %; MEASURED).
- Camera on every face shot: slow drift 0.003-0.01 hw per frame, plus a push-in of 5-40 % over the shot (MEASURED range 3-95 %, median ~30 %).
- Character head sway during holds: 0.005-0.02 hw per frame with direction changes every 20-40 f. INFERRED from tracker traces.

**R2. Talk mouth.** MEASURED (n = 8 talk shots).
- New mouth on 50-75 % of talk frames, on ones and twos; at most 3 f per mouth inside a phrase; 4-8 f closed or small mouth at phrase ends.
- 4-6 mouth drawings per character, in non-repeating order (no A-B-A-B).
- Mouth position fixed; size follows the shape.

**R3. Brows during talk.** MEASURED (n = 3 of 8 talk shots), rate INFERRED.
- On each stressed word (about every 1-1.5 s), re-draw brows: rise or tilt 0.03-0.06 hw over 1-2 f, hold for the word, ease back over 3-4 f, or keep as the new expression.

**R4. Swap transitions with in-betweens.** MEASURED (n = 58).
- Rate: 1 per s per featured face (0.6 per s for listeners, 1.5 per s for reactors).
- Blink-swap (70 %): f0 one feature leads (brow or mouth); f1 lids half; f2-3 closed (new mouth drawn here); f4 new eyes half or squashed oval; f5 new face. Total 5-6 f.
- Morph swap (20 %): 5-10 f on ones; mouth opens or narrows in 3-5 sizes; brows and lids change in 2-3 steps at the same time.
- Hard pop (10 %): only on a stressed talk word.
- Accents (sweat, blush): on with the swap frame or the frame after the closure; off in 1 f.

**R5. Blinks.** MEASURED (n = 51 closures).
- 0.9-1 closures per s in total, of which about 1/3 are plain blinks (0.3 per s) and 2/3 carry a swap or brow change.
- Shape: half 1 f, closed 1-2 f, half 1 f.
- Optional brow lead: a single brow lifts 0.03 hw 1 f before the blink.

**R6. Eye darts and squints.** MEASURED (n = 3), rate INFERRED.
- A squint is a 4-7 f progression: lids narrow about 15 % of eye height per frame; brows tilt 3-5 deg per frame.
- Look changes go through a swap, not a slide of the pupils alone.

**R7. Face-group slide (head turn).** MEASURED (n = 4).
- Slide all features 0.05-0.10 hw sideways (plus 0-0.10 hw down for a look-down) over 4-9 f on ones, ease out.
- Put 1-2 closed-lid frames inside the slide.

**R8. Head bob, nod and tilt.** MEASURED (nod n = 1, bob n = 3), period INFERRED.
- Nod: tilt to 8-10 deg (or drop 0.05-0.07 hw) over 4-7 f, hold 6-8 f, return over 6-7 f.
- Talk bob: 0.02-0.04 hw on stressed words, period 15-25 f.

**R9. Holds.** MEASURED (n = 154 hold runs).
- Drawing holds: median 2 f between changes inside bursts; 36 % of face-time in holds of 15 f or more; 19 % in holds of 30 f or more; longest 54 f.
- Never hold a drawing longer than 2 s, and never hold it with a frozen head and camera.

**R10. Ink.** MEASURED.
- No line boil, no opacity fades. Each frame is one full-strength drawing.

## 7. Files
- `fm1_swap_inbetweens.jpg`: #01 10-frame smirk-to-grin morph; #09 7-frame progressive squint.
- `fm1_blinks.jpg`: #01 blink with a mouth swap inside it; #15 swap through closed lids and a squashed-oval in-between; #02 brow raise leading a blink.
- `fm1_turn_nod.jpg`: #01 feature-group slide on a head turn; #07 nod (fixed crop: head tilt and feature drop).
- `fm1_talk.jpg`: #22 talk with brows re-drawn on a stressed word; #04 blink-swap into a yell; #02 talk bursts.
- `fm1_holds_camera.jpg`: #04 listener chef with a frozen drawing but a constantly moving camera; his only blink; #02 39 f hold then an 8 f escalation.
- Scratch (not copied; contains Rick frames): /root/fm/ (scripts in /root/fm/scripts: face.py tracker and probe, final.py totals, summ.py, featc.py, zoom.py, fixed.py).
