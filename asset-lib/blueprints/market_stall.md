# market_stall (`market_stall`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT market_stall`
- Size (mm): None; polycount None
- Rick parallel: **market stall** (T029 census class); default material class `raw wood`; overrides {'ob_stripe_red': 'red paint', 'ob_cream': 'trim'}
- Use: `alib.place("market_stall", loc=(x,y,0), rot=deg)` or `alib.place_class("market stall", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_cream | trim | - | - | 82.7/13.0/0.0/90.0 |
| ob_stripe_red | red paint | 55/75/3.0 | - | 52.2/65.7/0.1/33.2 |
| ob_wood | raw wood | 56/34/6.5 | - | 56.5/37.0/2.8/71.1 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/market_stall.jpg
