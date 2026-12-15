# coffee_table_round_01 (`coffee_table_round_01`)  status: **ok**

- Source: https://polyhaven.com/a/coffee_table_round_01 (CC0 1.0, by ?); fetch: `phfetch.py model coffee_table_round_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **table** (T029 census class); default material class `painted metal`
- Use: `alib.place("coffee_table_round_01", loc=(x,y,0), rot=deg)` or `alib.place_class("table", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| coffee_table_round_01 | painted metal | 45/25/2.5 | 75.7/16.0/1.6/-86.4 | 56.9/31.3/1.4/-82.6 |

## Adjustment applied (params/coffee_table_round_01.json)

- coffee_table_round_01: cls painted metal, Lgain 0.427, Cgain 3.2, Dgain 1.264, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/coffee_table_round_01.jpg
