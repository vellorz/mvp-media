# spinning_wheel_01 (`spinning_wheel_01`)  status: **near**

- Source: https://polyhaven.com/a/spinning_wheel_01 (CC0 1.0, by ?); fetch: `phfetch.py model spinning_wheel_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **tool** (T029 census class); default material class `raw wood`
- Use: `alib.place("spinning_wheel_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_014.jpg box [225, 1035, 285, 1052]: tool, plastic, yellow-green, wear none, grain none, gloss no
- r22_002.jpg box [230, 580, 300, 650]: tool, painted metal, black, wear none, grain none, gloss yes
- r23_031.jpg box [20, 575, 170, 660]: knife, raw wood, tan orange, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| spinning_wheel_01 | raw wood | 56/34/6.5 | 18.4/3.2/3.5/0.0 | 35.7/8.1/8.6/74.1 |

## Adjustment applied (params/spinning_wheel_01.json)

- spinning_wheel_01: cls raw wood, Lgain 9.0, Cgain 3.2, Dgain 0.598, smooth 0.6, hue 2.26

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/spinning_wheel_01.jpg
