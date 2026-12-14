# standing_chalkboard_01 (`standing_chalkboard_01`)  status: **ok**

- Source: https://polyhaven.com/a/standing_chalkboard_01 (CC0 1.0, by ?); fetch: `phfetch.py model standing_chalkboard_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **sign board** (T029 census class); default material class `raw wood`; overrides {'standing_chalkboard_01_board': 'trim'}
- Use: `alib.place("standing_chalkboard_01", loc=(x,y,0), rot=deg)` or `alib.place_class("sign board", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| standing_chalkboard_01_board | trim | - | 24.3/0.0/0.5/0.0 | 27.5/0.0/0.3/0.0 |
| standing_chalkboard_01_frame | raw wood | 56/34/6.5 | 48.6/32.0/2.0/55.3 | 56.5/33.5/1.3/72.6 |

## Adjustment applied (params/standing_chalkboard_01.json)

- standing_chalkboard_01_board: cls trim
- standing_chalkboard_01_frame: cls raw wood, Lgain 1.302, Cgain 1.087, Dgain 1.0, smooth 0.6, hue 15.865

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/standing_chalkboard_01.jpg
