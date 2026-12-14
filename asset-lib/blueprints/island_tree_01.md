# island_tree_01 (`island_tree_01`)  status: **near**

- Source: https://polyhaven.com/a/island_tree_01 (CC0 1.0, by ?); fetch: `phfetch.py model island_tree_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'island_tree_01_leaves': 'foliage'}
- Use: `alib.place("island_tree_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| island_tree_01 | tree trunk | 55/18/12.9 | 32.9/3.0/10.9/90.0 | 54.5/8.2/15.8/76.0 |
| island_tree_01_leaves | foliage | 57/40/8.9 | 24.3/15.2/15.2/116.6 | 56.1/40.3/28.6/124.9 |

## Adjustment applied (params/island_tree_01.json)

- island_tree_01: cls tree trunk, Lgain 2.751, Cgain 2.6, Dgain 0.76, smooth 0.3, hue -22.112
- island_tree_01_leaves: cls foliage, Lgain 5.0, Cgain 1.508, Dgain 0.5, smooth 0, hue 11.037

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/island_tree_01.jpg
