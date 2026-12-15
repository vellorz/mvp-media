# ceramic_vase_03 (`ceramic_vase_03`)  status: **ok**

- Source: https://polyhaven.com/a/ceramic_vase_03 (CC0 1.0, by ?); fetch: `phfetch.py model ceramic_vase_03 1k`
- Size (mm): None; polycount None
- Rick parallel: **vase** (T029 census class); default material class `plastic`
- Use: `alib.place("ceramic_vase_03", loc=(x,y,0), rot=deg)` or `alib.place_class("vase", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ceramic_vase_03 | plastic | 70/35/2.0 | 92.2/3.6/2.1/45.0 | 91.8/3.6/0.7/33.7 |

## Adjustment applied (params/ceramic_vase_03.json)

- ceramic_vase_03: cls plastic, Lgain 1.011, Cgain 1.001, Dgain 1.434, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ceramic_vase_03.jpg
