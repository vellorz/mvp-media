# ams1: Amsterdam (Sat Dec 5 video, Sinterklaas steamboat, poster 0200) - PC GPU render package, all shots

Work in D:\AI\MVP-render\ams1 with absolute D: paths only. One GPU job at a time, and only after the London and Stockholm renders have finished. Never stop another program, and delete nothing.

1. Join: `copy /b ams.blend.part0+ams.blend.part1 ams.blend`. The SHA256 must equal `98c55d6e157a0e6920daee9298e1852ea0b805966a3161e6ebd92dd4912f3669` (87113453 bytes). Textures are packed, including the real poster 0200.
2. Test: `blender.exe -b ams.blend --python pctest.py -- D:\AI\MVP-render\ams1\test S05:404 S10:858 S16:1616 S18:1912`
3. Render all shots (resume-safe): `blender.exe -b ams.blend --python pcrender.py -- D:\AI\MVP-render\ams1\frames`. That is 18 shots and 1941 frames, all hard cuts.
4. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ams1\frames D:\AI\MVP-render\ams1\clips`
5. Push `clips/*.mp4` and `test/*.png` to `render-test/ams1/clips` and `render-test/ams1/test` on claude/project-thread-hipiwl.

The pcrender, pcencode and pctest scripts are the same as Barcelona bcn2 (8 spp plus OptiX denoise on the GPU) with one change. Each shot enables its own `CHR_<shot>` collection and also its own `SHC_<shot>` collection, which holds the rule 410/429 shadow twins from the shared rig (Stockholm's dshadow).

## Gates passed in the cloud before packing
- **Rig and shading (rules 412/411):** the cast is on London's tall, shaded rig. CASTCHECK PASS for 15 kinds. The saint's legs are measured under the robe; the robe is 2.31 H.
- **Shadows (rules 410/429):** directional shadow twins on the outdoor shots, blobs in the B/J interiors. `DSHADOW_STATIC_FAULTS 0`, `TWINVIS_LEAKS 0`. dshadowcheck on S16 with a locked camera: 0 fails, tint 0.39.
- **Rigcheck:** 0 faults. FOOT flags remain only for the saint on the steamer deck and on the saddle, which is by design.
- **Faces:** headover 0. The occprobe residue is 1-7 frame arm passes, max 0.32. Head-edge cuts are only transient: S04 during the whip arrival, S17 kidM1 for 1 frame, S16 saintB for 1 frame.
- **Contact check:** PASS. **Signcut:** only S18, where the BOEKHANDEL sign exits the top of frame during the push to the poster.
- **Gags (rule 430):** 2 gags, blush 430-496 and noodle 1428-1488, neither on lipsync frames.
- **Pruning:** the pruned blend renders pixel-identical to the build blend on 4 probe frames.
