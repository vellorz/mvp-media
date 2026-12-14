# wooden_picnic_table (`wooden_picnic_table`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_picnic_table (CC0 1.0, by ?); fetch: `phfetch.py model wooden_picnic_table 1k`
- Size (mm): None; polycount None
- Rick parallel: **table** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_picnic_table", loc=(x,y,0), rot=deg)` or `alib.place_class("table", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_picnic_table_bottom | raw wood | 56/34/6.5 | 39.2/13.0/2.6/57.5 | 56.1/34.8/3.1/73.1 |
| wooden_picnic_table_table | raw wood | 56/34/6.5 | 40.0/9.9/3.8/45.0 | 54.9/37.9/5.8/73.0 |

## Adjustment applied (params/wooden_picnic_table.json)

- wooden_picnic_table_bottom: cls raw wood, Lgain 2.169, Cgain 2.157, Dgain 1.0, smooth 0.6, hue 10.928
- wooden_picnic_table_table: cls raw wood, Lgain 2.279, Cgain 2.595, Dgain 1.0, smooth 0.6, hue 12.156

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_picnic_table.jpg
