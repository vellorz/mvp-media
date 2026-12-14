# Wooden Candlestick (`wooden_candlestick`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_candlestick (CC0 1.0, by Josh Dean); fetch: `phfetch.py model wooden_candlestick 1k`
- Size (mm): [98.3029305934906, 99.87897053360939, 219.74407136440277]; polycount 3328
- Rick parallel: **candle** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_candlestick", loc=(x,y,0), rot=deg)` or `alib.place_class("candle", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_candlestick | raw wood | 56/34/6.5 | 40.0/13.9/3.1/54.0 | 56.1/34.5/3.0/71.6 |

## Adjustment applied (params/wooden_candlestick.json)

- wooden_candlestick: cls raw wood, Lgain 2.185, Cgain 2.096, Dgain 1.0, smooth 0.6, hue 15.57

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_candlestick.jpg
