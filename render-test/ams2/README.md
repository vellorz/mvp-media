# ams2: Amsterdam (posts Sun Dec 6) - round 18 restyle, PC GPU render package, all shots

Work in D:\AI\MVP-render\ams2 with absolute D: paths only. One GPU job at a time: start only when no other blender.exe is running (London and Stockholm go first). Never stop another program, delete nothing. GPU cap 170 W; run Blender with `--threads 8`.

1. Join: `copy /b ams.blend.part0+ams.blend.part1 ams.blend`. SHA256 must equal `98f0e4506f056a385d968488c2743e08e72c1a30ee787b8782165c284192caf0` (88286508 bytes). Textures packed (incl. poster 0200).
2. Test (timed): `blender.exe -b --threads 8 ams.blend --python pctest.py -- D:\AI\MVP-render\ams2\test S05:380 S10:900 S16:1600 S18:1850`
3. Render all shots (resume-safe): `blender.exe -b --threads 8 ams.blend --python pcrender.py -- D:\AI\MVP-render\ams2\frames`. 18 shots, 1941 frames, hard cuts.
3b. Speed (London r22 set, shared-rig/PC_SPEED_SETTINGS.md): OptiX devices only, GPU OIDN denoise and persistent data are on by default. The owner requires the full style in the video, so speed changes must leave the pixels unchanged. Run step 2 twice: once with env DENOISEGPU=0 PERSIST=0 COMPDEV=CPU into test (reference), once with COMPDEV=GPU into test_gpu (defaults otherwise). Compare per frame: mean abs diff <= 0.3 and p99.9 <= 12 of 255. If it holds, run step 3 with COMPDEV=GPU; if not, run step 3 with DENOISEGPU=0 PERSIST=0 COMPDEV=CPU. Push one pair to test/ and report s/f for both.
4. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ams2\frames D:\AI\MVP-render\ams2\clips`
5. Push `clips/*.mp4` and `test/*.png` to `render-test/ams2/clips` and `render-test/ams2/test` on claude/project-thread-hipiwl.

pcrender/pctest use exactly the style-frame setup (stills_ams.py): named compositor dilate sizes scaled to the render size, 24 spp + OpenImageDenoise, S06 at 64 spp, seed 0, the blend's own bounce settings, per-shot CHR_/SHC_ collections. Style frames r18: 21/28 lookcheck rows, clip probe PASS 5141 tests, text margins PASS. Per-shot light-linking rebuild (Stockholm sth2 VRAM lesson; INCLUDE/EXCLUDE states restored on re-link) plus persistent data and GPU-denoise flag: cloud CPU A/B against the style-frame stills script on S05/S06/S10/S16 = pixel-identical (diff 0). Pruned blend renders pixel-identical to the build blend (S17 1760, S18 1850). S06 lens f/2.2 (r18 stills were f/2.0).
