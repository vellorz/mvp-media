# Television_01 (`Television_01`)  status: **ok**

- Source: https://polyhaven.com/a/Television_01 (CC0 1.0, by ?); fetch: `phfetch.py model Television_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **monitor** (T029 census class); default material class `painted wood`
- Use: `alib.place("Television_01", loc=(x,y,0), rot=deg)` or `alib.place_class("monitor", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Television_01 | painted wood | 56/40/1.7 | 29.8/2.2/3.3/0.0 | 38.8/2.2/2.9/90.0 |

## Adjustment applied (params/Television_01.json)

- Television_01: cls painted wood, Lgain 1.7, Cgain 1.001, Dgain 0.625, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Television_01.jpg
