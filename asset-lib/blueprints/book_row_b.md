# book_row_b (`book_row_b`)  status: **near**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT book_row_b`
- Size (mm): None; polycount None
- Rick parallel: **books** (T029 census class); default material class `fabric`; overrides {'ob_titleband': 'trim'}
- Use: `alib.place("book_row_b", loc=(x,y,0), rot=deg)` or `alib.place_class("books", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_spine0 | fabric | 48/54/2.0 | - | 45.5/58.1/0.1/28.8 |
| ob_spine1 | fabric | 48/54/2.0 | - | 44.7/39.2/0.1/-84.1 |
| ob_spine2 | fabric | 48/54/2.0 | - | 48.6/36.1/2.9/146.3 |
| ob_spine3 | fabric | 48/54/2.0 | - | 67.1/49.6/6.0/84.2 |
| ob_spine4 | fabric | 48/54/2.0 | - | 48.2/40.8/0.1/59.0 |
| ob_spine6 | fabric | 48/54/2.0 | - | 63.5/55.7/5.7/72.2 |
| ob_spine7 | fabric | 48/54/2.0 | - | 52.5/19.8/0.1/-149.5 |
| ob_spine8 | fabric | 48/54/2.0 | - | 76.5/29.3/7.5/82.1 |
| ob_titleband | trim | - | - | 74.5/35.1/6.0/90.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/book_row_b.jpg
