# watering_can_metal_01 (`watering_can_metal_01`)  status: **ok**

- Source: https://polyhaven.com/a/watering_can_metal_01 (CC0 1.0, by ?); fetch: `phfetch.py model watering_can_metal_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **jar** (T029 census class); default material class `bare metal`
- Use: `alib.place("watering_can_metal_01", loc=(x,y,0), rot=deg)` or `alib.place_class("jar", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| watering_can_metal_01 | bare metal | 47/10/2.0 | 48.6/5.1/3.3/-78.7 | 47.1/7.1/2.0/-81.9 |

## Adjustment applied (params/watering_can_metal_01.json)

- watering_can_metal_01: cls bare metal, Lgain 1.094, Cgain 0.863, Dgain 0.864, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/watering_can_metal_01.jpg
