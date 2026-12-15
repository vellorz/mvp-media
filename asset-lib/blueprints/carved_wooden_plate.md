# carved_wooden_plate (`carved_wooden_plate`)  status: **ok**

- Source: https://polyhaven.com/a/carved_wooden_plate (CC0 1.0, by ?); fetch: `phfetch.py model carved_wooden_plate 1k`
- Size (mm): None; polycount None
- Rick parallel: **dishes** (T029 census class); default material class `raw wood`
- Use: `alib.place("carved_wooden_plate", loc=(x,y,0), rot=deg)` or `alib.place_class("dishes", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| carved_wooden_plate | raw wood | 56/34/6.5 | 60.0/10.3/3.5/60.9 | 56.9/32.9/2.9/72.1 |

## Adjustment applied (params/carved_wooden_plate.json)

- carved_wooden_plate: cls raw wood, Lgain 0.871, Cgain 2.776, Dgain 1.0, smooth 0.6, hue 6.473

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/carved_wooden_plate.jpg
