# Lantern_01 (`Lantern_01`)  status: **ok**

- Source: https://polyhaven.com/a/Lantern_01 (CC0 1.0, by ?); fetch: `phfetch.py model Lantern_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **lantern** (T029 census class); default material class `bare metal`; overrides {'Lantern_01_glass': 'glass'}
- Use: `alib.place("Lantern_01", loc=(x,y,0), rot=deg)` or `alib.place_class("lantern", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [148, 398, 190, 420]: lantern, painted metal, dark red, wear light, grain none, gloss yes
- r23_028.jpg box [550, 905, 590, 955]: lantern, glass, glowing yellow, wear none, grain none, gloss yes
- r23_044.jpg box [650, 215, 695, 260]: lantern, painted metal, red, wear light, grain none, gloss yes
- r23_045.jpg box [662, 155, 686, 200]: lantern, glass, white, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| Lantern_01_brass | bare metal | 47/10/2.0 | 15.3/6.1/3.6/59.0 | 24.7/6.3/4.3/59.0 |
| Lantern_01_glass | glass | - | 14.1/5.0/1.5/-90.0 | 31.8/3.0/1.1/-90.0 |

## Adjustment applied (params/Lantern_01.json)

- Lantern_01_brass: cls bare metal, Lgain 2.669, Cgain 1.0, Dgain 0.642, smooth 0
- Lantern_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/Lantern_01.jpg
