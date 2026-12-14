# rail_track_4m (`rail_track_4m`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT rail_track_4m`
- Size (mm): None; polycount None
- Rick parallel: **rail track** (T029 census class); default material class `raw wood`; overrides {'ob_rail': 'iron', 'ob_tie': 'raw wood'}
- Use: `alib.place("rail_track_4m", loc=(x,y,0), rot=deg)` or `alib.place_class("rail track", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [20, 722, 700, 760]: rail track, raw wood, tan, wear light, grain fine, gloss no
- r23_013.jpg box [50, 1005, 700, 1040]: rail track, raw wood, tan, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_rail | iron | 30/3/1.0 | - | 29.4/3.6/7.6/71.6 |
| ob_tie | raw wood | 56/34/6.5 | - | 60.0/35.1/8.5/70.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rail_track_4m.jpg
