# sth8: Stockholm Nobel REBUILD 2 (owner's 8 animatic notes, Dec 4 2026). See STATE.md.
Blend: sth8.blend.part0..2 joined = SHA256 33600ccd5809997e587cb3110fcd0b139e453a15b78010f7cca4993637e717fb (277560080 bytes), textures packed.
Built by src/build8b.sh: scene_sth8.py (+ rb8/sets8 shots8 devices8 relight8 churn8 prune8), fix_r30, fix_r50 (r31/r32/r41 fixes), propcheck (0 overlaps), stills, music_sth8 + mix_sth.

PC steps (D:\AI\MVP-render\sth8; one GPU job at a time; never stop another program; D: must stay >= 200 GB free):
1. Worktree: `D:\AI\tools\PortableGit\cmd\git.exe -C D:\AI\shared\mvp-media fetch origin claude/project-thread-uuvbfc`, then `... worktree add D:\AI\MVP-render\sth8\wt -B sth8-push origin/claude/project-thread-uuvbfc`.
2. Join: `copy /b wt\render-test\sth8\sth8.blend.part0+wt\render-test\sth8\sth8.blend.part1+wt\render-test\sth8\sth8.blend.part2 sth8.blend`; check the SHA256.
3. Copy pcrender.py, pcencode.py, chain_sth8p.bat to D:\AI\MVP-render\sth8.
4. PREVIEW: `wmic process call create "cmd /c D:\AI\MVP-render\sth8\chain_sth8p.bat"` (50 % res, 6 spp; disk guard; deletes its frames after encode; pushes render-test/sth8/prev).
