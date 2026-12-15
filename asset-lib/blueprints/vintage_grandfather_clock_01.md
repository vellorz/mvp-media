# Vintage Grandfather Clock 01 (`vintage_grandfather_clock_01`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_grandfather_clock_01 (CC0 1.0, by Yann Kervran, James Ray Cock); fetch: `phfetch.py model vintage_grandfather_clock_01 1k`
- Size (mm): [996.6365396976471, 795.2136099338531, 2190.5919313430786]; polycount 12604
- Rick parallel: **clock** (T029 census class); default material class `painted wood`; overrides {'vintage_grandfather_clock_01_glass': 'glass'}
- Use: `alib.place("vintage_grandfather_clock_01", loc=(x,y,0), rot=deg)` or `alib.place_class("clock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_grandfather_clock_01 | painted wood | 56/40/1.7 | 29.0/16.3/2.1/49.8 | 53.7/42.8/2.1/52.6 |
| vintage_grandfather_clock_01_glass | glass | - | 20.8/3.2/0.4/-90.0 | 36.5/1.0/0.3/-90.0 |

## Adjustment applied (params/vintage_grandfather_clock_01.json)

- vintage_grandfather_clock_01: cls painted wood, Lgain 4.975, Cgain 1.786, Dgain 0.579, smooth 0.8
- vintage_grandfather_clock_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_grandfather_clock_01.jpg
