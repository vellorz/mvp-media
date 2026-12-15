# catalogue_open (`catalogue_open`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT catalogue_open`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `paper`; overrides {'ob_cover_cream': 'paper', 'ob_red': 'red paint', 'ob_ink': 'trim'}
- Use: `alib.place("catalogue_open", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_cover_cream | paper | 72/37/2.6 | - | 72.5/28.0/0.3/85.9 |
| ob_ink | trim | - | - | 21.6/5.0/10.5/-76.0 |
| ob_red | red paint | 55/75/3.0 | - | 49.4/65.4/3.8/30.5 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/catalogue_open.jpg
