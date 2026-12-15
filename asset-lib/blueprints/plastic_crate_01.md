# Plastic Crate 01 (`plastic_crate_01`)  status: **ok**

- Source: https://polyhaven.com/a/plastic_crate_01 (CC0 1.0, by PierreB3D); fetch: `phfetch.py model plastic_crate_01 1k`
- Size (mm): [298.00063371658325, 408.00413489341736, 264.1694247722626]; polycount 18320
- Rick parallel: **crate** (T029 census class); default material class `plastic`
- Use: `alib.place("plastic_crate_01", loc=(x,y,0), rot=deg)` or `alib.place_class("crate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| plastic_crate_01 | plastic | 70/35/2.0 | 27.1/22.4/2.9/20.9 | 35.7/33.6/1.6/22.8 |

## Adjustment applied (params/plastic_crate_01.json)

- plastic_crate_01: cls plastic, Lgain 1.788, Cgain 1.304, Dgain 0.994, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/plastic_crate_01.jpg
