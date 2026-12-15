# held_book_open (`held_book_open`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT held_book_open`
- Size (mm): None; polycount None
- Rick parallel: **books** (T029 census class); default material class `fabric`; overrides {'ob_ream': 'paper', 'ob_ink': 'trim'}
- Use: `alib.place("held_book_open", loc=(x,y,0), rot=deg)` or `alib.place_class("books", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_cover_crimson | fabric | 48/54/2.0 | - | 40.8/52.8/3.9/28.0 |
| ob_ream | paper | 72/37/2.6 | - | 68.2/29.3/1.8/86.1 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/held_book_open.jpg
