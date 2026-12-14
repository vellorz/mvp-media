# fir_sapling_medium (`fir_sapling_medium`)  status: **ok**

- Source: https://polyhaven.com/a/fir_sapling_medium (CC0 1.0, by ?); fetch: `phfetch.py model fir_sapling_medium 1k`
- Size (mm): None; polycount None
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'fir_sapling_medium_twigs': 'foliage'}
- Use: `alib.place("fir_sapling_medium", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| fir_sapling_medium_twigs | foliage | 57/40/8.9 | 17.6/12.2/7.1/125.0 | 51.0/42.4/12.9/124.4 |

## Adjustment applied (params/fir_sapling_medium.json)

- fir_sapling_medium_twigs: cls foliage, Lgain 5.0, Cgain 2.252, Dgain 0.906, smooth 0, hue 2.185

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/fir_sapling_medium.jpg
