# sth6: Stockholm Nobel (Fri Dec 4). Batched fix re-render after the sth5 fresh verifier (rule 365: render-level criticals), 16 shots.
Why: sth5's r31c ID-mask OPENING (3 px) erased thin limbs of small/distant characters, so limbs were drawn as bead chains (S14 f1430; also at whips). Crop-tested in the cloud:
- opening 0 -> solid limbs;
- closing 8 -> whip speckle (S09 f905) filled, limbs still solid (REFERENCE crops in /root/cc/final5/raw, summarized in STATE.md).
fix_r32.py is the only change from sth5 (sth5c.blend -> sth6.blend): r31 nodes closing 8 / opening 0.

PC steps (D:\AI\MVP-render\sth6, absolute paths; one GPU job at a time; never stop another program):
1. Make the worktree: `D:\AI\tools\PortableGit\cmd\git.exe -C D:\AI\shared\mvp-media fetch origin claude/project-thread-uuvbfc`, then `... worktree add D:\AI\MVP-render\sth6\wt -B sth6-push origin/claude/project-thread-uuvbfc`.
2. Join: `copy /b wt\render-test\sth6\sth6.blend.part0+wt\render-test\sth6\sth6.blend.part1+wt\render-test\sth6\sth6.blend.part2 sth6.blend`. SHA256 must be b3d417439c0f139bbc75d348b009e3cffac20fb6f14b158763977f157dd70ed5 (214703762 bytes).
3. Copy pcrender.py, pcencode.py and chain_sth6.bat from wt\render-test\sth6 to D:\AI\MVP-render\sth6.
4. Launch via WMI ONLY: `wmic process call create "cmd /c D:\AI\MVP-render\sth6\chain_sth6.bat"`. It waits for GPU_FREE_ams3.txt and no blender.exe, renders, encodes, writes GPU_FREE_sth6.txt, then pushes clips, fg_0770-0904 and render.log to render-test/sth6/out with PortableGit.
