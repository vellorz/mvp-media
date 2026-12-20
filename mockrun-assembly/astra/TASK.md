# Astra task: shotspec.py (track B, mock run 2026-12-19) — bounded, <= 2 h

Goal (persistent: keep working until done; checkpoint after each sub-step):
Write `shotspec.py` (pure Python 3.11 stdlib, NO Blender, NO network) in this folder plus `test_shotspec.py` (unittest).

Inputs (read-only copies):
- ../inputs/plan/shotplan.json  (list of 25 shots: id, t0, t1, f0, f1, earning_word, loc, framing, camera, action, cast, closeup, gag, rick_ref, rick_class)
- ../inputs/plan/camera_plan.json (track K camera plan; read it to align camera classes, don't modify)
- optional: a words json (ElevenLabs-style alignment: list of {"word","start","end"} seconds, or {"words":[...]}) passed via --words. It may be absent.

CLI: `python shotspec.py --plan PLAN --out shotspec.json [--words WORDS] [--fps 30] [--camplan CAMPLAN]`

Output shotspec.json = {"fps":30, "source":{...}, "shots":[...]}; per shot:
- id, loc, framing, rick_ref, rick_class, earning_word
- f0, f1: from word timings when --words is given (shot boundaries snapped to the nearest word start of the earning word / next shot's first word; keep contiguity f1==next f0; never shorter than 24 f), else plan f0/f1. Record "timing_source": "words"|"plan".
- cast: instances list [{inst, kind, role}] parsed from the free-text "cast" ("monk, extras x2" -> monk_1, extra_1, extra_2; "monk, monk, shop man" -> dedupe to monk_1 + shopman_1). kind map: monk->monk, shop man->shopman, extras->extra, others -> slug.
- beats: list of {f, verb, inst, action_class, gesture?, prop?} found by scanning "action" for verbs (pats, pulls, glances, tucks, turns, walks, knocks, opens, leans, holds up, points, runs, carries, gives, takes, bakes, tastes, cheers, gasps, shows, ...). Beats are spread over [f0,f1] in text order (first beat at f0+6, last no later than f1-6) unless a word timing matches the verb, then keyed to that word's frame. action_class vocabulary (rickpack-style): hold_present, reach_grab, put_down, tuck_away, look_around, turn, walk, knock, door_open, lean_out, point_go, show_prop, push_pull_carry, react, talk.
- turnplan: C's TURNPLAN format {inst: {"keys": [[f, yaw_deg], ...], "kind": kind}} — e.g. "turns from camera to profile" -> keys [[f_turn0, 0], [f_turn1, 90]] for profile right (direction from "walks right"/"left"); hold through the first 30 % of the shot when the shot also walks (S06).
- walks: [{inst, f0, f1, dir: "+X"|"-X"}].
- camera: list of {f0, f1, cls} with cls in {push, pull, pan-follow, truck-follow, crash-zoom, snap-punch-in, dive, tilt, hold} parsed from the "camera" text ("dive into robe pocket"->dive, "truck-follow side walk"->truck-follow, "small push; then hold then pan to door opening"->push,hold,pan-follow split over the shot). If camera_plan.json has an entry for the shot, copy its moves as "camplan_ref".
- props: [{name, holder_inst, contact:[[f_a,f_b],...]}] for hand-contact intervals (track M handprop): e.g. S05 paper held from pull beat to tuck beat; S07 spoon held from "holds up" to f1; door contact for knock frames (3 knocks = 3 contacts of 4 f, 8 f apart).
- closeup text and "insert": true when closeup starts with "PROP CU".

Rules: deterministic, no randomness. Unknown verbs are reported in "warnings". Keep the module < 500 lines.
Tests: S05, S06, S07 from the real plan must produce: S05 beats pats/pulls/glances/tucks, paper contact interval; S06 turnplan monk keys 0->90 inside first 30 %, walk +X, camera truck-follow; S07 3 knock contacts, door_open beat, lean_out beat for shopman_1, spoon contact. Plus a words-timing test with a synthetic words file.

Checkpoint protocol: after EACH sub-step (parser, beats, turnplan, camera, props, words timing, tests green, final run) append 2-4 lines to PARTIAL.md (what is done, what is next, command to verify). Finally run the tests and `python shotspec.py --plan ../inputs/plan/shotplan.json --out shotspec.json` and write a short DONE section in PARTIAL.md.
Write only inside this folder (D:\AI\MVP-render\mockrun\assembly\astra). Do not touch git.

## UPDATE 23:16Z (coordinator): VO is now take 2. Read words ONLY from take2_final.words.json (path ../inputs/plan/take2_final.words.json when it appears); never take 1. Frames must be shot-relative-ready: shotspec is re-run after every re-time.
