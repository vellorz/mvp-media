# wall_clock (`wall_clock`)  status: **ok**

- Source: https://polyhaven.com/a/wall_clock (CC0 1.0, by ?); fetch: `phfetch.py model wall_clock 1k`
- Size (mm): None; polycount None
- Rick parallel: **clock** (T029 census class); default material class `painted wood`; overrides {'wall_clock_glass': 'glass'}
- Use: `alib.place("wall_clock", loc=(x,y,0), rot=deg)` or `alib.place_class("clock", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wall_clock | painted wood | 56/40/1.7 | 52.9/11.0/7.6/-100.3 | 53.7/11.2/4.5/-100.3 |

## Adjustment applied (params/wall_clock.json)

- wall_clock: cls painted wood, Lgain 1.076, Cgain 0.995, Dgain 0.399, smooth 0.8
- wall_clock_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wall_clock.jpg
