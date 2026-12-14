# Wooden Lantern 01 (`wooden_lantern_01`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_lantern_01 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model wooden_lantern_01 1k`
- Size (mm): [221.04809433221817, 234.72441732883453, 530.1365610212088]; polycount 8321
- Rick parallel: **lantern** (T029 census class); default material class `raw wood`; overrides {'wooden_lantern_01_glass': 'glass'}
- Use: `alib.place("wooden_lantern_01", loc=(x,y,0), rot=deg)` or `alib.place_class("lantern", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [148, 398, 190, 420]: lantern, painted metal, dark red, wear light, grain none, gloss yes
- r23_028.jpg box [550, 905, 590, 955]: lantern, glass, glowing yellow, wear none, grain none, gloss yes
- r23_044.jpg box [650, 215, 695, 260]: lantern, painted metal, red, wear light, grain none, gloss yes
- r23_045.jpg box [662, 155, 686, 200]: lantern, glass, white, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_lantern_01 | raw wood | 56/34/6.5 | 42.4/22.5/3.1/63.4 | 55.7/34.2/2.7/73.1 |
| wooden_lantern_01_glass | glass | - | 12.2/2.0/0.9/90.0 | 12.2/2.0/0.9/90.0 |

## Adjustment applied (params/wooden_lantern_01.json)

- wooden_lantern_01: cls raw wood, Lgain 1.875, Cgain 1.417, Dgain 1.0, smooth 0.6, hue 9.361
- wooden_lantern_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_lantern_01.jpg
