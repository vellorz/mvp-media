# tea_set_01 (`tea_set_01`)  status: **ok**

- Source: https://polyhaven.com/a/tea_set_01 (CC0 1.0, by ?); fetch: `phfetch.py model tea_set_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **dishes** (T029 census class); default material class `plastic`
- Use: `alib.place("tea_set_01", loc=(x,y,0), rot=deg)` or `alib.place_class("dishes", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| tea_set_01 | plastic | 70/35/2.0 | 83.1/4.0/9.8/71.6 | 84.3/4.1/8.4/76.0 |

## Adjustment applied (params/tea_set_01.json)

- tea_set_01: cls plastic, Lgain 0.956, Cgain 0.986, Dgain 0.334, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/tea_set_01.jpg
