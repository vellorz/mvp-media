# Dining Chair 02 (`dining_chair_02`)  status: **ok**

- Source: https://polyhaven.com/a/dining_chair_02 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model dining_chair_02 1k`
- Size (mm): [433.5707724094391, 576.4201134443283, 973.3776897192001]; polycount 22013
- Rick parallel: **chair** (T029 census class); default material class `leather`
- Use: `alib.place("dining_chair_02", loc=(x,y,0), rot=deg)` or `alib.place_class("chair", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_061.jpg box [30, 700, 140, 880]: seat, fabric, grey-green, wear none, grain fine, gloss no
- r21_062.jpg box [30, 700, 140, 880]: seat, fabric, tan, wear none, grain strong, gloss no
- r21_006.jpg box [60, 1160, 260, 1260]: seat, leather, white, wear none, grain none, gloss no
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| dining_chair_02 | leather | 47/46/0.6 | 25.5/4.2/1.0/45.0 | 34.1/9.2/0.8/49.4 |

## Adjustment applied (params/dining_chair_02.json)

- dining_chair_02: cls leather, Lgain 3.807, Cgain 1.365, Dgain 0.475, smooth 0.7

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/dining_chair_02.jpg
