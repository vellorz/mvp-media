# hay_bale (`hay_bale`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT hay_bale`
- Size (mm): None; polycount None
- Rick parallel: **hay** (T029 census class); default material class `raw wood`; overrides {'ob_rope': 'trim'}
- Use: `alib.place("hay_bale", loc=(x,y,0), rot=deg)` or `alib.place_class("hay", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_031.jpg box [220, 700, 300, 750]: hay bale, other, golden yellow, wear none, grain strong, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_rope | trim | - | - | 64.3/21.0/8.1/84.6 |
| ob_straw | raw wood | 56/34/6.5 | - | 59.6/38.1/1.4/85.5 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/hay_bale.jpg
