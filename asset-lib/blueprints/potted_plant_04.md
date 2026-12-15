# potted_plant_04 (`potted_plant_04`)  status: **ok**

- Source: https://polyhaven.com/a/potted_plant_04 (CC0 1.0, by ?); fetch: `phfetch.py model potted_plant_04 1k`
- Size (mm): None; polycount None
- Rick parallel: **potted plant** (T029 census class); default material class `trim`
- Use: `alib.place("potted_plant_04", loc=(x,y,0), rot=deg)` or `alib.place_class("potted plant", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| potted_plant_04 | trim | - | 77.3/3.2/0.9/90.0 | 77.6/3.0/0.9/90.0 |

## Adjustment applied (params/potted_plant_04.json)

- potted_plant_04: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/potted_plant_04.jpg
