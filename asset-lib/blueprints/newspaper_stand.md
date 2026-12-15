# newspaper_stand (`newspaper_stand`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT newspaper_stand`
- Size (mm): None; polycount None
- Rick parallel: **shelf** (T029 census class); default material class `raw wood`; overrides {'ob_paper': 'paper', 'ob_ink': 'trim', 'ob_signpaint': 'paper'}
- Use: `alib.place("newspaper_stand", loc=(x,y,0), rot=deg)` or `alib.place_class("shelf", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_ink | trim | - | - | 25.1/3.6/7.7/-71.6 |
| ob_paper | paper | 98/10/2.6 | - | 98.0/9.5/11.2/108.4 |
| ob_signpaint | paper | 72/37/2.6 | - | 69.8/30.0/0.0/90.0 |
| ob_wood | raw wood | 56/34/6.5 | - | 56.9/35.2/4.0/71.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/newspaper_stand.jpg
