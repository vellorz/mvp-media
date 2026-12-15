# Tree Small 02 (`tree_small_02`)  status: **ok**

- Source: https://polyhaven.com/a/tree_small_02 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model tree_small_02 1k`
- Size (mm): [2921.434998512268, 4292.873501777649, 4649.933725595474]; polycount 4652585
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'tree_small_02_leaves': 'foliage'}
- Use: `alib.place("tree_small_02", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| tree_small_02_leaves | foliage | 57/40/8.9 | 22.0/12.7/14.0/135.0 | 56.5/43.6/23.8/124.8 |
| tree_small_02_trunk | tree trunk | 55/18/12.9 | 31.0/6.1/8.4/71.6 | 54.9/18.2/13.8/70.6 |

## Adjustment applied (params/tree_small_02.json)

- tree_small_02_leaves: cls foliage, Lgain 4.742, Cgain 1.971, Dgain 0.5, smooth 0, hue -7.307
- tree_small_02_trunk: cls tree trunk, Lgain 2.701, Cgain 2.28, Dgain 1.185, smooth 0.3, hue 0.212

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/tree_small_02.jpg
