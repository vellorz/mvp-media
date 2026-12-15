# cardboard_box_01 (`cardboard_box_01`)  status: **ok**

- Source: https://polyhaven.com/a/cardboard_box_01 (CC0 1.0, by ?); fetch: `phfetch.py model cardboard_box_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **crate** (T029 census class); default material class `paper`
- Use: `alib.place("cardboard_box_01", loc=(x,y,0), rot=deg)` or `alib.place_class("crate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| cardboard_box_01 | paper | 72/37/2.6 | 63.1/28.2/2.0/85.9 | 72.5/36.7/1.6/85.2 |

## Adjustment applied (params/cardboard_box_01.json)

- cardboard_box_01: cls paper, Lgain 1.306, Cgain 1.232, Dgain 1.5, smooth 0.5

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/cardboard_box_01.jpg
