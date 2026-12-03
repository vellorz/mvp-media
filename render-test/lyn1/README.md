# lyn1: Lyon (posts Tue Dec 8) - round 16 style frames (18/28), PC GPU render package, all shots

Work in D:\AI\MVP-render\lyn1 with absolute D: paths only. One GPU job at a time: start only when no other blender.exe is running (London, Stockholm and Amsterdam go first). Never stop another program, delete nothing. GPU cap 170 W; run Blender with `--threads 8`.

1. Join: `copy /b lyn.blend.part0+lyn.blend.part1+lyn.blend.part2+lyn.blend.part3+lyn.blend.part4+lyn.blend.part5 lyn.blend`. SHA256 must equal `145a4a6e74f5c5db8d23e1c6dbb6e10a91324400617f52f6234eabbe9c61552c` (255743600 bytes). Textures packed.

GPU MEMORY (Dec 3 PC test: 9.8 GB peak, out of GPU memory on the 8 GB 3070): pctest/pcrender/pcmask now start ONE child Blender per shot; each child drops every object hidden for its shot and purges unused textures before rendering (cloud test S05b: peak 4.17 GB -> 1.71 GB, pixels identical). Commands below are unchanged; the parent prints ALL_DONE / MASK_ALL_DONE after the last child, SHOT_FAILED if a child dies (rerun: it resumes). Each child spends ~40 s pruning before its first frame.
2. Test + speed A/B (timed, check the `Peak` memory line stays under 7.5 GB): `blender.exe -b --threads 8 lyn.blend --python pctest.py -- D:\AI\MVP-render\lyn1\test S05b:328 S15:930 S17:1110 S06b:420`. It renders each frame with the blend's old CPU denoise/compositor (`old_*`) and with the GPU speed settings (`test_*`, London N-015: OIDN on the GPU, GPU compositor FULL precision, persistent data, OPTIX devices only) and prints `AB_DIFF shot frame mean max` (per 255). If every mean is under 0.5, render with the speed settings (default). If any is 0.5 or more, run steps 3-4 with `set FAST=0` first and report the diff.
3. Render all shots (resume-safe): `blender.exe -b --threads 8 lyn.blend --python pcrender.py -- D:\AI\MVP-render\lyn1\frames`. 25 shots, 1890 frames + 18 dissolve handle frames (S04/S05 at 260, S19/S20 at 1366, S22/S23 at 1746). Prints SHOT_DONE per shot, ALL_DONE at the end.
4. Character masks for the post grade (50 %, 1 spp, fast): `blender.exe -b --threads 8 lyn.blend --python pcmask.py -- D:\AI\MVP-render\lyn1\masks`. Prints MASK_ALL_DONE.
5. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\lyn1\frames D:\AI\MVP-render\lyn1\clips`
6. Zip masks: `powershell Compress-Archive D:\AI\MVP-render\lyn1\masks\* D:\AI\MVP-render\lyn1\masks.zip` (split into parts under 90 MB if larger).
7. Push `clips/*.mp4`, `test/*.png`, `masks.zip` (or parts) and `masks/ids.json` to `render-test/lyn1/` on claude/project-thread-a76lkz.

The grade (contour, rims, skin, captions) runs in the cloud post on these frames, as for the style frames. Settings match stills_lyn.py: blend's own light/bounce/denoise settings, seed 0, 24 spp, S06b 48 spp. Known open gaps at render: lookcheck rows 7, 9, 10, 13, 14, 18, 22, 28 (style_frames_r16 report).

Motion check (London videochecks/propcheck.py, Dec 2): no MOVER or CAMJUMP in any shot (no per-frame helpers: everything is keyed at build). FLOAT: S15 programme sheets lowered to touch the terrace; S20's programme now lies flat, tumbles down the street in two wind hops and lands (its one FLOAT line is the mid-hop frame, by design).
