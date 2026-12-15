# brass_vase_01 (`brass_vase_01`)  status: **near**

- Source: https://polyhaven.com/a/brass_vase_01 (CC0 1.0, by ?); fetch: `phfetch.py model brass_vase_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **vase** (T029 census class); default material class `bare metal`
- Use: `alib.place("brass_vase_01", loc=(x,y,0), rot=deg)` or `alib.place_class("vase", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| brass_vase_001 | bare metal | 47/10/2.0 | 45.9/14.9/4.7/98.1 | 47.1/20.6/3.1/92.9 |

## Adjustment applied (params/brass_vase_01.json)

- brass_vase_001: cls bare metal, Lgain 0.936, Cgain 0.4, Dgain 0.3, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/brass_vase_01.jpg
