# Small Oil Can 01 (`small_oil_can_01`)  status: **near**

- Source: https://polyhaven.com/a/small_oil_can_01 (CC0 1.0, by Raven van de Werken); fetch: `phfetch.py model small_oil_can_01 1k`
- Size (mm): [266.0944238305092, 103.84923219680786, 236.79310083389282]; polycount 16746
- Rick parallel: **jar** (T029 census class); default material class `painted metal`
- Use: `alib.place("small_oil_can_01", loc=(x,y,0), rot=deg)` or `alib.place_class("jar", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| small_oil_can_01 | painted metal | 45/25/2.5 | 22.7/16.1/1.2/21.8 | 41.6/41.1/1.9/27.8 |

## Adjustment applied (params/small_oil_can_01.json)

- small_oil_can_01: cls painted metal, Lgain 5.0, Cgain 1.701, Dgain 1.323, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/small_oil_can_01.jpg
