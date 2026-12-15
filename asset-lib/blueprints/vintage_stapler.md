# vintage_stapler (`vintage_stapler`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_stapler (CC0 1.0, by ?); fetch: `phfetch.py model vintage_stapler 1k`
- Size (mm): None; polycount None
- Rick parallel: **office prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("vintage_stapler", loc=(x,y,0), rot=deg)` or `alib.place_class("office prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_stapler | painted metal | 45/25/2.5 | 45.9/26.0/7.3/-162.3 | 56.5/30.8/7.5/-162.8 |

## Adjustment applied (params/vintage_stapler.json)

- vintage_stapler: cls painted metal, Lgain 1.407, Cgain 1.667, Dgain 0.3, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_stapler.jpg
