# ldn3: London tree video, verifier round 3 - PC GPU, changed shots only
Work in D:\AI\MVP-render\ldn3 with absolute D: paths only. One GPU job at a time; never stop another program; delete nothing.
ldn3.blend = ldn2.blend + patch_r3.py (S03 tag string, S05 SAVOY sign, S06 drag, S07 covers, S08 staging, S10 saw/fall/camera, S12 ship+wake, S13 crane cable, S15 push, crowd card removed for S17/S18).
1. SHA256 of ldn3.blend must equal ldn3.blend.sha256. Textures are packed.
2. Render: `blender.exe -b ldn3.blend --python pcrender.py -- D:\AI\MVP-render\ldn3\frames S03 S05 S06 S07 S08 S10 S12 S13 S15 S17 S18` (1,107 frames)
3. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ldn3\frames D:\AI\MVP-render\ldn3\clips`
4. Push `clips/*.mp4` to `render-test/ldn3/clips/` on claude/project-thread-dkaisr.
