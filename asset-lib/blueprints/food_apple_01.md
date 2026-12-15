# food_apple_01 (`food_apple_01`)  status: **ok**

- Source: https://polyhaven.com/a/food_apple_01 (CC0 1.0, by ?); fetch: `phfetch.py model food_apple_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **food** (T029 census class); default material class `plastic`
- Use: `alib.place("food_apple_01", loc=(x,y,0), rot=deg)` or `alib.place_class("food", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| food_apple_01 | plastic | 70/35/2.0 | 32.9/39.4/2.1/25.9 | 41.2/43.4/1.1/28.9 |

## Adjustment applied (params/food_apple_01.json)

- food_apple_01: cls plastic, Lgain 1.5, Cgain 0.953, Dgain 1.259, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/food_apple_01.jpg
