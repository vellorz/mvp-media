# hanging_picture_frame_01 (`hanging_picture_frame_01`)  status: **near**

- Source: https://polyhaven.com/a/hanging_picture_frame_01 (CC0 1.0, by ?); fetch: `phfetch.py model hanging_picture_frame_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **wall frame** (T029 census class); default material class `painted wood`; overrides {'hanging_picture_frame_01_glass': 'glass', 'hanging_picture_frame_01_artwork': 'trim'}
- Use: `alib.place("hanging_picture_frame_01", loc=(x,y,0), rot=deg)` or `alib.place_class("wall frame", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| hanging_picture_frame_01 | painted wood | 56/40/1.7 | 18.0/1.0/4.2/0.0 | 16.9/1.4/3.7/0.0 |
| hanging_picture_frame_01_glass | glass | - | 20.0/1.4/0.1/90.0 | 20.8/1.4/0.1/135.0 |

## Adjustment applied (params/hanging_picture_frame_01.json)

- hanging_picture_frame_01: cls painted wood, Lgain 9.0, Cgain 1.0, Dgain 0.3, smooth 0.8
- hanging_picture_frame_01_glass: cls glass
- hanging_picture_frame_01_artwork: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/hanging_picture_frame_01.jpg
