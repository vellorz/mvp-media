# alarm_clock_01 (`alarm_clock_01`)  status: **ok**

- Source: https://polyhaven.com/a/alarm_clock_01 (CC0 1.0, by ?); fetch: `phfetch.py model alarm_clock_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **clock** (T029 census class); default material class `painted metal`; overrides {'alarm_clock_01_Glass': 'glass'}
- Use: `alib.place("alarm_clock_01", loc=(x,y,0), rot=deg)` or `alib.place_class("clock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| alarm_clock_01 | painted metal | 45/25/2.5 | 51.4/9.0/5.0/-90.0 | 54.1/8.1/4.5/-90.0 |
| alarm_clock_01_Glass | glass | - | 12.2/1.4/0.4/0.0 | 26.7/0.0/0.3/0.0 |

## Adjustment applied (params/alarm_clock_01.json)

- alarm_clock_01: cls painted metal, Lgain 1.026, Cgain 1.051, Dgain 0.467, smooth 0.6
- alarm_clock_01_Glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/alarm_clock_01.jpg
