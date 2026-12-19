# Change report, Nov 23 2026: coordinated motion (rules 356-364) for the next render of any video

What changes in the next build (Cape Cod, D.C. dc15, and every later video):
1. Turn, arm and body moves are planned as ONE combo per beat (rule 362), not as separate head, arm and lean keys. Use lib.combo(ch, frame, name, side=..., face=...) from mvp-media claude/project-thread-d5lr4u 514579c (b90b066 plus the shared rig fixes ymnxtb e57354a, rule 354b; re-run cast.py and call lib.rigcheck before rendering) (det/lib.py, motion.py, motion_combos.json). Set cast.json "turns", "poses" and "combos": true for each character that uses them.
2. Only the 14 MEASURED combos are on. The 9 INFERRED ones (look_back_shrug, startle_recoil, double_take, wave_hello, clap, cross_arms_huff, akimbo_scold, think_chin, turn_away_back) and the back-of-head face raise an error until the owner approves them and they are listed in "combos_approved".
3. Head and torso start on the same frame; the arm within 3 frames of the head (356, 357). Feet stay planted unless the combo says step or hop (358). Leans 10-30 deg about the hip, drawn one step per frame (359). Head tilt counts as a turn (360). Arm moves median 3 f, one arm at a time (361).
4. Before render: m6sheet.py previews for each combo used, placed beside 2+ Rick frames in REFERENCE_SHEETS/ with PASS/FAIL (rules 329, 330). Existing combo sheets: motion-library/REFERENCE_SHEETS/ (23, all PASS).
5. Probe: motion.moving_parts() per combo; flag any shot where a character holds every part still for a whole beat.
Nothing in existing builds changes unless a scene calls lib.combo (regression test: max pixel diff 0).
Docs: gap report entry V (sha256 eb48287b...), guide v1.22 (sha256 42d722aa...), RULES_CONSOLIDATED.md rules through 364 (sha256 ca49f5f3..., idjjf0 eb6207d).

## Round 8 (10:05 AM CT): owner review 2 + walk
- Approved and on by default: startle_recoil, cross_arms_huff, jog, sprint, back of head (ec45d35).
- Reworked (INFERRED, off until owner OK): look_back_shrug and turn_away_back (whole body turns: 'top' channel q/qb/back, legs turn/back), double_take (longer, body swings on the snap), clap (clap_up poses, hands touch on the chin line in front of the face, fx clap2 dashes outside the body), think_chin (chin_hi / chin_hi_tap). Previous versions kept in motion_combos.json previous_r7.
- New (INFERRED): walk (cast.walk_legs, POSES walk_out/in/mid, 12-frame loop).
- Catalogue 61 -> 71 items. Sheets REFERENCE_SHEETS/round8 (6 PASS). Previews ours/round8. Blender test blender-test/m8test.mp4, rigcheck 0. Code d5lr4u 6f394ac.

## Round 9 (12:15 PM CT): owner review 3
- APPROVED (on by default): look_back_shrug, turn_away_back, double_take, clap, think_chin (d5lr4u 714b4e0).
- Walk rejected and redone: walk v2 (cast.walk2_legs, WALK_STYLES st/nm/br, views R/L/F; motion channel 'swing'); combos walk, walk_stroll, walk_brisk, walk_toward, all INFERRED. Round-8 walk kept under previous_r8; its legs/poses marked REJECTED in the catalogue (76 items).
- Sheets REFERENCE_SHEETS/round9 (4 PASS). Previews ours/round9. Blender test blender-test/m9test.mp4 (rigcheck 0 after a front-foot fix). Builders: slide speed = stride/step (m9test.walk_move).

## Round 10 (3:45 PM CT): walk arms
- Owner: arms swung together and stayed bent inward. Now opposite swing with the legs (Rick #24 f733-771): cast.WALK_ARMS -> POSES wa<st><n|f|t><k>; leading-side arm drawn behind the torso (lib BACK_Y); 'swing' rotation no longer used by the walk combos (channel kept). Events before this change kept under previous_r9.
- Sheets REFERENCE_SHEETS/round10 (4 PASS); previews ours/round10; Rick refs rick-walk-refs/; Blender test blender-test/m10test.mp4 (rigcheck 0). Code d5lr4u 1f0bf3c. Walks INFERRED until owner OK.

## Round 11 (4:25 PM CT): walks approved, ground-shadow fix, rule 367 tested
- Owner 3:40 PM CT: walks v3 APPROVED and on by default (combos walk, walk_stroll, walk_brisk, walk_toward; d5lr4u 5b08bf3). Library is a floor (rules 366, 366b).
- Shadow glitch: all ground blobs shared one height, so overlaps tore. Each blob now has its own height; rigcheck SHADOW_OVERLAP blocks a repeat (old 3 faults, new 0).
- Rule-367 probe rebuilt (d5lr4u 94946ea): overlap-only pairs, mirror references, shadows-only probe pass, furniture and third-blob filters, one frame cached. Before fix 5/69 FAIL (holes up to 23 %), after 0/69 (worst jump 5.9 pts); 10 % limit kept, guidance level. Gap report V.6, guide v1.32.
- Builder use: m11test.py shows the steps (RIGCHECK_ONLY run writes <out>_pairs.json; SHADOW_ONLY=1 render of the close-pair frames; python3 shadowcheck.py PAIRS FRAMEDIR 10).
