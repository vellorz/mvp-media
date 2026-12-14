# Boulder 01 (`boulder_01`)  status: **ok**

- Source: https://polyhaven.com/a/boulder_01 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model boulder_01 1k`
- Size (mm): [1272.6830840110779, 1830.7338953018188, 1003.8918256759644]; polycount 123976
- Rick parallel: **rock** (T029 census class); default material class `stone`
- Use: `alib.place("boulder_01", loc=(x,y,0), rot=deg)` or `alib.place_class("rock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r22_057.jpg box [322, 620, 342, 760]: rocket, raw wood, golden yellow, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| boulder_01 | stone | 55/15/5.0 | 34.9/8.9/4.2/63.4 | 49.4/11.4/5.3/68.2 |

## Adjustment applied (params/boulder_01.json)

- boulder_01: cls stone, Lgain 1.957, Cgain 1.121, Dgain 0.871, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/boulder_01.jpg
