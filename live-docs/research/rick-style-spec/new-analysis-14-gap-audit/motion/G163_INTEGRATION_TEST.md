# G163 INTEGRATION TEST: all new Rick kits in one shot (stamp Dec 8 2026 02:45Z; thread integration-shot; scratch /root/g163/)
Until now each kit was only tested alone. This test builds one ordinary Rick beat the way a builder would, with every new kit at once, to find what breaks when they are combined.
- Clip: `characters/g163_integration_v1_vs_rick.mp4` (Rick left, ours right, 540x960 each, 30 fps, crf 24, 240 f = 8.0 s).
- Strip: `characters/g163_integration_v1_strip.jpg` (Rick top, ours bottom, every 8th frame, word stamps).
- Script: `gap-audit/kit/int163/int163.py` (+ `compose163.sh`, `strip163.py`).
- Status: findings are from one shot, n=1. Everything here is INFERRED until a second shot repeats it.

## 0. The shot
**Rick reference.** #02 14.24-22.24 ("Then, he gives them one strange rule. Every prisoner who goes in comes out after exactly 15 minutes, and he waits at the door with a stopwatch."). This is the G156/G162 prop-show exemplar.
- Measured by frame difference on the extracted frames:
  - a dissolve f21-32 into the guard shot, centred on 'one' (f29);
  - a continuous guard shot with a slow drift (f32-140);
  - an eased push f140-164 from a full figure to an ECU of the stopwatch. Peak speed is at f156 (0.67 of the move, slow-build) and it lands on 'minutes' (f164);
  - a hold, then a dissolve f178-191 to a new angle at the door (centred on 'waits', f186), and a dissolve from f225 into 'So'.
- The guard's stopwatch hand is ALREADY RAISED beside his head from the first guard frame (pre-posed). He never lip-syncs. A prisoner walks in and out of the door behind him.

**Ours.** One continuous shot in the same teal corridor (set from air156/t156prop.py). Word timings are Rick's json3 onsets shifted to f0, so the two halves of the clip line up word for word, but here the guard SAYS the line.
| beat | frames | kit / rule |
|---|---|---|
| talk mouths on ones, 3 sentences | 0-63, 66-175, 178-230 | facelife161.plan_face(talk=...) over the faces152 talk_* mouths (575, 633) |
| face change deadpan_tick -> smug under a blink | half 37, shut 38-39, half 40, smug 41 ('strange' = f37) | plan_face swap style 'blink', brow dip 6/4/2/0 (633b) |
| talk gesture: hand raised beside the head on 'rule.' with a body reaction, held, back on the next phrase | in-between 53, pose 54 (= 'rule.'), held, returns 66-67 ('Every') | verbplan 'gesture' (key 0, start -3), L.gesture inb, react147 'raise_one' (623, G150) |
| stopwatch lift, 6 drawings on ones, lands -2 f before the noun | 157-162 | verbplan 'calm' (key -2); new lift cards from the gen_arms156 IK recipe; react147 'raise_one' |
| eased push, 22 f, lands ON 'minutes' | 142-164 (smoothstep), then a slow creep +10 % to the end | 634 prop show, G148 shape, end framing re-solved for billboards (t156prop.py trick) |
| glint | 165-167 (+1..+3) | air156 glint cards, verbplan 'glint' |
| second character listening: blinks + eye darts only | look at the speaker @R1, dart to the lens @F at 96 and 200, back at 124 | faces152 applied to organbuilder; blinks from facelife161.patch_finish (G94, 633b) |
| hold camera | f0-142 slow push +10 % | G74 / 634 holds |

## 1. Integration bugs hit (in the order a builder meets them)
| # | bug | where | fix in int163 | status |
|---|---|---|---|---|
| 1 | **`facelife161` cannot be imported inside Blender.** It imports `cv2` and `PIL` at module top, and Blender 4.2's Python has neither. So `patch_finish(L)`, the "UNTESTED" hook, fails on import in every lib.py scene. | face161/facelife161.py top | Stub modules (`types.ModuleType`) for cv2 / PIL / PIL.Image/ImageDraw/ImageFilter before the import. The blink planner needs neither. After that, patch_finish runs and works. | worked around in the scene; **open in the kit** (move the cv2/PIL imports inside the Composer/card functions) |
| 2 | **The default `L.lipsync(ch, words, ...)` does nothing on the teacher.** LF's lipsync2 groups by held face and looks for `<face>_t<l>` cards, then falls back to `TALK_ORDER` talkA-D. The teacher has neither, so it prints `LIPSYNC_SKIP` and the mouth stays shut. The faces152 talk_* cards are not wired into any default. | lib_faces_patch.py + faces152 | Composer route (bug 3). The card route needs `shapes=('deadpan_tick@F','talk_pursed@F',...)` passed by hand. | open (LF: use the faces152 talk_* set as the teacher's default TALK_ORDER) |
| 3 | **Card route: talking erases the face change and every speaker blink.** With whole cards, LF's finish keeps the LAST key on a frame, so talk keys on every frame overwrite the swap/blink keys. patch_finish then skips blinks on talk frames. Result in the ROUTE=cards dry run: the speaker had **0 closures in 8 s** and the blink-covered swap never played. The talk_* cards also carry the deadpan eyes and brows, so a smug face could never show while talking. | LF finish dedupe + patch_finish talk skip + faces152 talk cards | **Composer route.** `plan_face(240, 'deadpan_tick', swaps=[...], talk=ranges)` plus `Composer.card()` gives one full-opacity composite per frame (eyes/brows of the held face, mouth of the talk level, lids, brow dip). These go to lib as plain face keys. 49 cards. The clip shows smug eyes talking, and the blink cover lands exactly (f37-41). | fixed by route choice; **builders must use the Composer route for any talking face** (doc/playbook line needed) |
| 4 | **Speech merged into one talk range starves the blinks.** Merging words whose gap is <= 4 f (LF's own merge rule) turned the whole 8 s line into ONE range. plan_face only blinks at line onset/end, so it gave 3 closures = **0.38/s**, under the 633 floor of 0.5. | plan_face talk rule + builder's range merge | Never merge across a sentence end: ranges 0-63, 66-175, 178-230 give 5 closures = 0.62/s (4 with a half frame), inside 0.5-0.85. | fixed in int163.talk_ranges(); open in the kit (plan_face could add mid-line blinks on long lines; Rick B9 blinks at line onset/end, but a 4 s line is longer than any G151 sample) |
| 5 | **Registering kit cards.** lib.char builds one textured plane per face key in `L.CI[kind]['faces']`. The kits add 672 (g157) + 1,344 (g161) teacher cards, so registering all of them (FL.register_lib) would build ~2,500 planes per teacher. If the builder prunes the dict to the faces he keys, patch_finish then wants `<face>_half/_shut` at finish() time, after char() has built the cards; it silently falls back to a plain closure or nothing. | lib.char + FL.patch_finish / register_lib | int163 registers exactly base + `_half` + `_shut` per used face before char() (card route), or only the composite keys (Composer route). | open (a `register_used(L, kind, faces)` helper in facelife161) |
| 6 | **Order and setup traps** (found by reading; not rendered both ways). (a) `FL.patch_finish(L)` must come AFTER `LF.apply(L)`. Reversed, LF wraps the patched finish and both blink layers run. (b) `L.TX` must point at the texture farm BEFORE `LF.apply(L)`, because apply() globs L.TX for `_t` talk cards. (c) LF lipsync shifts every word +0.1 s (+3 f), while plan_face(talk) keys mouths on the onset, so the two kits disagree by 3 f. | LF / FL | int163 does (a) and (b) in that order and uses plan_face timing (onset). | open (document; pick one mouth offset) |
| 7 | **Second character: face kits are teacher-only.** g157 / g161 cards exist only as `teacher_h_*`. `faces152.apply(cast, chars=('organbuilder',))` works: deadpan_tick and the @R1/@L1 group slides rendered correctly on the capped head. But the half-lid builder and the Composer hard-code `teacher` filenames, so the listener has no half-lid frames. patch_finish falls back to closed-only blinks: 6 closures, 0.75/s, all CC (no half). | faces154 / face161 | faces152 cards for the listener built in `int163.py cards` into /root/g163/tex_lis; blinks closed-only. | half-lids for other cast = **open** |
| 8 | **Missing base assets for non-teacher cast.** organbuilder has no mirrored `_arm_L` / `_armS_L` cards in /root/cc/tex, so L.char crashes (`Cannot read organbuilder_arm_L.png`). Only teacher and choirman have full arm sets. | /root/cc/tex (base library) | Flipped copies written into the scene's tex farm (never into cc/tex). | open (library asset gap) |
| 9 | **'point_up' hides behind the head.** Arm cards sit behind the face disc (rule 268), and point_up's hand is 107 px out and 693 px up, i.e. behind the big head. The finger gesture rendered as a sliver of arm. | pose library vs head size | Used 'raise' (hand beside the head, outside the outline). The mitten still half-overlaps the head edge. | open (pose table needs a visibility check per head width) |
| 10 | **No prop attachment for standard gesture cards.** hands156.json covers 12 cards. There is no hand table for the library's `_m` in-betweens or the plain 'arm' card, so a prop cannot ride `L.gesture(inb=True)` or the hanging arm. Also, the 623 calm prop rise (5-6 f on ones) has no in-between drawings (gesture() gives 1 in-between). | air156 / lib.gesture | Six lift drawings `swl0-6` (hang -> raise, arcing out sideways then up, ease-out) built with the gen_arms156 IK recipe and cast.pose_arm, with their own hand table (hands163.json). The stopwatch hand holds swl0 from the cut. | fixed locally; open as a kit (`prop_arm(path, n)` generator + hand table for every pose card) |
| 11 | **Prop-show push framing.** The first render (v0, kept in /root/g163/v0) framed the push end on the face-prop midpoint at 0.62 m. It landed on a big cut-off face with a small dial at the edge. Rick lands on the DIAL, centre-right, about half a head wide, with the face cut at the left edge. Also the prop was at production scale (dial ~0.25 head width). | 634 recipe has no end-framing numbers; t156prop solve | v1 aims 80 % prop / 20 % head at 0.70 m, and the prop is hero-scaled (×1.25, dial ~0.5 head width). | fixed in v1; the 634 card should say "end framing = prop centre-right, ~0.5 of frame width" |
| 12 | **verbplan has no prop-show or camera output.** There is no 'prop_show' class. 'calm' (key -2, 8 f move) and 'glint' (0 f) were combined by hand, and the 22 f push was keyed by hand from the anchor frame. Nothing in plan92 emits camera keys for the 634 classes. | plan92 | Hand-keyed from `plan()` anchor_f. | open (`plan()` could return a `camera` event for 634 classes) |
| 13 | **Render cost.** At 6 spp a frame took ~35 s. A bench on a saved .blend: hiding the floor alone halved the time; the characters alone took 1.3 s per 2 samples. The lib `_paint` set materials plus glossy/diffuse bounces dominate. | lib set materials | 4 spp + OIDN denoise + diffuse/glossy bounces 1 → ~7.6 s/frame on this 4-core box (240 f in ~31 min). | note for production; no look change visible at 540 W |
| 14 | **react147 + gesture + prop on the same arm.** These composed cleanly: react keys the shoulder pivot LOCATION, gesture keys its ROTATION and card visibility, and the prop parented to the pivot follows both. No bug. | - | - | OK |

## 2. By eye vs Rick: what reads as Rick and what does not (ranked by how much it hurts the likeness)
Watched side by side at 1x and frame by frame (strip; frames 60, 164 and 200 compared at full size). Worst first.
1. **The guard talks; Rick's guard never moves his mouth.** The narrator speaks over a silent, held face (#02 f30-f237: the same half-lidded smug the whole time, one smile in the ECU). Ours flaps on ones for 7.7 s, and that alone makes it read as a different show. The talk kit works (bugs 2-4 fixed), but this beat should not have used it. Builder rule: only quoted lines get mouths (rule 185 already says so). The brief's "says a line" made this test unlike its reference.
2. **Edit structure: one shot vs Rick's four.** Rick uses a dissolve into the guard on 'one' (f21-32), the guard shot, a push to the dial, a dissolve to a new low angle at the door on 'waits' (f178-191), and a dissolve out at f225. Ours is one continuous shot (as briefed). From f178 on it just holds the ECU, while Rick has already moved to a fresh angle. The 8 s feels long and static after 'minutes'.
3. **Camera height and lens.** Rick shoots from low, looking up, with a wide lens. The set's ceiling beams, lamp boxes, door frame and hard sun shapes on the floor give depth in every frame. Ours is level at chest height and shows a flat wall plane, a pastel floor and blob shadows, so it reads as a stage flat. This is not a kit issue, but it is the biggest visual gap in any frame without faces.
4. **The prop arrives instead of being there.** Rick has the stopwatch raised beside the head from the first guard frame (pre-posed, as in the 634/G156 default). The push then travels to a prop that is already in place. Ours lifts it during the push (f157-162), so the first 15 f of the push go toward empty wall. The lift itself looks fine (6 drawings, arcs out, no pop), but pre-pose is what Rick does here.
5. **Listener.** Rick's background prisoner walks in and out of the door, a visible event under 'goes in / comes out'. Ours stands frozen and only blinks and darts (per G94/633). It reads as correct listener behaviour, but here it is not what Rick did: the narration describes an action, and Rick shows it.
6. **No captions.** Rick's word-by-word captions (rule 567) are a large part of the look. The test omitted them (not a motion kit).
7. **What already reads as Rick:**
   - the push itself: f142-164 eased vs Rick's f140-164 (peak f156), landing on 'minutes', ending on the dial centre-right with the face cut at the left edge;
   - the glint on the noun;
   - the face change under a blink (half/shut/shut/half with brow dip);
   - faces152 drawings (eye line, strokes, smug) next to Rick's guard;
   - the hand raise held to the phrase end and dropped on 'Every';
   - the listener's look at the speaker and the darts to the lens;
   - blink rates (speaker 0.62/s, listener 0.75/s).
   These are subtle, correct details that nobody will notice is missing, and none of them hurt.

## 3. Which kits a builder can adopt today
| kit | verdict | why |
|---|---|---|
| faces154/faces152 (cards) | **adopt today** for the teacher, and for other cast via `apply(cast, chars=(...))` + `cast.head` (worked on organbuilder) | correct drawings and side looks; only cost is building the cards per character |
| face161/facelife161 plan_face + Composer | **adopt today for any speaking or acting featured face** | the only route where talk + expression + blink-cover + brow dip combine correctly (bug 3); split talk ranges at sentence ends (bug 4) |
| face161 patch_finish(L) | **adopt with the import stub** (bug 1), for held/listening faces only | works in a real scene (listener: 6 irregular closures, correct angle-matched blink cards); useless on talking faces; needs exact card registration (bug 5) and order LF -> FL (bug 6); half-lids teacher-only (bug 7) |
| react147 | **adopt today** | composed cleanly with gesture + a parented prop (row 14) |
| plan92/verbplan | **adopt** for key frames (gesture key = 'rule.' exactly; calm -2 f); **needs work**: no prop_show class, no camera events (bug 12) | |
| air156 prop/glint recipe | **adopt the glint and the push solve**; **needs work** on attachment: hand table for every pose card + a prop-arm generator (bug 10); push end framing numbers into 634 (bug 11) | |
| cam148/G148 shapes + G162/634 | **adopt** (the smoothstep push matched Rick's f140-164 move within 2 f) | builder still hand-keys; no planner |
| sit155, act159, act160, air156 airborne | **not exercised** by this beat (no sit, tool, sneak, catch or flight). Their example scripts share the lib setup used here, so bugs 1, 5, 6 and 8 will hit them as soon as they get faces or a second cast member | test in the next integration shot |
| base library (lib.py / cc tex) | **needs work** | missing mirrored arms for non-teacher cast (bug 8); point_up hidden by the head (bug 9); set materials make renders 5x slower than the characters (bug 13) |

**Before real renders:**
1. move the cv2/PIL imports in facelife161;
2. add a `register_used()` helper;
3. state "Composer route for talking faces" in the playbook;
4. default to pre-posed props for prop shows;
5. keep mouths for quoted lines only;
6. second integration shot with a sit or tool action plus a cut/dissolve plan (rule 630).
