# Hanging Industrial Lamp (`hanging_industrial_lamp`)  status: **ok**

- Source: https://polyhaven.com/a/hanging_industrial_lamp (CC0 1.0, by Kuutti Siitonen); fetch: `phfetch.py model hanging_industrial_lamp 1k`
- Size (mm): [549.6065020561218, 549.606442451477, 1355.3501134738326]; polycount 9530
- Rick parallel: **lantern** (T029 census class); default material class `painted metal`; overrides {'hanging_industrial_lamp_glass': 'glass'}
- Use: `alib.place("hanging_industrial_lamp", loc=(x,y,0), rot=deg)` or `alib.place_class("lantern", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [148, 398, 190, 420]: lantern, painted metal, dark red, wear light, grain none, gloss yes
- r23_028.jpg box [550, 905, 590, 955]: lantern, glass, glowing yellow, wear none, grain none, gloss yes
- r23_044.jpg box [650, 215, 695, 260]: lantern, painted metal, red, wear light, grain none, gloss yes
- r23_045.jpg box [662, 155, 686, 200]: lantern, glass, white, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| hanging_industrial_lamp | painted metal | 45/25/2.5 | 61.6/13.4/3.2/116.6 | 51.8/12.1/1.8/114.4 |
| hanging_industrial_lamp_glass | glass | - | 38.0/2.0/10.3/90.0 | 25.9/1.4/11.0/0.0 |

## Adjustment applied (params/hanging_industrial_lamp.json)

- hanging_industrial_lamp: cls painted metal, Lgain 0.684, Cgain 0.935, Dgain 1.498, smooth 0.6
- hanging_industrial_lamp_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/hanging_industrial_lamp.jpg
