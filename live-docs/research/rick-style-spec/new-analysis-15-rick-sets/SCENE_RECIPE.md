# Rick-level scene recipe (v1, Dec 7 2026 18:05Z, sets thread, from S62)

The steps for building any NEW scene to Rick's newest-five tier (#21-#25). Evidence: FINDINGS S43, S49-S62; sheets s62_*.
Rick's scenes are realistic SURFACES and ASSETS under a bright, saturated, cartoon-friendly light, with flat 2D characters in front.
Our past shortfall: procedural surfaces and blob trees, so ~1.5x less fine detail and too few very rich areas.

## 0. Plan the place (before any modelling)
- One hub set per video (rule 611), built as a 360 world (657). List the 5 stations: aerial, low close, hero insert, reverse, approach.
- Write the three depth layers for every planned shot: NEAR (ground or an object cut by the frame edge, 0.5-3 m), MID (characters + hero prop, 3-8 m), FAR (backdrop to the horizon, lighter/bluer). Rick: 85 % of frames have all three; only inserts and wall close-ups have two.
- Pick time of day per scene, and the relight in the back half (S14).

## 1. Surfaces: scanned PBR on every big surface
- Ground, road, floor, walls, rock, wood = scanned/photo-grade PBR (Megascans via Fab, or Poly Haven / ambientCG CC0). Never a flat colour or a procedural-only material on a surface bigger than ~5 % of frame.
- Tile it at real-world scale (asphalt pebbles ~1-2 cm, planks 12-18 cm wide). Too large = smeared, too small = noise.
- Tint into Rick's palette, without repainting: warm wood (1.0, .8, .6), blue-grey asphalt (.95, 1.0, 1.15), lime grass. Keep the texture's fine grain.
- Keep about 1/3 of the frame CALM (sky, smooth painted wall, distant field) and about 1/3 RICH (grass, asphalt, wood grain, gravel, foliage). Rick's set tiles: 39 % calm / 31 % mid / 30 % rich. Ours were 26 / 60 / 14.
- Check: tiles.py (kit/s62) on the still. Target: rich (>1.5) >= 25 %, non-sky median fine >= 1.0.

## 2. Assets: game-quality, not primitives
- Trees: real branching models with leaf cards (Megascans trees, Poly Haven tree models). Grade toward Rick's lime-cyan green: HueSat hue ~.55, value up 4-6x, leaf translucency .4. Build a dense tree LINE (25+ trees in 3-4 depth rows), not 3 single trees.
- Grass: dense thin blades (scanned grass clumps, thousands of linked copies) over a scanned lawn texture. Never fat blade cards.
- Props and vehicles: modelled small parts (bevels, bolts, nail heads, rims, trim). Free Fab-licensed cars are allowed (owner 17:18Z). Bevel every hard edge 3-10 mm.
- Words only on 3D objects (656). Hero sign/prop per video.

## 3. Light
- DAY: one hard sun from the side or 3/4 back (side key 58 %), crisp shadows, bright saturated sky (DAYH .75,.82,.92 / DAYZ .16,.33,.75), weak fill. Back-lit hubs need a hidden HDRI fill (.35).
- NIGHT: navy sky that lights the set, moon disc + glow, warm practicals IN FRAME (lamps, fire, headlights, neon, torches; Rick 16/40 frames), lamps ~5-40 W small, haze between layers. Desaturate land materials, never the global grade.
- INTERIOR: warm practical pools + dark corners; window shows night blue or daylight; no flat fill.
- Bright yellows/gold: Standard view + Medium High Contrast, about -0.6 EV (AgX bleaches them, S60).

## 4. Atmosphere and FX (Rick: something moves in 45 % of frames)
- Weather layer per scene: rain + fog (night storms, cockpit), wind (blown leaves, swaying grass), dust motes in light shafts, smoke column (one metaball chain), fire + embers + sparks on hits. 3D on ones (593), 1-3 FX per 10 s.
- Aerial haze for the FAR layer (rickenv.haze after the world exists).

## 5. Camera and grade
- Lens 18-24 mm, camera low (0.6-1.7 m) close to the NEAR layer, DOF mostly off (651).
- Grade: grade_rick, AgX Medium High Contrast (Standard for gold), SAT 1.05-1.25, bloom on practicals. Score day sets against Rick's day frames only.

## 6. Still check before any build (all must pass)
1. Five-station stills: no void, no set edge, no floating object.
2. tiles.py: rich >= 25 %, non-sky fine median >= 1.0.
3. Three layers visible in each planned wide/medium shot.
4. Light check: day = one hard key + crisp shadows; night = practicals in frame + navy sky.
5. FX layer planned for the scene (what moves?).
6. Side-by-side sheet against 2+ Rick frames (rule 330).

## Tools (kit/)
test_assay.py PHOTO=1 DRESS=1 (interior with scanned textures), test_kitroad.py KIT=photo TREEROWS=1 (road with scanned asphalt + tree models), rickenv.pbr (scanned material), phfetch.py (Poly Haven CC0), kit/s62/tiles.py + flat.py (detail measure).
Open: Megascans via Fab on the PC (owner signed-in route), Blender vs UE5 still test with the same Megascans set.

## v2 additions (2026-12-07 19:15Z, sets thread, from DRESSING_S65.md + S66)
### 7. Dressing (Rick 11 props/frame vs ours 5; full table in DRESSING_S65.md)
- Interiors >= 10 nameable props, exteriors >= 7. Use real scanned/modelled props (Poly Haven CC0 models, Megascans on the PC), not primitive boxes.
- Near layer in 80 % of shots: a counter, hood, crate, barrel, rug or grass cut by the bottom or side frame edge; 2+ edge-cut objects in wides and mediums.
- >= 5 small details per frame (bottles, coins, nails, leaves, papers) clustered near the action.
- Interior back walls >= 60 % covered (shelves, cabinets, frames, lamps); no plain span wider than ~25 % of the frame.
- One calm area only (sky or the floor under the action), <= 25 % of the frame; break up bare ground with debris/decals/puddles.
- Practicals in >= 40 % of frames. Mid layer 3-6 props; far layer never empty.
- Dress order: near-cut object -> back wall/skyline -> mid props -> small clutter, then check the counts.
### 8. Interior light split (S66, Rick #23 16.5 s)
- Warm practicals (stove, oil lamps, pendant) against a COOL blue fill from the windows on the opposite wall: test_assay.py COOLWIN=1 (hidden area lights behind each window + one blue wall bounce). Corners stay dark.
