# Island Tree 02 (`island_tree_02`)  status: **near**

- Source: https://polyhaven.com/a/island_tree_02 (CC0 1.0, by Rob Tuytel, Rico Cilliers); fetch: `phfetch.py model island_tree_02 1k`
- Size (mm): [8485.51321029663, 4078.6155462265015, 3408.9039135724306]; polycount 1762064
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'island_tree_02_leaves': 'foliage'}
- Use: `alib.place("island_tree_02", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| island_tree_02 | tree trunk | 55/18/12.9 | 18.0/2.0/5.5/0.0 | 47.8/6.1/10.8/68.2 |
| island_tree_02_leaves | foliage | 57/40/8.9 | 25.1/15.8/15.2/116.6 | 56.9/40.2/28.8/124.9 |

## Adjustment applied (params/island_tree_02.json)

- island_tree_02: cls tree trunk, Lgain 5.0, Cgain 2.6, Dgain 1.3, smooth 0.3, hue -29.456
- island_tree_02_leaves: cls foliage, Lgain 4.862, Cgain 1.465, Dgain 0.5, smooth 0, hue 10.788

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/island_tree_02.jpg
