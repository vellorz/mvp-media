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

## Dec 21: collision gate + standing pre-post review (owner: "catch these before I see them")
- setcheck.collisions (in all_sets): dressing props (root + children = one prop) may not pass through each other;
  resting contact < 4 cm is fine, sacks nest, foliage clumps a prop passes through are deleted. Multi-part props
  (bench, chairs, bike, sugarcone tips, sack ties, gate cart) are parented so they move and ground as one.
- floating_props now grounds the whole assembly (lowest child), not the root mesh alone.
- Before ANY still goes to the owner: (1) set gates, (2) seamcheck all cams, (3) review/crops.py tiles and a look at
  every tile, (4) PC apicheck job with review/set_review_rules.json (collisions, unjustified shadows, mismatched pairs,
  floating, black glitches, blank primitives, duplicate text, Rick-gap note) on the PC stills.
- Lighting: mats.ambient_cut(0.6) = world lights the set at 0.6x while the camera still sees the full sky.
