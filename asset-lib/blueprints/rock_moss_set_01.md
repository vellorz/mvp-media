# rock_moss_set_01 (`rock_moss_set_01`)  status: **ok**

- Source: https://polyhaven.com/a/rock_moss_set_01 (CC0 1.0, by ?); fetch: `phfetch.py model rock_moss_set_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **rock** (T029 census class); default material class `stone`
- Use: `alib.place("rock_moss_set_01", loc=(x,y,0), rot=deg)` or `alib.place_class("rock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r22_057.jpg box [322, 620, 342, 760]: rocket, raw wood, golden yellow, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| rock_moss_set_01 | stone | 55/15/5.0 | 40.0/15.0/5.5/82.4 | 54.1/16.5/9.3/79.4 |

## Adjustment applied (params/rock_moss_set_01.json)

- rock_moss_set_01: cls stone, Lgain 2.062, Cgain 0.945, Dgain 0.617, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rock_moss_set_01.jpg
