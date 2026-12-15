# Ottoman_01 (`Ottoman_01`)  status: **ok**

- Source: https://polyhaven.com/a/Ottoman_01 (CC0 1.0, by ?); fetch: `phfetch.py model Ottoman_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **stool** (T029 census class); default material class `leather`
- Use: `alib.place("Ottoman_01", loc=(x,y,0), rot=deg)` or `alib.place_class("stool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Ottoman_01 | leather | 47/46/0.6 | 23.9/3.2/3.0/26.6 | 29.0/3.6/1.1/33.7 |

## Adjustment applied (params/Ottoman_01.json)

- Ottoman_01: cls leather, Lgain 1.868, Cgain 1.0, Dgain 0.433, smooth 0.7

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Ottoman_01.jpg
