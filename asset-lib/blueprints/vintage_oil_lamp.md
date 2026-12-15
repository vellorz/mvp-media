# Vintage Oil Lamp (`vintage_oil_lamp`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_oil_lamp (CC0 1.0, by Monsta3D); fetch: `phfetch.py model vintage_oil_lamp 1k`
- Size (mm): [219.9999988079071, 219.9999913573265, 801.6371909276536]; polycount 7208
- Rick parallel: **lantern** (T029 census class); default material class `bare metal`; overrides {'vintage_oil_lamp_glass': 'glass', 'vintage_oil_lamp_flame': 'glass'}
- Use: `alib.place("vintage_oil_lamp", loc=(x,y,0), rot=deg)` or `alib.place_class("lantern", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [148, 398, 190, 420]: lantern, painted metal, dark red, wear light, grain none, gloss yes
- r23_028.jpg box [550, 905, 590, 955]: lantern, glass, glowing yellow, wear none, grain none, gloss yes
- r23_044.jpg box [650, 215, 695, 260]: lantern, painted metal, red, wear light, grain none, gloss yes
- r23_045.jpg box [662, 155, 686, 200]: lantern, glass, white, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_oil_lamp | bare metal | 47/10/2.0 | 37.6/13.4/8.0/76.0 | 47.1/11.4/7.2/78.7 |
| vintage_oil_lamp_glass | glass | - | 11.4/3.6/5.7/-90.0 | 11.0/2.2/6.2/0.0 |

## Adjustment applied (params/vintage_oil_lamp.json)

- vintage_oil_lamp: cls bare metal, Lgain 1.595, Cgain 0.663, Dgain 0.3, smooth 0
- vintage_oil_lamp_glass: cls glass
- vintage_oil_lamp_flame: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_oil_lamp.jpg
