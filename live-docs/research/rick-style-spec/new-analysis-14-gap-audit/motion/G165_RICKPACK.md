# G165 RICKPACK: one opt-in module that wires the Rick kits into the builder library (stamp Dec 8 2026; thread rick-pack; scratch /root/g165/)
G163 found 13 breakages when a builder glued a dozen kits by hand. `rickpack` does that wiring once, in the right order, and stops on the known traps instead of rendering a silently wrong shot.
- Module: `gap-audit/kit/rickpack/rickpack.py` (~800 lines, most of it thin wrappers and recipes that call the kits).
- Tests: `int165.py` (the G163 shot rebuilt as int163 v2), `smoke165.py` (organbuilder: talk + gesture, 2 s), `/root/g165/traps165.py` (trap checks), `compose165.sh` + `strip165.py`.
- Clip: `characters/g165_rickpack_shot_vs_rick.mp4` (Rick left, ours right, 540x960 each, 30 fps, crf 24, 240 f). Strip: `characters/g165_rickpack_shot_strip.jpg` (Rick top, ours bottom, every 8th frame, word stamps).
- Kit edit: `face161/facelife161.py` (in place; original kept at /root/g165/facelife161.orig.py). Nothing in /root/cc/src or /root/cc/tex was touched.
- Status: one full shot plus one smoke test (n=2), both rendered Dec 8. cam_action reads plan92/camplan (6.4); face2 hook off (6.5). The wiring is MEASURED by the test runs; every Rick-likeness judgement is still the G163 one.

## 1. Builder how-to
```python
import sys; sys.path[:0] = ['/root/cc/src', '/root/mm/gap-audit/kit/rickpack']
import bpy, lib as L, rickpack as rp
rp.apply(L)                                              # ONCE, before L.init and L.char
sc = L.init(N); cam, tg = L.cam('S', 35)
g  = L.char('S0', 'teacher', 'S', (0.22, 0, 0), (0, N - 1), 'deadpan_tick@F')
li = L.char('S1', 'organbuilder', 'S', (-0.48, 0.25, 0), (0, N - 1), None)
rp.say(g, words)                                         # [(t_sec, 'word'), ...] or [(t, 'word', t_end)] or [('word', t0, t1)]
rp.face_change(g, 37, 'smug')                            # under a blink (default), or 'pop' / 'ramp'
rp.gesture(g, -1, rp.plan_key('gesture', 48)[0], 'raise', hold_to=66)   # lands ON the key, held to the next phrase
ev = rp.action(g, 'prop_show', 164, sx=1, pose='raise', prop=my_prop_root)
rp.listen(li, 0, N - 1, toward='R1')
L.finish(g); L.finish(li)                                # the pack resolves faces, cards, reacts and blinks here
L.kloc(cam, 0, C0); L.kloc(tg, 0, T0)
rp.cam_hold(cam, tg, 0, N - 1, push=0.10)               # G74 hold: slow push
rp.cam_action(cam, tg, 'prop_show', 164, ev['target'], head=g['hp'])   # 634 class move, G148 ease
rp.render_setup(sc); rp.render_resume(sc, OUT)           # 4 spp + OIDN; skips frames already on disk
```
That is the whole acting part of the G163 shot. int163 needed ~60 lines of hand glue for the same beat (stubs, farm, registration, composite keying, hand table, push solve); int165 has 8 lines of acting and 4 of camera.
Rules for the builder:
1. Call `rp.apply(L)` before anything else that touches lib. Call `L.finish` on every character BEFORE keying the camera with `cam_action` (the push end is solved on the finished, billboarded cards).
2. Mouths only for quoted lines (rule 185, G163 section 2 item 1). `rp.say` is for a character who really says the line. A narrated beat keeps a held face: use `rp.face_change` alone.
3. Prop shows are pre-posed by default (634, G128 59 %). Use `prepose=False, lift=[cards]` only when Rick lifts it in shot.

## 2. API
| call | what it does | kits reused |
|---|---|---|
| `apply(L, cast=None, tex_dirs=(), react=True, gesture623=True, rise=2, strict=True, rate=0.68, prebuild=True)` | Builds the texture farm and sets `L.TX`. Then `LF.apply(L)`, then `FL.patch_finish(L)` (in that order), then `gesture623.apply(L)`. Wraps `L.char`, `L.face` (and `L._setface`), `L.gesture` and `L.finish`. `cast={'organbuilder': {'faces': [...]}}` pre-builds cards for those kinds. | lib_faces_patch, facelife161, gesture623 |
| `say(ch, words, offset=0, talk_faces=None, closeup=True)` | Talk by the plan_face + Composer route (G163 bug 3). Ranges are split at sentence ends (`. ? ! ; :`). If blinks fall under 0.5/s or a gap goes over 3 s, the line is also split at clause commas. Mouths key on the word onset. | facelife161.plan_face / Composer, faces_rick.talk_plan |
| `face_change(ch, f, face, style='blink')` | Expression change: `'blink'` = the mouth leads 1 f, the swap is hidden under half/shut/shut/half and the brows dip 6/4/2/0. `'pop'` = 1 f. `'ramp'` = the mouth shrinks over 5 in-betweens (R11). `None` = auto. Any character with `say` or `face_change` uses the Composer route. | plan_face |
| `accent(ch, kind, f_on, f_off)` | Blush, tears, sweat or tint on a Composer face (G161 ramps). | add_accents |
| `listen(ch, f0, f1, face='deadpan_tick', toward='R1', darts=None)` | Listener: held look at the speaker, eye darts to the lens (default one ~28 f dart every ~100 f), blinks only (patch_finish with this kind's own half/shut drawings). No mouth. | G94, patch_finish |
| `gesture(ch, sx, key, pose, hold_to=None, calm=False, react=None)` | A 623 gesture that LANDS on `key` (3 f rise, or 5 f when calm), is held to `hold_to`, and returns to hang in 2 f. react147 is added by itself. | gesture623, react147 |
| `L.gesture(...)` (wrapped) | Every pose call gets 623's `inb_frames` rise (default 2 = 3 f) and a react147 reaction on the same frames. The reaction is held until that arm's next `'hang'`, then eased back over 3 f. Two arms rising together make ONE reaction (`up`/`fling` -> `lift`, `shrug`/`palm` -> `shrug`). Single arm: `point*` -> point, `scratch`/`chin` -> touch_head, `reach*` -> reach, else raise_one. Opt out: `react=False` per call, `ch['rp_react']=False` per character, `apply(react=False)` globally. | react147 |
| `action(ch, cls, word_frame, **kw)` | Recipe classes: `prop_show`, `sit`, `stand`, `airborne`, `tool_rotary`, `startle`, `cheer`. Returns `dict(key, start, target, cam, ...)`. Key frames come from plan92/verbplan's class table (`plan_key`). | see section 4 |
| `plan_key(cls, word_frame)` | (key, move length, face lead) from verbplan.T, with a frozen fallback copy if verbplan does not import. | plan92/verbplan |
| `hand_anchor(ch, sx)` / `hands()` | An empty that rides the hand of whatever pose card is shown, keyed per frame. The hand table covers every cast.POSES card plus air156/act159/act160/int163 cards. | air156 recipe |
| `glint(parent, frames)` | air156 glint cards (grow, full, fade). | air156 |
| `cam_hold(cam, tg, f0, f1, push=0.10)` | G74 hold: slow push. | - |
| `cam_action(cam, tg, cls, word_frame, target, head=None, style=None, key=None, **over)` | Keys the 634 move for the class from **plan92/camplan.CAM** (G166; see 'camplan wiring' below), eased with camplan's G148 `ease()` (shape + peak). Where camplan leaves the size to the builder, `FRAMING` holds the solved end spot (prop_show, tool_rotary), solved 3x with the camera there, because cards billboard. camplan drift/hold classes return None (no move). A class missing from camplan raises. | camplan (G166), G162, G148, G163 solve |
| `render_setup(sc, spp=4)`, `render_resume(sc, out)` | G163 bug 13 settings (4 spp, OIDN, diffuse/glossy bounces 1). render_resume skips frames already on disk, so a render restarts from the last frame after an environment restart. | - |

## 3. Switches
| switch | default | effect when off |
|---|---|---|
| `react` | on | Gestures move the arm only (pre-G147 look). |
| `gesture623` | on | lib's own rise: 1 in-between, 2 f. `rise` is ignored. |
| `rise` | 2 | In-between frames before an energetic pose lands (2 = 3 f rise, G75 / rule 361). `rp.gesture(calm=True)` uses 4. |
| `strict` | on | Traps print `RICKPACK WARN` and the build goes on. |
| `rate` | 0.68 | Target closures/s for speakers and listeners (633 band 0.5-0.85). |
| `prebuild` | on | Cards are built only on demand (at `L.char` and `L.finish`). |
| `tex_dirs` | () | Extra texture folders, searched before the kit folders and /root/cc/tex. |
| `RICKPACK_SCRATCH` env | /root/g165/rp/ | Where built cards, composites, the farm and job caches go. |
| `rp.MAX_BLINK_GAP` | 90 f | Longest closure gap allowed on a talking face before the line is also split at commas. |

## 4. What each G163 breakage became
| G163 # | breakage | in rickpack |
|---|---|---|
| 1 | facelife161 cannot be imported in Blender (cv2/PIL at the top) | **Fixed in the kit.** cv2/PIL are imported lazily inside eye_groups, half_from, shut_from, _one, Composer.compose/accents/_overlay/card. Checked: `import facelife161; plan_face(...)` runs in Blender 4.2. |
| 2 | default lipsync does nothing on the teacher | Not used. `rp.say` always uses the Composer, with the faces152 talk_* mouths as levels. |
| 3 | card route erases the swaps and speaker blinks | Composer route for every speaking or acting face. Its characters bypass the LF/FL blink layers (the composites carry the blinks). |
| 4 | one merged range starves blinks (0.38/s) | Never merges across a sentence end. It also splits at commas when blinks fall below 0.5/s or a gap goes over 3 s, and tries 12 seeds for the plan with the shortest longest gap. A line that still misses the band raises (shots of 3 s or more; shorter shots get a warning). |
| 5 | registering 2,500 cards, or half/shut dropped | `L.char` builds NO face card. At `L.finish` the pack adds exactly the keyed faces, their `_half`/`_shut` lid cards and the composites. These are found in the farm or built in one batched python3 subprocess. |
| 6 | order traps: LF before FL, L.TX before LF, mouth offset | `apply` does farm, then `L.TX`, then LF, then FL, then 623. Mouths use the onset timing (plan_face). LF's +3 f lipsync is not used. |
| 7 | half-lids teacher-only; Composer teacher-only | **Fixed.** The Composer takes `name=` (kit edit), so composites work for any kind with faces152 applied. Half/shut drawings for any kind are built with facelife161's own half_from/shut_from. Organbuilder got clean half-lids (/root/g165/lids.jpg). If a kind's eyes do not parse, it warns and blinks closed-only. With no blink card at all, it raises. |
| 8 | missing mirrored arms for non-teacher cast | Built at `L.char` (flipped `_arm_L`/`_armS_L` into scratch). **New, found by the smoke test:** organbuilder has no pose cards at all and no split torso/legs cards (`_btop`, `_blegs`), so react147 and combos crashed. Only teacher, choirman and priest have split cards in cc/tex. Both sets are now built on first use with cast.pose_arm / cast.split_body. |
| 9 | point_up hides behind the head | `point_up` raises (use raise / point_out). |
| 10 | no hand table for standard cards | `hands()` computes every cast.POSES hand and merges the kit tables. A pose card with no entry raises when a prop rides it. The in-shot lift still needs drawn cards (int163 swl0-6). |
| 11 | push end framing | `FRAMING['prop_show']` (was RULE634; frames from camplan): aim 80 % prop / 20 % head at 0.70 m, solved with the camera at its end spot. The ECU lands with the dial centre-right and the face cut at the left edge (stills 164/200). |
| 12 | verbplan has no prop-show or camera output | Keys come from `plan_key` (verbplan.T). Camera now comes from plan92/camplan.CAM (Dec 8, see 'camplan wiring'). The RULE634 dict is gone. |
| 13 | render cost | `render_setup`: ~7.2 s/frame for this shot on the 4-core box. |
| 14 | react + gesture + prop on one arm | Still composes cleanly. The prop rides `hand_anchor` on the pivot. |
| - | silent FACEFALLBACK in lib.face (a missing face shows the character's first card) | The wrapped `L.face` keeps the key. A face with no card that faces152 cannot draw raises at finish. |

## 5. Action recipes and the 634 camera table
Recipes are thin. Each one keys what the kit script keyed and cites it. All of them suppress the automatic react, because they call react147 themselves.
| class | body (source) | 634 camera (`cam_action`) |
|---|---|---|
| prop_show | Pre-posed pose card from the cut, prop on `hand_anchor`, glint +1..+3 (G156 R5, G163). Or a lift on ones landing -2 f before the noun (verbplan calm) + react raise_one. | push 22 f landing ON the noun, ease-in-out, end 0.70 m on 80 % prop / 20 % head, then a creep of +10 % (G156/G163, Rick #02 f140-164) |
| sit / stand | G155 leg drawings + hip drop on ones, 5-6 f, landing -2 f before the result word (verbplan). Teacher only (raises for other kinds). | push +15 % from -6 to +4 f, ease-in-out (634 / G155) |
| airborne | G156 R7: lands +2 f after the result word, 14 f flight (6 up / 4 hang / 4 down), flail arms, dangle/splay legs, squash, shock/ouch/sad faces. Teacher only. | follow the body from -20 to +20 f, snap-start (G162 DEFAULT 100 %) |
| tool_rotary | G159: 9 crank drawings on ones, knob hand, head + torso sway (period 18 f). Returns the crank axis empty for the tool mesh. Teacher cards only. | push 6 f landing ON the result word, end 0.45 m (G159) |
| startle | G150 v4 combo (face ahead, one in-between, arms up, sweat) + react lift + optional hat3d hat launched with startle78/hatfx | push +18 % from -10 to +8 f, snap-start. GUIDANCE only (G162: push 60 %) |
| cheer | G150 v2: eager -> cheesy_grin, one-arm raise held, react cheer (2 f dip), head bobs every 4 f | none: celebrate varies (G162), so `cam_action` returns None |
The camera column above is the G165 RULE634 as rendered. Since Dec 8 `cam_action` takes every class from plan92/camplan.CAM: prop_show is unchanged, and sit, stand, airborne, tool_rotary and startle changed (see 6.4). Any class missing from camplan raises (rule 634: measure Rick first).

## 6. Test results
### 6.1 int163 v2 (the G163 shot through rickpack)
- **Build:** one `rp.apply(L, cast={'organbuilder': {}})`. Cards built by the pack: 53 teacher composites, plus organbuilder deadpan_tick and blink @F/@R1 (faces152), half/shut @F/@R1 (new), mirrored arms, 14 pose sets and split torso/legs. Three subprocess batches, ~20 s each, cached after the first run.
- **Speaker** (Composer): talk ranges (0-10), (11-63), (66-175), (178-230). The sentence split gave 2 ranges and 0.62/s, but one 164 f stare, so the comma rule split at 'Then,' and 'minutes,'. Result: **6 closures = 0.75/s**, 5 with a half frame, longest gap 106 f (inside the 66-175 line: plan_face blinks only at line onset/end, Rick B9). The swap to smug at f37 is under a blink. smug_grin pops at f166.
- **Listener** (organbuilder, card route + patch_finish): **6 closures = 0.75/s** at f23, 67, 101, 138, 145 and 206, with 4 half-lid frames from its own new half cards (G163 had closed-only). Darts at 96 and 200.
- **Gesture:** left 'raise' lands ON 'rule.' (f54, verbplan gesture key 0) after a 3 f rise. react147 raise_one was added by itself, held to 'Every' (f66), then eased back.
- **Prop show:** stopwatch pre-posed at 'raise' from f0 (the G163 section 2 item 4 fix: it no longer arrives late). Glint f165-167. Push f142-164 lands on 'minutes' with the dial centre-right and the face cut at the left edge.
- **Render:** 4 spp + OIDN, **~7.2 s/frame** (Cycles time per frame from the log), 240 f in ~30 min. Rendered through `render_resume` (resumable).
- **Render (measured, Dec 8):** 240/240 frames, Cycles median **7.4 s/frame** (7.3 s for f0-137 with the box to itself; the mean 8.7 s includes f138-239 sharing the CPU with the smoke test and camera checks), ~35 min wall. One process, no resume needed. Frames /root/g165/v2/.
- **By eye vs Rick** (sheet /root/g165/eye/cmp.jpg: Rick / g163_integration_v1 / g165 at f10, 40, 56, 100, 150, 164, 175, 210):
  - **Better than G163:** the stopwatch is up beside the head from f0, where Rick holds it (Rick f40-f100); G163 had it at the hip until the push. The ECU at f164-175 lands like Rick's (face cut at the left edge, dial right of centre), as in G163. The swap to smug under the blink and the listener's half-lid blinks show; the listener now looks at the speaker with heavy lids, closer to Rick's deadpan than G163's open eyes.
  - **Same as G163 (out of scope for the pack):** one continuous shot where Rick has an empty-corridor establisher (f0-30) and cuts back to a medium at ~f200 (ours stays in the ECU to f239). The set is a flat wall, not Rick's deep corridor. Rick has no listener on screen for most of the beat.
  - **New faults:** (1) the raised stopwatch sits at the right frame edge and the G74 hold push crops it slightly by f120-142. Rick keeps it fully inside, just right of the head. Start framing should be ~0.1 m wider or further right (a scene fix, not a pack fix). (2) At 'rule.' (f54) the gesture arm goes up while the other hand holds the watch up, so he reads as both hands raised. Rick only holds the watch. A prop_show hand should block the 623 gesture on that character, or the gesture should go to a low palm. (3) f0 shows an open grinning talk mouth on 'Then,'; Rick is deadpan with a small mouth.
### 6.2 Smoke test: organbuilder talks and gestures (2 s, `smoke165.py`, frames /root/g165/sm/)
Rendered Dec 8: 60/60 frames, ~11.7 s/frame (shared CPU), frames /root/g165/sm/, sheet /root/g165/sm_sheet2.jpg, zoom /root/g165/sm_zoom.jpg. Log: `S0: speaker blinks 0.5/s (1 closures in 60 f)`, talk ranges (3-37) and (44-55), swap to smug at f40 under a blink. No error and no RICKPACK WARN.
- **Talk works on a non-teacher kind:** the organbuilder's Composer mouths change on the words (f4-f56), on his own head card and hat.
- **Swap under the blink:** f41 shows eyes shut with the smug mouth, then smug half-lids. Correct.
- **Gestures:** the right arm goes out low on 'voice.' (f28-f40), back down, then the left arm rises on 'Listen!' (f45) and holds to the cut. The pose cards and mirrored arms built for him render. The 'palm' card reads as a low reach rather than a palm-out, and any react147 torso motion is too small to see at this scale.
- **Blinks:** 1 closure in 2 s = 0.5/s, the bottom of the 633 band (a short shot only gets a warning-level check).
- **Set fault (not pack):** the sun throws the card's shadow onto the wall/floor seam as a dark blob next to his legs.
### 6.3 Trap checks (`/root/g165/traps165.py`, no render)
All six known traps raise `RickPackError` with a fix hint: point_up; sit on a non-teacher kind; an unmeasured camera class ('hug'); a pose card with no hand-table entry; a face with no card (lib's silent fallback); a 6.6 s unpunctuated line (0.15/s). The order check passed: `L.finish` is rickpack's, LF and FL are applied, 623 is on, and L.TX points to the farm.

## 6.4 camplan wiring (Dec 8)
- `rickpack.cam_action` now reads **plan92/camplan.CAM** through `camplan.cam_event(cls, style, word_frame, key, a)`: move type, start/land frames, G148 shape + peak, zoom (image scale, +0.28 = 1.28x) and pan. `rp.RULE634` is removed (`rp.CAM_TABLE` = camplan.CAM). New optional arguments: `style=` (camplan style rows, e.g. ('prop_show', 'thrust')), `key=` (body key, for rel='key' classes), `a=`, `words=`. `**over` overrides any field.
- What camplan leaves to the builder (zoom None = "solve the end framing") is in `rp.FRAMING`: prop_show dist 0.70 / aim 80 % prop / creep +10 %, tool_rotary dist 0.45. Alias: rickpack 'creep' = camplan 'sneak'.
- `camplan.cam_key` is NOT called directly. It starts from the camera's current location rather than from its value at the start frame, and it keys only start..land. `cam_hold` keys every frame, so frames after the land would snap back to the hold path. rickpack keeps its own keying loop: it evaluates the start from the fcurves, keys to the scene end and adds the creep.
- **prop_show identical:** camplan has the same frames (-22 / 0 vs the noun). The int165 scene was built with the old code and with the new code, and the camera and target were dumped every frame: **max difference 0.000 m over 240 f** (/root/g165/camcmp/). One difference had to be pinned to get this: camplan says `slow_build` with peak 0.67, while G165 rendered smoothstep (`ease_in_out`, peak 0.50). `FRAMING['prop_show']['g165_shape']` keeps the smoothstep. Dropping it would make the push lag by up to 0.16 of the move at f152 (~0.15 m of a 0.93 m move), with the same start, land and end spot.
- **Other classes changed by camplan** (old RULE634 -> camplan): sit -6/+4 ease 0.15 -> **-8/+15 snap_start zoom +17 %**; stand -6/+4 -> **+2/+36 slow_build +10 %**; airborne follow -20/+20 -> **-18/+22, zoom +58 %** now applied as a dolly along the view line (camplan's pan 0.37 W is not applied: the follow already rides the body); reach zoom 0.30 (distance share) -> **+28 % image scale**; creep -10/+25 +16 % -> camplan sneak -10/+25 +17 %; phone dist-solve 0.45 m -> **camplan zoom x4.5, peak 0.6**; tool_rotary ease_in_out -> **slow_build** (same -6/0 and 0.45 m solve); **startle: push +18 % -> no move** (camplan: drift, G162 guidance only; pass move='push', start=-10, land=8, shape='snap_start', zoom=0.18 to get the old move); cheer, gesture: no move (same). New classes now available: effort, reveal, sneak, standup, plus about 20 drift/hold classes. erupt (no size), reveal_pronoun (no pan size) and jolt (track) raise and ask for the size or hand keys. Sweep: /root/g165/camcls165.py -> camcls.log, no crash.
- **Traps re-run** (/root/g165/traps2.log): all six still raise RickPackError, and the order check passes. The unmeasured-class trap now says "not in camplan.CAM".
- **camplan.py fix:** as found, camplan.py did not import (SyntaxError at line 77: `a['cam_type']='crane'` inside a single-quoted src string). The quotes were changed to double quotes (text only, no logic). The original is at /root/g165/camplan.orig_syntaxerr.py. verbplan imports camplan lazily, so `plan_key` was not affected, but `verbplan.plan()` camera events would have failed.

## 6.5 face2 hook (faces thread)
`rp.apply(L, face2=False)`. When True it sets `RICKPACK_FACE2=1`. The card-build subprocess (`_build_cast`) then runs `import face2; face2.apply(cast)` right after `faces152.apply(cast)`, and job caches get an `f2_` prefix so they never reuse faces152 results. It is OFF by default, so int165 and smoke165 are unchanged. No face code was touched. Caveats for the faces thread: the farm and scratch tex/ already hold faces152 cards, so use a fresh `RICKPACK_SCRATCH` for face2 runs. facelife161's own `_cast()` (the Composer path) applies faces152 separately and needs the same hook there.

## 7. Open
1. **Mid-line blinks.** plan_face blinks only at line onsets and ends. A 3.6 s sentence still holds 106 f without a closure. Rick's B9 sample has no line that long, so this needs a measurement before plan_face gets mid-line blinks.
2. **Composer is front-only.** A speaking face looking @L/@R is flattened to @F, with a warning or a raise.
3. **Per-kind card sets** for sit, airborne and tool exist for teacher only (the pack raises for other kinds).
4. **The in-shot prop lift** needs drawn lift cards with hand entries (int163 swl0-6). No generator exists yet.
5. ~~camplan.py should become the camera table behind `cam_action`.~~ Done Dec 8 (see 'camplan wiring'). Still open: prop_show keeps the G165 smoothstep easing (pinned) instead of camplan's slow_build 0.67.
7. **Prop hand vs gesture** (int165 f54): a character holding a prop up still takes a 623 raise on the other arm, so he reads as both hands up. Needs a rule.
8. **face2 hook** is in place but OFF (see below). The faces thread turns it on.
6. **Edit structure.** Rick's four shots and dissolves (G163 section 2 item 2) are out of scope here. The pack makes one shot.

## v2 (G169): the three 6.1 faults fixed (Dec 8 2026; scratch /root/g169/)
- **Clip:** `characters/g169_rickpack_shot_v2_vs_rick.mp4` (Rick left, ours right, 540x960 each, 30 fps, crf 24, 240 f). **Strip:** `characters/g169_rickpack_shot_v2_strip.jpg` (131 KB, every 8th frame). Frames /root/g169/v2/, built by /root/g169/compose169.sh + strip169.py (copies of compose165/strip165 with new paths). 240/240 frames rendered fresh, 4 spp + OIDN, ~7.3 s/frame (29 min wall), 0 RICKPACK WARN. Originals kept at /root/g169/int165.orig.py and rickpack.orig.py. No face code touched.
- **Rick check:** burst `burst.py 02 14.24 8.0` (/root/g169/rick_burst.jpg). Rick's narrator says "he gives them". f0-25 is the empty corridor, so no face shows on 'Then,'. The teacher fades in at f22-30 with a deadpan face, half-lids and a small closed mouth, and his mouth does not open for the whole beat. He holds the stopwatch up in one hand from his first frame to the cut (f239), and his other arm hangs still throughout. He makes no gesture on 'rule.'.
- **Fault 1 (stopwatch cropped by f120), fixed in int165, shot-specific:** the start framing is now cam (0.02, -1.75, 0.95) and tg (0.02, 0, 0.93). It was (-0.10, -1.55, 0.95) and (-0.10, 0, 0.93): 0.12 m further right and 0.20 m wider. Projected watch bbox: the right edge was 1.025 at f0 and 1.063 at f142 (out of frame). It is now 0.884 at f0 and 0.910 at f140. The push end spot is unchanged (solved by FRAMING), so f164 on matches G165.
- **Fault 2 (free arm raised while the watch is held), fixed by a new general rickpack rule, the prop-hold rule:** `rp.action('prop_show')` registers a hold, by default from the pose to the cut (`hold_to=` ends it earlier). Inside a hold, `L.gesture`/`rp.gesture` drops any pose on the free arm, and any pose or hang on the prop arm, with a `RICKPACK WARN` and a return of None. `rp.gesture` then also skips its return to hang. A gesture called BEFORE the action that falls inside the hold is a trap (RickPackError when strict). Opt-outs only where Rick does it: `prop_ok=True` on the gesture, or `free_ok=[(f0, f1)]` on the action. Recipes (which call lib directly) are not affected. int165's `rp.gesture(g, -1, GK, 'raise', hold_to=wf('Every'))` is removed, so the automatic react147 raise_one at f52-66 is gone too. Rule checks are in /root/g169/rule169.py (rule169.log): gesture before action raises; free-arm and prop-arm gestures after the action are dropped (0 reacts); prop_ok keys; free_ok passes; a gesture after hold_to keys. This closes open item 7.
- **Fault 3 (open grin on 'Then,'), fixed in int165, shot-specific (no face code):** `rp.say` now gets the words without 'Then,', so f0-10 hold deadpan_tick with the small mouth (Rick has no face there, and his first face is deadpan and closed). Talk ranges are now (11-63), (66-175) and (178-230). Speaker blinks are still 6 closures = 0.75/s. The swaps at f37 (smug, under a blink) and f166 (smug_grin pop) are unchanged. Listener unchanged.
- **By eye** (/root/g169/st/sheet.jpg f0/54/120, /root/g169/push.jpg f140-200): f0 is deadpan with a closed small mouth. At f54 the free arm hangs and only the watch is up. f120 has the watch fully inside, right of the head. The push lands as in G165. **Still different from Rick (out of scope, as in 6.1):** our teacher still lip-syncs a narrated line (Rick keeps the mouth shut: rule 185 says no mouth here, and the narrator line is "he gives"). There is still no establisher or cut-back, the set is flat, and the listener is on screen.
