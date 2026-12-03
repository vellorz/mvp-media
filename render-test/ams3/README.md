# ams3: Amsterdam (posts Sun Dec 6) - partial re-render of S10, S11, S16 only (verifier + owner's-eye fixes on master v2)

Work in D:\AI\MVP-render\ams3 with absolute D: paths only. One GPU job at a time: start only when no other blender.exe is running
(Stockholm sth4 and Lyon go first). Never stop another program, delete nothing. GPU cap 170 W (check `nvidia-smi -q -d POWER`); run Blender with `--threads 8`.

Fixes in this blend (everything else is identical to ams2):
- S10: the grey horse's rooftop path. Hooves land on the ridges (36 contact frames), no 0.31 m one-frame drop (max 0.21 m/f), keys every frame.
- S11: soot puffs last 12 f each with gaps (verifier row 17: the 22 f puffs overlapped into ~50 f).
- S16: the horse casts a directional sun shadow like the riders (no purple blob, row 13); lamp C2_lamp3 hidden 1597-1648 (its cap sat behind the saint's mitre).

1. Join: `copy /b ams.blend.part0+ams.blend.part1 ams.blend`. SHA256 must equal `2f150d3f5344a050ff2f30e1e3dea04751caf28bb2156ed4058bf7975b47a762` (88283038 bytes).
2. Render S10 and S16 on the GPU path (both passed the ams2 compositor A/B):
   env COMPDEV=GPU: `blender.exe -b --threads 8 ams.blend --python pcrender.py -- D:\AI\MVP-render\ams3\frames S10 S16`
3. Render S11 on the CPU reference path (S11 failed the ams2 A/B):
   env DENOISEGPU=0 PERSIST=0 COMPDEV=CPU: `blender.exe -b --threads 8 ams.blend --python pcrender.py -- D:\AI\MVP-render\ams3\frames S11`
   147 + 85 + 159 = 391 frames, resume-safe.
4. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\ams3\frames D:\AI\MVP-render\ams3\clips`
5. Push `clips/*.mp4` to `render-test/ams3/clips` on claude/project-thread-hipiwl.

pcrender/pctest/pcencode are the ams2 scripts, unchanged.
