# Barrel 03 (`barrel_03`)  status: **ok**

- Source: https://polyhaven.com/a/barrel_03 (CC0 1.0, by Serhii Khromov); fetch: `phfetch.py model barrel_03 1k`
- Size (mm): [633.943498134613, 638.5995149612427, 930.4736243899824]; polycount 1473
- Rick parallel: **barrel** (T029 census class); default material class `painted metal`
- Use: `alib.place("barrel_03", loc=(x,y,0), rot=deg)` or `alib.place_class("barrel", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [130, 30, 260, 100]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r23_031.jpg box [10, 20, 130, 80]: barrel, raw wood, brown, wear light, grain strong, gloss no
- r25_021.jpg box [485, 615, 515, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no
- r25_025.jpg box [330, 630, 420, 700]: barrel, raw wood, golden tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| barrel_03 | painted metal | 45/25/2.5 | 38.0/20.0/1.1/-90.0 | 55.3/38.1/1.2/-90.0 |

## Adjustment applied (params/barrel_03.json)

- barrel_03: cls painted metal, Lgain 2.319, Cgain 1.884, Dgain 1.5, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/barrel_03.jpg
