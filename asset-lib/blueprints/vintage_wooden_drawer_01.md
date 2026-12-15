# vintage_wooden_drawer_01 (`vintage_wooden_drawer_01`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_wooden_drawer_01 (CC0 1.0, by ?); fetch: `phfetch.py model vintage_wooden_drawer_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **cabinet** (T029 census class); default material class `raw wood`
- Use: `alib.place("vintage_wooden_drawer_01", loc=(x,y,0), rot=deg)` or `alib.place_class("cabinet", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_wooden_drawer_01 | raw wood | 56/34/6.5 | 40.0/30.9/2.5/56.8 | 56.1/35.7/2.5/73.6 |

## Adjustment applied (params/vintage_wooden_drawer_01.json)

- vintage_wooden_drawer_01: cls raw wood, Lgain 2.068, Cgain 1.037, Dgain 1.0, smooth 0.6, hue 12.885

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_wooden_drawer_01.jpg
