# LIB 21/24: Rick #21 (insurance scam) + #24 (tree sign) role outfits (fork L1, Dec 7 2026)
Files: build_lib_21_24.py -> lib_21_24.json (11 entries, rick_outfits format + 'c16'); sheet_lib_21_24.py -> audit/c16_lib_21_24.jpg (v2).
Frames: /home/user/c16/l1/hi/v21_t*.png, v24_t*.png (1080x1920, scratch). base = median of the lit middle 40% of the torso box.

| id | src (FRONT) | base | conf | hat fn | notes |
|---|---|---|---|---|---|
| scammer21 | #21 t37.5 (+t39 belt) | (214,176,16) meas (200,164,8) | MEASURED | none | yellow polo, dark placket 2 white buttons, brown belt gold buckle; sunglasses on hair = accessory prop (new) |
| scammer21@qR | #21 t39.0 3/4 | same | MEASURED | - | placket u~0.62 |
| ranger21 | #21 t39.0 (night, t43) | (160,156,138) | hue INFERRED (night meas 101,114,148) | hats_brims.ranger recoloured tan-brown | 2 flap pockets, gold collar badge, radio strap, black duty belt |
| insurer21 | #21 t34.0 | (38,54,104) | top MEASURED, v>0.5 INFERRED (desk) | none | navy pinstripe (finish rib), white V, red tie gold stripes, gold pin; hair black bob |
| driver21 | #21 t43.0 (t41, day t7.5) | (44,120,80) | day-corrected (night 27,87,65) | none | lime chest band + yellow collar line, darker hem panel; round glasses, curly hair |
| quietdriver21 | #21 t60.5 seated | (140,54,76) | top MEASURED, lower INFERRED | none | maroon hoodie, white drawstrings, zip; finish dots (Rick shows a fine dot print) |
| doctor21 | #21 t13.0 small | (244,244,240) | pockets MEASURED, opening INFERRED | none | white coat, pen pocket, lower pocket |
| hivis24 | #24 t13.0 (t16) | (184,206,58) | MEASURED | hats_caps.hardhat (white) | NOT capboy: the hi-vis figure wears a white hard hat; capboy (orange/red cap, green shirt, on the ladder) shows no vest in #24, so no capboy hi-vis variant was traced |
| visorwalker24 | #24 t25.0 (t24.5) | (150,130,206) | MEASURED | hats_caps.visor (white, teal band) | lavender track jacket, zip, 2 white side stripes; curly grey hair |
| sheriff24 | #24 t30.0 full | (194,170,119) | MEASURED | hats_brims.sheriff (brown) | collar points, nameplate, star, 2 flap pockets, placket buttons, belt + square buckle; finish 2 folds. Sunglasses on the hat crown need a prop (not in hat fn) |
| sheriff24@qL | #24 t29.0 3/4 | same | MEASURED-ish | - | badge u~0.45, pocket u 0.48-0.66 |

All sil = capsule_r. New hat types needed: none (ranger/sheriff need recolour + a sunglasses prop).
v1 -> v2: ranger got the second chest pocket; driver band moved from v0.2 to mid-chest (v0.36-0.46) + darker hem panel.
Finish patterns use fabric76 kinds only (pinstripe = 'rib').

## Dec 7 ~22:00Z: insurer21 lapels + dashed stitch (details34 fork)
- From Rick #21 t34 at 3x: the lapels are separate inked polys, slightly lighter navy (44,64,118), outer top u .265 / .735, inner edge on the white V, meeting at v .49-.535. A light-blue (150,180,228) dashed stitch runs 0.024 W inside each OUTER edge: dash .021 W, gap .014 W, line .007 W. There are no pinstripes on the lapels, because lapel polys are drawn over the base pinstripe.
- The two old un-inked dark lapel-edge lines were removed. The stitch is written as `"stitch": {"edge": [3, 0], ...}` on the lapel poly and expanded by outfits/stitch16.py (hooked into sil16's rick_outfit wrapper), AFTER the view16 remap, so the far lapel (shrunk x0.6 on 3/4) keeps its stitch.
- Outer top u .265 (not .25) keeps the lapel centre at u >= .38, so view16 shrinks the far lapel instead of dropping it as a far pocket (|uc-.5| > .12 rule).
- Other Rick suit roles with stitching: none found in the current libraries (bowlerexpert23 has a plain placket). Rick's insurer tie stripes run diagonally; ours still use the old trace (not changed).
