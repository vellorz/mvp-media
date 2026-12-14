# propane_tank (`propane_tank`)  status: **ok**

- Source: https://polyhaven.com/a/propane_tank (CC0 1.0, by ?); fetch: `phfetch.py model propane_tank 1k`
- Size (mm): None; polycount None
- Rick parallel: **street prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("propane_tank", loc=(x,y,0), rot=deg)` or `alib.place_class("street prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| propane_tank | painted metal | 45/25/2.5 | 37.6/37.6/2.3/25.2 | 55.3/41.1/1.9/25.9 |

## Adjustment applied (params/propane_tank.json)

- propane_tank: cls painted metal, Lgain 2.426, Cgain 0.979, Dgain 0.788, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/propane_tank.jpg
