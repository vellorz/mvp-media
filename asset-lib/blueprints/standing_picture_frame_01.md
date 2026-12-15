# standing_picture_frame_01 (`standing_picture_frame_01`)  status: **near**

- Source: https://polyhaven.com/a/standing_picture_frame_01 (CC0 1.0, by ?); fetch: `phfetch.py model standing_picture_frame_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **wall frame** (T029 census class); default material class `painted wood`; overrides {'standing_picture_frame_01_glass': 'glass', 'standing_picture_frame_01_artwork': 'trim'}
- Use: `alib.place("standing_picture_frame_01", loc=(x,y,0), rot=deg)` or `alib.place_class("wall frame", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| standing_picture_frame_01 | painted wood | 56/40/1.7 | 18.0/1.0/0.1/0.0 | 20.4/1.4/0.2/0.0 |

## Adjustment applied (params/standing_picture_frame_01.json)

- standing_picture_frame_01: cls painted wood, Lgain 9.0, Cgain 1.0, Dgain 1.0, smooth 0.8
- standing_picture_frame_01_glass: cls glass
- standing_picture_frame_01_artwork: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/standing_picture_frame_01.jpg
