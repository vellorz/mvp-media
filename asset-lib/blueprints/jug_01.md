# Jug 01 (`jug_01`)  status: **ok**

- Source: https://polyhaven.com/a/jug_01 (CC0 1.0, by Kuutti Siitonen); fetch: `phfetch.py model jug_01 1k`
- Size (mm): [275.3216624259949, 167.5262302160263, 211.31345149478875]; polycount 5770
- Rick parallel: **jar** (T029 census class); default material class `plastic`
- Use: `alib.place("jug_01", loc=(x,y,0), rot=deg)` or `alib.place_class("jar", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| jug_01 | plastic | 70/35/2.0 | 85.9/17.0/11.1/105.9 | 70.6/36.4/2.1/102.8 |

## Adjustment applied (params/jug_01.json)

- jug_01: cls plastic, Lgain 0.522, Cgain 1.79, Dgain 0.331, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/jug_01.jpg
