# Wooden Military Crate (`wooden_military_crate`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_military_crate (CC0 1.0, by Prabhjinder Singh); fetch: `phfetch.py model wooden_military_crate 1k`
- Size (mm): [1242.0655488967896, 519.7786092758179, 464.8151993751526]; polycount 22986
- Rick parallel: **crate** (T029 census class); default material class `painted wood`
- Use: `alib.place("wooden_military_crate", loc=(x,y,0), rot=deg)` or `alib.place_class("crate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_military_crate | painted wood | 56/40/1.7 | 26.3/15.6/2.7/45.0 | 48.6/44.6/3.0/48.7 |

## Adjustment applied (params/wooden_military_crate.json)

- wooden_military_crate: cls painted wood, Lgain 5.0, Cgain 1.851, Dgain 0.445, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_military_crate.jpg
