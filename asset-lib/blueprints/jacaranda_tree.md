# Jacaranda Tree (`jacaranda_tree`)  status: **near**

- Source: https://polyhaven.com/a/jacaranda_tree (CC0 1.0, by Rob Tuytel, Rico Cilliers); fetch: `phfetch.py model jacaranda_tree 1k`
- Size (mm): [24169.849395751953, 18028.766632080078, 19829.095542430878]; polycount 312356
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'jacaranda_tree_leaves': 'foliage'}
- Use: `alib.place("jacaranda_tree", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| jacaranda_tree_leaves | foliage | 57/40/8.9 | 14.1/7.8/11.9/123.7 | 32.9/34.1/20.8/124.2 |
| jacaranda_tree_trunk | tree trunk | 55/18/12.9 | 10.2/7.1/6.1/63.4 | 29.4/18.2/14.0/73.6 |

## Adjustment applied (params/jacaranda_tree.json)

- jacaranda_tree_leaves: cls foliage, Lgain 5.0, Cgain 2.6, Dgain 0.5, smooth 0, hue 4.837
- jacaranda_tree_trunk: cls tree trunk, Lgain 5.0, Cgain 1.706, Dgain 1.132, smooth 0.3, hue 3.349

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/jacaranda_tree.jpg
