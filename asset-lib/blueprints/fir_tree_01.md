# Fir Tree 01 (`fir_tree_01`)  status: **ok**

- Source: https://polyhaven.com/a/fir_tree_01 (CC0 1.0, by Rob Tuytel, Rico Cilliers); fetch: `phfetch.py model fir_tree_01 1k`
- Size (mm): [26732.96093940735, 6541.954040527344, 19267.957717180252]; polycount 7853731
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'fir_tree_01_twig': 'foliage'}
- Use: `alib.place("fir_tree_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| fir_tree_01_twig | foliage | 57/40/8.9 | 15.3/13.6/5.7/126.0 | 52.5/46.6/11.2/124.4 |

## Adjustment applied (params/fir_tree_01.json)

- fir_tree_01_twig: cls foliage, Lgain 5.0, Cgain 2.105, Dgain 1.216, smooth 0, hue 1.857

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/fir_tree_01.jpg
