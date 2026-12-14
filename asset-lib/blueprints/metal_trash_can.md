# Metal Trash Can (`metal_trash_can`)  status: **ok**

- Source: https://polyhaven.com/a/metal_trash_can (CC0 1.0, by GurJas Studios); fetch: `phfetch.py model metal_trash_can 1k`
- Size (mm): [1846.9352722167969, 556.2898814678192, 906.1697272554738]; polycount 13960
- Rick parallel: **street prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("metal_trash_can", loc=(x,y,0), rot=deg)` or `alib.place_class("street prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| metal_trash_can | painted metal | 45/25/2.5 | 38.0/2.2/7.2/0.0 | 40.0/3.2/4.6/63.4 |
| metal_trash_can_rust | painted metal | 45/25/2.5 | 34.9/6.3/4.6/59.0 | 38.8/11.4/4.9/63.4 |
| metal_trash_can_rust.001 | painted metal | 45/25/2.5 | - | 42.0/6.7/14.1/56.3 |

## Adjustment applied (params/metal_trash_can.json)

- metal_trash_can: cls painted metal, Lgain 1.27, Cgain 2.4, Dgain 0.676, smooth 0.6
- metal_trash_can_rust: cls painted metal, Lgain 1.385, Cgain 2.08, Dgain 0.747, smooth 0.6
- metal_trash_can_rust.001: cls painted metal, Lgain 1.108, Cgain 1.621, Dgain 0.666, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/metal_trash_can.jpg
