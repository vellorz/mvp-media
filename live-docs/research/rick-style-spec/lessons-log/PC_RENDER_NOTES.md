# PC render notes (append-only lessons log)

## Protocol for EVERY thread (coordinator, chats, render, Rick analysis, scheduling, PC session, and all future threads)
1. **Read this file before starting any render, edit, rule change or posting step.**
2. **Append a new numbered entry (next N-number) as soon as you learn something**: a fault, a cause (mark CONFIRMED or SUSPECTED), a rule or probe, how a future render should adjust, or an operational lesson. Do not wait to be told. Commit and push to `claude/project-thread-c13biq`.
3. **Append only.** Never edit or delete old entries. Add `Superseded by N-0xx` as a new entry if an old one proves wrong.
4. The owning threads (rulebook `RULES_CONSOLIDATED.md`, gap report, checklist, master guide) fold entries into their own documents on their next loop and write `Folded into <doc> <date>` as a new entry here, so nothing is lost and nothing is lost twice.
5. Owner's instruction (2026-11-21): this is a constant, automatic feedback loop that applies to the whole project and gets better with every video rendered or edited. It must not depend on being asked each time.

---

Written first by the PC render session (RTX 3070, Blender 4.2.23, OptiX). **Append new entries at the bottom; never edit or delete old ones.**
Purpose: every lesson found while rendering or checking videos is recorded here as soon as it is found, so the rulebook, gap report and master guide threads can fold it in.
Each entry: date, package, what was seen, cause (CONFIRMED or SUSPECTED), the rule or check to apply, how a future render should adjust.

---

## 2026-11-21 entries (rounds bf3 to bf13, Black Friday test video)

### N-001 Overlapping shot frame ranges play twice (SUSPECTED cause of the 37 s double zoom)
- Seen: owner reported the camera zooming in twice around 37 s (frames ~1105-1125).
- Facts (CONFIRMED from `sc['shots']` in the blends): shot ranges overlap by 4-12 frames at every boundary, for example S11 1051-1125 and S12 1114-1218; S01 0-170 and S02 163-297; S03 292-432 and S04 426-528.
- Cause (SUSPECTED): if clips are joined whole, the overlap frames play twice, which reads as a repeated zoom or jump.
- Rule: when joining shots, trim each clip to its own frame range so that no global frame number plays twice, unless the overlap is a deliberate dissolve.
- Check: list global frame numbers across all clips after assembly; any number appearing twice outside a declared dissolve is a fail.
- Future render: keep unique ranges per shot or declare dissolves explicitly in the shot table.

### N-002 Camera-parented prop shows as a black blob (CONFIRMED, bf9 S03)
- Seen: dark blurred box in the bottom-left of S03 from ~9.7 s that moved with the camera.
- Cause (CONFIRMED by ray cast): `truck_mirror` (and `truck_mirror_ink`) were parented to `cam_S03` at local offset (-0.13, -0.22, -0.6), 0.6 m in front of the lens, so they rode with the camera and were out of focus.
- Rule: no prop may be parented to a camera unless it is deliberately a lens overlay.
- Check: scan every object whose parent is a camera or whose parent chain reaches one.
- Future render: place framing props in the world, not on the camera. Fixed in bf10 (mirror removed).

### N-003 Black quad where an arm should be (SUSPECTED cause, bf10 S04 f510)
- Seen: a big black rectangle in front of the granny's torso at ~17 s.
- Facts (CONFIRMED): the ray hit `S04_x0_granny_arm-1_arm`, a flat ribbon (dims 0.74 x 0 x 0.56 m, zero thickness in Y). A scan of all 210 arm objects found no arm stretched more than about 1.3x its median size, so it is not a scale blow-up.
- Cause (SUSPECTED, not proven): a zero-thickness arm ribbon seen broadside renders its back side black.
- Rule: arm meshes need thickness (for example solidify about 0.03) or a double-sided material, and must never render as a black plane.
- Check: render one test frame per shot at several poses and flag large near-black regions that belong to arm objects.

### N-004 Held props are parented to pivots or bodies, not hands (CONFIRMED object names, bf10)
- Seen: sign-holder at ~26 s with detached limbs; officer with newspaper at ~49 s with glitching arms.
- Facts (CONFIRMED): `S07_owner_placard`/`S08_owner_placard` are parented to `S07/S08_owner_bpiv`; `S15_paper` is parented to `S15_oldcop`. They do not follow the hands.
- Rule: a held prop is attached to a hand attach point, and both arms reach its grip points.
- Check: for each held prop, measure the distance from each hand to its nearest grip point on every frame; fail above a small threshold.

### N-005 Arm/hand through own face (REPORTED, not traced)
- Seen in the opening officer and other characters.
- Rule: hands never enter the head or torso volume. Check: per-frame distance of each hand to the head sphere.

### N-006 Ledger text outside the ruled lines (REPORTED, not traced)
- Seen on the S14 desk ledger. Rule: text stays inside the page's ruled area. Check: compare text bounds to the page's line bounds.

### N-007 Redundant establishing shot at 6-8 s (REPORTED, design call, not traced)
- The traffic reveal repeats traffic already visible behind the officer. Rule: a shot may not show only what the previous shot already showed.

### N-008 Tool lesson: stereo stems read 3 dB hot (owner note, scripts not seen here)
- `bedcheck.py` and `sfxcheck.py` read stereo stems 3 dB hot. Calibrate before comparing to loudness thresholds.

### N-009 Operations: texture-load crash is memory pressure (CONFIRMED, bf13)
- Seen: Blender died during texture upload with `UNKNOWN EXCEPTION`, then `Malloc returns null` (about 1.4 GB). The known-good bf11 blend failed the same way, so it was not the new package.
- Cause (CONFIRMED by control test): a Hermes router python process used about 6 GB and the commit charge was nearly full (about 4.5 GB of the 51 GB limit free). Fixed by a PC restart (5.4 GB RAM and 20.7 GB commit free afterwards).
- Rule: before starting a render, require at least 5 GB free RAM and at least 15 GB free commit. Crash dumps land in `D:\AI\MVP-render\tmp\bf.crash.txt`. If the crash is at the texture load, run a control with a previously good blend before blaming the new one.

### N-010 Operations: Blender can hang after ALL_DONE (CONFIRMED, bf10)
- The render process stayed alive after printing `ALL_DONE`, holding the GPU, which slowed the encode. The chain script now waits for `ALL_DONE`, gives the process 60 s to exit, then stops it. Never stop it before `ALL_DONE`.
- The harmless line `Error: Not freed memory blocks` at exit does not mean a failure.

### N-011 Operations: how a package is run on this PC
- Download `render-test/bfN` at the named commit into `D:\AI\MVP-render\bfN`, check size (and hash when given), confirm pcrender.py and pcencode.py match the previous package, then run `chain.ps1`: render, encode, push clips to `render-test/bfN/clips` on `claude/project-thread-c13biq`. Typical total is about 1,867 frames, about 40 clips (each under 11 MB), about 55-70 min render. Pushes come from the worktree `D:\AI\MVP-render\wt-bf`.
- Test frames: `pctest.py ... S03:330 S16:1660 S12:1190` run first and pushed to `render-test/bfN/test`.

### N-012 Operations: upload limits for posting
- The browser upload tool only reads files in the session's allowed folders. Put the posting file in a shared folder or ask for the folder to be added before scheduling. Pinterest blocks fetching a file from another origin (CSP), so a URL fetch inside the page does not work.

### N-013 Rig: testing new pose/turn cards in Blender (Nov 23 2026)
- A short rig test (about 100 frames, 720x1280, Cycles CPU 8 spp) runs in the cloud in about 22 min as a tracked background task, so the PC GPU stays free for video renders. Use `r5test.py OUTDIR PCT [frames]` on branch claude/project-thread-ymnxtb.
- lib.finish() needs `shadow.png` in the texture folder; cast.py does not make it, so a bare test folder fails with "Cannot read shadow.png". Copy the real one from a build's tex/ folder.

### N-014 Rig: run lib.rigcheck before every render (Nov 23 2026, rule 354b)
- Call `L.rigcheck(range(start,end+1,2))` after finish() and stop if RIGCHECK_FAULTS > 0. It catches coplanar character cards (see-through arms), feet below the floor and shadow-casting ground-blob cards. After changing cast.py, re-run it; it stops with POSE_CLIP if a pose drawing touches its canvas edge.

### N-015 Speed: styled renders on the 3070 (London v22, Dec 2 2026)
- Symptom: a styled full-video render (style layer with ~315 compositor operations) ran at 26.5 s/frame, with the 3070 near 0-20 % and about 6 CPU threads busy. Earlier unstyled videos ran under 10 s/frame.
- Causes, measured stage by stage from Blender's own log, in order of cost:
  1) Denoising: the blends use OpenImageDenoise with the ACCURATE prefilter, which by default runs on the i7 CPU (about 11 s/frame at 1440x2560).
  2) The compositor ran on the CPU (about 6 s/frame).
  Persistent data and turning off the CPU render device made no measurable difference (both are kept, since they are harmless).
- Fix, with the look unchanged (pixel A/B on S01 f20-22 against the original frames: mean diff 0.05/255, p99.9 4-5, only sub-pixel outline-edge steps; visually identical at 4x):
  - `scene.cycles.denoising_use_gpu = True` (the same OIDN, inputs and prefilter, run on the GPU)
  - `scene.render.compositor_device = 'GPU'` (Blender 4.2 GPU compositor; precision FULL)
  - enable only the OPTIX devices: `d.use = (d.type == 'OPTIX')`, so no CPU hybrid
  - `scene.render.use_persistent_data = True`
- Result: 7.1-8.3 s/frame steady (setup 1.2 + sync 2.0 + sample+denoise 4.5 + comp/save 0.5). The GPU now draws 145-168 W during sampling (cap 170 W), and CPU load is about 12 %.
- Code: mvp-media claude/project-thread-dkaisr render-test/style1/pcrender_style.py (aef62eb), env PERSIST=1 COMPDEV=GPU DENOISEGPU=1. Evidence pair: render-test/style1/v22ab/.
- OWNER RULE (Dec 2 03:45Z): the full style from the rounds must be in the video, and a longer render is acceptable for it. Only speed fixes that leave the pixels unchanged are allowed (always A/B 3 frames against the current setting before switching).

## N-016 (Dec 3 2026, Lyon lyn1): PC idle ~4 h waiting on a parked Remote Control session
- Frames finished ~08:30Z with ALL_DONE; masks/encode/push were steps the RC session was to run next, but it parked (~06:56Z) and nothing ran until a re-dispatch at 11:34Z. Owner: "This is unacceptable."
- Rule: every PC job is one detached script chain (render -> extra passes -> encode -> push -> GPU_FREE_<job>.txt marker), launched on the PC; queued jobs' chains wait on the previous marker. Doc + template: handoff/2026-11-29_sunday-run/shared-rig/PC_JOB_CHAIN.md, chain_template.bat.
- Also from lyn1: a keyed-hide_render blend overflowed the 3070 (9.8 GB); one child Blender per shot with batch_remove of shot-hidden objects + orphans_purge -> ~2 GB, pixels identical (mvp-media a76lkz render-test/lyn1/speed_lyn.py). Real speed with the N-015 settings was ~8.7 s/frame for Lyon.
