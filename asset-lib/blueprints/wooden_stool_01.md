# Wooden Stool 01 (`wooden_stool_01`)  status: **near**

- Source: https://polyhaven.com/a/wooden_stool_01 (CC0 1.0, by Kuutti Siitonen); fetch: `phfetch.py model wooden_stool_01 1k`
- Size (mm): [425.3551661968231, 442.36281514167786, 437.35266576914]; polycount 10946
- Rick parallel: **stool** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_stool_01", loc=(x,y,0), rot=deg)` or `alib.place_class("stool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_stool_01 | raw wood | 56/34/6.5 | 40.0/6.4/5.6/38.7 | 56.5/16.5/5.7/75.1 |

## Adjustment applied (params/wooden_stool_01.json)

- wooden_stool_01: cls raw wood, Lgain 2.358, Cgain 3.2, Dgain 1.0, smooth 0.6, hue 20.522

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_stool_01.jpg
