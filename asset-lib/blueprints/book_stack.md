# book_stack (`book_stack`)  status: **near**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT book_stack`
- Size (mm): None; polycount None
- Rick parallel: **books** (T029 census class); default material class `fabric`; overrides {'ob_titleband': 'trim'}
- Use: `alib.place("book_stack", loc=(x,y,0), rot=deg)` or `alib.place_class("books", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_spine0 | fabric | 48/54/2.0 | - | 45.1/58.2/0.5/28.8 |
| ob_spine3 | fabric | 48/54/2.0 | - | 68.2/52.0/2.3/84.5 |
| ob_spine4 | fabric | 48/54/2.0 | - | 46.7/39.7/0.8/56.3 |
| ob_spine6 | fabric | 48/54/2.0 | - | 64.3/53.8/0.1/71.6 |
| ob_spine7 | fabric | 48/54/2.0 | - | 54.1/19.7/0.6/-149.5 |
| ob_spine8 | fabric | 48/54/2.0 | - | 76.9/31.6/1.2/79.0 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/book_stack.jpg
