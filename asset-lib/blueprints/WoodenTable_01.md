# WoodenTable_01 (`WoodenTable_01`)  status: **ok**

- Source: https://polyhaven.com/a/WoodenTable_01 (CC0 1.0, by ?); fetch: `phfetch.py model WoodenTable_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **table** (T029 census class); default material class `raw wood`
- Use: `alib.place("WoodenTable_01", loc=(x,y,0), rot=deg)` or `alib.place_class("table", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| WoodenTable_01 | raw wood | 56/34/6.5 | 38.4/7.3/3.6/45.0 | 56.1/38.3/8.7/73.4 |

## Adjustment applied (params/WoodenTable_01.json)

- WoodenTable_01: cls raw wood, Lgain 2.888, Cgain 1.509, Dgain 0.733, smooth 0.6, hue 3.116

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/WoodenTable_01.jpg
