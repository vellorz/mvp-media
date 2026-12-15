# wooden_cutting_board (`wooden_cutting_board`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_cutting_board (CC0 1.0, by ?); fetch: `phfetch.py model wooden_cutting_board 1k`
- Size (mm): None; polycount None
- Rick parallel: **dishes** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_cutting_board", loc=(x,y,0), rot=deg)` or `alib.place_class("dishes", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_cutting_board | raw wood | 56/34/6.5 | 49.0/26.6/6.9/63.4 | 57.3/33.6/6.7/72.6 |

## Adjustment applied (params/wooden_cutting_board.json)

- wooden_cutting_board: cls raw wood, Lgain 1.175, Cgain 1.201, Dgain 0.902, smooth 0.6, hue 8.0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_cutting_board.jpg
