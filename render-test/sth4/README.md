# sth4: Stockholm Nobel video (Fri Dec 4): the ONE batched fix re-render (rule 365), 16 shots. Supersedes sth3 (never rendered).

Why: faults on the finished sth2 render, from my own check plus the fresh verifier (Dec 2):
- dotted pale rings round the feet
- hovering medals
- dotted/beaded bodies on every whip and fast move
- the S07 run strobing sharp/smeared every other frame
- the S06 will not in the tuggers' hands
- a grey rectangle under the feet on bright floors
- the S01 fuse spark vanishing for 8 frames
- a closed bin lid with the will on top

Fixes, all applied to the sth2 blend by these scripts in order, nothing else changed:
- fix_r30.py: card trim below the visible art; medals set onto the pedestals.
- fix_r31.py + fix_r31_comp.py: ID-mask closing 4 / opening 2 before the ink ring; no object motion blur on character rigs (camera blur stays); contact-decal fade; spark 2 at f22; open bins.
- fix_r31b.py: the will keyed under the measured mitten tips.

Cloud crop tests of each fix are in REFERENCE_SHEETS. Static frames are unchanged (S14 crop mean diff 0.76/255).

Work in D:\AI\MVP-render\sth4 with absolute D: paths only. One GPU job at a time (start only when no blender.exe is running); never stop another program; delete nothing outside our own 0-byte placeholders. Run Blender with --threads 8. Check nvidia-smi power.limit is ~170 W first.

1. Join: `copy /b sth4.blend.part0+sth4.blend.part1+sth4.blend.part2 sth4.blend`; SHA256 must equal `10e4b71e5076f6ef0b94675f1c4bd2f18ab7c18d44e86b5ccd3a6f5a116839f1` (214654291 bytes). Textures are packed.
2. Render 16 shots (resume-safe, FAST=1, the same scripts/settings that passed the sth2 A/B): `blender.exe -b sth4.blend --threads 8 --python pcrender.py -- D:\AI\MVP-render\sth4\frames S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12 S13 S14 S16 S17` (S15, the map, is kept from sth2). Expected ~3.8 h (sth2 times; motion blur off on characters may make it a little faster).
3. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\sth4\frames D:\AI\MVP-render\sth4\clips`
4. Push `clips/*.mp4`, the S08 mattes `fgmask/fg_0770.png ... fg_0904.png` and render.log to `render-test/sth4/out/` on claude/project-thread-uuvbfc. Use `git config gc.auto 0` on the clone.
