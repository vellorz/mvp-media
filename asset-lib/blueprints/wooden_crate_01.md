# Wooden Crate 01 (`wooden_crate_01`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_crate_01 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model wooden_crate_01 1k`
- Size (mm): [825.2729177474976, 408.9537411928177, 349.6182831004262]; polycount 6576
- Rick parallel: **crate** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_crate_01", loc=(x,y,0), rot=deg)` or `alib.place_class("crate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_crate_01 | raw wood | 56/34/6.5 | 35.7/24.1/2.3/53.6 | 56.1/34.8/2.4/71.6 |

## Adjustment applied (params/wooden_crate_01.json)

- wooden_crate_01: cls raw wood, Lgain 2.613, Cgain 1.308, Dgain 1.0, smooth 0.6, hue 16.283

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_crate_01.jpg
