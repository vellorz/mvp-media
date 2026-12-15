# utility_box_01 (`utility_box_01`)  status: **ok**

- Source: https://polyhaven.com/a/utility_box_01 (CC0 1.0, by ?); fetch: `phfetch.py model utility_box_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **street prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("utility_box_01", loc=(x,y,0), rot=deg)` or `alib.place_class("street prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| utility_box_01 | painted metal | 45/25/2.5 | 50.6/9.1/1.9/-96.3 | 52.9/9.0/0.8/-96.3 |

## Adjustment applied (params/utility_box_01.json)

- utility_box_01: cls painted metal, Lgain 1.078, Cgain 1.003, Dgain 1.261, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/utility_box_01.jpg
