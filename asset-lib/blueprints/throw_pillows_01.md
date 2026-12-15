# throw_pillows_01 (`throw_pillows_01`)  status: **ok**

- Source: https://polyhaven.com/a/throw_pillows_01 (CC0 1.0, by ?); fetch: `phfetch.py model throw_pillows_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **cushion** (T029 census class); default material class `fabric`
- Use: `alib.place("throw_pillows_01", loc=(x,y,0), rot=deg)` or `alib.place_class("cushion", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_038.jpg box [70, 790, 180, 835]: cushion, plastic, rainbow striped, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| throw_pillows_01 | fabric | 48/54/2.0 | 45.5/48.1/11.8/52.0 | 48.2/50.3/10.1/50.7 |

## Adjustment applied (params/throw_pillows_01.json)

- throw_pillows_01: cls fabric, Lgain 1.158, Cgain 1.158, Dgain 0.3, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/throw_pillows_01.jpg
