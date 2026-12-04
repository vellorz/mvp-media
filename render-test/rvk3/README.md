# rvk3: Reykjavik Christmas book flood (Wed Dec 9 video), 27 scenes, 1720 f
Blend: rvk3.blend.part0..N joined = SHA256 b3a70165e94c439d82bd68584e6982e301c48d823bbc9438a555b16d65639c36 (298838803 bytes), textures packed.
Built: src/scene_rvk3.py (+ rbr/sets3 shots3 devices3 relight3, sth8 engine), then src/patch_r1.py (room N back wall). Audio: mix_rvk3.wav (-14.0 LUFS, TP -1.8).
PC steps (D:\AI\MVP-render\rvk3; one GPU job at a time; never stop another program; D: must stay >= 200 GB free):
1. Worktree: git -C D:\AI\shared\mvp-media fetch origin claude/project-thread-tegld4; worktree add D:\AI\MVP-render\rvk3\wt -B rvk3-push origin/claude/project-thread-tegld4
2. Join: copy /b wt\render-test\rvk3\rvk3.blend.part0+...+partN rvk3.blend; check SHA256.
3. Copy pcrender.py, pcencode.py, chain_rvk3p.bat to D:\AI\MVP-render\rvk3.
4. PREVIEW: wmic process call create "cmd /c D:\AI\MVP-render\rvk3\chain_rvk3p.bat" (50 %, 6 spp; disk guard; pushes render-test/rvk3/prev).

## rvk3b (patched r2+r3, stills round 2)
rvk3b.blend.part0..3 joined (4 parts) = SHA256 dc5e4465fc5ea72ca125fb77f8b88d40dc9dd762715c8cf4bd7d7fe753464951 (298857776 bytes) = rvk3 + patch_r2 (cutter ink hulls hidden: S27 poster window) + patch_r3 (single-pane window, S24/S17 framing, S17 clamp + podium numbers, S26 promenade fill).
chain_rvk3p2.bat re-renders S17 S24 S26 S27 from rvk3b after rvk3p (waits on GPU_FREE_rvk3p), overwrites those clips in prev/.
