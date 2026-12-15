# sofa_02 (`sofa_02`)  status: **near**

- Source: https://polyhaven.com/a/sofa_02 (CC0 1.0, by ?); fetch: `phfetch.py model sofa_02 1k`
- Size (mm): None; polycount None
- Rick parallel: **sofa** (T029 census class); default material class `fabric`
- Use: `alib.place("sofa_02", loc=(x,y,0), rot=deg)` or `alib.place_class("sofa", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no
- r25_004.jpg box [262, 698, 318, 716]: bench, raw wood, orange-brown, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| sofa_02 | fabric | 48/54/2.0 | 20.8/1.4/1.9/90.0 | 23.1/2.0/2.2/135.0 |

## Adjustment applied (params/sofa_02.json)

- sofa_02: cls fabric, Lgain 5.0, Cgain 0.951, Dgain 1.268, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/sofa_02.jpg
