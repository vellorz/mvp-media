# Rick motion library: coordinated face, arms, torso and legs (round 6, Nov 23 2026)

Owner (Nov 23 2026): face turns, arm gestures, leg motion and posture are ONE simultaneous movement; keep discovering and adding, never remove.

## What was measured
- 70 motion events auto-detected in 5 Rick videos not analysed before (#05 5WMQhPObNqQ, #08 t3OXkhlI6NQ, #13 nzbkkEZFM8g, #21 e9NoHjAXYIY,
  #23 TRUkQ1wbV2E), each a 20-frame every-frame strip (rick-strips/), labelled by TWO independent measurers (labels/A*.json, B*.json; spec
  labels/LABEL_SPEC.md). 63 strips usable for both.
- Agreement (labels/agreement.json): part moves or not: head 84 %, arms 89 %, torso 87 %, legs 95 %. Start frame within 2 f: arms 90 %, head 80 %,
  torso 80 %, legs 100 % (n 5). Leader 65 % [uncertain]. Turn kind 9/20 [uncertain].
- Coordination (paired, both measurers): head->torso offset agrees within 2 f in 9/10 (median 0 f); arm->head 8/10 (offsets -6..+5, median 0);
  arm->torso 8/11 (73 %, uncertain).
- Plus 347 older labels (#03 #04 #10 #12 #14 #22 #24): 149 of 347 actions have another action of the same character within 12 f; 93 of 143 arm
  actions have a face change within 2 f (labels/mine_out.json).

## What Rick does (model)
Head and torso change on the same frame; the arm lands within 3 frames either side; the legs stay planted unless the character walks, runs,
sits or shifts weight; head TILT is the most common head change in a gesture; leans 10-30 deg; arm moves 2-4 drawn frames, one arm 75 %.
About 37 % of Rick's events move two or more parts together; the rest are single-part changes.

## Combos (engine/cartoon-3d/render/blender/det/motion_combos.json; lib.combo)
MEASURED (usable): tilt_talk, lean_reach, laugh_lean_back, laugh_bob, swing_down, toss, point_out_tilt, turn_and_point, eureka_point_up,
victory_up, dip_talk, panic_clutch, startle_dash, glance_shift.
INFERRED (owner approval each): look_back_shrug, startle_recoil, double_take, wave_hello, clap, cross_arms_huff, akimbo_scold, think_chin,
turn_away_back. Previews ours/, rule-330 sheets REFERENCE_SHEETS/ (checklist.json: all whole-character and proportion checks PASS).

## Rules
Proposed 356-364 (see engine/cartoon-3d/RULES_356-364_coordinated_motion_PROPOSED_APPEND.md on mvp-media claude/project-thread-d5lr4u).

## Dec 3 2026 note (rules 461-468, 470; Antigravity scripts and limbs study)
The combos above are BEAT ANCHORS, not clips: blend between them with a spline and NOISE micro-drift, keep the always-moving floor (at least 95 % of frame pairs above 1 px/f), and render every limb on ones at 30 fps (owner MUST, rule 470; twos only in flagged POP_GAG_2S spans). Library growth stays per rule 366/366a; the pack's gesture-from-script recipe (new-analysis-10-antigravity-scripts-limbs/GESTURE_FROM_SCRIPT_RECIPE.md) is the way to pick which anchor a script line gets. MOTION_CATALOGUE.json is unchanged; its 78 items are audited in LIMB_TERM_COVERAGE.md there. Any new INFERRED move still needs a preview to the owner (366a).
