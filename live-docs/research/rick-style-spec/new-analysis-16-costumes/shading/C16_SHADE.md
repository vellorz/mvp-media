# C16 Garment shading / volume (costume thread, Dec 7 2026)

Sheet: c16_shade_v1_vs_rick.jpg (rows: Rick crop | ours now (_shade411) | ours shade16 v3).
Code (mvp-media branch claude/project-thread-3xxwx9, costumes16/shade/): measure.py (probe), shade16.py (kit), ours.py (runs the probe on cast.body cards), summ.py, mksheet.py. Data: data/rick_probe.json, ours_now.json, ours_v3.json (copies here in data/).

## Method
- Rick: 33 torsos hand-boxed (inside the ink) from 1080x1920 frames of 13 videos (#02 #03 #04 #05 #07 #09 #12 #13 #15 #17 #21 #22 #23 #24 #25; frame list = seeds.json + boxes.json, frames from `ffmpeg -ss <t>`). 5 dropped after a by-eye check of the base masks (navy guard merged with ink #02 32 s, chef apron clipped white #04 8.3 s, head in box #07 32 s b, pattern-only #25 40 s, dot armour #22 41 s b). n = 28.
- Probe: garment base pixels = not ink and within 26 Lab-ab of the dominant ab cluster; per ROW, u runs across that row's own garment extent (so it follows the outline); v runs top to bottom; Lab L normalised by the torso median (percent); map 10 u x 9 v bins, median across torsos.
- Ours: the same probe on all 22 cast.json body cards (cast.py from tegld4 rvk3/src), torso rows only; 4 cards (priest, tsar, emperor, singerM) fail the probe (patterned / near-black) and are left out of medians.

## Rick (MEASURED, n=28)
- Key light from SCREEN-LEFT on 86 % of torsos, 0 % from the right (rest ~flat). Matches T019's "soft right shade" on heads.
- Profile across the torso (middle rows): lit left edge +8..12 % L in the outer 10 % (mean bin 7 %), next bin +2 %, a FLAT lit plateau over u 0.2-0.6 (+1..0 %), then a soft core shadow over the right third: -3 % (u .65), -9 % (.75), -19 % (.85), -22 % (.95). Not a linear ramp.
- left-right (right minus left) median -11.4 % (IQR -23.7..-5.4); edge vs centre -4.8 % (IQR -9.4..-0.7; the bright left edge offsets the dark right edge); hem row -2.9 % vs mid (IQR -7.2..+0.2); top-bottom ~0; no tinted rim.
- Garment chroma median 41 (IQR 27-62) on this sample.

## Ours before (cast._shade411)
- Linear ramp lit from the RIGHT: left -10 %, right +11 % (lr +12.4 %, 95 % of cards right-lit), no edge or hem term, plus an amber 3 px rim on the right edge. Mirror of Rick and half his contrast range.

## shade16 (v3, P: core .25 from u .55 to .98, left edge +12 % over u 0-.24, hem -4.5 % below v .80)
- Per-row u across the garment (cylinder that follows the capsule), applied to Lab L only: a/b kept, so navy/black and saturated clothes keep their colour (rule 603); no rim tint.
- Ours after (n=18): lr -15.1 % (Rick -11.4, inside his IQR), edge -7.4 % (Rick -4.8, inside IQR), hem -2.8 % (Rick -2.9), left-lit 100 %. Mean map right third -3/-10/-18/-24 vs Rick -3/-9/-19/-22. Gap closed on direction, shape and depth.
- Iterations: v1 (core .22, edge .13/.11) left edge too weak; v2 edge too strong (+13 in bin 0); v3 kept.
- Use: `import shade16; shade16.apply(cast)` with SHADE16=1 (or force=True). cast.json "shade16_side":"R" or env SHADE16_SIDE=R mirrors one card.

## Caveats
- INFERRED: Rick lights from screen-left as a fixed rig habit; our 3D scenes must not mirror the torso card (a card flipped for a left-facing turn would put the light on the right). Builders: flip the drawing, not the shaded texture, or render the L/R textures separately.
- Rick's chroma 41 vs ours 28-33 on these samples contradicts G47's "ours 1.3-1.6x more saturated" (different samples/probe): no chroma change proposed from this study.
- Hand boxes were set by eye at ~5 % precision; the per-row extent makes the map insensitive to box width but arms/details crossing the torso add noise.
