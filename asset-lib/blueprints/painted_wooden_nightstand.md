# painted_wooden_nightstand (`painted_wooden_nightstand`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_nightstand (CC0 1.0, by ?); fetch: `phfetch.py model painted_wooden_nightstand 1k`
- Size (mm): None; polycount None
- Rick parallel: **cabinet** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_nightstand", loc=(x,y,0), rot=deg)` or `alib.place_class("cabinet", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_nightstand | painted wood | 56/40/1.7 | 36.1/5.0/1.9/-90.0 | 42.7/5.0/1.3/-90.0 |

## Adjustment applied (params/painted_wooden_nightstand.json)

- painted_wooden_nightstand: cls painted wood, Lgain 1.479, Cgain 1.091, Dgain 1.0, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_nightstand.jpg
