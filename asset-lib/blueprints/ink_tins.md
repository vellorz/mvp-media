# ink_tins (`ink_tins`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT ink_tins`
- Size (mm): None; polycount None
- Rick parallel: **jar** (T029 census class); default material class `bare metal`; overrides {'ob_wood': 'raw wood', 'ob_lid_red': 'red paint', 'ob_lid_blue': 'trim', 'ob_lid_black': 'trim'}
- Use: `alib.place("ink_tins", loc=(x,y,0), rot=deg)` or `alib.place_class("jar", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_lid_black | trim | - | - | 23.5/5.4/3.8/-78.7 |
| ob_lid_blue | trim | - | - | 40.8/62.0/4.5/-69.2 |
| ob_lid_red | red paint | 55/75/3.0 | - | 52.2/66.6/4.9/33.9 |
| ob_tin | bare metal | 59/3/2.0 | - | 58.8/3.0/0.9/90.0 |
| ob_wood | raw wood | 56/34/6.5 | - | 56.9/34.8/2.8/70.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ink_tins.jpg
