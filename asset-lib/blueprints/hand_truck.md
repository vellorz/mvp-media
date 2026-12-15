# Hand Truck (`hand_truck`)  status: **ok**

- Source: https://polyhaven.com/a/hand_truck (CC0 1.0, by Mutanzom3D); fetch: `phfetch.py model hand_truck 1k`
- Size (mm): [593.2528674602509, 692.5271153450012, 1402.51275151968]; polycount 13220
- Rick parallel: **cart** (T029 census class); default material class `painted metal`
- Use: `alib.place("hand_truck", loc=(x,y,0), rot=deg)` or `alib.place_class("cart", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [230, 525, 285, 605]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_013.jpg box [215, 560, 285, 680]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_014.jpg box [135, 640, 228, 840]: minecart, painted wood, red-orange, wear heavy, grain fine, gloss no
- r23_053.jpg box [450, 780, 500, 845]: minecart, painted metal, red, wear light, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| hand_truck | painted metal | 45/25/2.5 | 36.5/17.0/11.0/29.7 | 55.7/41.3/6.3/32.9 |

## Adjustment applied (params/hand_truck.json)

- hand_truck: cls painted metal, Lgain 2.454, Cgain 2.027, Dgain 0.3, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/hand_truck.jpg
