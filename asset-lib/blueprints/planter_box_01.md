# planter_box_01 (`planter_box_01`)  status: **ok**

- Source: https://polyhaven.com/a/planter_box_01 (CC0 1.0, by ?); fetch: `phfetch.py model planter_box_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **planter** (T029 census class); default material class `raw wood`
- Use: `alib.place("planter_box_01", loc=(x,y,0), rot=deg)` or `alib.place_class("planter", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| planter_box_01 | raw wood | 56/34/6.5 | 39.2/12.6/3.6/71.6 | 56.1/33.2/2.8/72.6 |

## Adjustment applied (params/planter_box_01.json)

- planter_box_01: cls raw wood, Lgain 2.199, Cgain 2.342, Dgain 1.0, smooth 0.6, hue 1.003

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/planter_box_01.jpg
