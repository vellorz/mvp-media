# Painted Wooden Cabinet (`painted_wooden_cabinet`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_cabinet (CC0 1.0, by Kirill Sannikov); fetch: `phfetch.py model painted_wooden_cabinet 1k`
- Size (mm): [1194.674551486969, 616.6356205940247, 1181.8697528215125]; polycount 2227
- Rick parallel: **cabinet** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_cabinet", loc=(x,y,0), rot=deg)` or `alib.place_class("cabinet", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_cabinet | painted wood | 56/40/1.7 | 85.1/5.8/5.0/101.3 | 63.1/9.8/2.2/102.5 |

## Adjustment applied (params/painted_wooden_cabinet.json)

- painted_wooden_cabinet: cls painted wood, Lgain 0.545, Cgain 1.622, Dgain 0.378, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_cabinet.jpg
