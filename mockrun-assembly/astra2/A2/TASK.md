# Astra job A2: rungates.py — one gate runner per shot blend (track B, mock run) — bounded, <= 2 h

Persistent goal: keep working until every item below is done; checkpoint after each sub-step.
Work ONLY inside this folder (D:\AI\MVP-render\mockrun\assembly\astra2\A2). No network, no git. Do NOT run Blender or any render.
Do NOT edit anything under src/ (read-only copies of the gates; never change their thresholds).

Gate sources (read each file's argv/env handling, how it is meant to run, its PASS/FAIL output and exit code):
- src/motion/ (track M, branch 8no9kp@981f005): walkphase.py, bodymotion.py, handprop.py, shouldergap.py, blcollide.py (--contacts), bpyrun.py (their runner helper), motionprobe.py, contactevents.py
- src/charfix/ (track C, 8lsacm@e4eb71f): turnsync.py, facealive.py, facesanity.py, headgap.py, nosecheck.py
- src/camfollow/ (track K, nomqq7@9195cc0): camfollow_check.py (needs camera_plan.json)
- src/sets/ (track S, occupu@503e409): lightonchar_check.py

Deliverable: rungates.py (+ test_rungates.py, README_rungates.md):
`python rungates.py SHOT.blend --shot S06 --out report_dir [--blender PATH] [--camplan camera_plan.json] [--contacts contacts.json] [--turnplan turnplan.json] [--only g1,g2] [--gatedir DIR]`
- Two execution modes, chosen automatically:
  (a) PC Blender: run each gate as a subprocess `blender -b SHOT.blend --factory-startup -P <gate.py> -- <args>` (or the form the gate's source expects), default blender path D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe, override with --blender or env BLENDER.
  (b) cloud bpy module (python3.11 + pip bpy==4.2.0, no blender binary): run `python3 <gate.py> <args>` if the gate opens the blend itself via bpy.ops.wm.open_mainfile, else a tiny generated wrapper that opens the blend then runs the gate with runpy and the right sys.argv.
  Detect per gate from its source which mode/argv it supports; record that in a GATES table inside rungates.py (name, owner track, path, mode, argv template, needs: camplan/contacts/turnplan/shot) so a new gate is one table row.
- Capture each gate's stdout/stderr, exit code, wall time, and the PASS/FAIL/WARN verdict (parse the gate's own output; a non-zero exit with no verdict = ERROR). Missing required input (e.g. no camplan) = SKIPPED with reason, not FAIL.
- Write report_dir/gates_<shot>.json ({shot, blend, mode, started, gates:[{name, owner, verdict, rc, secs, summary, log}] , overall}) and gates_<shot>.md (one table row per gate + overall). overall = PASS only if every non-skipped gate PASSes.
- Gate timeouts (default 900 s each, --timeout), run sequentially (RAM is tight), exit code 0 only on overall PASS.
Tests (unittest, NO Blender, NO bpy): stub gates in a temp dir that print PASS / FAIL / nothing+rc1 / sleep past timeout; check argv plumbing for both modes (build the command lines without executing Blender), SKIPPED on missing inputs, report JSON/MD shape, exit code.

Checkpoint protocol: after EACH sub-step (read gate CLIs -> GATES table, runner core, report writers, tests green, README) append 2-4 lines to PARTIAL.md (done / next / verify command). Finally `python -m unittest -v` and write a DONE section in PARTIAL.md listing each gate's detected CLI.
