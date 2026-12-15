# fancy_picture_frame_01 (`fancy_picture_frame_01`)  status: **ok**

- Source: https://polyhaven.com/a/fancy_picture_frame_01 (CC0 1.0, by ?); fetch: `phfetch.py model fancy_picture_frame_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **wall frame** (T029 census class); default material class `bare metal`; overrides {'fancy_picture_frame_01_canvas': 'trim'}
- Use: `alib.place("fancy_picture_frame_01", loc=(x,y,0), rot=deg)` or `alib.place_class("wall frame", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| fancy_picture_frame_01 | bare metal | 47/10/2.0 | 61.2/28.9/15.4/74.1 | 47.8/28.2/10.7/73.5 |
| fancy_picture_frame_01_canvas | trim | - | 57.6/9.4/2.1/69.4 | 70.2/10.2/2.3/71.6 |

## Adjustment applied (params/fancy_picture_frame_01.json)

- fancy_picture_frame_01: cls bare metal, Lgain 0.558, Cgain 1.011, Dgain 0.3, smooth 0
- fancy_picture_frame_01_canvas: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/fancy_picture_frame_01.jpg
