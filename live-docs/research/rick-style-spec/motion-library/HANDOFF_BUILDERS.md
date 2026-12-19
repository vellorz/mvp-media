# Switching on coordinated combos (round 6) in a build

- Code: mvp-media branch claude/project-thread-d5lr4u, commit b90b066 (on ymnxtb a34e98e = 353a/354a turns + poses, on v7vnb2 be340ee). Merge into
  your build branch. Additive and opt-in: a scene without combos renders pixel-identical (r5test frames 30 and 66, max pixel diff 0).
- cast.json, per character: "turns": "all", "poses": "all", "combos": true. Re-run cast.py: writes <kind>_btop / _blegs / _blegsw1 / _blegsw2
  split-body textures, new pose cards (reach, swing, throw, hands_head, + inferred wave_a/b, clap_open/clap, cross) and the "back" face.
- Scene: lib.combo(ch, frame, name, side=+1 (toward screen right) / -1, face='smug', frm=<current head level>, face2=None) BEFORE finish().
  Returns the last frame it changes. finish() hides the original body card for that character and shows the split torso/legs cards.
- MEASURED (usable): tilt_talk, lean_reach, laugh_lean_back, laugh_bob, swing_down, toss, point_out_tilt, turn_and_point, eureka_point_up,
  victory_up, dip_talk, panic_clutch, startle_dash, glance_shift.
- INFERRED (raise an error unless named in cast.json "combos_approved"; owner has approved none yet): look_back_shrug, startle_recoil,
  double_take, wave_hello, clap, cross_arms_huff, akimbo_scold, think_chin, turn_away_back.
- Rules (proposed 356-363): head and torso change on the same frame; arm within 3 f; legs planted unless walking/running/sitting/shifting;
  leans 10-30 deg; aim for 8+ combo uses of 5+ kinds per video [inferred target]; no combo more than 3 times per character.
- Before the render: rule 330 sheet for your cast (python3 m6sheet.py <your cast>.json OUT  with a <your cast>_m6.json list of combos), castcheck,
  a short test (m6test.py shows the pattern).
- Gotchas: lean pivot = body-texture row 520 (HIP_ROW in cast.py AND lib.py), inside the hem (HEMY 545). If your rig moved the hem (DC rule 336
  fix 09eca41), check the sheet and adjust HIP_ROW in both files. lib.finish needs shadow.png in tex/ (N-013). No extra lean rotations on root.
- References: README.md, REFERENCE_SHEETS/, CONTRIBUTING.md here; owner page https://claude.ai/artifact/BPoRZ6XZqY4Zjfuju193Ai
