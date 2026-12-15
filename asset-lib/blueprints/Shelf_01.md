# Shelf_01 (`Shelf_01`)  status: **ok**

- Source: https://polyhaven.com/a/Shelf_01 (CC0 1.0, by ?); fetch: `phfetch.py model Shelf_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **shelf** (T029 census class); default material class `painted wood`
- Use: `alib.place("Shelf_01", loc=(x,y,0), rot=deg)` or `alib.place_class("shelf", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Shelf_01 | painted wood | 56/40/1.7 | 48.6/2.2/3.3/0.0 | 56.1/2.2/2.5/0.0 |

## Adjustment applied (params/Shelf_01.json)

- Shelf_01: cls painted wood, Lgain 0.974, Cgain 1.001, Dgain 0.648, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Shelf_01.jpg
