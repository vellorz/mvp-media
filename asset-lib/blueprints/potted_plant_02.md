# Potted Plant 02 (`potted_plant_02`)  status: **ok**

- Source: https://polyhaven.com/a/potted_plant_02 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model potted_plant_02 1k`
- Size (mm): [701.1570334434509, 657.3865860700607, 841.1787391305552]; polycount 69806
- Rick parallel: **potted plant** (T029 census class); default material class `plastic`; overrides {'potted_plant_02_leaves': 'foliage'}
- Use: `alib.place("potted_plant_02", loc=(x,y,0), rot=deg)` or `alib.place_class("potted plant", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| potted_plant_02_leaves | foliage | 57/40/8.9 | 58.4/28.3/14.5/132.1 | 57.3/36.4/9.2/125.0 |
| potted_plant_02_pot | plastic | 70/35/2.0 | 52.5/35.2/2.9/50.8 | 69.4/37.0/1.7/52.8 |

## Adjustment applied (params/potted_plant_02.json)

- potted_plant_02_leaves: cls foliage, Lgain 0.871, Cgain 1.414, Dgain 0.709, smooth 0, hue -7.206
- potted_plant_02_pot: cls plastic, Lgain 1.852, Cgain 0.93, Dgain 0.863, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/potted_plant_02.jpg
