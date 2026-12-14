# grain_sack (`grain_sack`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT grain_sack`
- Size (mm): None; polycount None
- Rick parallel: **sack** (T029 census class); default material class `canvas`; overrides {'ob_rope': 'trim'}
- Use: `alib.place("grain_sack", loc=(x,y,0), rot=deg)` or `alib.place_class("sack", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_burlap | canvas | 60/13/0.6 | - | 62.0/20.1/0.3/81.5 |
| ob_rope | trim | - | - | 64.3/21.1/0.4/84.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/grain_sack.jpg
