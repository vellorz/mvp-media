# modular_street_seating (`modular_street_seating`)  status: **ok**

- Source: https://polyhaven.com/a/modular_street_seating (CC0 1.0, by ?); fetch: `phfetch.py model modular_street_seating 1k`
- Size (mm): None; polycount None
- Rick parallel: **bench** (T029 census class); default material class `raw wood`; overrides {'modular_street_seating_supports': 'painted metal', 'modular_street_seating_connectors': 'painted metal', 'modular_street_seating_armrests': 'painted metal'}
- Use: `alib.place("modular_street_seating", loc=(x,y,0), rot=deg)` or `alib.place_class("bench", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_004.jpg box [262, 698, 318, 716]: bench, raw wood, orange-brown, wear none, grain fine, gloss no
- r25_021.jpg box [300, 674, 360, 695]: bench, raw wood, tan, wear none, grain fine, gloss no
- r22_007.jpg box [380, 815, 450, 838]: bench, raw wood, tan, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| modular_street_seating_connectors | painted metal | 45/25/2.5 | 21.6/8.2/4.3/-90.0 | 27.8/11.0/6.2/-84.8 |
| modular_street_seating_timber | raw wood | 56/34/6.5 | 37.3/15.3/7.4/42.3 | 54.9/37.2/10.6/74.1 |

## Adjustment applied (params/modular_street_seating.json)

- modular_street_seating_connectors: cls painted metal, Lgain 2.754, Cgain 0.655, Dgain 0.581, smooth 0.6
- modular_street_seating_timber: cls raw wood, Lgain 2.646, Cgain 1.793, Dgain 0.737, smooth 0.6, hue 23.668
- modular_street_seating_supports: cls painted metal
- modular_street_seating_armrests: cls painted metal

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/modular_street_seating.jpg
