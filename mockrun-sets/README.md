# mockrun-sets (track S, mock run 2026-12-19): sets, environment FX, light on characters (rule 723)
Branch vellorz/mvp-media claude/project-thread-occupu. Cloud: Blender 4.2 as `bpy==4.2.0` in a python3.11 venv (`pip install bpy==4.2.0 numpy`).

| File | What |
|---|---|
| lightonchar_pass.py | Blender pass (rule 723): soft cartoon directional shade on face + body cards from each character's motivated key light (_CHR lights). Run after the face/turn passes, before render. Env LOC_SHADE (shade/lit, default .45 shader = ~.67 measured), LOC_E0/E1 (terminator), LOC_K, LOC_ONLY. |
| lightonchar_check.py | Checker: Blender probe (head/body boxes, projected key direction, predicted shadow direction) + pixel measure (shade/lit ratio .55-.80, gradient within 45 deg of the key, cast shadow within 30 deg via a twins-off diff render). |
| still.py | Cloud still harness for the rvk7-style packed blends: `python still.py BLEND OUT.png SHOT FRAME PCT SPP [pass.py ...]`, env PROBE=json, SHADOWDIFF=png. |
