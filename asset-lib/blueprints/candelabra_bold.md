# candelabra_bold (`candelabra_bold`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT candelabra_bold`
- Size (mm): None; polycount None
- Rick parallel: **candle** (T029 census class); default material class `bare metal`; overrides {'ob_candle': 'trim', 'ob_flame': 'trim', 'ob_gold': 'trim'}
- Use: `alib.place("candelabra_bold", loc=(x,y,0), rot=deg)` or `alib.place_class("candle", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_candle | trim | - | - | 91.4/12.0/0.4/94.8 |
| ob_flame | trim | - | - | 100.0/0.0/0.7/0.0 |
| ob_gold | trim | - | - | 52.5/39.1/2.8/84.1 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/candelabra_bold.jpg
