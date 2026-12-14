# Large Castle Door (`large_castle_door`)  status: **ok**

- Source: https://polyhaven.com/a/large_castle_door (CC0 1.0, by Tina); fetch: `phfetch.py model large_castle_door 1k`
- Size (mm): [2012.115716934204, 338.9068990945816, 2964.752435684204]; polycount 12640
- Rick parallel: **door** (T029 census class); default material class `raw wood`
- Use: `alib.place("large_castle_door", loc=(x,y,0), rot=deg)` or `alib.place_class("door", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| large_castle_door | raw wood | 56/34/6.5 | 29.4/8.6/3.8/54.5 | 49.8/26.6/5.0/72.3 |

## Adjustment applied (params/large_castle_door.json)

- large_castle_door: cls raw wood, Lgain 3.5, Cgain 2.4, Dgain 1.0, smooth 0.6, hue 13.438

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/large_castle_door.jpg
