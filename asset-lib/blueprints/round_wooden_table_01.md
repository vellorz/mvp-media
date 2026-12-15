# Round Wooden Table 01 (`round_wooden_table_01`)  status: **near**

- Source: https://polyhaven.com/a/round_wooden_table_01 (CC0 1.0, by Ulan Cabanilla); fetch: `phfetch.py model round_wooden_table_01 1k`
- Size (mm): [1399.3489742279053, 1399.3489146232605, 1005.0213932991028]; polycount 8640
- Rick parallel: **table** (T029 census class); default material class `raw wood`
- Use: `alib.place("round_wooden_table_01", loc=(x,y,0), rot=deg)` or `alib.place_class("table", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| round_wooden_table_01 | raw wood | 56/34/6.5 | 29.8/11.7/2.9/-45.0 | 47.1/35.4/1.9/73.6 |

## Adjustment applied (params/round_wooden_table_01.json)

- round_wooden_table_01: cls raw wood, Lgain 9.0, Cgain 3.028, Dgain 1.0, smooth 0.6, hue 37.298

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/round_wooden_table_01.jpg
