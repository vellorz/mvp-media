# Book Encyclopedia Set 01 (`book_encyclopedia_set_01`)  status: **ok**

- Source: https://polyhaven.com/a/book_encyclopedia_set_01 (CC0 1.0, by John Malcolm); fetch: `phfetch.py model book_encyclopedia_set_01 1k`
- Size (mm): [551.2974057346582, 163.06233406066895, 237.41818653931634]; polycount 67306
- Rick parallel: **books** (T029 census class); default material class `leather`; overrides {'book_encyclopedia_set_01_paper': 'paper'}
- Use: `alib.place("book_encyclopedia_set_01", loc=(x,y,0), rot=deg)` or `alib.place_class("books", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| book_encyclopedia_set_01_cover | leather | 47/46/0.6 | 45.1/32.3/8.5/61.8 | 46.7/44.3/2.4/61.1 |

## Adjustment applied (params/book_encyclopedia_set_01.json)

- book_encyclopedia_set_01_cover: cls leather, Lgain 1.098, Cgain 1.424, Dgain 0.3, smooth 0.7
- book_encyclopedia_set_01_paper: cls paper

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/book_encyclopedia_set_01.jpg
