# Row 16 blur under grain + row 28 hidden legs (Lyon, Dec 1 2026, for Amsterdam's report)

Pass bands unchanged (row 16 6-14 px @1080; row 28 12-15 px per 200 px head). Both are INFERRED measurer fixes (Claude).

## Row 16: blur_sigma (lookcheck/ and lookcheck_mask/ lookcore.py)
Row 27's film grain kept the occluder's Laplacian variance at the grain's own level, so the search stopped near 1-3 px whatever
the real blur. Both boxes are now low-passed by the same gaussian first (3.5 px @1080, `pre=`), then matched as before. Gaussians
compose, so the match still lands on the occluder's own sigma while grain drops out.

Test: Lyon S06 still (1080x1920), a sharp region pasted back blurred at a known sigma, gaussian grain added.
| true sigma | grain | old | new |
|---|---|---|---|
| 0.5 | 0 / 0.9 % / 1.5 % | 0.5 / 0.5 / 0.5 | 1.0 / 1.0 / 1.0 |
| 2 | 0 / 0.9 % / 1.5 % | 2.0 / 1.5 / 1.0 | 2.0 / 2.0 / 2.0 |
| 4 | 0 / 0.9 % / 1.5 % | 4.0 / 1.5 / 1.0 | 4.0 / 4.0 / 4.0 |
| 6 | 0 / 0.9 % / 1.5 % | 6.0 / 1.5 / 1.0 | 6.5 / 6.0 / 6.0 |
| 8 | 0 / 0.9 % / 1.5 % | 7.0 / 1.5 / 1.0 | 8.0 / 8.0 / 8.0 |
| 12 | 0 / 0.9 % / 1.5 % | 9.5 / 1.5 / 1.0 | 12.0 / 11.5 / 10.5 |
| 14 | 0 / 0.9 % / 1.5 % | 9.5 / 1.5 / 1.0 | 14.0 / 13.5 / 12.0 |
Limits: near-sharp occluders read up to +0.5 px; at 1.5 % grain the top of the band reads ~2 px low (a 14 px occluder still passes).

## Row 28: hidden legs (lookcheck_mask/lookcheck.py)
The old test counted every character pixel below the torso box (>= 400 = legs visible), so hanging arms plus a leg sliver above a
desk modesty panel read as visible legs and FAILed on width (Amsterdam S02, S06, S17b). Now legs are measurable only when the
limb cards (mask part 0) put >= 400 px in the lower leg band (from 0.4 torso heights below the torso box down) AND reach >= 0.8
torso heights below it. Otherwise NOT_MEASURABLE (never a pass; the verifier judges leg width by eye there).

Synthetic masks (torso 288 px tall):
| case | old | new |
|---|---|---|
| full legs | measured | measured |
| behind a desk: arms + 3 px leg sliver | measured (FAIL) | NOT_MEASURABLE |
| arms only below the hem | measured (FAIL) | NOT_MEASURABLE |
| shins + feet visible under a table top | measured | measured |
Needs part-coded masks (maskbox.py, 20+3k limbs). Without a mask the box-only path is unchanged.
