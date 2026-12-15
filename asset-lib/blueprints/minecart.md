# minecart (`minecart`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT minecart`
- Size (mm): None; polycount None
- Rick parallel: **minecart** (T029 census class); default material class `red paint`; overrides {'ob_iron': 'iron', 'ob_wood_dark': 'trim'}
- Use: `alib.place("minecart", loc=(x,y,0), rot=deg)` or `alib.place_class("minecart", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_012.jpg box [230, 525, 285, 605]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_013.jpg box [215, 560, 285, 680]: minecart, painted wood, red-orange, wear light, grain fine, gloss no
- r23_014.jpg box [135, 640, 228, 840]: minecart, painted wood, red-orange, wear heavy, grain fine, gloss no
- r23_053.jpg box [450, 780, 500, 845]: minecart, painted metal, red, wear light, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_iron | iron | 26/3/1.0 | - | 22.7/3.2/0.7/-71.6 |
| ob_red | red paint | 55/75/3.0 | - | 51.4/73.0/0.4/35.0 |
| ob_wood_dark | trim | - | - | 42.7/20.6/2.1/59.5 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/minecart.jpg
