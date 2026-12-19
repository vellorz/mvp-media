# Why full v3 fails "texture" (rickcheck tex 8.0 vs Rick p50 4.6, p90 5.7), Dec 16 ~21:17Z
- NOT render samples: S04 f240 rendered at 16 vs 64 spp (PCT50, OIDN accurate, albedo+normal) gives tex 5.09 vs 5.09 and only 0.5 grey levels mean difference off-edge. Raising SPP will not fix it. Seed is static (use_animated_seed False), adaptive threshold .03.
- Partly the encode: a YouTube-like 3 Mbps re-encode drops tex 8.2 -> 7.0 (Rick downloads are ~5.4 Mbps YouTube re-encodes). Still FAIL, so most of the gap is real content.
- Temporal or spatial denoise (hqdn3d) removes ~22-25 % of our tex in every shot but ~0-6 % of Rick's; NLM removes 35-55 % ours vs 15-30 % Rick. Our surfaces carry fine 1-3 px, low-colour detail that Rick does not.
- Where (texture_heat_v3.jpg): sea surface ripples/specular, snow banks (sparkly scan texture), scanned facade grain (stone/clapboard), ship rigging/hull detail. Characters and skies are cool (low).
- Agrees with codex T194: our mid-frequency RMS +6.5 % over Rick, while local COLOUR variance is -41 %. Rick's surfaces = larger-scale, painted, colour-varied variation; ours = fine grey grain.
- FIX for Thursday (sets): scale scanned textures up 2-3x (or blur the albedo/bump ~1.5 px at 1080), cut bump strength ~50 %, calm the sea normal map (fewer, larger ripples), snow = smooth albedo with soft large-scale variation (no sparkle); add colour variation at 32-128 px scale (seams, weathering gradients, patches). Gate: rickcheck tex <= 5.7 (p90) on a 1080 test frame per set before the full render.

## Test renders, Dec 16 ~21:55Z (S04 f240, PCT50, day_D blend). The rickcheck "tex" number does NOT respond to texture fixes
| variant | tex | edge | colour var 32 px |
|---|---|---|---|
| base (detailpass) | 8.98 | .080 | 21.1 |
| all set scans downsampled 4x + bump x0.5 (texsoft.py) | 8.34 | .078 | 20.6 |
| ground/water/snow: UVs x0.4 (2.5x bigger stones), bump x0.3, 50 % toward the mean colour (ground.py) | 8.95 | .048 | 22.7 |
- 55 % of the frame's tex comes from the paving. Calming it visibly works (S04_ground_calm_A_vs_B.jpg: bigger, softer stones, closer to Rick). But tex stays flat, because weaker joints drop below Canny and are then counted as "off-edge texture". A naive UV scale on every set material also scales face and label cards, so never apply texscale.py globally.
- CONCLUSION: do not use rickcheck tex as the set gate. Use codex T194/T212 metrics instead (weak-edge density, local colour variance, smooth-area fraction) plus a blind look. Ground recipe for Thursday: about 2.5x larger paving, bump about 0.3, joints half contrast, keep edge density >= .05 (Rick p10 .047).
- Still unexplained: temporal denoise strips about 25 % of our tex but about 0 % of Rick's. Samples are not the cause (16 vs 64 spp gave identical results), so suspects are OIDN instability under camera motion or the x264 crf14 encode. This is weak evidence; not chased further tonight.
