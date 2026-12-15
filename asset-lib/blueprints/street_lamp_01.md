# Street Lamp 01 (`street_lamp_01`)  status: **near**

- Source: https://polyhaven.com/a/street_lamp_01 (CC0 1.0, by Josh Dean); fetch: `phfetch.py model street_lamp_01 1k`
- Size (mm): [704.3362259864807, 386.49316132068634, 3870.5554008483887]; polycount 30610
- Rick parallel: **lamp post** (T029 census class); default material class `painted metal`; overrides {'street_lamp_01_glass': 'glass', 'street_lamp_01_bulb': 'glass'}
- Use: `alib.place("street_lamp_01", loc=(x,y,0), rot=deg)` or `alib.place_class("lamp post", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r24_039.jpg box [480, 600, 540, 630]: light bar, plastic, red, wear none, grain none, gloss yes
- r22_003.jpg box [578, 800, 598, 940]: post, painted wood, red, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| street_lamp_01 | painted metal | 45/25/2.5 | 11.0/2.2/4.7/-90.0 | 25.9/3.2/17.0/-90.0 |
| street_lamp_01_glass | glass | - | 18.0/2.0/0.1/90.0 | 23.1/1.4/0.3/135.0 |

## Adjustment applied (params/street_lamp_01.json)

- street_lamp_01: cls painted metal, Lgain 5.0, Cgain 2.6, Dgain 0.3, smooth 0.6
- street_lamp_01_glass: cls glass
- street_lamp_01_bulb: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/street_lamp_01.jpg
