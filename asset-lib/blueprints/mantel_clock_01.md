# Mantel Clock 01 (`mantel_clock_01`)  status: **ok**

- Source: https://polyhaven.com/a/mantel_clock_01 (CC0 1.0, by Yann Kervran, Rico Cilliers); fetch: `phfetch.py model mantel_clock_01 1k`
- Size (mm): [483.6633503437042, 250.80496072769165, 160.9499454498291]; polycount 29742
- Rick parallel: **clock** (T029 census class); default material class `painted wood`; overrides {'mantel_clock_01_glass': 'glass'}
- Use: `alib.place("mantel_clock_01", loc=(x,y,0), rot=deg)` or `alib.place_class("clock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| mantel_clock_01 | painted wood | 56/40/1.7 | 25.5/7.2/4.9/38.7 | 39.6/14.1/4.2/42.0 |

## Adjustment applied (params/mantel_clock_01.json)

- mantel_clock_01: cls painted wood, Lgain 3.683, Cgain 1.447, Dgain 0.3, smooth 0.8
- mantel_clock_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/mantel_clock_01.jpg
