# ArmChair_01 (`ArmChair_01`)  status: **ok**

- Source: https://polyhaven.com/a/ArmChair_01 (CC0 1.0, by ?); fetch: `phfetch.py model ArmChair_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **armchair** (T029 census class); default material class `fabric`
- Use: `alib.place("ArmChair_01", loc=(x,y,0), rot=deg)` or `alib.place_class("armchair", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Armchair_01 | fabric | 48/54/2.0 | 68.6/1.0/4.3/0.0 | 69.0/1.0/2.6/90.0 |

## Adjustment applied (params/ArmChair_01.json)

- Armchair_01: cls fabric, Lgain 0.974, Cgain 1.0, Dgain 0.675, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ArmChair_01.jpg
