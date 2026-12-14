# Barrel_02 (`Barrel_02`)  status: **ok**

- Source: https://polyhaven.com/a/Barrel_02 (CC0 1.0, by ?); fetch: `phfetch.py model Barrel_02 1k`
- Size (mm): None; polycount None
- Rick parallel: **barrel** (T029 census class); default material class `raw wood`
- Use: `alib.place("Barrel_02", loc=(x,y,0), rot=deg)` or `alib.place_class("barrel", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [130, 30, 260, 100]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r23_031.jpg box [10, 20, 130, 80]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r25_021.jpg box [485, 615, 515, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no
- r25_025.jpg box [330, 630, 420, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Barrel_02 | raw wood | 56/34/6.5 | 40.0/44.9/1.1/-79.7 | 56.1/35.4/1.0/-45.0 |

## Adjustment applied (params/Barrel_02.json)

- Barrel_02: cls raw wood, Lgain 2.097, Cgain 0.75, Dgain 1.0, smooth 0.6, hue 40

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Barrel_02.jpg
