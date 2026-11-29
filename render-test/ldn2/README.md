# ldn2: London tree video, two-shot fix (S09 + S16) - PC GPU
Work in D:\AI\MVP-render\ldn2 with absolute D: paths only. One GPU job at a time; never stop another program; delete nothing.
Fixes from the r1 eye pass (patch_r2.py on ldn1.blend): S09 woods sky dome showed as a pale panel; S16 tree cones near black (self-shadow bands) -> fill lights, no cone self-shadow.
1. SHA256 of ldn2.blend must equal the value in ldn2.blend.sha256. Textures are packed.
2. Render only two shots: `blender.exe -b ldn2.blend --python pcrender.py -- D:\AI\MVP-render\ldn2\frames S09 S16` (303 frames)
3. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ldn2\frames D:\AI\MVP-render\ldn2\clips`
4. Push `clips/*.mp4` to `render-test/ldn2/clips/` on claude/project-thread-dkaisr.
