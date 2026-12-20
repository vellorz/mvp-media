# Astra job A1: shotspec v2 on take 2 (track B, mock run Lisbon custard tart) — bounded, <= 2 h

Persistent goal: keep working until every item below is done; checkpoint after each sub-step.
Work ONLY inside this folder (D:\AI\MVP-render\mockrun\assembly\astra2\A1). Pure Python 3.11 stdlib. No Blender, no network, no git.

Starting code: shotspec.py, test_shotspec.py, shotspec.json (v1, built on the retired take-1 plan; 5 tests green).
Locked inputs (take 2; take 1 is retired, never use it):
- inputs/shotplan.json (25 shots, 1975 f total, S05 401-467, S06 467-527, S07 527-583) — f0/f1 per shot are LOCKED: use them as-is.
- inputs/take2_final.words.json (list of {word,start,end} seconds) — key beats to word frames (30 fps) inside each shot.
- inputs/camera_plan.json (track K) — read-only.
- inputs/contacts_take2.json (lead's contact SFX events {f,kind,what,surface,char,shot}) — use to key contact beats where they fall in the shot.

Sub-steps (append 2-4 lines to PARTIAL.md after EACH: done / next / verify command):
1. Re-target to take 2: --words inputs/take2_final.words.json; plan f0/f1 stay locked (no boundary snapping when the plan is locked: add --lock-plan, default ON); timing_source "plan+words".
2. Fix: S07 "door opens" / "opens" beat belongs to the door/shop man (inst shopman_1, action_class door_open, prop door), never the monk. Generalise: the subject of "X opens"/"door opens" is the thing named before the verb; a door opened from inside is the inside character.
3. Fix: S06 rick_ref. If the plan has none, set rick_class "walk_follow" and rick_ref null with flag "rick_ref_missing": true in warnings (do NOT invent a Rick video id).
4. New output turnplan_S05-S07.json in track C's format {inst: {"keys": [[f, yaw_deg], ...], "kind": "A|B|C"}}; yaw 0 = front, +90 = profile right.
   monk_1: front through S05; in S06 hold front for the first 30 % of the shot, turn to +90 by ~45 %, then hold +90 while walking right to f1; S07 knocking at the door: 3/4 right (+45) facing the door, held. shopman_1 (S07): appears at the door-open beat facing front-left (-30) toward the monk. kind: use "A" for a simple turn unless the beat says otherwise; document the choice.
5. New output contacts_S05-S07.json for track M handprop: [{shot, inst, hand: "L"|"R", target, f0, f1, kind}] covering: S05 robe pat (2 pats), recipe paper pull (grip from pull to tuck) and tuck; S07 knuckles on door (3 knocks, each a 3-4 f contact, from the word "knocked" and/or contacts_take2.json), shop man's hand on the door leaf from door-open to f1. Hand: monk right hand unless the text says left.
6. New output camsubjects.json for track K: {shot: {role: object_name}} for S05-S07, using the role names camera_plan.json uses for those shots (read them) mapped to builder names: monk -> "monk_1", shop man -> "shopman_1", door -> "shop_doorL", paper -> "PROP_recipe", gate -> "GATE_leafR". List any role you could not map in warnings.
7. Tests: keep all existing tests green (update the ones that assumed take-1 frames) and add tests for: S07 door_open subject = shopman_1; S06 rick flag; turnplan monk keys (front hold through 30 % of S06, +90 at f1 of S06); knock contacts = 3 inside S07; every contact interval inside its shot; camsubjects has monk_1 for S06.
8. Final run: python -m unittest -v; python shotspec.py --plan inputs/shotplan.json --words inputs/take2_final.words.json --camplan inputs/camera_plan.json --out shotspec.json (also writes the 3 new files). Write a DONE section in PARTIAL.md with the file list and test count.
