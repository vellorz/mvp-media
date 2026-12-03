# sth7: Stockholm Nobel FULL REBUILD (owner Dec 3 2026). See STATE.md for what changed.
Blend: sth7.blend.part0..3 joined = SHA256 d1d9e79748878263ff111515dd58c70067f5da3cdcbf8167b9d68181cda84ff8 (366646368 bytes), textures packed.
Built: src/scene_sth7.py (+ src/rebuild_a.py cast/paths, src/props_c.py props, src/rebuild_b.py join devices), then fix_r30, fix_r31, fix_r31b, fix_r32 (sth6 package), nofir.py, patch_dev.py.

PC steps (D:\AI\MVP-render\sth7; one GPU job at a time; never stop another program):
1. Worktree: `D:\AI\tools\PortableGit\cmd\git.exe -C D:\AI\shared\mvp-media fetch origin claude/project-thread-uuvbfc`, then `... worktree add D:\AI\MVP-render\sth7\wt -B sth7-push origin/claude/project-thread-uuvbfc`.
2. Join: `copy /b wt\render-test\sth7\sth7.blend.part0+wt\render-test\sth7\sth7.blend.part1+wt\render-test\sth7\sth7.blend.part2+wt\render-test\sth7\sth7.blend.part3 sth7.blend`; check the SHA256.
3. Copy pcrender.py, pcencode.py, chain_sth7p.bat to D:\AI\MVP-render\sth7.
4. PREVIEW first: `wmic process call create "cmd /c D:\AI\MVP-render\sth7\chain_sth7p.bat"` (50 % res, 6 spp; pushes render-test/sth7/prev). The full render chain (chain_sth7.bat) comes after the preview is checked.
