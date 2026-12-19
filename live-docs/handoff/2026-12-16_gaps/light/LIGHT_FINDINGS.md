# Light: why ours reads "too bright" (Dec 16 ~20:50Z, gap-ranking thread)
MEASURED (lightstats.py, 540x960): Rick #34+#35 (63 frames) vs our full v1 (119 frames), p10/p50/p90
- luma .33/.47/.58 vs ours .30/.46/.61: overall brightness is NOT the problem.
- saturation .24/.34/.47 vs ours .29/.47/.57: ours ~35 % more saturated (newest-5 band median .42).
- clipped share (L>.96) p90 .108 vs ours .153: ours has more blown areas (big white planes).
- top-minus-bottom luma +.16 median vs ours +.06 (ours down to -.25): Rick's frames are brighter at the top (sky/key from above) and darker at the ground; ours have bright floors and even fill.
S15 Christmas room test (rvk7r_interior_s21, f950, PCT50): the white blown top is the light ceiling plane r600_ceil (mat ceil600, base .68/.59/.45) lit hard, NOT a lamp or bloom. Multiplying the ceiling colour by (.32,.26,.22) + exposure -0.2 + saturation .80 cut clipped share .161 -> .033 and luma .61 -> .55 (S15_light_A_vs_D.jpg). Halving fills/bounces did nothing visible. The cone tree still blows out (N_treekey 1040 W inside/near it).
RULES (proposed for BUILD_ORDER):
1. No large light-coloured ceiling/wall plane in frame: ceilings in Rick interiors are dark wood/shadow; per-shot clipped share (L>.96) <= .06 outside sky and practical bulbs.
2. Keep the ground darker than the upper frame (top-bottom luma >= +.05 per shot); floors darker albedo or key from above/behind, not a flood on the floor.
3. Saturation target per video median .34-.42 (Rick #34/35 .34, newest-5 .42); ours .47: grade 0.8-0.9 or lower albedo saturation (test per scene; interiors keep warmth).
4. Practical lights (tree, lamps) must not clip their host object; emissive bulbs only.
