# G67 Rick head physics (Dec 7 2026, owner 07:38-07:40Z: head bob + hat movement in every move, nitty-gritty)

Tools (kit tkrtgf gap-audit/kit/walk66): autohead.py VID T DUR LABEL (dumps 30 fps frames, auto-finds the biggest cream head disc, tracks x/y + independent x/y scale), tilt.py LABEL (rotation search ±24 deg), headscore.py RICK OURS PERIOD (phase-folded profile + RMS error), batch.py (runs autohead over every traceable catalog action), headscale.py / headphys.py / disc.py (manual-box variants; disc.py = cream-disc width/top/bottom by segmentation).

## Cowboy brisk walk, Rick #07 21.4-23.4 s (6 steps, MEASURED)
Step period 10.7 f. Phase 0 = head top = legs spread (stride), 0.5 = legs passing.

| phase | y (HW, + down) | squash sx/sy | tilt (deg, + = back) |
|---|---|---|---|
| 0.04 | -0.097 | 0.924 | +4.7 |
| 0.12 | -0.075 | 0.931 | +6.9 |
| 0.21 | -0.035 | 0.949 | +3.5 |
| 0.29 | +0.032 | 1.029 | +1.1 |
| 0.38 | +0.089 | 1.145 | +0.1 |
| 0.46 | +0.113 | 1.170 | -3.9 |
| 0.54 | +0.113 | 1.120 | -5.1 |
| 0.62 | +0.081 | 1.058 | -5.7 |
| 0.71 | +0.029 | 1.022 | -4.0 |
| 0.79 | -0.030 | 0.981 | -2.1 |
| 0.88 | -0.070 | 0.945 | +2.3 |
| 0.96 | -0.107 | 0.903 | +2.0 |

- Bob 0.22 HW peak to peak, nearly sinusoidal when folded; single steps show a sharp bottom (1 f turn) and a rounder top.
- Squash at the low: width +7 %, height -6 % (volume ~kept); unfolded single frames reach +11 % wide / -10 % tall for 1 frame (disc.py: w 148 -> 164-170 px at f9/f20/f30) then recover over 2-3 f. Stretch at the top: width -4 %, height +6-8 %.
- Tilt ±6 deg: nods INTO the travel direction on the way down and back on the way up, lagging the bob by ~0.12-0.18 of a step (~1.5 f).
- Neck give: mustache-to-torso distance shrinks ~0.09 HW for ~4 f after the body's low (#07 24.0 s): the head trails the body ~1-2 f.
- Hat: sits ~0.05 HW lower on the face just after the top and ~0.05 higher at the bottom = trails the head by ~2 f (brim column distance 36-37 vs 50-52 px). Brim tilts with the head nod, slightly late.
- Face features slide inside the disc: chin distance +15 % at the top (features ride up), -8 % at the low.

## Other walkers (first pass)
- #16 knight (helmet, armour): 7 f/step, bob ~0.05-0.08 HW, NO measurable squash (rigid helmet, ratio 1.00 ± 0.04).
- #19 policeman stroll: ~5-6 f/step, bob ~0.06 HW, short low steps.
- #12 boss bouncy walk toward the lens: knees bend but the head shows NO bob (glide).
=> bob/squash scale with gait energy and character material; brisk strut = biggest.

## Ours (gen_walk brisk, head layer on the head pivot)
Head dict per frame: sx = 1 + 0.92*0.075*s, sy = 1 - 0.075*s with s = -cos(2pi(u-0.05)); tilt = 5.0 * -cos(2pi(u-0.18)) (+ = forward, rot about Y); dz = -0.03 * -cos(2pi(u-0.10)) HW; hip bob 0.09 HW.
Score vs Rick (same tracker on our render w6): RMS bob 0.009 HW, squash 0.027, tilt 1.3 deg; p2p 0.223 vs 0.220. Clip characters/g67_walk_head_v2_vs_rick.mp4.

## Next
Hat/hair follow-through layer (separate hat card on a lagged spring); batch over 332 catalog actions (sit, turn, hit, startle, pick-up, landing) to get per-move head rules; Antigravity T026 second measurer (bridge 76baba1).
