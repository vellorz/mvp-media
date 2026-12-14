# ridge_tent (`ridge_tent`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT ridge_tent`
- Size (mm): None; polycount None
- Rick parallel: **tent** (T029 census class); default material class `canvas`; overrides {'ob_trim': 'trim', 'ob_bamboo': 'trim', 'ob_dark': 'trim', 'ob_rope': 'trim'}
- Use: `alib.place("ridge_tent", loc=(x,y,0), rot=deg)` or `alib.place_class("tent", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [450, 170, 540, 240]: tent, fabric, pale lavender, wear none, grain none, gloss no
- r25_013.jpg box [320, 40, 450, 140]: tent, fabric, pale lavender, wear none, grain none, gloss no
- r25_017.jpg box [470, 155, 600, 225]: tent, fabric, pale mauve, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_canvas | canvas | 60/13/0.6 | - | 66.3/13.4/0.6/-63.4 |
| ob_trim | trim | - | - | 48.6/42.3/2.6/-83.2 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ridge_tent.jpg
