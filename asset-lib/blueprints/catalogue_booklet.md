# catalogue_booklet (`catalogue_booklet`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT catalogue_booklet`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `paper`; overrides {'ob_cover_cream': 'paper', 'ob_red': 'red paint', 'ob_stamp_blue': 'trim', 'ob_ink': 'trim'}
- Use: `alib.place("catalogue_booklet", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_cover_cream | paper | 72/37/2.6 | - | 75.3/28.0/0.8/88.0 |
| ob_ink | trim | - | - | 25.9/7.1/2.7/-81.9 |
| ob_red | red paint | 55/75/3.0 | - | 51.8/64.5/0.1/29.7 |
| ob_stamp_blue | trim | - | - | 42.0/66.5/0.2/-68.8 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/catalogue_booklet.jpg
