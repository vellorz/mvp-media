# GreenChair_01 (`GreenChair_01`)  status: **ok**

- Source: https://polyhaven.com/a/GreenChair_01 (CC0 1.0, by ?); fetch: `phfetch.py model GreenChair_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **armchair** (T029 census class); default material class `leather`
- Use: `alib.place("GreenChair_01", loc=(x,y,0), rot=deg)` or `alib.place_class("armchair", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| GreenChair_01 | leather | 47/46/0.6 | 35.3/4.2/2.2/135.0 | 38.8/4.2/1.1/135.0 |

## Adjustment applied (params/GreenChair_01.json)

- GreenChair_01: cls leather, Lgain 1.297, Cgain 1.0, Dgain 0.485, smooth 0.7

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/GreenChair_01.jpg
