# wooden_bowl_02 (`wooden_bowl_02`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_bowl_02 (CC0 1.0, by ?); fetch: `phfetch.py model wooden_bowl_02 1k`
- Size (mm): None; polycount None
- Rick parallel: **dishes** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_bowl_02", loc=(x,y,0), rot=deg)` or `alib.place_class("dishes", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_bowl_02 | raw wood | 56/34/6.5 | 42.7/37.0/3.9/54.1 | 56.5/35.9/3.4/72.1 |

## Adjustment applied (params/wooden_bowl_02.json)

- wooden_bowl_02: cls raw wood, Lgain 1.748, Cgain 0.862, Dgain 1.0, smooth 0.6, hue 14.321

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_bowl_02.jpg
