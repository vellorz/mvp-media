Claude spot-check of the Antigravity extension run (Nov 29 2026). Videos: rick-reference 20, 22, 26-33 (laptop), our 2K masters Barcelona r3t and Nuremberg r4c, Cape Cod r6d preview.
- tone.py (existing, new-analysis-8 spotcheck): tone_listA.jsonl, tone_our_renders.jsonl. Agrees with Antigravity within 0.01 luma on all 9 new videos.
- kin2_lowmem.py = kin2.py with a rolling 5-frame window (same maths; the original ran out of memory on 9 parallel jobs). Reproduces kin2.py exactly on #22 (move 90.0, burst 6.1, p90 17.7, hook 24.4). Results kin2_listA.jsonl.
- lap.py: whole-frame Laplacian variance at 540x960, top 68 % of frame (above caption band), every 6th frame, median. NOT comparable with Antigravity's lap_var_1080 numerically. lap540.jsonl.
- frames_*.png: six hand-viewed frames (#28 f45 and f75, #32 f6, #26 f720, #29 f39, #27 f36, #31 f1170).
