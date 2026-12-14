# Wooden Barrels 01 (`wooden_barrels_01`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_barrels_01 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model wooden_barrels_01 1k`
- Size (mm): [4440.432071685791, 3344.5359468460083, 956.7059241235256]; polycount 33142
- Rick parallel: **barrel** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_barrels_01", loc=(x,y,0), rot=deg)` or `alib.place_class("barrel", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [130, 30, 260, 100]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r23_031.jpg box [10, 20, 130, 80]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r25_021.jpg box [485, 615, 515, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no
- r25_025.jpg box [330, 630, 420, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_barrels_01_barrel01 | raw wood | 56/34/6.5 | 32.2/15.6/7.7/50.2 | 54.5/37.9/9.8/73.0 |
| wooden_barrels_01_barrel02 | raw wood | 56/34/6.5 | 32.9/16.1/8.6/52.4 | 54.9/37.4/14.1/73.0 |
| wooden_barrels_01_pieces | raw wood | 56/34/6.5 | 36.5/15.6/9.7/50.2 | 55.7/37.0/15.2/72.6 |

## Adjustment applied (params/wooden_barrels_01.json)

- wooden_barrels_01_barrel01: cls raw wood, Lgain 3.732, Cgain 1.763, Dgain 0.76, smooth 0.6, hue 16.956
- wooden_barrels_01_barrel02: cls raw wood, Lgain 3.536, Cgain 1.736, Dgain 0.575, smooth 0.6, hue 16.803
- wooden_barrels_01_pieces: cls raw wood, Lgain 2.665, Cgain 1.763, Dgain 0.502, smooth 0.6, hue 13.151

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_barrels_01.jpg
