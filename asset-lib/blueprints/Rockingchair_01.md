# Rockingchair_01 (`Rockingchair_01`)  status: **ok**

- Source: https://polyhaven.com/a/Rockingchair_01 (CC0 1.0, by ?); fetch: `phfetch.py model Rockingchair_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **chair** (T029 census class); default material class `raw wood`
- Use: `alib.place("Rockingchair_01", loc=(x,y,0), rot=deg)` or `alib.place_class("chair", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Rockingchair_01 | raw wood | 56/34/6.5 | 26.7/9.1/1.2/35.5 | 52.5/41.8/2.9/74.6 |

## Adjustment applied (params/Rockingchair_01.json)

- Rockingchair_01: cls raw wood, Lgain 9.0, Cgain 2.188, Dgain 1.0, smooth 0.6, hue 24.719

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Rockingchair_01.jpg
