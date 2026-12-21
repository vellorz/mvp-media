# mockrun-sets (track S, mock run 2026-12-19): sets, environment FX, light on characters (rule 723)
Branch vellorz/mvp-media claude/project-thread-occupu. Cloud: Blender 4.2 as `bpy==4.2.0` in a python3.11 venv (`pip install bpy==4.2.0 numpy`).

| File | What |
|---|---|
| lightonchar_pass.py | Blender pass (rule 723): soft cartoon directional shade on face + body cards from each character's motivated key light (_CHR lights). Run after the face/turn passes, before render. Env LOC_SHADE (shade/lit, default .45 shader = ~.67 measured), LOC_E0/E1 (terminator), LOC_K, LOC_ONLY. |
| lightonchar_check.py | Checker: Blender probe (head/body boxes, projected key direction, predicted shadow direction) + pixel measure (shade/lit ratio .55-.80, gradient within 45 deg of the key, cast shadow within 30 deg via a twins-off diff render). |
| still.py | Cloud still harness for the rvk7-style packed blends: `python still.py BLEND OUT.png SHOT FRAME PCT SPP [pass.py ...]`, env PROBE=json, SHADOWDIFF=png. |

## Dec 20 notes
- On the PC set `PH_ROOT=D:\AI\ue5\phcache` (tex/<id>/diff_* layout lives there, not in D:\AI\polyhaven).
- Rule 723 v4 (soft gradient) defaults are in lightonchar_pass.py; checker needs <frame>_lcoff.png (LOC_OFF=1) and <frame>_noshw.png per probe frame.
- fxplan_sets.json: env FX per shot for the GATE / RIVER / QUEUE / NOW shots (Rick Q4: FX in 67 % of shots; this plan covers 78 %).

## Dec 21 set gates (owner Dec 20 faults)
Every build (street.py, gate.py) now ends with `setcheck.all_sets(coll)` and refuses to save if anything is left:
coplanar v2 (40i0lc@5124c83, every pair incl. same material, min-area 0.002, push then --grow), attach (parts on a
door/gate leaf must be its children), floating_props (sacks, barrels, crates, cones, bench... settle on what is under
them), dark_slabs (no near-black flat material wider than 12 cm in two axes), light_sources (every light-shaft FX names
a sun or a lit opening, never a door). `SETCHECK_REPORT=1` reports without fixing.
seamcheck.py: render-pass gate for black seams. `seamcheck.py render BLEND ALL|CAM,.. FRAME OUTDIR [PCT]` (bpy) then
`python3 seamcheck.py check OUTDIR/<cam>_f<frame> ...` (numpy, scipy, PIL, OpenEXR). Flags light paint that gets no
light AND looks black. All 20 set cameras pass (Dec 21). Assembly: run it on each shot's key frames before handing to R.
