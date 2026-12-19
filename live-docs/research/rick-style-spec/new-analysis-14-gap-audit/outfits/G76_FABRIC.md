# G76b Fabric finish on outfits (Dec 7 2026 ~10:20Z)

Follows G47 (Rick newest-five torsos carry finer detail: Laplacian 29 vs older 8.8, ours 15; our chroma 1.3-1.6x higher).
Rick newest-five torso patches at 1080 (31 auto-found, sheet outfits/g76_rick_newest_torsos.jpg):
- Micro-pattern on the fabric in ~1/4 of outfits: small dot/flower grid (#21 52 s red, #25 16 s purple), fine vertical ribs (#25 8-14 s teal robe), stitched lacing (#22 26 s). Contrast ~8-10 L below the base, spacing ~3-5 % of torso width, dot radius ~0.5 %.
- Fold / seam lines in the base colour, darker ~14 L, thin, no ink (#22 42 s cream shirt folds, #23 60 s seam, conductor side panels and pocket flap in #03).
- Soft shading: lighter chest, darker hem and sides (our cylinder shade already does the sides; hem darkening ~8-12 L was missing).
- Denim on the farmer (#14?) has a visible dot weave; armour (knight) has light plate highlights.
Older-video outfits (most of the G70 13) are plain: do NOT add patterns where the Rick crop has none.

Kit gap-audit/kit/fabric76 (tkrtgf): fabric76.py (pattern_layer: dots, rib, twill, knit, check; shade()), finish76.json (per-outfit finish read off each Rick crop: vgrad hem darkening, folds/seams, farmer denim dots over the bib, king_teal ribs, knight plate highlights, cowboy shirt twill), prev76.py (reference painter + metric; new detail keys "pattern" with "region" and "over" (detail index it sits on, so trims stay on top), "fold", and outfit-level "vgrad").
Sheet outfits/g76_fabric_finish_v1.jpg: Rick | ours G70 | ours G76.
Metric (torso.py patch, upper torso): farmer bib dots only show below the patch; king_teal 1.9 -> 5.5; others +0-2 (folds are soft). The real gap is the newest-style outfits with prints; the kit now draws them.
cast.py integration: support "pattern"/"fold"/"vgrad" in rick_outfits entries exactly like prev76.py (pattern after its "over" poly, folds blurred 1.2 px, vgrad = 1 - vgrad/60 * v^1.5 over the torso height).
