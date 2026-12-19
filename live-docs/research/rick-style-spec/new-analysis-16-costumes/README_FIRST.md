# new-analysis-16-costumes (thread "Copy Rick's character costumes exactly", Dec 7 2026)
Took CHARACTER COSTUMES over from the gap thread (coordinator 19:04Z). Code: mvp-media branch claude/project-thread-3xxwx9, folder costumes16/.
- shading/  C16_SHADE.md, sheet: Rick torso shading measured (n=28), kit shade16.
- silhouette/  C16_SILHOUETTE.md, sheets: 6 garment classes + capsule_r, kit sil16.
- audit/  c16_capsule_v1_vs_rick.jpg (capsule_r + shade16 on real outfits).
- hats/  three sheets (25 hat types as 3D meshes beside Rick crops); notes in costumes16/hats/HATS_NOTES_*.md; test rig hatrig.py (Freestyle ink).
- views/  C16_VIEWS.md + sheet: 3/4 outfit cards (view16).
- PROPOSED_RULES_C16.md: rules 670-673 (cards to the owner).
Lessons: hat3d (tkrtgf) inverted-hull ink never showed in Blender 4.2 (mixed lathe normals) and _lathe wrote no mesh when the signed volume was positive; use Freestyle on a hats collection. Rick lights torsos from the LEFT; our 411 shade was the mirror at half contrast.

## Round 2 (Dec 7 ~21:20Z)
- Bicorne v2 + kettle plume v2 (folded/fan parts need volume; owner 20:19Z note). hats/c16_bicorne_v2_vs_rick.jpg
- hatink_layer.py: hat ink without whole-scene Freestyle (OOM fix). hats/c16_hatink_layer_test.png
- hats_period.py: 10 more Rick hats. hats/c16_hats_period_vs_rick.jpg, _v2_
- Outfit libraries lib_21_24 / lib_22_25 / lib_23_old (41 roles). audit/c16_lib_*.jpg
- Guide v2.30, gap report AR.2. CHANGE NOTE for the next render: SEAT bicorne 0.34 -> 0.28; use hatink_layer instead of Freestyle on the main layer; give each hat child its own action copy.
