# rick_galleon_v2 (`rick_galleon_v2`)  status: **near**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT rick_galleon_v2`
- Size (mm): None; polycount None
- Rick parallel: **ship** (T029 census class); default material class `painted wood`; overrides {'ob_hull_charcoal_pl': 'trim', 'ob_hull_terracotta_pl': 'painted wood', 'ob_trim_gold': 'trim', 'ob_wood_pl': 'raw wood', 'ob_wood_dark': 'trim', 'ob_sail_cream_seam': 'canvas', 'ob_sail_reef': 'trim', 'ob_rope': 'trim', 'ob_window_dark': 'trim', 'ob_lantern_glow': 'trim'}
- Use: `alib.place("rick_galleon_v2", loc=(x,y,0), rot=deg)` or `alib.place_class("ship", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_hull_terracotta_pl | painted wood | 56/40/1.7 | - | 41.2/38.9/4.4/44.0 |
| ob_trim_gold | trim | - | - | 56.9/41.1/4.1/85.8 |
| ob_wood_pl | raw wood | 56/34/6.5 | - | 46.3/29.2/9.1/69.7 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rick_galleon_v2.jpg
