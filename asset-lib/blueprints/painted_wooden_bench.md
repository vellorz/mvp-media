# Painted Wooden Bench (`painted_wooden_bench`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_bench (CC0 1.0, by Kirill Sannikov); fetch: `phfetch.py model painted_wooden_bench 1k`
- Size (mm): [1164.9435758590698, 496.5430945158005, 889.2914750613272]; polycount 630
- Rick parallel: **bench** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_bench", loc=(x,y,0), rot=deg)` or `alib.place_class("bench", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_004.jpg box [262, 698, 318, 716]: bench, raw wood, orange-brown, wear none, grain fine, gloss no
- r25_021.jpg box [300, 674, 360, 695]: bench, raw wood, tan, wear none, grain fine, gloss no
- r22_007.jpg box [380, 815, 450, 838]: bench, raw wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_bench | painted wood | 56/40/1.7 | 25.5/12.1/2.3/24.4 | 52.2/41.0/2.4/36.9 |

## Adjustment applied (params/painted_wooden_bench.json)

- painted_wooden_bench: cls painted wood, Lgain 5.0, Cgain 2.176, Dgain 0.562, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_bench.jpg
