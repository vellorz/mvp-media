# G166 Verb planner: new action classes + Rick's action camera (Dec 8 2026; thread plan-camera; scratch /root/g166/)
G163 bug 12 found that `plan92/verbplan` had no prop-show class and no camera output, so the G163 push was keyed by hand. This adds both.
- Kit: `gap-audit/kit/plan92/` → `verbplan.py` (classes, styles, phases, `ev['cam']`), `camplan.py` (new: camera table, G148 easing, `cam_key`), `classpick.py` (facts → new classes, `pick_action`).
- Sources: G153 R1-R9, G159 T-A/T-B/T-C, S1-S3, K1-K3, G134, G162 per-class verdicts, G148 shapes, rule 634, G163.
- Status: every class anchor and camera window comes from the same Rick clips it is tested on, so the in-sample scores below are fits, not evidence. One small out-of-sample camera check was run (section 4). Its result is weak.

## 1. What a builder gets
`plan(words, actions)` returns one event per action. Each event has the old fields plus these:
- `phases`: the secondary frames for the new classes. Examples: glint, hand_pop, o_eyes, launch/apex/land, impact/flash.
- `style`: the variant used.
- `cam`: the camera event.

`cam` is one of two kinds:
- A move: `{type, start_f, land_f, shape, peak, magnitude{zoom, pan}, frame_target, src, default: True}`. Only classes where rule 634 or a G162 DEFAULT names a Rick move get one.
- No move: `{type: 'drift' | 'hold', src, note}`.
  - **drift**: Rick keys no move to this action. The shot keeps its generic slow push or drift (G74, G148). Classes that are not measured also get drift, because 634 forbids invented moves.
  - **hold**: Rick's frames hold the camera still on this action, so we hold too.

`camplan.cam_key(cam, tg, event, L=None, cam_end=None, tg_end=None, zoom=None, pan=None)`:
- Keys a camera and its TRACK_TO target on ones, from start_f to land_f, with CONSTANT interpolation.
- The easing follows G148: speed rises as sin² to the peak position and falls as cos² after it. The peak sits at 0.04 for snap_start, 0.5 for ease_in_out and 0.9 for slow_build. A probe of the curve lands each shape in G148's own class.
- The start framing is wherever the objects are when it is called.
- push/pull/follow dolly along the view line so the target plane scales by (1+zoom). truck/pan/follow shift by pan × the frame width at the target.
- It uses `L.kloc` / `L._const` when `L` is given.
- drift/hold events key nothing and return `[]`.
- If a class has no measured size (prop_show ECU, rotary ECU, erupt), it raises an error that asks for `cam_end/tg_end` (the builder-solved framing, as in G163). It never guesses.
- No bpy import. Tested on mock objects in plain python and on a real camera + empty in Blender 4.2 (`/root/g166/test_camkey.py`): 39 keys, scale 1.28, peak speed at 0.89 of a slow_build move, all keys CONSTANT.
- rick-pack can call `from camplan import cam_key`.

`classpick.pick_action(facts)` returns a ready action dict `{cls, anchor, style, launch, travel}`. The new facts are: `to_lens`, `lift` (arc/flick/thrust), `tool` (tool noun), `result`, `airborne`, `phone`, `wide`, `place`, `subject`, `style`. New verb sets: SIT, STAND, SNEAK, CATCH, REACH, PHONE, LAUNCH. 'catch' moved out of TAKE.

## 2. Classes (key = offset vs the anchor word onset, f = 1/30 s)
| class (style) | anchor word | key | move | camera (`cam`) | source |
|---|---|---|---|---|---|
| prop_show | prop noun / the word the prop lands on ('minutes') | 0 | none (pre-posed); glint +1..+2 | **push** -22..0, slow_build peak 0.67; end = prop centre-right, ~0.5 W (builder solves) | 634, G153 R5, G163 |
| prop_show arc / flick / thrust | prop noun | -1 / 0 / 0 | 8 / 3 / 24 f, arm only | arc **hold** (#05); flick drift (cut vs push unclear); thrust **push** -24..0 (n=1) | G153 R6 |
| sit (flop) | result word, or the word after it | -2 | 5 f (flop 3), legs 1 f late | **push** -8..+15 snap_start +17 % | 634/G155; G162 sit medians n=4 |
| stand (calm) | verb / subject pronoun | +4 (calm +9) | 4 f (calm 6) | **push** +2..+36 slow_build, zoom 0.10 (not pinned: Rick +3..+70 %) | 634/G155; G162 n=3 |
| airborne (thrown) | result word ('fired'); `launch` = subject noun → +2 | +2 (land) | 6 up / 3-4 hang / 4-5 down | **follow** -18..+22 snap_start, +58 %, pan 0.37 W toward `travel` | G153 R7, G162 DEFAULT 5/5 |
| airborne burst / hop / swing | 'up' / 'skip' / destination noun (`launch` = verb, 0 f) | 0 / +1 / +7 | 5 / 3 / 25 f | burst **hold** (#10); hop and swing follow | G153 R8-R9 |
| tool_rotary | result noun | 0 | cycles from the cut, never stops; 8-9 f per turn (crank), 6-8 (stir/knit) | **push** -6..0 slow_build into an ECU of the work point (builder solves) | 634, G159 T-B |
| tool_stroke (long) | object word, else verb | +3 (impact) | raise -8, hold 3-5 (long: 22 f stroke from -1) | **hold** (static in 4/4) | G159 T-C |
| sneak (guard / wide) | verb (guard: place noun) | 0 | 1 in-between; O-eyes -12, sweat -9, stop +18, bend +19..+23 | **push** -10..+25 ease_in_out +17 % (weak, INFERRED); wide = drift | G159 S1-S3, G162 weak default |
| catch (passive / net) | object pronoun/noun | 0 (passive +5, net +5) | hand pops -5, look down +1 | reflex drift (shot arc); passive/net **hold** | G159 K1-K3 |
| phone (slow) | phone noun | -2 (G91 calm) | 8 f | **push** crash -6..+5, x4.5 (zoom 3.5), peak 0.6; slow -17..+12 snap_start +12 % | G162 DEFAULT 4/5 |
| reach | reach / pick-up verb | 0 | 6 f bend ~40 deg | **push** -9..+29 slow_build +28 % | G134, G162 DEFAULT 3/4 |

These older classes now also carry camera output:
- **effort**: push from the end pose, +0..+30 f, +25 % (G85 #02). The crane variant needs `cam_end`.
- **reveal**: truck -6..0 vs the key, so the object enters ~1 f before its noun. The pan size is for the builder to set; 0.12 W comes from #615, n=1.
- **reveal_pronoun**: pan, then the swap +2 f (G135). Length not measured.
- **erupt**: pull 0..+23 (G88). Size: solve the framing.
- **jolt / vehicles**: track for the whole shot (no frames).
- **count_gesture**: a push ON the counted noun only when `a['counted']` is given (G145). Its length is the G148 generic 36 f, flagged in `src`.

Every other class gets drift. Each drift entry states Rick's G162 rate in `src`: startle always moves but has no default, take/throw/point/gesture/strike vary, turn is not measured, and the reciprocating tool push is n=1.

## 3. Tests (all IN-SAMPLE)
- Old tests unchanged: `verbplan.py` 8/8, `oos` 2/3, `g142` 5/7 (same as before this change), `g144` 3/5, `classpick.py` 12/12, rvk6_dryrun output identical.
- `python3 verbplan.py g166`, body keys: **26/26 within ±3 f**. These are the same Rick clips the offsets were read from, with traced = the doc's offset on the json3 onset, so this only checks that the code reproduces the docs.
- Camera vs Rick's measured move windows (G162 table, G159 #22, G163 #02), 26 rows:
  - family 22/26, start within ±3 f 14/26, land within ±3 f 11/26;
  - the misses are sit (G162 family split: truck 2 / push 1 / tilt 1), stand #54, airborne (spread ±15 f), and phone #179 / #319 (late moves);
  - the recipe windows are medians of these same rows, so the timing spread is the real finding: only prop_show, rotary tool, phone-slow #347 and sneak #341 land within ±3 f at both ends.
- `classpick.py g166`: 13/13. The facts were written by hand from the doc rows, so this checks the routing only.

## 4. Out-of-sample camera check (pre-registered: /root/g166/oos_pred.json, then /root/g166/oos_cam.py)
Method:
- 8 fresh catalog rows from the default classes. None is among G162's 104 examples.
- Predictions were written before probing.
- The shot window comes from the G162 thumbnail-cut detector. The move comes from the same G162 measure (speed > 15 % of peak around the peak), using the full-frame ORB probe (v<NN>.json). The edge probe exists only for G162's rows, so character motion leaks more here.

| row | class / word | Rick move (vs word) | planner | family | start ±3 | land ±3 |
|---|---|---|---|---|---|---|
| #22 24.8 | reach 'reaches' | pan/truck 0.90 W, +30..+84 | push -9..+29 | X | X | X |
| #25 27.0 | reach 'picks' | pan/truck 0.55 W, -16..-5 | push | X | X | X |
| #15 13.28 | reach 'ammo,' | pan/truck 0.64 W, -44..-28 | push | X | X | X |
| #19 35.48 | reach 'buy' | push +1.7 % (near hold), +24..+34 | push | OK | X | X |
| #12 24.6 | phone 'emails' | push +183 %, -28..+5 slow-build | crash push -6..+5 | OK | X | OK |
| #16 31.68 | airborne 'every' | pan/truck, +14..+23 | follow -18..+22 | OK | X | OK |
| #15 58.64 | airborne 'pounds' | push +35 %, -12..+3 snap-start | follow | OK | X | X |
| #25 26.2 | sneak 'creeps' | pan/truck 0.55 W (following him), +8..+19 | push -10..+25 | X | X | X |

**OOS: family 4/8, start 0/8, land 2/8.**
- Reach failed 3/4 on family. Rick trucked or panned in 3 of the 4 fresh reach shots. G162's "push 3/4" reach default (n=4) does not hold here.
- The sneak row is the G159 S1 shot. The camera pans after the creeper, which matches G159's "slow push + pan after him" rather than G162's push.
- Phone and airborne kept the family.
- Start frames miss everywhere. The planner's fixed start offsets are not reliable; land frames are a little better.
- Caveats: n=8, a full-frame probe (character leak, e.g. the creeper's own travel), automatic shot windows (two hit the 6 s window limit), and #25 'picks' / 'creeps' are the same shot.

## 5. Recommendations
1. Use the camera events whose family held out of sample (phone push, airborne follow) and the 634 classes timed on one exemplar that the docs confirm (prop_show and rotary push landing ON the noun). For all of these, treat `land_f` as the anchor and start_f as a suggestion.
2. **Reach: demote the G162 reach default to guidance.** OOS 1/4 push; Rick trucks or pans to the reach as often. This needs the owner's call under 634 ("default ONLY if copying Rick exactly supports it"). Until then, the code still emits push per G162. Change `CAM['reach']` to drift if the owner agrees.
3. Sneak: the move is a push and/or a pan that follows the sneaker, so `travel` matters. Weak default; keep it flagged.
4. Body anchors for the new classes have **no OOS test yet**. Next blind test: 1-2 fresh rows per class (sit/stand from the 54 seated rows; tool rows #01 23.0, #22 6.0 unreadable).

## 6. Files
- Kit `gap-audit/kit/plan92/`: verbplan.py (T + VAR + _phases + plan(camera=True) + G166 / G166CAM tests), camplan.py, classpick.py (CASES166, pick_action).
- Scratch `/root/g166/`:
  - plan92_orig_backup/ (pre-change copy);
  - test_camkey.py (plain python + `blender -b -P`);
  - oos_pred.json, oos_cam.py, oos_cam.json;
  - rvk6_before/after.txt.
