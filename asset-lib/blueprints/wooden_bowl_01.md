# wooden_bowl_01 (`wooden_bowl_01`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_bowl_01 (CC0 1.0, by ?); fetch: `phfetch.py model wooden_bowl_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **dishes** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_bowl_01", loc=(x,y,0), rot=deg)` or `alib.place_class("dishes", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_bowl_01 | raw wood | 56/34/6.5 | 47.8/18.4/4.8/60.6 | 56.1/34.8/3.8/72.6 |

## Adjustment applied (params/wooden_bowl_01.json)

- wooden_bowl_01: cls raw wood, Lgain 1.49, Cgain 1.61, Dgain 1.0, smooth 0.6, hue 8.437

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_bowl_01.jpg
