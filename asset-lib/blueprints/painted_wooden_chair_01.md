# Painted Wooden Chair 01 (`painted_wooden_chair_01`)  status: **ok**

- Source: https://polyhaven.com/a/painted_wooden_chair_01 (CC0 1.0, by Kuutti Siitonen); fetch: `phfetch.py model painted_wooden_chair_01 1k`
- Size (mm): [431.75144493579865, 539.8241728544235, 956.4821355743334]; polycount 724
- Rick parallel: **chair** (T029 census class); default material class `painted wood`
- Use: `alib.place("painted_wooden_chair_01", loc=(x,y,0), rot=deg)` or `alib.place_class("chair", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| painted_wooden_chair_01 | painted wood | 56/40/1.7 | 94.5/1.0/1.6/0.0 | 70.6/2.8/1.9/116.6 |

## Adjustment applied (params/painted_wooden_chair_01.json)

- painted_wooden_chair_01: cls painted wood, Lgain 0.409, Cgain 2.053, Dgain 0.942, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/painted_wooden_chair_01.jpg
