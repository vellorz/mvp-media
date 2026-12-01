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

## Follow-up (same day, Lyon r14 frames with part-coded masks)
1. Row 28 leg band now reads the WHOLE character mask below the torso box, not part 0 only: Lyon's standing legs are drawn on the
   body card (part 1), so the part-0 test called S14's fully visible legs hidden and the width was read on the arms. Leg width uses
   part 0 when limb cards fill the leg band, else the whole character there. Hidden-leg cases above still go NOT_MEASURABLE
   (arms end near the hem: reach < 0.8 torso heights).
2. Row 7 `contour_mask`: (a) skips up to 3 non-ink silhouette pixels (anti-aliased card edge, row 11 key rim, which by rule sits
   outside the ink) before counting; it read 0 px on lit sides; (b) the ink run stops where the colour leaves the outline's own
   (sum-abs RGB > 60 from the first ink pixel): at night or on dark coats every interior pixel is luma < 0.2 and runs read 40-100 px.
Lyon r14 (25 stills, same masks): row 7 contour lines PASS 6 / FAIL 27 -> 9 / 24; row 28 leg lines 9 / 5 / 1 NM -> 9 / 6 / 0 NM
(S14 legs measured again). Known limit left: a dark garment in the outline's own colour still fuses (Lyon S22 tm, S11 mc).

## Row 10 falloff: garment mode by chromaticity (lookcore.py `_modal_chroma`, mask path only)
The RGB mode (tol 90 sum-abs) splits one garment into a lit and a shadowed "colour" once the falloff passes ~20 %, so a small
second material (a white stole, a collar) became the "dominant garment" and read 0 % (Lyon S04 arch: purple robe 148 lit / 93
shadow, measured on the white stole). The mode is now taken on chromaticity (r, g share of r+g+b, bins 0.03, tol 0.045): shading
moves luma, not chroma. Lyon r14, same frames and masks: falloff lines PASS 23 / FAIL 10 -> 26 / 7. Remaining FAILs are real
(night crescents too faint, white garments clipped flat). Pass band unchanged (>= 10 %).
