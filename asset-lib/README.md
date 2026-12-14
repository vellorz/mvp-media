# asset-lib: Rick-matched free 3D asset library

Free downloaded 3D assets (Poly Haven CC0 now; Fab Standard / Megascans on the PC next) plus own-built pieces
where no free asset exists. Every asset has a **blueprint** (source, licence, Rick class it parallels, Rick
reference frames, measured look before/after) and a **Rick-adjusted version** that drops into any Blender build:

```python
import sys; sys.path.insert(0, '<mvp-media>/asset-lib/api'); import alib
alib.place('wine_barrel_01', loc=(1.2, 3.0, 0), rot=25)        # Rick-adjusted, base on the ground
alib.place('handcart', loc=(0, 2, 0), rot=30, height=1.0)      # own-built
alib.place_class('crate', loc=(2, 1, 0), seed=4)               # any library crate
alib.list_ids('lantern')
```
One import per .blend (hidden `ALIB_LIBRARY/ALIB_<id>` collection, origin = base centre), copies are collection
instances. `make_real=True` for ray-snapping or per-copy edits. Missing files are built automatically
(`alib.ensure`): download (tools/phfetch.py, cache) + Rick adjustment (tools/stylise.py + params/<id>.json).
Env: `ALIB_ROOT` (this folder), `ALIB_CACHE` (downloads), `ALIB_BUILT` (adjusted glTFs), `ALIB_PY`
(system python with numpy + opencv-python-headless). PC: put CACHE/BUILT under `D:\AI\asset-lib\` (never C:).

## How the Rick adjustment is decided (measured, not by eye)
1. **Rick targets**: 265 surface patches inside props/furniture/vehicles/trees on Rick #21-#25 (1 fps,
   720x1280), marked by 3 agents (`rick-measure/*.json`), measured by `tools/patchmeas.py`: median L,
   chroma C, fine grain hf, hue per material x lit/shade. Day lit medians: raw wood L56 C34 hue 72 (tight),
   painted wood 56/40, car paint 58/32 (67 % glossy), fabric 48/54, leather 47/46, foliage 57/40 hue 125,
   tree trunk 55/18 hue 72, white surfaces L95-99, shade about half of lit. 2/3 of Rick prop surfaces show
   no/light wear and no scratches. Stone and rubber targets are INFERRED (n<3).
2. **Calibrated look-dev** (`tools/lookdev.py`): sun from camera-left (Rick side key), sky fill, Standard view +
   Medium High Contrast; tuned so a white cube's lit face = L95 (Rick white) and shade ~L48. Renders go through
   JPEG q85 before measuring (YouTube path). Material regions come from the IndexMA pass, lit side from normals.
3. **Two-round closed loop** (`tools/calibrate.py`): measure raw -> gains (brightness, chroma, hue for classes
   with a tight Rick hue, detail) pulled 75-80 % toward the class target -> `tools/stylise.py` rewrites the
   textures (de-grime dark blotches, bilateral smoothing of scan scratches, halve baked AO, roughness to the class
   gloss profile, flatter normals) -> render -> measure -> refine once.
4. Status in catalog.json: ok = lit L within 8 and C within max(8, 25 %) of the class target.

Lessons: raw scans render ~20 L too dark and red-brown vs Rick wood; boosting detail to Rick's grain number
only amplifies scratches (Rick grain = plank seams and grain lines), so wood detail gain is capped at 1.

## Folders
api/alib.py (builder API) · tools/ (fetch, look-dev, measure, calibrate, stylise, batch, build_lib) ·
ownbuilt/ownbuilt.py (hand cart, ridge tent, banner, minecart, rail track) · params/ (per-asset calibration
record) · blueprints/ · sheets/ (raw | Rick-adjusted | Rick reference crops) · catalog.json · rick-measure/.
