# Wooden Ladder (`wooden_ladder`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_ladder (CC0 1.0, by Miroslav Turura); fetch: `phfetch.py model wooden_ladder 1k`
- Size (mm): [959.1718018054962, 500.0000149011612, 1334.923267364502]; polycount 8492
- Rick parallel: **ladder** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_ladder", loc=(x,y,0), rot=deg)` or `alib.place_class("ladder", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_ladder | raw wood | 56/34/6.5 | 36.5/11.2/4.1/63.4 | 55.7/32.3/4.7/73.8 |

## Adjustment applied (params/wooden_ladder.json)

- wooden_ladder: cls raw wood, Lgain 2.628, Cgain 2.4, Dgain 1.0, smooth 0.6, hue 7.045

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_ladder.jpg
