# printed_sheet (`printed_sheet`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT printed_sheet`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `paper`; overrides {'ob_newsprint': 'paper', 'ob_ink': 'trim', 'ob_red': 'red paint'}
- Use: `alib.place("printed_sheet", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_ink | trim | - | - | 24.7/6.1/17.4/-80.5 |
| ob_newsprint | paper | 90/4/2.6 | - | 89.8/4.1/1.1/104.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/printed_sheet.jpg
