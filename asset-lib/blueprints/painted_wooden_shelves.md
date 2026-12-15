# painted_wooden_shelves (`painted_wooden_shelves`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_shelves (CC0 1.0, by ?); fetch: `phfetch.py model painted_wooden_shelves 1k`
- Size (mm): None; polycount None
- Rick parallel: **shelf** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_shelves", loc=(x,y,0), rot=deg)` or `alib.place_class("shelf", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_shelves | painted wood | 56/40/1.7 | 25.1/7.8/1.6/33.7 | 33.7/9.2/1.4/35.5 |

## Adjustment applied (params/painted_wooden_shelves.json)

- painted_wooden_shelves: cls painted wood, Lgain 2.098, Cgain 0.928, Dgain 1.0, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_shelves.jpg
