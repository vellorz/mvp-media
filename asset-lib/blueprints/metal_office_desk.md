# Metal Office Desk (`metal_office_desk`)  status: **ok**

- Source: https://polyhaven.com/a/metal_office_desk (CC0 1.0, by Ulan Cabanilla); fetch: `phfetch.py model metal_office_desk 1k`
- Size (mm): [2000.0003576278687, 947.2135305404663, 787.5000089406967]; polycount 6898
- Rick parallel: **desk** (T029 census class); default material class `painted metal`
- Use: `alib.place("metal_office_desk", loc=(x,y,0), rot=deg)` or `alib.place_class("desk", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_034.jpg box [60, 960, 640, 1030]: desk, leather, teal green, wear none, grain none, gloss no
- r25_025.jpg box [300, 725, 540, 750]: table, raw wood, tan, wear light, grain fine, gloss no
- r25_031.jpg box [165, 775, 320, 798]: table, raw wood, tan, wear none, grain fine, gloss no
- r23_017.jpg box [60, 950, 380, 1250]: counter, painted wood, warm brown varnish, wear light, grain strong, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| metal_office_desk | painted metal | 45/25/2.5 | 39.2/3.0/1.7/-90.0 | 41.6/6.1/1.5/-71.6 |

## Adjustment applied (params/metal_office_desk.json)

- metal_office_desk: cls painted metal, Lgain 1.194, Cgain 2.4, Dgain 1.244, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/metal_office_desk.jpg
