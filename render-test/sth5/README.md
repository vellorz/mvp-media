# sth5: Stockholm Nobel video (Fri Dec 4): the ONE batched fix re-render (rule 365), 16 shots. Supersedes sth4: the sth4 render is UNUSABLE (fix_r30 trimmed the cards but its UV update compared float32 to float64 and never fired, so every body/arm/face card's art was squashed into the shorter card). fix_r30 now compares with a tolerance; fix_r31c opens 3 px. Checked: before/after renders of all 16 shots (bodies, arms, faces intact; full-res S02/S06/S14/S08/S16 crops), rings gone at full res.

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

Work in D:\AI\MVP-render\sth5 with absolute D: paths only. One GPU job at a time (start only when no blender.exe is running); never stop another program; delete nothing outside our own 0-byte placeholders. Run Blender with --threads 8. Check nvidia-smi power.limit is ~170 W first.

1. Join: `copy /b sth5.blend.part0+sth5.blend.part1+sth5.blend.part2 sth5.blend`; SHA256 must equal `dc56002f22c97667b1bb1aa92ded6d4ba842eeec2b7764f0b159d15600227a39` (214716656 bytes). Textures are packed.
2. Render 16 shots (resume-safe, FAST=1, the same scripts/settings that passed the sth2 A/B): `blender.exe -b sth5.blend --threads 8 --python pcrender.py -- D:\AI\MVP-render\sth5\frames S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12 S13 S14 S16 S17` (S15, the map, is kept from sth2). Expected ~3.8 h (sth2 times; motion blur off on characters may make it a little faster).
3. Encode: `blender.exe -b --python pcencode.py -- D:\AI\MVP-render\sth5\frames D:\AI\MVP-render\sth5\clips`
4. Push `clips/*.mp4`, the S08 mattes `fgmask/fg_0770.png ... fg_0904.png` and render.log to `render-test/sth5/out/` on claude/project-thread-uuvbfc. Use `git config gc.auto 0` on the clone.
