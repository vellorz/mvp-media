# Sofa_01 (`Sofa_01`)  status: **ok**

- Source: https://polyhaven.com/a/Sofa_01 (CC0 1.0, by ?); fetch: `phfetch.py model Sofa_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **sofa** (T029 census class); default material class `fabric`
- Use: `alib.place("Sofa_01", loc=(x,y,0), rot=deg)` or `alib.place_class("sofa", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no
- r25_004.jpg box [262, 698, 318, 716]: bench, raw wood, orange-brown, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Sofa_01 | fabric | 48/54/2.0 | 65.1/6.7/1.1/71.6 | 58.8/6.7/1.3/63.4 |

## Adjustment applied (params/Sofa_01.json)

- Sofa_01: cls fabric, Lgain 0.771, Cgain 1.0, Dgain 1.468, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Sofa_01.jpg
