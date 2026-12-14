# Old Military Crate (`old_military_crate`)  status: **ok**

- Source: https://polyhaven.com/a/old_military_crate (CC0 1.0, by Jack Mava); fetch: `phfetch.py model old_military_crate 1k`
- Size (mm): [1815.3856992721558, 979.0960550308228, 300.932839512825]; polycount 10476
- Rick parallel: **crate** (T029 census class); default material class `painted wood`
- Use: `alib.place("old_military_crate", loc=(x,y,0), rot=deg)` or `alib.place_class("crate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| military_crate_m_01 | painted wood | 56/40/1.7 | 42.7/13.0/3.5/98.7 | 55.7/34.1/2.9/96.7 |

## Adjustment applied (params/old_military_crate.json)

- military_crate_m_01: cls painted wood, Lgain 1.772, Cgain 2.4, Dgain 0.454, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/old_military_crate.jpg
