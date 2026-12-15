# Vintage Telephone Wall Clock (`vintage_telephone_wall_clock`)  status: **near**

- Source: https://polyhaven.com/a/vintage_telephone_wall_clock (CC0 1.0, by Adrian C); fetch: `phfetch.py model vintage_telephone_wall_clock 1k`
- Size (mm): [342.80551970005035, 192.5630047917366, 501.2321323156357]; polycount 15864
- Rick parallel: **phone** (T029 census class); default material class `painted wood`; overrides {'vintage_telephone_wall_clock_glass': 'glass'}
- Use: `alib.place("vintage_telephone_wall_clock", loc=(x,y,0), rot=deg)` or `alib.place_class("phone", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_034.jpg box [520, 855, 640, 895]: phone, plastic, black, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_telephone_wall_clock | painted wood | 56/40/1.7 | 35.3/36.4/2.9/38.4 | 34.9/38.0/1.6/37.5 |
| vintage_telephone_wall_clock_glass | glass | - | 20.4/1.0/0.1/90.0 | 25.5/1.4/0.3/135.0 |

## Adjustment applied (params/vintage_telephone_wall_clock.json)

- vintage_telephone_wall_clock: cls painted wood, Lgain 9.0, Cgain 1.562, Dgain 0.816, smooth 0.8
- vintage_telephone_wall_clock_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_telephone_wall_clock.jpg
