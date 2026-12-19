# Rick (@RicksClips3000) whole-body TURN recipe — for the Blender post-pass

Sources: inventory `new-analysis-5/inventory/occurrences_actions.csv` (31 `vocab==turn` rows, 1 excluded = 22 C10 f379-389 which is a head tilt with face swaps, not a facing change), plus 2 turns found by grepping/looking at frames that are not in the inventory (12 yellow coworker f700, 22 craftsman back-view carry f376-389 per log line 367). 7 videos, 13,225 frames (440.8 s), 129 shots.
Visually checked from extracted frames: **24 turns in all 7 videos** (list below). Frame numbers are 1-based like the csv.
MEASURED = counted on the frames (or taken from the log and confirmed on the frames). INFERRED = a judgment or generalization from the measured cases.

## Recipe table

| # | Parameter | Value | n / spread | Label |
|---|---|---|---|---|
| 1 | Turn method | **Swap to a new drawing (new card texture/pose).** Never rotate the 2D card in 3D, never squash/stretch it | 24/24 checked | MEASURED |
| 2 | Pure snap (0 in-betweens, A→B on the next frame) | **~65 %** of turns | 20 of 31 (inventory 1-f and 2-f rows that the frames show have no in-between) | MEASURED |
| 3 | 1 in-between drawing (3/4 or back-of-head between A and B), on ones | **~20 %** | 6/31: v03 f1422, v03 f1014-16, v22 f469, v22 f191-193, v24 f1034, v12 f1459-61 | MEASURED |
| 4 | Redraw on ones, 3-4 drawings | **~10 %** | 3/31: v14 f144-148 (5 f), v24 f414-417 (4 f), v12 f693-697 (head snap + 4 f body follow) | MEASURED |
| 5 | Smooth tween (slide/rotate a head layer) | **~3 %**, only small head angles | 1/31: v22 f1765-1772 (8 f) | MEASURED |
| 6 | Drawings on twos | **never seen**: every in-between is on ones | 0/10 multi-frame turns | MEASURED |
| 7 | Duration (first changed frame → last changed frame) | **1 f** median; 2-3 f with an in-between; max 5 f (ignoring the one 8-f tween) | 1 f: 20, 2-3 f: 6, 4-5 f: 3, 8 f: 1 | MEASURED |
| 8 | Lead part | **Whole figure (head + torso + arms + hat) swaps on the same frame** in most turns | ~17/31 | MEASURED |
| 9 | Head-only turn (body card rigid) | ~23 % | 7/31 (v03 f1422, v24 f1034, v10 f257, f265, v14 f1170, f1397, v22 f1765) | MEASURED |
| 10 | Head leads body | **+1 to +2 f** when it happens | v12 f1460→1461 (1 f), v22 f191-192 → body f193 (2 f), v12 f693 head → body f694-697 | MEASURED (n=3) |
| 11 | Eyes lead head | eyes glance to the new direction **2 f** before the head swap | v14 GB f1256 → head f1258 (n=1); plus a pupil-direction swap is common | MEASURED n=1 / INFERRED as a rule |
| 12 | Arms | same frame as the body in snaps; in redraw turns the arm lags **+1 to +3 f** and finishes on the new gesture (point, wave, axe) | v14 arm f145-147 after head f144; v24 arm/wave f417-418 after legs f414; v03 boss arm settles f501 | MEASURED |
| 13 | Legs/feet | **pivot in place: no step.** Legs keep their drawing or swap with the body. If the character is already walking, the walk cycle continues straight through the turn | standing: 0 steps in ~20 standing turns; walking: v12 f373, v22 f469, v22 f193 carry on walking | MEASURED |
| 14 | Feet anchor | the card's ground point stays still; no hop, no slide during the turn (slides only come after, as an exit) | all checked | MEASURED |
| 15 | Angles covered | **front↔back (180° in one swap): ~42 %** (13); **3/4↔front: ~26 %** (8); **mirror 3/4-left ↔ 3/4-right: ~10 %** (3: v03 f80, f1422, v14 f144); front→profile: 1; small head angle only: ~16 % (5) | n=31 | MEASURED |
| 16 | Back view drawing | blank head disc (no face) + hair mass/hat/costume knot; body = same bean with the back of the costume | v04 f389-393, v22 f470, v14 f1416, v12 f681 | MEASURED |
| 17 | Mirror flip | 3/4 left→right turns **mirror the drawing** (hair, monocle, hat brim, hairpin switch sides). The single in-between is a back-of-head/hair-mass drawing | v03 f1421→1422→1423, v14 f143→144 | MEASURED |
| 18 | Squash/stretch, smear, motion blur | **none** | 0/24 | MEASURED |
| 19 | Anticipation | **none in the body** (no wind-up, no counter-turn). In ~10 % an **eye-close/blink of 2 f comes right before** the turn | v03 f1420-21, v14 f142-143 (2/24) | MEASURED |
| 20 | Overshoot | **none** | 0/24 | MEASURED |
| 21 | Settle | 0-1 f; the face/expression swap lands on the turn frame (sweat drop pops on the same frame, v04 f394); sometimes a blink on the frame after (v24 f1036) | n=24 | MEASURED |
| 22 | Hold before | the old pose holds ≥ 6 f before the turn (typical 10-40 f) | e.g. v04 f296-348, v22 f460-468, v03 f64-79 | MEASURED |
| 23 | Hold after | the new pose holds **≥ 10 f** (10-39 f measured) | v04 back view f351-388 (38 f), v03 boss back f587-609 (23 f), v22 f470-486 (17 f), v14 f148-158 (11 f) | MEASURED |
| 24 | VO sync | the turn frame lands **on a word onset or caption swap (0 ±1 f)** | v12 f682 "starts" (0 f), v03 f587 "But", v24 f1084 "his", v14 f1416 "was a" + camera jolt, v12 f1460 "he" | MEASURED (n=5) / INFERRED as a rule |
| 25 | Camera interplay | when the camera orbits past about 90° around a character, the card is **swapped to the mirrored/3/4 drawing on 1 f** instead of being rotated | v03 f80, v03 f1014-16 | MEASURED (n=2) |
| 26 | Why (motive) | **to camera / react with a new expression ~45 %** (14); look at an event or turn away ~15 % (4: clouds, explosion, snub); start/continue a walk or exit ~15 % (4); face a speaker/point ~10 % (3); camera orbit ~7 % (2); other ~8 % | n=31 | MEASURED counts, motive INFERRED |
| 27 | Frequency | **0.75 turns per 10 s** (33 / 440.8 s; per video 2-8, i.e. 0.3-1.3 per 10 s); **0.26 per shot** (about 1 shot in 4 has a turn) | 7 videos | MEASURED |
| 28 | Crowd cascade | several characters turn to camera **one after another, 7-11 f apart**, each a 1-f snap | v12 f682, f693, f700, f709 | MEASURED (n=1 shot) |

## Post-pass rules to code (INFERRED from the table)

1. A turn = a texture/pose-ID swap on a keyed frame. Default `snap` (0 in-betweens). 20 % of the time insert one in-between drawing (3/4, or back-of-head for a mirror turn) for 1 frame. Only for "reveal" gestures (point, wave) do a 3-4 frame redraw on ones, with the arm finishing 1-3 f after the head.
2. Never interpolate rotation/scale on the card. Keep the ground anchor fixed. No squash/stretch, overshoot or ease.
3. Head-only turns (head layer swaps, body rigid) ≈ 1 in 4. Otherwise head, torso, arms and hat swap on the same frame; optionally lead with the head by 1-2 f.
4. Pair every turn with an expression swap on the same frame; an optional 2-f blink right before.
5. Place the turn frame on a VO word onset (0 ±1 f) and hold the new facing ≥ 10 f.
6. Back view = the same bean with a blank head disc + hair/hat; 3/4L↔3/4R = mirrored texture.
7. Feet never step for a turn; a walk cycle runs straight through.
8. If the camera orbits more than about 60-90° around a card, swap to the matching 3/4/mirrored drawing on one frame (billboard + view-swap).
9. Budget: about 0.75 turns per 10 s; crowds turn to camera as a staggered cascade every 7-11 f.

## Evidence list (visually checked; frames in /tmp/agentB/frames/<tag>/, sheets in /tmp/agentB/frames/sheet_<tag>.jpg)

| Video | Char | Frames | What the frames show | Type |
|---|---|---|---|---|
| 03 | C1 | f79→80 | camera orbit; drawing mirrored (hair side switches), 1 f | mirror snap |
| 03 | boss | f499→500(-501) | front→3/4, vest buttons shift, arm hip→belly settles f501 | snap + 1-f arm settle |
| 03 | boss | f586→587 | front→back (hat + head back) on "But"; holds to f609 | snap 180° |
| 03 | boss | f609→610 | back→front with angry face, arm moves same frame | snap 180° |
| 03 | C3 | f1013-1016 | front→3/4 right with a face change, while the camera orbits; 1 in-between | 1 in-between |
| 03 | W | f1420-21 blink, f1422 hair-mass in-between, f1423 mirrored face | head only; cap brim/monocle switch sides | 1 in-between, mirror |
| 04 | captain | f349→350 | front→back whole figure, looks at the storm; holds 38 f | snap 180° |
| 04 | C1 | f393→394 | back of head→front + sweat drop pops on the same frame | snap 180° |
| 10 | C (lying) | f257, f265 | small head redraws to camera | head snap |
| 12 | C2 | f372→373 | 3/4→front head while the walk continues | snap in walk |
| 12 | purple | f681→682 | back→front on VO "starts" | snap 180° |
| 12 | white shirt | f692→693, body f694-697 | back→front head, then the body follows over 4 f | snap + follow |
| 12 | yellow | f699→700 | back→front (not in inventory) | snap 180° |
| 12 | green | f708→709 | back→front | snap 180° |
| 12 | employee | f1459 lean, f1460 head upright, f1461 body upright | head leads by 1 f; then slide exit | 1 in-between |
| 14 | inventor | f142-143 blink, f144 head swap (mirror), f145-147 arm points back, hold f148-158 | redraw on ones | 5 f redraw |
| 14 | INV | f1415→1416 | front→back whole body, on the camera jolt / explosion | snap 180° |
| 14 | GB | f1256-57 eyes, f1258 head to front | eyes lead by 2 f; arms stay on the wall | snap |
| 22 | C6 | f191 head 3/4, f192 head profile, f193 body profile then exits right | head leads body by 2 f | 1-2 in-between |
| 22 | craftsman | f468 front 3/4, f469 3/4 back, f470 back | during walk, legs keep stepping | 1 in-between |
| 22 | C1 | f806→807 | back of head→front, knee lift same frame | snap 180° |
| 22 | C1 helmet | f1765-1772 | head slides from screen-left to front, body rigid | tween (rare) |
| 24 | C2 | f414 legs straighten, f415-416 head, f417 front + wave starts | redraw on ones, 4 f | redraw |
| 24 | sheriff | f943→944 | 3/4 back→front, angry face, arms + axe swing on the same frame | snap |
| 24 | tow guy | f1033 back 3/4, f1034 3/4 face, f1035 front, f1036 blink | head only, body in chair | 1 in-between |
| 24 | deputy | f1083→1084 | 3/4→front head + torso, eyes-closed smile, VO "his" | snap |

Not checked visually (from logs only): 12 NG f834-835, 12 NH f1440-1442, 14 INV f1170 and f1397 (head), 24 C1 f437-439.

## Contact sheets
- /tmp/agentB/sheet_1_snap_back2front_v04_f394.jpg: 0-in-between 180° snap + same-frame sweat drop
- /tmp/agentB/sheet_2_inbetween_walkaway_v22_f469.jpg: 1 in-between while walking away
- /tmp/agentB/sheet_3_redraw_on_ones_v24_f414.jpg: 4-f redraw on ones, arm/wave lags
- /tmp/agentB/sheet_4_head_leads_body_v12_f1459.jpg: head leads body by 1 f
- /tmp/agentB/sheet_5_headonly_backofhead_v03_f1422.jpg: blink → hair-mass in-between → mirrored face
- /tmp/agentB/sheet_6_snap_with_action_v24_f944.jpg: snap with the action on the same frame
- /tmp/agentB/sheet_7_cascade_4turns_v12_f682-709.jpg: crowd cascade, 4 snaps 7-11 f apart
- /tmp/agentB/sheet_8_profile_head_leads_v22_f191.jpg: head to profile 2 f before the body, then exit

Tools: /tmp/agentB/scripts/ext.py (ffmpeg select + labelled sheet), /tmp/agentB/scripts/crop.py (crop/zoom sheet).
