# Brass Candleholders (`brass_candleholders`)  status: **ok**

- Source: https://polyhaven.com/a/brass_candleholders (CC0 1.0, by Tina); fetch: `phfetch.py model brass_candleholders 1k`
- Size (mm): [1052.9398620128632, 364.6823465824127, 835.2597653865814]; polycount 41936
- Rick parallel: **candle** (T029 census class); default material class `bare metal`; overrides {'brass_candleholders_flame': 'glass', 'brass_candleholders_candles': 'paper'}
- Use: `alib.place("brass_candleholders", loc=(x,y,0), rot=deg)` or `alib.place_class("candle", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| brass_candleholders_02 | bare metal | 47/10/2.0 | 24.3/10.0/15.9/83.7 | 46.7/12.0/22.3/90.0 |
| brass_candleholders_03 | bare metal | 47/10/2.0 | 34.1/10.0/7.3/84.3 | 46.7/10.2/4.5/84.3 |

## Adjustment applied (params/brass_candleholders.json)

- brass_candleholders_02: cls bare metal, Lgain 3.071, Cgain 0.838, Dgain 0.3, smooth 0
- brass_candleholders_03: cls bare metal, Lgain 1.665, Cgain 0.963, Dgain 0.3, smooth 0
- brass_candleholders_flame: cls glass
- brass_candleholders_candles: cls paper

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/brass_candleholders.jpg
