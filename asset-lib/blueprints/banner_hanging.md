# banner_hanging (`banner_hanging`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT banner_hanging`
- Size (mm): None; polycount None
- Rick parallel: **banner** (T029 census class); default material class `fabric`; overrides {'ob_gold': 'trim', 'ob_iron': 'iron', 'ob_cream': 'trim'}
- Use: `alib.place("banner_hanging", loc=(x,y,0), rot=deg)` or `alib.place_class("banner", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_016.jpg box [120, 260, 190, 320]: banner, fabric, cream, wear none, grain none, gloss no
- r22_003.jpg box [180, 684, 228, 706]: banner, fabric, royal blue, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_banner | fabric | 48/54/2.0 | - | 40.8/61.4/0.5/-70.1 |
| ob_cream | trim | - | - | 82.4/13.0/0.0/90.0 |
| ob_gold | trim | - | - | 63.1/43.3/0.5/83.4 |
| ob_iron | iron | 30/3/1.0 | - | 32.5/3.2/13.5/-90.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/banner_hanging.jpg
