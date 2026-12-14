# Fire Hydrant (`fire_hydrant`)  status: **ok**

- Source: https://polyhaven.com/a/fire_hydrant (CC0 1.0, by Gonçalo Felício); fetch: `phfetch.py model fire_hydrant 1k`
- Size (mm): [874.623566865921, 317.74356961250305, 799.4560238003032]; polycount 86316
- Rick parallel: **street prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("fire_hydrant", loc=(x,y,0), rot=deg)` or `alib.place_class("street prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no
- r24_023.jpg box [300, 155, 420, 200]: sign board, painted wood, dark green, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| fire_hydrant | painted metal | 45/25/2.5 | 41.2/41.0/2.1/34.1 | 55.7/41.1/2.5/34.1 |
| fire_hydrant_aged | painted metal | 45/25/2.5 | 45.9/34.5/2.4/37.9 | 56.1/40.0/2.6/38.9 |

## Adjustment applied (params/fire_hydrant.json)

- fire_hydrant: cls painted metal, Lgain 1.891, Cgain 0.896, Dgain 0.676, smooth 0.6
- fire_hydrant_aged: cls painted metal, Lgain 1.444, Cgain 1.103, Dgain 0.603, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/fire_hydrant.jpg
