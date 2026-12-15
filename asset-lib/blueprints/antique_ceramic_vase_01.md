# antique_ceramic_vase_01 (`antique_ceramic_vase_01`)  status: **ok**

- Source: https://polyhaven.com/a/antique_ceramic_vase_01 (CC0 1.0, by ?); fetch: `phfetch.py model antique_ceramic_vase_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **vase** (T029 census class); default material class `plastic`
- Use: `alib.place("antique_ceramic_vase_01", loc=(x,y,0), rot=deg)` or `alib.place_class("vase", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| antique_ceramic_vase_01 | plastic | 70/35/2.0 | 67.8/10.6/6.0/-14.0 | 72.2/9.4/1.4/-21.8 |

## Adjustment applied (params/antique_ceramic_vase_01.json)

- antique_ceramic_vase_01: cls plastic, Lgain 0.912, Cgain 1.132, Dgain 0.774, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/antique_ceramic_vase_01.jpg
