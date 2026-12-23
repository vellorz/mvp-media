# camfollow: the camera follows the action (fix 7, track K, mock run 2026-12-19)

Owner's fix 7: "Camera tracks the action the way Rick does: when the line describes a movement, the camera follows it.
Measure Rick's moving-camera % of frames, motion per shot and crash-zoom count; our video must land inside Rick's
p10-p90 band (rickcam.py)."

## Files
| file | what | runs in |
|---|---|---|
| `rickfollow.py` | video metrics: camera moving %, per-shot camera motion, crash-zoom events/min, subject-travel events and the share the camera follows | python + opencv |
| `camgate.py` | `band` builds `rickband.json` from Rick results; `check` gates a video on Rick's p10..p90 for the 4 owner metrics; `selftest` = rule-698 proof on Rick | python |
| `camfollow.py` | Blender module: `chain()` Rick's eased move chain, `follow()` pan/tilt (or truck) follow with lag, push and a framing guard, `crash()` snap crash zoom, `whip()` whip join, `apply_plan()` | Blender / bpy |
| `camplan_check.py` | plan gate: every narration line with a travel verb has a camera follow in a shot that carries it | python |
| `camfollow_check.py` | per-frame Blender check of every follow window: follow ratio, zoom, subject in frame, no pops; crash zooms reach x1.4 | Blender / bpy |
| `plan/make_camera_plan.py` | builds `camera_plan.json` from the lead's `shotplan.json` + script (shot-relative, re-times itself) | python |
| `test/test_scene.py` | bench: 2 shots, walker + thrown parcel; `before` / `after` / `chain` modes | bpy |
| `rick7/`, `rickband.json` | 7 cloud Rick videos measured; band (replace with the 35-video run from track Q: `camgate.py band <35 json>`) | |

## Pipeline (per video)
1. `make_camera_plan.py` -> `camplan_check.py camera_plan.json` (PASS before the build).
2. Builder fills `"subjects"` (role -> object name), calls `camfollow.apply_plan(plan)` after the shot cameras exist and the scene
   resolution is set (the framing guard reads the frame shape).
3. `camfollow_check.py SHOT.blend camera_plan.json` (PASS before the render).
4. After the render: `camgate.py check final.mp4` (Rick p10..p90) and rickcam.py (rule 706) as before.

## Rick numbers, 35 videos (rickfollow.py on the PC via track Q, Dec 20; rick35/, rickband.json = this band)
| metric | min | p10 | median | p90 | max | our Reykjavik |
|---|---|---|---|---|---|---|
| camera moving % of frames | 53.7 | 60.5 | 74.7 | 84.5 | 93.7 | 69.6 |
| per-shot camera motion (px/f@1080) | 5.12 | 5.9 | 10.38 | 16.32 | 18.73 | 9.06 |
| crash-zoom events / min | 4.0 | 6.3 | 16.7 | 26.9 | 34.2 | 14.1 |
| follow share of travel events | 0.375 | 0.477 | 0.714 | 0.919 | 0.938 | 0.67 |
Rule 698 self-test on 35: gate (min..max, 10 % margin) 35/35; p10..p90 27/35 per metric, all four 14/35 (warn level).
Reykjavik passes with no warning: the whole-video numbers were never our gap; the fault is per shot (narrated moves
not followed), which camplan_check + camfollow_check now gate.

## Earlier band, 7 cloud videos 04/10/12/22/24/34/35 (rick7/)
| metric | min | p10 | median | p90 | max |
|---|---|---|---|---|---|
| camera moving % of frames | 71.4 | 71.5 | 74.7 | 81.2 | 89.8 |
| per-shot camera motion (median of shot means, px/f@1080) | 8.65 | 8.77 | 11.08 | 15.55 | 16.54 |
| crash-zoom events / min | 14.9 | 15.6 | 23.8 | 30.1 | 34.2 |
| follow share of subject-travel events | 0.667 | 0.68 | 0.75 | 0.894 | 0.913 |
Rule 698 self-test: gate (Rick min..max, 10 % margin) 7/7; warn level p10..p90 5/7 per metric, all four at once 3/7.
Rule 724 (owner Dec 19 22:47Z, "whatever makes us have the style that he does"): FAIL outside min..max, WARN outside p10..p90,
and every shot is planned to land near Rick's median.

## Bench (test/test_scene.py, 270x480 Cycles, 240 f)
| check | before (static base camera) | after (camfollow) |
|---|---|---|
| camfollow_check walk window | follow 0.01, in-frame 0.44: FAIL | follow 0.77, zoom -8 %, in-frame 1.00, 0 pops: PASS |
| camfollow_check thrown window | follow 0.00, in-frame 0.54: FAIL | follow 0.68, zoom +29 %, in-frame 1.00: PASS |
| crash zoom f200 | lens x1.0: FAIL | x1.93: PASS |
| rickfollow follow share | 0.00 | 1.00 |
| moving % / crash zooms per min | 0.4 / 7.5 | 81.0 / 15.1 |
The bench is 8 s and two shots, so its whole-video numbers are not a Rick comparison; the full render is.

Stills: `test/K_before_after_walk.jpg`, `test/K_before_after_thrown.jpg`.

## K2 check of the follow detector (Gemini Helium, 30 Rick strips)
`follow_share` catches 7/8 real follows but also counts pushes/reveals during travel (16/19), so it is a coupled-move share, not strict following. Strict following is gated per shot in Blender (camfollow_check). Details out/K2/SCORE.md.

## Known limits
- Travel events are found from LK corner residuals. Flat card characters give few corners; trucks through deep sets add
  parallax that reads as subject motion. Follows therefore default to pans/tilts (mode "aim"), as Rick's lateral moves are
  mostly rotations (CAM2, INFERRED).
- Class track shares are INFERRED from Rick's overall follow ratio (median 0.5 on follow events) until track Q's Q2
  per-action numbers land; then edit `CLASS` only.

## Framing (Dec 20, pop thread request; INFERRED, WARN only)
camera_plan.json now carries a `framing` block (Rick: camera 0.3-0.6 m, 18-24 mm, 25-50 deg off the facade, slight up-tilt,
hero ~0.38 of frame height with at most 1 shot in 5 a tiny beat under 0.15, foreground near the lens, sky in outdoor shots).
camfollow_check.py prints per-shot hero height / camera height / lens and a video summary, WARN only. It becomes a gate
(and a camgate video band) only after P-A1's 35-video census passes Rick (rule 698). Bench: hero 0.32/0.47, eye-height
cameras 2/2 -> WARN, as expected for the old bench camera.

## Rig yaw cap (Dec 20, pop thread catch)
The 2D rig (cards, noodle arms, hand cards, wleg curves) only lines up from the shot camera's own yaw. apply_plan now ends
with yaw_cap(): the camera's world yaw stays within a soft (tanh) 8 deg of its keyed yaw, and the rest of each pan becomes
lens shift_x, so the subject still travels on screen the same way (no parallax either way). Whip frames keep their rotation.
Get the 3/4 view by turning the SET root around the characters (~-25..-62 deg, pop after.py @796a2d2), not the camera.
Plan key `rig_yaw_tol_deg` (or framing.rig_yaw_tol_deg); null turns it off once C's rig faces any camera.
Verified: bench PASS (walk 0.73, thrown 0.61), journey PASS, K1's 10 cases 10/10. Bench pans of 25-32 deg were moved into shift.

## rickframe.py (Dec 21): Rick framing for all 25 shots
camera_plan.json shots carry `frame_spec` (kind ext/int/insert, cam_h, lens, yaw off facade, side, hero, hero_h, feet_y,
hero_x, fg, sky, at). Build order per journey: build cast + set, point every rig LOCKED_TRACK at the journey camera,
`rickframe.place(cam, hero, frame_spec, frame)` (keys the BASE pose), `rickframe.foreground(cam, frame, hero)` where fg,
THEN camfollow.apply_plan (follows/crashes/whips ride on top), then camfollow_check. `rickframe.measure()` gives hero_h,
sky share (top 20 %, rays that hit nothing), foreground share (hits < 3 m), cam height, lens without rendering.
Demo on B's v3e (S06-S08): sky 0.00 -> 0.01-0.54, perspective street, barrel at the frame edge, hero solved to spec
(test/K_framing_S06-S08_before_after.jpg). Street yaw 45 (35 left the facade filling the sky band). INFERRED until P-A1 v2.
Known: hero_h is the card bounding box, ~15 % larger than the visible figure; P-A1 v2 calibrates on visible pixels.
`rickframe.place_journeys(plan)` (CLI `--journeys --apply`) keys each camera's base path: a shot holds its pose from f0;
a "move" join eases to the next pose over the last 18 f before the join (Rick chained move); whip/cut/dissolve joins switch
on the join frame (CONSTANT). Foreground props show only inside their own shot. Verified on v3e S06-S08 (hold, 18-f ease at f527, switch at f583).

## Aimed crash zooms (Dec 21, B: a centre crash landed on the shop man's apron)
Plan crashes carry `subject` (the shot's frame_spec hero) and `close: true`. crash() then pans/tilts with the same snap
ease so the subject's face (its _head/_d_/_face cards, else the top 20 % of its box) lands at x 0.5, y 0.58, and sizes
the zoom from the subject's on-screen height so head + shoulders fill 0.75 of the frame (scale clamped 1.4..4). Lens
shift is accounted for. Hold runs to the end of the shot's no-cut run (move joins), not to the camera's end, so the next
whip/cut shot keeps its own base lens. Bench: walker face lands at (0.48, 0.59). Cases 10/10, journey PASS.
S08 (lead): no crash; medium head-to-knees (hero_h 1.2, feet_y -0.35) + small push on the belly shake f603-651.

## Zoom targets (Dec 21, owner: zooms land on the prop being used, the action or the face - never the belly)
rickzoom.py measures Rick's zoom-ins (crash + slow push), their zoom centre and end frames. #22 + #35 (56 zoom-ins, by eye,
rickzoom7/LABELS_22_35.md): face/character 46 %, prop/hand 38 %, place 16 %, torso-only 0. Every plan crash and every
non-travel push now names `target` face/hand/prop/place + `subject`; follow(target="face") tracks the head, crash aims at
the face (y 0.58) or centres the prop/hand and sizes it to 0.45 of frame height (Rick inserts). Checks: camplan_check FAILs a
zoom without a target and a place share > 0.25; camfollow_check FAILs a zoom whose target is not where Rick puts it at its end
(face x .2-.8, y .40-.85; prop/hand centred and >= .15 of frame height). Bench: aimed crash PASS (face at .48,.59), old
centre crash FAIL (face at 1.36,.80). Q16 (lead): quoted lines push onto the speaker's face (S07 f566 monk, S09 f674 shop man).
P-Z1 (Astra, 35 videos) confirms the shares.

## Whip fix (Dec 21, B/Astra BX2: S08 whip_in flashed a sharp empty window at f583 and reversed)
Same-camera whips leaked the out-phase's last key into the in-phase, so the camera ended the whip still turned (bench:
-17.9 deg left over) and the join frame sat on a full 35 deg. Now the in-phase starts from a snapshot of the pre-whip pose,
the join frame is already on its way back (20 deg, continuing the same direction), and the camera is back at 0 five frames
later. Motion blur: use_motion_blur is not animatable, so it is switched on for the scene and the SHUTTER is keyed (CONSTANT):
0 outside whips, 1.0 on the whip frames, so every in-between frame is smeared like Rick's. Cases 10/10, journey PASS.

## MEASURED framing (Dec 21 pm): P-A1 v2 partial (Astra orchestrator + 4 sub-agents, 26/35 Rick videos, 772 frames)
Supersedes the pop report's low up-tilted camera (by eye). Rick: camera LEVEL (78 %; horizon at 0.52 of frame) at ~0.72 of
the character's height ('eye' 78 %, 'low' 4 %); yaw off facade ext p50 10-20 (p75 30), interior p50 0; hero height ext medium
p10/50/90 .16/.41/.62, interior .27/.48/.73, ext wide .05/.11/.22, tiny (<.15) 10 %; foreground in 21 % (ext) / 30 % (int)
of frames covering .07-.21; sky top-20 % ext medium p50 .16. frame_spec now uses cam_h_rel 0.72 + tilt_deg 0 + yaw 20/10 +
hero .41/.48, foreground on 6 of 25 shots; foreground() avoids every character box. Sheet test/K_framing_measured_vs_byeye.jpg.

## Beat framing (Q17, Dec 21)
`plan/beats_lisbon.py camera_plan.json` writes `beats` (46 narrated beats: words, what they name, subject, Rick median fill).
`rickframe.place_beats(plan, hero_of)` keys one camera pose per beat (char .58 H, char_action .55, crowd .35, place wide,
prop insert at 43 % bbox area); 7-f snaps 2 f before the word inside a run, hard switch at whip/cut joins. Then
`camfollow.apply_plan(plan)` (beat_mode skips planned crashes: the beat snaps are the zooms).
CLI: `rickframe.py BLEND plan OUT --beats [--only S06,S07] --apply`, then `--framefill` -> OUT/beats_ours.csv for Q17 framefill.py.
S06-S08 on v3e: FRAMEFILL PASS (named on screen 1.00, fills in band 1.00, 6 beats). Sheet test/K_beats_S06-S08.jpg.
Fix: place()/place_prop() keep the solved pose after measure() (its frame_set re-read old keys, so every beat had one pose).
Q17 v2 (7 Rick videos, 199 beats): beat targets now char .45, char_action .40, crowd .35, place <= .10, prop area .30; S06-S08 framefill (7-video bands) PASS 6/6.

### What the camera does while a beat holds (beatpush.py, Dec 21)
Measured on the 199 Q17 beats of 7 Rick videos (rick7/beatpush7.json; longest run per beat without cut, crash or whip, 174 holds):
63 % of holds push in > 2 %, 24 % pull out > 2 %, 7 % stay still. Net zoom p10/50/90 -12/+6/+36 %; push-ins alone median +13 %.
Per second p25/50/75: char +2/+8/+16, crowd +6/+8/+17, prop -1/+5/+15, char_action -4/+2/+6, place -11/+1/+13 %.
`beats[].hold_zoom` cycles through those quartiles per class x beat length (capped 30 %). place_beats keys it (no separate
push pass needed) and pans to keep a moving subject where it was framed. apply_plan ignores chain/follow/nochain/crash in beat_mode.

### beatcheck.py (Dec 21)
`python -I beatcheck.py BLEND plan/camera_plan.json OUT --shots S05,...` -> OUT/beats_<blend>.csv (Q17 framefill input + object, land_f)
and OUT/beatcheck_<blend>.json (MISSING, LATE, LOST, HIDDEN, INSIDE, JUMP, BELLY). S06-S08: PASS; a planted wall and a wrong pan are caught
(HIDDEN, LOST). INSIDE, JUMP, LATE, MISSING and BELLY have not been tried on a planted fault yet. `rickframe.resolve()` picks the shot's own rig (S05_monk) before the subjects map.

### insertcam.py: prop close-ups over a built shot (Dec 21)
`python -I insertcam.py IN.blend plan/inserts/J3.json OUT.blend`, as the LAST camera step. Lays framed windows (prop area, or width/height share)
over the shot's own camera. The camera only slides on the line rig -> shot camera, so card yaw and hand contacts do not move
(measured on J3 and J6: yaw change 0.00 deg, hands 0.000 m, S11 camera unchanged). Sheet test/K_inserts_J3_J6.jpg.
J3_tins_first.json (tins on "tiny cups", custard bowl on "yellow cream") is the one that matches the words; J3.json fits the first build's action order. The f0 insert sets the shot's opening size.
Sizes tuned to Q17: framefill PASS on J3 (tins first, 5 beats) and J6 (2 beats); beatcheck PASS on both.
place_beats clamps every beat to its camera's no-cut run and the scene end (a beat past the end tilted the camera 15-22 deg; reproduced and fixed).
Size changes between neighbouring character beats (Dec 21): Rick changes size >= 1.2x in 79 % of 38 pairs, median 1.5x; one size runs p90 3.0 s,
longest 4.5 s. beats_lisbon.py alternates a median and a big target, big on quoted lines; beatcheck flags SAME over 4.5 s (WARN over 3.0 s).

## Quoted lines and big reactions (Dec 21)
`rick7/quotes_reactions.csv` (read by eye off Rick stills, about +-1.5 % of frame height): speaker's face on a quoted line 14-25 %, median 18
(16 quotes, 8 videos); actor of a one-person reaction 28-78 %, median 48 (18 reactions, 10 videos; 14 of 18 are under 60 %).
Beats carry `kind` = quote / reaction. `place_beats` sizes a quote on the FACE (.22) and takes per-beat `spec` (hero_x to keep the
other person out). `beatcheck` FAILs outside Rick's range and WARNs under our aim (face 18 %, actor 60 %).
Sizes are now measured on a card's visible pixels (`card_pts`). Before this, faces read about 1.4x and bodies about 1.2x too big, so every
framefill/beatcheck size result from before this commit is too high and has to be rerun. `plan/poses/J2_v2.json` = absolute camera keys.

## Backgrounds in the opening (Dec 21, owner: "first 15 seconds is basically one scene")
`viewcheck.py VIDEO` counts views (colour histogram of the frame) and the longest one. Rick, 7 videos: 6-11 views in the first 16 s, at most 7.25 s
on one, 9.75 s anywhere. Rough cut 1 (S01-S09): 4 views, 11.75 s on the gate = FAIL. Plan beats can carry `cut` (hard cut to a new view),
`spec` {yaw, side, hero_x} (move round the subject) and `zoom_keys` [[frame, lens gain]] (the push on the laugh). S01-S05 use them.

`reactpush.py plan.json` (owner check 8) runs on the plan before a build: reaction words need a reaction beat with the actor at 40 % of frame height
or a face at 15 %, spoken lines need the speaker's face. Rick's camera pushes 0-11 % on reactions, so the push itself only warns.

`seencheck.py BLEND plan OUT --shots S16 --clips DIR` (owner-issue row 18): renders two small stills per beat, with and without the named subject; the
pixels that differ are the subject as the camera sees it. Then compares the rendered clip on those pixels. About 20 s per beat on 4 cloud cores.

## Joins: no plain cuts (Dec 22, Q142)
Rick, 7 videos: 0, 0, 0, 0, 2, 4 and 13 plain cuts, median none; 3-13 blends a minute (median 9), each 3-5 frames long; inside a place the camera travels
(10-40 frames). `rick7/joins7.json`. Q's older 3-13 cuts a minute counted blends and snap zooms as cuts.
| file | what |
|---|---|
| `cutrate.py` | counts plain cuts in a video or, with `--plan`, in a plan; also run by `camplan_check.py` |
| `travel.py` | turns a cut inside one set into a camera move on the finished blend; `about` swings around a person; held props baked to the camera's bearing turn with it |
| `xfade.py` | 4-frame blend between two sets, made in the join, no render |
| `reframe.py` | pitch, pan and lens only: whole heads, less bare floor; cards and hands keep their contacts |

Order on a journey: place_beats or the builder's cameras, apply_plan, insertcam, `travel.py`, `reframe.py`, then the gates. Before a travel check that nobody jumps
or is swapped on the join frame (`plan["fades"]` is for those). Plan keys: `travels`, `fades`, `reframes` (plan/reframes_lisbon.json).

## Dec 23 2026: blurred swings refused, picture size
- `swingcheck.py VIDEO`: refuses blurred sideways camera swings (whip pans). 7 of 7 Rick videos pass, the Lisbon film fails at its six. `camgate.py check VIDEO` runs it by itself, so `cameracheck.py film` does too.
- `camgate.py` measures at 1080 wide. The fast-zoom count also moves with the OpenCV version (Rick 34: 36.0 on 5.1, 39.6 on 4.11), so its limit has 4.5 a minute of room. The playbook's `cameracheck.py` limits decide.
