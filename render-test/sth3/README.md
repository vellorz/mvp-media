# sth3: Stockholm Nobel video (Fri Dec 4) - fix re-render of 15 shots (rule 365, one batched round)

Why: the finished sth2 render shows two render-level faults. (1) Dotted pale rings on the floor round every character's feet: the character cards reached below the floor, and Cycles wrote their object index for scattered pixels where they crossed it, so the compositor drew ink and wrap rings round each speck. (2) The Nobel medals hovered 3 cm above their pedestals. `fix_r30.py` (run on the sth2 blend, nothing else changed) trims every character card's empty bottom (5366 cards, UVs moved with them) and sets the 5 medals onto the pedestals. A cloud crop test of S14 f1480 shows the rings gone and no other change.

Work in D:\AI\MVP-render\sth3 with absolute D: paths only. One GPU job at a time (start only when no blender.exe is running); never stop another program; delete nothing outside our own 0-byte placeholders. Run Blender with --threads 8. Check nvidia-smi power.limit is ~170 W first.

1. Join: `copy /b sth3.blend.part0+sth3.blend.part1+sth3.blend.part2 sth3.blend`; SHA256 must equal `2fa8eedd4e7308d54aaa43ebbc9ce40ba2d871396b1febfc2ac8b75050312e5c` (214464238 bytes). Textures are packed.
2. Render the 15 shots (resume-safe, FAST=1, the same scripts and settings that passed the sth2 A/B): `blender.exe -b sth3.blend --threads 8 --python pcrender.py -- D:\AI\MVP-render\sth3\frames S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12 S13 S14 S16 S17` (S01 and S15 have no feet on a floor and are kept from sth2). Expected ~3.6 h on the 3070 (sth2 times).
3. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\sth3\frames D:\AI\MVP-render\sth3\clips`
4. Push `clips/*.mp4`, the S08 occluder mattes `fgmask/fg_0770.png ... fg_0904.png` and render.log to `render-test/sth3/out/` on claude/project-thread-uuvbfc. Use `git config gc.auto 0` on the clone.
