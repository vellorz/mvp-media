# chess_set (`chess_set`)  status: **ok**

- Source: https://polyhaven.com/a/chess_set (CC0 1.0, by ?); fetch: `phfetch.py model chess_set 1k`
- Size (mm): None; polycount None
- Rick parallel: **game** (T029 census class); default material class `painted wood`; overrides {'chess_set_pieces_white': 'plastic', 'chess_set_pieces_black': 'plastic'}
- Use: `alib.place("chess_set", loc=(x,y,0), rot=deg)` or `alib.place_class("game", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| chess_set_board | painted wood | 56/40/1.7 | 36.1/4.0/12.5/-90.0 | 40.4/1.0/11.4/-90.0 |
| chess_set_pieces_black | plastic | 70/35/2.0 | 19.6/2.0/11.5/-90.0 | 41.2/1.0/10.2/90.0 |
| chess_set_pieces_white | plastic | 70/35/2.0 | 93.7/1.4/18.2/0.0 | 94.9/1.4/14.6/180.0 |

## Adjustment applied (params/chess_set.json)

- chess_set_board: cls painted wood, Lgain 3.308, Cgain 2.019, Dgain 0.3, smooth 0.8
- chess_set_pieces_black: cls plastic, Lgain 5.689, Cgain 1.0, Dgain 0.3, smooth 0.8
- chess_set_pieces_white: cls plastic, Lgain 0.846, Cgain 1.0, Dgain 0.3, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/chess_set.jpg
