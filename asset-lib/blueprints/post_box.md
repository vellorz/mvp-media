# post_box (`post_box`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT post_box`
- Size (mm): None; polycount None
- Rick parallel: **street prop** (T029 census class); default material class `red paint`; overrides {'ob_base_black': 'trim', 'ob_gold': 'trim'}
- Use: `alib.place("post_box", loc=(x,y,0), rot=deg)` or `alib.place_class("street prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_base_black | trim | - | - | 25.5/3.6/1.3/-56.3 |
| ob_gold | trim | - | - | 57.6/42.3/0.1/83.2 |
| ob_red | red paint | 55/75/3.0 | - | 50.2/71.6/0.6/34.8 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/post_box.jpg
