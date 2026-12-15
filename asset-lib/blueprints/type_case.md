# type_case (`type_case`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT type_case`
- Size (mm): None; polycount None
- Rick parallel: **cabinet** (T029 census class); default material class `raw wood`; overrides {'ob_wood_dark': 'trim', 'ob_gold': 'trim'}
- Use: `alib.place("type_case", loc=(x,y,0), rot=deg)` or `alib.place_class("cabinet", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_gold | trim | - | - | 58.0/44.3/21.1/83.5 |
| ob_wood | raw wood | 56/34/6.5 | - | 57.3/35.7/1.6/70.6 |
| ob_wood_dark | trim | - | - | 40.8/23.7/0.5/62.4 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/type_case.jpg
