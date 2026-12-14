# Pine Tree 01 (`pine_tree_01`)  status: **ok**

- Source: https://polyhaven.com/a/pine_tree_01 (CC0 1.0, by Rob Tuytel, Rico Cilliers); fetch: `phfetch.py model pine_tree_01 1k`
- Size (mm): [26719.930171966553, 1300.55171251297, 17577.758572995663]; polycount 17427094
- Rick parallel: **tree** (T029 census class); default material class `tree trunk`; overrides {'pine_tree_01_twig': 'foliage'}
- Use: `alib.place("pine_tree_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tree", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [330, 1005, 395, 1060]: tree trunk, raw wood, brown, wear light, grain strong, gloss no
- r23_008.jpg box [385, 1175, 450, 1255]: tree trunk, raw wood, pale tan, wear none, grain strong, gloss no
- r24_003.jpg box [220, 200, 420, 340]: tree canopy, foliage, bright yellow-green, wear none, grain strong, gloss no
- r24_005.jpg box [505, 380, 545, 560]: tree trunk, raw wood, light grey-brown, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| pine_tree_01_twig | foliage | 57/40/8.9 | 10.2/5.4/5.5/111.8 | 34.5/20.0/8.2/126.9 |

## Adjustment applied (params/pine_tree_01.json)

- pine_tree_01_twig: cls foliage, Lgain 3.5, Cgain 2.4, Dgain 1.321, smooth 0, hue 12.235

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/pine_tree_01.jpg
