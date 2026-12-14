# handcart (`handcart`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT handcart`
- Size (mm): None; polycount None
- Rick parallel: **cart** (T029 census class); default material class `raw wood`; overrides {'ob_iron': 'iron'}
- Use: `alib.place("handcart", loc=(x,y,0), rot=deg)` or `alib.place_class("cart", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [230, 525, 285, 605]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_013.jpg box [215, 560, 285, 680]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_014.jpg box [135, 640, 228, 840]: minecart, painted wood, red-orange, wear heavy, grain fine, gloss no
- r23_053.jpg box [450, 780, 500, 845]: minecart, painted metal, red, wear light, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_wood | raw wood | 56/34/6.5 | - | 56.1/35.9/3.1/70.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/handcart.jpg
