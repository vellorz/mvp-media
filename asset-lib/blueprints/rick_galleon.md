# rick_galleon (`rick_galleon`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT rick_galleon`
- Size (mm): None; polycount None
- Rick parallel: **ship** (T029 census class); default material class `painted wood`; overrides {'ob_hull_charcoal': 'trim', 'ob_hull_terracotta': 'painted wood', 'ob_trim_gold': 'trim', 'ob_wood': 'raw wood', 'ob_wood_dark': 'trim', 'ob_sail_cream': 'canvas', 'ob_rope': 'trim'}
- Use: `alib.place("rick_galleon", loc=(x,y,0), rot=deg)` or `alib.place_class("ship", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_trim_gold | trim | - | - | 61.6/43.1/1.4/86.0 |
| ob_wood | raw wood | 56/34/6.5 | - | 53.3/32.3/4.5/69.9 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rick_galleon.jpg
