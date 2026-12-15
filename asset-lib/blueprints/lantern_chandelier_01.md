# Lantern Chandelier 01 (`lantern_chandelier_01`)  status: **ok**

- Source: https://polyhaven.com/a/lantern_chandelier_01 (CC0 1.0, by Kirill Sannikov); fetch: `phfetch.py model lantern_chandelier_01 1k`
- Size (mm): [579.170286655426, 574.6368169784546, 877.587977796793]; polycount 5971
- Rick parallel: **lantern** (T029 census class); default material class `bare metal`; overrides {'lantern_chandelier_01_glass': 'glass', 'lantern_chandelier_01_lamp': 'glass'}
- Use: `alib.place("lantern_chandelier_01", loc=(x,y,0), rot=deg)` or `alib.place_class("lantern", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [148, 398, 190, 420]: lantern, painted metal, dark red, wear light, grain none, gloss yes
- r23_028.jpg box [550, 905, 590, 955]: lantern, glass, glowing yellow, wear none, grain none, gloss yes
- r23_044.jpg box [650, 215, 695, 260]: lantern, painted metal, red, wear light, grain none, gloss yes
- r23_045.jpg box [662, 155, 686, 200]: lantern, glass, white, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| lantern_chandelier_01 | bare metal | 47/10/2.0 | 21.6/8.9/2.7/54.5 | 28.6/8.5/4.3/54.5 |
| lantern_chandelier_01_glass | glass | - | 17.3/2.0/7.1/90.0 | 27.8/3.2/16.9/71.6 |
| lantern_chandelier_01_lamp | glass | - | 100.0/1.4/1.8/135.0 | 100.0/1.4/1.8/90.0 |

## Adjustment applied (params/lantern_chandelier_01.json)

- lantern_chandelier_01: cls bare metal, Lgain 2.221, Cgain 1.048, Dgain 0.704, smooth 0
- lantern_chandelier_01_glass: cls glass
- lantern_chandelier_01_lamp: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/lantern_chandelier_01.jpg
