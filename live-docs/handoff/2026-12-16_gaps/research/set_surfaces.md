# Set surfaces: why our sets look flat next to Rick, and a material recipe

Date 2026-12-16. Analysis only (no Blender run). Scripts: /tmp/surf/scripts/{lib,measure2,flat,bands,viz}.py (ephemeral container; mask check image /tmp/surf/maskgrid.jpg).

Inputs
- Rick: reference/rick-new/34 (33 frames) + 35 (30 frames) = 63 frames, 540x960.
- Ours: attachments/T194/ours_00..11 (12 frames, 540x960, cloud Cycles, 16 spp + OIDN at 75 % res).
- S04 detail-pass test: left half (A, as rendered) and right half (B, Poly Haven scanned textures), each 720x1280 downscaled to 540x960 (INTER_AREA) so all numbers are on the same pixel grid.

Labels: MEASURED = computed here; INFERRED = my reading / judgement, not measured.

## 1. Measurements on SET pixels (characters masked out)

Character mask (rough): compact near-white discs 400-40000 px (head ellipse x1.5 + body box 3.2 head-heights below) + dark ink-outline components that enclose area (tall bbox, fill < 45000 px) + thin dark strokes (V<60, removed by 5x5 opening) **within 60 px of a detected figure**, dilated 7 px. Visual check: catches most figures; misses a few small ones (ours_00, ours_08 partly). Subtitle words are not masked (small).
A variant that removes thin dark lines everywhere (literal reading of the brief) is also given: it strips Rick's set ink lines (tower, sandbags, wire) so it understates Rick; the primary table is "near figures only".

Measures: edge = Canny(50,150) density; DoG = mean |G(s=2) - G(s=8)|; fine = mean |I - median3(I)|; tile = median over 32 px tiles (>=90 % set) of per-channel colour std (mean of B,G,R); lap = std of Laplacian (for reference to earlier numbers). Gray 0-255.

### Primary (thin lines masked near figures only) — p10 / p50 / p90  (MEASURED)

| measure | Rick (n=63) | Ours (n=12) | S04 A (ours as rendered) | S04 B (detail pass) |
|---|---|---|---|---|
| set fraction | .68 / .95 / 1.00 | .71 / .88 / 1.00 | .885 | .885 |
| edge density | **.042 / .074 / .104** | **.023 / .037 / .077** | .041 | **.080** |
| mid-freq DoG 2v8 | 5.0 / **8.1** / 12.8 | 5.4 / **6.5** / 8.1 | 7.2 | **9.2** |
| fine noise (med3 residual) | 1.08 / **2.11** / 2.96 | 0.41 / **0.79** / 1.40 | 0.63 | **1.35** |
| 32 px tile colour std | 7.1 / **15.5** / 30.8 | 6.4 / **9.3** / 16.9 | 11.4 | **17.9** |
| Laplacian std | 22.6 / 32.7 / 39.5 | 11.5 / 16.5 / 19.4 | 14.6 | 17.7 |

### Variant (thin dark lines removed everywhere)

| measure | Rick | Ours | S04 A | S04 B |
|---|---|---|---|---|
| edge | .025 / .057 / .086 | .019 / .030 / .073 | .037 | .077 |
| DoG | 4.1 / 7.5 / 11.9 | 4.7 / 6.2 / 7.8 | 6.9 | 8.8 |
| fine | 0.68 / 1.50 / 2.40 | 0.35 / 0.65 / 1.27 | 0.54 | 1.28 |
| tile std | 4.4 / 9.7 / 23.7 | 4.6 / 6.7 / 12.2 | 10.1 | 16.9 |

Per-image ours (primary): edge .020-.094; the three "rich" frames are ours_03/04/07 (ship rigging, dock planks, wallpaper: edge .075-.094, fine 1.3-1.6) — i.e. where we *do* use detailed assets we reach Rick's median. The flat ones are ours_00, 08, 11 (edge .020-.027, tile std 5.4-6.5).

### Grain check on FLAT regions only (no Canny(30,90) edge within 3 px and |DoG| < 1.5) (MEASURED)

| | flat fraction | fine on flat (p50) | high-pass std s=1 on flat (p50) | chroma(a*) fine on flat (p50) |
|---|---|---|---|---|
| Rick | .26 | **.094** | **.504** | .048 |
| Ours | .34 | **.101** | **.517** | .078 |
| S04 A | .36 | .046 | .432 | .034 |
| S04 B | .24 | .135 | .726 | .053 |

### Frequency bands (median mean |DoG| between successive Gaussian sigmas) (MEASURED)

| band (sigma) | 0.5-1 | 1-2 | 2-4 | 4-8 | 8-16 |
|---|---|---|---|---|---|
| Rick | 2.44 | 2.92 | 3.91 | 4.82 | 5.94 |
| Ours | 1.34 | 2.06 | 3.01 | 3.97 | 5.43 |
| ours / Rick | **0.55** | 0.71 | 0.77 | 0.82 | 0.91 |
| S04 A | 1.17 | 1.83 | 2.95 | 4.57 | 6.60 |
| S04 B | 1.82 | 2.62 | 3.92 | 5.66 | 8.07 |
| B / A | 1.56 | 1.43 | 1.33 | 1.24 | 1.22 |

## 2. Grain vs missing detail — verdict

- **Grain is not our gap at 540 px delivery (MEASURED).** On flat set regions our luminance noise equals Rick's (fine .101 vs .094, HP std .517 vs .504). Over all set pixels our fine residual is *lower* than Rick (0.79 vs 2.11, 0.37x). If grain were the issue we would see excess at the finest band; instead the finest band is our *largest* deficit (0.55x Rick). The earlier "Laplacian ours 7.8 vs Rick 4.6-5.4" is not reproduced with this mask: Laplacian std on set pixels is ours 16.5 vs Rick 32.7. (INFERRED: the earlier figure was probably taken over whole frames or a different normalisation.)
- One small grain-like residue: chroma speckle on flat areas is ~1.6x Rick (a* fine .078 vs .048). Low-level colour blotch from 16 spp + OIDN, not visible as luminance grain. Minor.
- **The gap is detail (MEASURED):** edge density 0.50x Rick (p50 .037 vs .074), tile colour std 0.60x (9.3 vs 15.5), mid-freq DoG 0.80x (6.5 vs 8.1), fine 0.37x. Deficit grows toward finer scales (0.91x at sigma 8-16 -> 0.55x at 0.5-1): large shapes are fine, surface texture/small props are missing.
- **The detail pass alone closes it on S04 (MEASURED):** A->B edge .041->.080 (Rick p50 .074), tile std 11.4->17.9 (Rick 15.5), DoG 7.2->9.2 (Rick 8.1), fine 0.63->1.35 (Rick 2.11, still 0.64x). Flat-region noise rises to .135 in B, but that is texture, not render noise.
- Rough split of our edge gap (INFERRED from S04 being ~one shot): ~85-100 % materials/props, ~0 % grain. Remaining finest-band deficit after B (1.82 vs 2.44, 0.75x) I attribute mostly to **rendering at 75 % and upscaling + OIDN smoothing** (INFERRED; not tested here) plus fewer small props.
- Practical consequence: do **not** raise denoise strength or samples to "fix grain"; spend the budget on textures, props and 100 % resolution.

## 3. By-eye comparison (6+ frames each; Rick 34/f_004,012,020,030, 35/f_006,014,022,029; ours 00,02,04,05,07,09,10,11; S04 A/B) (INFERRED)

| class | Rick shows | Ours shows |
|---|---|---|
| ground / paving | Sidewalk concrete slabs ~1 m with dark joints and soft per-slab tone change; asphalt with painted markings; WW1 mud with ripples, ruts, debris and mirror puddles; planks in trench floor. Grime/dirt only on ground and masonry. | Large light-grey tiles with thin joints and almost no tonal change (ours_02/05/10); flat orange plank floor (07); smooth sand mound (00). S04 B pavers fix this but come out grey and grimy (desaturated vs Rick's warm ground). |
| walls | Clean, saturated painted facades (teal, cream, red brick) whose detail is mostly **geometry**: window frames, sills, cornices, signs, awnings, many windows; office wall clean green with hard blind shadows. Little dirt. | Blue noise-plaster facade (00, 09) ok but few features; blue block wall drawn as flat rectangles with outlines (10); patterned wallpaper (07) is our most Rick-like. Red hut flat in A; B gave it plank texture. |
| wood | Heavy carved grain and bark on trees (34/f_012 is a close-up of exaggerated grain), plank trench walls, crates with stencils, desk. | Crates with procedural stripes (ok), floor planks flat, bookcase/door panels flat brown (11). |
| metal | Glossy car paint with environment reflections, chrome wheels, riveted plates, gauges. | Bollard is nicely rusty green (good); barrier/poles flat; few reflective surfaces. NB: S04 B replaced the red/white barrier with a grey-green marble-like texture: identity colour lost. |
| water | Small mirror puddles reflecting sky (34). | Open sea with normal-mapped waves (04/05) — fine, comparable. |
| sky | Painted volumetric clouds, saturated blue, sun glow, haze on far city/fields. | Flat gradient (blue-to-pale, or purple night) with no clouds; very little atmospheric haze. |
| props | Dense at all depths: sandbags by the dozen, wire, ladders, crates, telegraph poles, windmill, tents, wagon (34); cars, signs, traffic lights, lamps, trees, cones (35); interiors full of objects. Foreground occluders in many shots (sandbags, seat, door frame, car body). | 3-8 props per frame, mostly near/mid hero props (fish box, crates, bollard); far plane often empty sky/sea; occluders rare (ours_11 door frame). Rough count: Rick ~10-25 distinct objects/frame, ours ~3-8. |

## 4. Recipe (Blender 4.2, Cycles CPU, 1080x1920)

### 4.0 Core rule: detail as overlay on our paint, not texture replacement
S04 B shows the risk: swapping in scan colour greys everything and kills identity colours (barrier stripes, roof). Rick keeps flat saturated paint and adds detail in value/relief. Node pattern per material:

1. Texture Coordinate (UV, or Object + Image Texture projection Box, blend 0.15) -> Mapping, Scale = object-size / tile size (or use World-space with Scale 1/tile_m).
2. Scan `diff` -> RGB to BW -> Map Range (from its p5..p95 to 0.35..0.65) = detail D.
3. Mix Color **Overlay**, A = our flat paint colour, B = D, Factor = "detail" below -> Principled Base Color.
4. Per-object/per-plank colour jitter: Object Info Random (or Brick/Voronoi cell colour for planks/slabs) -> Hue/Saturation/Value on the result (hue ±h, value ±v from table).
5. Macro variation: Noise Texture (scale 0.3-0.5 per metre, detail 2) -> Map Range 0.92..1.08 -> multiply Value. Kills the "uniform plastic" look at mid distance.
6. Relief: scan `nor_gl` -> Normal Map (strength from table) -> Bump (from scan `disp`, Distance 0.02 m, strength from table) chained. Roughness: scan `rough` -> Map Range into the table range.
7. Grime (ground and masonry ONLY): Ambient Occlusion node (distance 0.3 m, Only Local) -> ColorRamp (0.6 -> 1) -> Multiply on Base Color, factor 0.15-0.3; plus a Z gradient on walls (bottom 0.5 m darker, factor 0.1).
8. Use 1k maps for mid/far and 2k only for ground and hero surfaces nearest the camera (1080 px wide frame; 4k+ is wasted RAM).

### 4.1 Per surface class (Poly Haven IDs verified to exist via api.polyhaven.com today; physical size from the asset's metadata)

| class | Poly Haven id (scan size) | tile size to use | detail (overlay factor) | colour jitter | normal / bump | roughness | notes |
|---|---|---|---|---|---|---|---|
| sidewalk / plaza paving | `square_concrete_pavers` (1.8 m), `concrete_pavers` (1.92 m), `interlocking_concrete_pavers` (1.8 m, = S04 B) | true scale (1.8-1.9 m); slabs read ~0.5-1 m | 0.55 | per-slab value ±8 %, hue ±0.01; keep base warm light grey (not scan grey) | 0.6 / 0.3 | 0.75-0.9 | joints darkened: Map Range on AO from `disp` so joints ~35 % darker; grime 0.25 |
| old town / harbour ground | `cobblestone_floor_01` (1.0 m) | 1.0 m | 0.6 | stone value ±10 % | 0.8 / 0.4 | 0.8 | grime 0.3 |
| road | `clean_asphalt` (2.1 m), `asphalt_02` (3 m) | true scale | 0.4 | value ±5 % | 0.4 / 0.2 | 0.85 | painted line decals on top (flat paint, overlay 0.2) |
| mud / battlefield | `brown_mud` / `brown_mud_dry` (1.3 m) | 1.3 m, plus macro noise 0.2/m | 0.6 | value ±12 % | 0.8 / 0.5 | 0.6 (wet) - 0.9 | puddles = separate plane, roughness 0.03, base dark; grime n/a |
| painted plaster walls (clean) | `painted_plaster_wall` (2 m), `white_stucco` (2 m), `beige_wall_001` (3 m) | true scale | **0.2-0.3** (keep clean) | per-building value ±4 % | 0.3 / 0.15 | 0.7 | detail mostly from geometry: window frames, sills (5-8 cm), cornice, signs; grime only bottom 0.5 m, 0.1 |
| brick / masonry | `red_brick_03` (1.0 m), `brick_wall_02` | 1.0 m | 0.6 | brick value ±10 %, hue ±0.02 | 0.8 / 0.4 | 0.85 | grime 0.25; for our blue "block" wall (ours_10) use `castle_wall_slates` (2.5 m) as stone plates at overlay 0.4 under the blue paint |
| painted wood (huts, facades) | `white_planks_clean` (1.8 m), `blue_painted_planks` (1.0 m) | true scale; boards ~12-15 cm wide | 0.45 | per-plank value ±6 % via Brick Texture cell colour | 0.5 / 0.25 | 0.6 | multiply our hut red/blue over the white planks (Overlay keeps saturation) |
| raw / dock wood | `weathered_planks` (2 m), `wood_floor_deck` (1.8 m), `wood_planks` (1.5 m) | true scale | 0.6 | per-plank hue ±0.02, value ±10 % | 0.7 / 0.4 | 0.7 | grime 0.15 between boards |
| furniture / crates / doors | `fine_grained_wood` (0.6 m), `wood_table_001` | 0.6 m; grain along long axis | 0.5 | ±5 % | 0.3 / 0.15 | 0.4-0.55 (lacquer) | trees/trunks: `bark_brown_01` (1 m) with bump 0.8, or exaggerated sculpt like Rick 34/f_012 |
| metal (painted, weathered) | `rusty_metal_02` (1 m), `green_metal_rust` (1 m), `painted_metal_shutter` (2 m), `corrugated_iron` (1.12 m) | true scale | 0.35; rust only as an **edge mask** (Geometry Pointiness or AO inverted -> ColorRamp) mixed at 0.3, never full-surface | ±3 % | 0.4 / 0.2 | 0.35-0.5 painted, 0.25 car paint (+ Coat 0.5) | keep identity colours (barrier stays red/white: paint as base, scan only in roughness/bump) |
| chrome / glass | none (procedural) | - | - | - | - | 0.05-0.15, Metallic 1 | needs an HDRI to reflect (sky below) |
| water | keep current wave normals | - | - | - | - | 0.02-0.05 | add mirror puddles on ground scenes; optional foam ring around piles |
| sky | `kloofendal_48d_partly_cloudy_puresky`, `kloofendal_38d_partly_cloudy_puresky`, `belfast_sunset_puresky` (dusk), `kloppenheim_02_puresky` (night-ish) | - | Hue/Sat on HDRI: saturation 1.2-1.3 for Rick's punchy blue | - | - | - | add World Volume Scatter density 0.002-0.005 or Mist pass comp (start 15 m, depth 80 m) for far haze |

### 4.2 Prop density targets (INFERRED from by-eye counts; Rick ~10-25 objects/frame, ours ~3-8)

| depth band | target per frame | examples |
|---|---|---|
| foreground occluder (0-1.5 m from cam) | 1 in >= 40 % of shots | out-of-focus crate edge, rope coil, sandbag, door frame, railing, lamp post |
| near (character plane +- 2 m) | 3-5 | crates, barrels, buckets, sign, bench, bollard, bicycle |
| mid (2-15 m) | 6-10 | lamp posts, carts, stacked crates, flags, awnings, shop signs, trees, parked vehicles |
| far (15 m+) | 10-20 silhouettes (instanced, cheap materials, haze) | rooftops, masts, chimneys, poles with wires, distant boats, hills |

Fill rule: no more than ~30 % of any frame should be a single untextured flat surface (ours_08/10/11 are 60-80 %).

### 4.3 Render / grain settings for 1080x1920 CPU (INFERRED — measurements show grain is fine at 540; these protect texture detail)

- Resolution 1080x1920 at **100 %** (stop rendering 75 % + upscale; it costs the finest band, which is our biggest deficit 0.55x).
- Samples: Noise Threshold 0.03, Max 64, Min 16 (adaptive). 16 spp fixed is OK for flat paint but textured surfaces denoised from 16 spp smear.
- Denoise: OpenImageDenoise, Passes **Albedo + Normal**, Prefilter **Accurate**, Quality High. Albedo/normal guides are what keep scanned textures from being smoothed away.
- Light paths: Max 6, Diffuse 3, Glossy 3, Transmission 6, Caustics off (reflective + refractive), Clamp Indirect 5, Filter Glossy 1.0.
- Film: Filter width 1.2 px (default 1.5 softens). Colour management: AgX (4.2 default) Medium High Contrast, or Standard if the cartoon palette was graded for it — keep whatever the characters were tuned for.
- Memory: 1k/2k textures as above; Cycles has no mipmapping by default, so 4k/8k maps cost RAM with no visible gain at this size.
- If time-limited, priority order: 100 % res > albedo/normal passes > more samples.

## 5. Validation plan
Re-render S04 with 4.0 (overlay instead of replacement, barrier keeps stripes) at 100 % res and re-run /tmp/surf/scripts/measure2.py logic: targets edge >= .07, tile std 13-18, DoG >= 8, fine >= 1.5, while flat-region luminance noise stays <= .15 and chroma fine <= .06.
