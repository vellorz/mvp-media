# Tree Stump 01 (`tree_stump_01`)  status: **ok**

- Source: https://polyhaven.com/a/tree_stump_01 (CC0 1.0, by Rob Tuytel); fetch: `phfetch.py model tree_stump_01 1k`
- Size (mm): [1425.5504608154297, 1590.3143286705017, 572.6675391197205]; polycount 41046
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`
- Use: `alib.place("tree_stump_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| tree_stump_01 | tree trunk | 55/18/12.9 | 38.0/11.7/7.4/74.7 | 54.1/18.4/10.5/73.6 |

## Adjustment applied (params/tree_stump_01.json)

- tree_stump_01: cls tree trunk, Lgain 2.025, Cgain 1.375, Dgain 1.3, smooth 0.3, hue -3.484

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/tree_stump_01.jpg
