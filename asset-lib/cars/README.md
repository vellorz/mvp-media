# Fab cars: Rick-matched

Source: free Fab Standard cars (D:\AI\fab\cars\LOG.md). Each car is exported to glTF-separate (`tools/export_car.py`, textures capped 2048 px, materials renamed without spaces),
classified per material in `seed_classes.json` (`fab_*`: body paint -> car paint, glass/lights -> glass, tyres -> rubber, rims/chrome -> bare metal, bumper/grille -> plastic, seats -> fabric),
calibrated (`tools/lookdev.py` -> `tools/calibrate.py` rounds 0 and 1, CPU Cycles SPP 24), then finished with the Rick car Principled table (`cars/rick_car_materials.json`) by `tools/carfinish.py`:
car paint keeps the car's own hue, roughness 0.34, clearcoat 0.30 / 0.23; bare metal rough 0.26 metal 0.9; plastic 0.48; tyre 0.68; upholstery 0.72; glass transmission 0.8 rough 0.09 ior 1.45.
Two outputs per car: `rick/<id>/` (studio-calibrated) and `rick/<id>__deep/` (the in-set `rick_deep` default: never lighten, chroma >= raw x1.15, no hue pull outside wood/foliage).
Grime, scratches and baked AO are removed by `stylise.py`. Binaries (glTF, textures, EXR) are not in git; rebuild with the tools.
Sheets: `sheets/cars/<id>.jpg` = raw | Rick-adjusted | in-set rick_deep. Per-material measured lit L/C: `params/fab_*.json` (`meas_r0` raw, `meas_r1` after round 0).

## Status
- fab_overland, fab_police_ew, fab_coupe: done (sheets + params).
- fab_aligned: body done; the four wheel meshes do not appear in the glTF/render (wheel nodes lost in export, to investigate). Do NOT place fab_aligned in a shot until wheels are fixed.
- fab_taxi/police/classic: see T134 (explicit FBX matrix reconstruction).

See the commit message / thread report. Known issue: the American Sedans FBX (taxi, police, classic, `Assets/*.fbx`) are a Unity-style hierarchy (every node carries -90 deg X, nested empties); Blender's importer leaves wheels, doors, hood and trunk scattered, so those three are NOT ready (seed classes are in place).

