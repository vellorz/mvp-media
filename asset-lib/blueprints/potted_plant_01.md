# Potted Plant 01 (`potted_plant_01`)  status: **ok**

- Source: https://polyhaven.com/a/potted_plant_01 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model potted_plant_01 1k`
- Size (mm): [588.9185070991516, 636.6117596626282, 1350.7787585258484]; polycount 96030
- Rick parallel: **potted plant** (T029 census class); default material class `plastic`; overrides {'potted_plant_01_leaves': 'foliage'}
- Use: `alib.place("potted_plant_01", loc=(x,y,0), rot=deg)` or `alib.place_class("potted plant", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| potted_plant_01_leaves | foliage | 57/40/8.9 | 43.9/23.9/9.0/128.3 | 56.5/36.9/11.3/125.0 |
| potted_plant_01_pot | plastic | 70/35/2.0 | 51.4/34.2/3.5/51.1 | 55.7/36.6/1.9/52.8 |

## Adjustment applied (params/potted_plant_01.json)

- potted_plant_01_leaves: cls foliage, Lgain 1.734, Cgain 1.687, Dgain 0.872, smooth 0, hue -2.739
- potted_plant_01_pot: cls plastic, Lgain 1.188, Cgain 0.992, Dgain 0.83, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/potted_plant_01.jpg
