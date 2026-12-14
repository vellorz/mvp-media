# signpost (`signpost`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT signpost`
- Size (mm): None; polycount None
- Rick parallel: **sign board** (T029 census class); default material class `raw wood`; overrides {'ob_signpaint': 'paper'}
- Use: `alib.place("signpost", loc=(x,y,0), rot=deg)` or `alib.place_class("sign board", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_signpaint | paper | 72/37/2.6 | - | 69.0/30.0/0.3/90.0 |
| ob_wood | raw wood | 56/34/6.5 | - | 57.3/36.1/4.6/70.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/signpost.jpg
