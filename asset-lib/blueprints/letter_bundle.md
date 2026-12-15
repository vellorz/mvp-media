# letter_bundle (`letter_bundle`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT letter_bundle`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `paper`; overrides {'ob_envelope': 'paper', 'ob_string_red': 'red paint', 'ob_stamp_blue': 'trim'}
- Use: `alib.place("letter_bundle", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_envelope | paper | 72/37/2.6 | - | 65.5/28.1/3.3/85.9 |
| ob_stamp_blue | trim | - | - | 42.0/61.7/5.2/-70.1 |
| ob_string_red | red paint | 55/75/3.0 | - | 47.5/69.4/0.1/34.4 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/letter_bundle.jpg
