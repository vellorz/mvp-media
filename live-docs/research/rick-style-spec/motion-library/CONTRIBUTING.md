# Adding to the Rick motion library (rule 363, owner standing rule Nov 23 2026)

The library only grows. Every video run, after its render:
1. Watch your render beside 2+ Rick clips of similar beats. List any turn, arm gesture, leg move or posture Rick uses that the library lacks.
2. For each one: cut a Rick frame strip (every frame, private: keep it here in rick-strips/, NEVER in the repo), note video id + frames.
3. Add it in code, additively: a pose in cast.py (new dated POSES.update block), or a combo in engine/cartoon-3d/render/blender/det/motion_combos.json
   (events: at / ch / v; channels face, look, turn, arm, lean, squash, hdy, htilt, legs, hop; see motion.py docstring).
4. Make the 2D preview: `python3 m6sheet.py m6demo.json OUT <combo>` and the rule-330 sheet (labels/refsheet.py) into REFERENCE_SHEETS/: whole
   characters, missing-limb + proportion checks must PASS.
5. Label it: MEASURED only with 2+ Rick examples where two measurers agree; otherwise INFERRED (off until the owner approves it by name; builds
   list approved names in cast.json "combos_approved").
6. Append an entry to catalogue.json (id, kind, status, added, run, evidence, preview, reference_sheet, code). Never delete or rewrite an entry;
   a better version is a new entry with "supersedes": "<old id>".
7. Append a dated section to the owner page "Rick Turns and Gestures" (https://claude.ai/artifact/BPoRZ6XZqY4Zjfuju193Ai): Rick crop beside our
   preview, PASS/INFERRED, approve/reject note. Never remove earlier sections.
8. Run the doc loop (rules, gap report entry, guide addendum, change report, memory).
