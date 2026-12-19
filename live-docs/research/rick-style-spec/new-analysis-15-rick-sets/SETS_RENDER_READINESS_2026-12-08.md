# Sets render-readiness estimate (sets thread, 2026-12-08 03:40Z)

Verdict: YES, start rendering, with one short PC test shot first.
Grade on stills: about 75-80 % of Rick's newest set look (my judgement from side-by-side stills, INFERRED, no blind second reader).

What holds (measured):
- All Reykjavik hubs have a scenekit preset inside a Rick band (luma/sat/colourfulness): harbour night, harbour_day, bookshop, livingroom, printshop, street_day_snow; town wide = town_street.
- No plain blocks: every surface is a scanned texture or a real CC0/Fab model; block census 0.00 on the street (PC v5).
- Rick tier: clean, semi-real, DOF off, 3 layers, props edge-cut near the lens (T029: 98 % of Rick's set area is tier A/B; ours matches that tier).
- Five-station coverage (rule 657) checked on all presets; holes found tonight were fixed.

What still differs or is untested:
1. Band checks are global numbers; nobody blind-compared our stills with Rick's.
2. Motion untested: snow/FX, lamp flicker, Cycles noise and flicker at video sample counts.
3. Render cost: a 405x720 still takes ~1 min on cloud CPU; 2K is ~13x the pixels, so real renders must go to the PC GPU. 360 street stations are heavy (~20 min/still on CPU).
4. Characters are cards placed per shot: their contact shadows and scale in each set are the builder's check.
5. Small: shop window reads dark from outside in daylight; harbour_day colourfulness at the low edge (72 vs Rick 89); hazy sky top on the harbour.

Recommendation: start now. First a ~5 s PC test of one day hub and one night hub at final settings, to measure render time and check flicker and noise; then the full video.

## Correction 04:00Z: blind second reader
A fresh reviewer got 6 pairs (each of our presets next to one Rick #21-#25 frame, random A/B order, not told which was which). It picked our frame in 6 of 6 pairs (70-90 % confidence) and scored our sets at ~55 % of Rick's. So my 75-80 % was too high; a fair grade is 55-65 %.
Its top gaps, most damaging first: (1) flat even lighting (no strong key, light pools, deep falloff; our hidden CAMFILL fill flattens interiors); (2) empty zones (bare ceiling/floor/deck, too few props); (3) weak depth (no near framing objects, little haze/atmosphere); (4) pale skies and blob clouds; (5) boxy houses and clean tiling.
Two of its fixes go against our measured Rick data and are not taken: depth of field (T025: Rick DOF off in 90 % of frames) and grime (T029: Rick sets are clean).
Revised advice: the sets are usable for a first test render, but lighting and density need another pass before a full video.

## Round 2 blind reader (04:50Z), after the lighting/density pass
A second fresh reviewer, different Rick frames, new A/B order: picked ours 6/6 again, overall ~35 % (pairs 25-45). Two readers: 55 % and 35 % -> fair grade ~40-50 %. Consistent gaps from both: (1) no strong warm key vs cool fill, no light shafts/fog/glows (atmosphere); (2) skies: flat night navy without moon/haze, day clouds small round puffs on a pale sky; (3) mixed style: interiors read photoreal, exteriors read toy-like; Rick keeps one painted, saturated semi-real look; (4) empty lower thirds; (5) plain box buildings.
Revised advice: NOT ready for a full video render yet. A short test render is still useful for timing/noise, but the sets need an atmosphere + sky + one-look pass first.

## Round 3 blind reader (04:35Z), after atmosphere/sky/palette pass (round-1 Rick frames, new order)
Ours picked 6/6 again; overall ~48 %. Interiors now 60-65 (living room 65), night harbour 45, day exteriors 25-35. Remaining top gaps: flat/repetitive exterior materials (house walls, snow plane, water plane), wide framing with empty lower third, sphere-built clouds, generic cloned dressing. Three readers: 55 / 35 / 48 -> ~45 %, interiors ahead of exteriors.
