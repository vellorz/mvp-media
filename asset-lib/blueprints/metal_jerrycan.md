# Metal Jerrycan (`metal_jerrycan`)  status: **ok**

- Source: https://polyhaven.com/a/metal_jerrycan (CC0 1.0, by Sean Buckley); fetch: `phfetch.py model metal_jerrycan 1k`
- Size (mm): [350.3298610448837, 171.74389213323593, 455.1599698197606]; polycount 20022
- Rick parallel: **jar** (T029 census class); default material class `painted metal`
- Use: `alib.place("metal_jerrycan", loc=(x,y,0), rot=deg)` or `alib.place_class("jar", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| metal_jerrycan | painted metal | 45/25/2.5 | 40.4/41.1/1.8/36.0 | 54.9/42.2/1.0/38.2 |

## Adjustment applied (params/metal_jerrycan.json)

- metal_jerrycan: cls painted metal, Lgain 2.123, Cgain 0.89, Dgain 1.065, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/metal_jerrycan.jpg
