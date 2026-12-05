# RICK_HEAD_TRACE (2026-12-05)
Direct pixel trace of Rick's heads (not an assumed shape). Method: single frame from D:\AI\rick-reference, flood-fill the cream face interior from a seed point, take the left/right extent of every row (the inner shape; the ink outline adds about 3% of head width). Script: trace.py (Blender python, numpy). Two clean, frontal, hat-free heads so far; the 02 trace failed (seed landed in shadow) and is dropped.

Width as a fraction of max width, by fraction of head height from the top (inner shape):

| height from top | 25 @28.0s (samurai) | 31 @33.0s (beach man) | Antigravity T008 median (outer, n=7) |
|---|---|---|---|
| 0.05 | 0.32 | 0.33 | - |
| 0.10 | 0.56 | 0.49 | - |
| 0.20 | 0.73 | 0.74 | 0.78 |
| 0.30 | 0.78 (brow notch) | 0.90 | 0.90 |
| 0.40 | 0.97 | 0.97 | - |
| 0.50 | 0.99 | 1.00 | - |
| 0.60 | 0.96 | 0.98 | - |
| 0.70 | 0.92 | 0.93 | 0.88 |
| 0.80 | 0.79 | 0.85 | 0.73 |
| 0.90 | 0.55 | 0.63 | 0.54 |
| 0.95 | 0.39 | 0.50 | - |
| inner H/W | 1.01 | 0.94 | 0.93 (outer) |
| widest row | 0.50 | 0.48 | 0.48 |

Reading: widest at the vertical middle, near-straight sides from 40-60%, a tapered crown (0.7 wide at 20%) and a chin that closes to about half width at 90-95%, (a circle gives 0.60 / 0.80 / 0.92 / 0.92 / 0.80 / 0.60 at 10 / 20 / 30 / 70 / 80 / 90% height and H/W 1.0). Against that, the traced heads are narrower than a circle near the top (0.49-0.56 at 10%, 0.73 at 20%), about the same at the chin (0.55-0.63 at 90%, 0.79-0.85 at 80%), and fuller through 30-70% (0.90-1.00), with H/W 0.94-1.01 inner. In short: an oval with a tapered crown and straight sides, not a round disc. Centre line drifts a little toward the lit side at the chin (up to 0.07 of width), so the real shape is hand-drawn and not perfectly symmetric.
Limits: 2 traced heads, and the 25 trace picks up the brow/topknot at 0.05-0.3. More heads can be added with trace.py.

