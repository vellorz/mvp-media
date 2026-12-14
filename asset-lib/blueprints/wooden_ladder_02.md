# Wooden Ladder 02 (`wooden_ladder_02`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_ladder_02 (CC0 1.0, by JN_3DPRINTINGNERD); fetch: `phfetch.py model wooden_ladder_02 1k`
- Size (mm): [989.5061254501343, 618.1379556655884, 1722.179728676565]; polycount 6126
- Rick parallel: **ladder** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_ladder_02", loc=(x,y,0), rot=deg)` or `alib.place_class("ladder", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_ladder_02 | raw wood | 56/34/6.5 | 35.3/12.5/3.6/65.6 | 55.7/33.7/3.8/72.6 |

## Adjustment applied (params/wooden_ladder_02.json)

- wooden_ladder_02: cls raw wood, Lgain 2.624, Cgain 2.322, Dgain 1.0, smooth 0.6, hue 6.775

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_ladder_02.jpg
