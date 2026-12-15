# Painted Wooden Table (`painted_wooden_table`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_table (CC0 1.0, by Kirill Sannikov); fetch: `phfetch.py model painted_wooden_table 1k`
- Size (mm): [2405.603766441345, 1136.9839906692505, 958.6371183395386]; polycount 600
- Rick parallel: **table** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_table", loc=(x,y,0), rot=deg)` or `alib.place_class("table", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_table | painted wood | 56/40/1.7 | 42.4/11.0/1.1/-100.3 | 52.5/16.2/0.9/-104.9 |

## Adjustment applied (params/painted_wooden_table.json)

- painted_wooden_table: cls painted wood, Lgain 1.686, Cgain 1.7, Dgain 1.0, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_table.jpg
