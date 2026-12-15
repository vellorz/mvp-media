# rick_rowboat (`rick_rowboat`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT rick_rowboat`
- Size (mm): None; polycount None
- Rick parallel: **boat** (T029 census class); default material class `painted wood`; overrides {'ob_hull_charcoal': 'trim', 'ob_hull_terracotta': 'painted wood', 'ob_trim_white': 'trim', 'ob_wood': 'raw wood'}
- Use: `alib.place("rick_rowboat", loc=(x,y,0), rot=deg)` or `alib.place_class("boat", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_hull_terracotta | painted wood | 56/40/1.7 | - | 59.2/43.8/2.6/43.2 |
| ob_trim_white | trim | - | - | 92.2/5.4/6.3/90.0 |
| ob_wood | raw wood | 56/34/6.5 | - | 58.0/33.6/5.3/71.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rick_rowboat.jpg
