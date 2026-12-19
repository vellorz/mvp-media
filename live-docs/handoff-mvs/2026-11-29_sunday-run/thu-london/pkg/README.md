# ldn1: London Trafalgar tree (Thu Dec 3 video) - PC GPU render package, all shots

Work in D:\AI\MVP-render\ldn1 with absolute D: paths only. One GPU job at a time; never stop another program; delete nothing.

1. Join: `copy /b ldn1.blend.part0+ldn1.blend.part1 ldn1.blend`; SHA256 must equal `649a49d607737925f4b5cc2b64a7f76f079dd5e5635d5e634d406a3ad1a627b3` (65864588 bytes). Textures are packed.
2. Test: `blender.exe -b ldn1.blend --python pctest.py -- D:\AI\MVP-render\ldn1\test S04:400 S08:760 S16:1645 S18:1850`
3. Render all shots (resume-safe): `blender.exe -b ldn1.blend --python pcrender.py -- D:\AI\MVP-render\ldn1\frames` (18 shots, 1884 frames incl. dissolve overlaps)
4. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ldn1\frames D:\AI\MVP-render\ldn1\clips`
5. Push `clips/*.mp4` and `test/*.png` to `render-test/ldn1/` on claude/project-thread-dkaisr.

Same pcrender/pcencode/pctest as Barcelona bcn2 (per-shot CHR_ collection, own camera, 8 spp + OptiX denoise on GPU).
Cloud gates before packing:
- Cast gate (rules 329/330/411/412): CASTCHECK PASS 12/12 at 3.65 H, shaded sheet beside Rick #21-#25.
- Probes: rigcheck 0, headover 0, headedge 0 on static characters, occprobe clean.
- Sign cuts occur only on the S09 fly-along and the S16 tilt.
- One shadow system: blobs; 410/429 not needed.
- One named gag: S16 noodle, frames 1600-1662.
- Prop macros: S03 tag and S15 plaque.
