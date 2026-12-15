# Wine Barrel 01 (`wine_barrel_01`)  status: **ok**

- Source: https://polyhaven.com/a/wine_barrel_01 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model wine_barrel_01 1k`
- Size (mm): [741.9015169143677, 756.035715341568, 871.2633550167084]; polycount 10820
- Rick parallel: **barrel** (T029 census class); default material class `raw wood`
- Use: `alib.place("wine_barrel_01", loc=(x,y,0), rot=deg)` or `alib.place_class("barrel", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [130, 30, 260, 100]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r23_031.jpg box [10, 20, 130, 80]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r25_021.jpg box [485, 615, 515, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no
- r25_025.jpg box [330, 630, 420, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wine_barrel_01 | raw wood | 56/34/6.5 | 34.1/13.5/3.1/63.4 | 55.7/35.7/3.5/73.6 |

## Adjustment applied (params/wine_barrel_01.json)

- wine_barrel_01: cls raw wood, Lgain 3.244, Cgain 2.062, Dgain 1.0, smooth 0.6, hue 7.555

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wine_barrel_01.jpg
