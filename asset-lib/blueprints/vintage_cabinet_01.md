# vintage_cabinet_01 (`vintage_cabinet_01`)  status: **near**

- Source: https://polyhaven.com/a/vintage_cabinet_01 (CC0 1.0, by ?); fetch: `phfetch.py model vintage_cabinet_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **cabinet** (T029 census class); default material class `raw wood`; overrides {'vintage_cabinet_01_glass': 'glass'}
- Use: `alib.place("vintage_cabinet_01", loc=(x,y,0), rot=deg)` or `alib.place_class("cabinet", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_cabinet_01_a | raw wood | 56/34/6.5 | 20.0/7.6/2.2/33.7 | 30.2/21.0/2.0/73.3 |
| vintage_cabinet_01_b | raw wood | 56/34/6.5 | 16.9/2.2/1.5/26.6 | 16.1/5.0/0.5/63.4 |

## Adjustment applied (params/vintage_cabinet_01.json)

- vintage_cabinet_01_a: cls raw wood, Lgain 5.0, Cgain 2.6, Dgain 1.0, smooth 0.6, hue 39.091
- vintage_cabinet_01_b: cls raw wood, Lgain 5.0, Cgain 2.6, Dgain 1.0, smooth 0.6, hue 40
- vintage_cabinet_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_cabinet_01.jpg
