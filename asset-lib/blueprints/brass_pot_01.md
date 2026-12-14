# Brass Pot 01 (`brass_pot_01`)  status: **ok**

- Source: https://polyhaven.com/a/brass_pot_01 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model brass_pot_01 1k`
- Size (mm): [301.94565653800964, 301.69259011745453, 290.94765486661345]; polycount 3760
- Rick parallel: **pot** (T029 census class); default material class `bare metal`
- Use: `alib.place("brass_pot_01", loc=(x,y,0), rot=deg)` or `alib.place_class("pot", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [120, 630, 220, 690]: pan, painted metal, speckled blue-grey, wear light, grain fine, gloss yes
- r23_031.jpg box [300, 760, 500, 860]: pan, painted metal, blue-grey, wear light, grain fine, gloss yes
- r23_005.jpg box [95, 725, 140, 770]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes
- r23_008.jpg box [20, 800, 80, 870]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| brass_pot_01 | bare metal | 47/10/2.0 | 43.5/19.9/2.6/69.8 | 47.1/22.8/2.2/69.1 |

## Adjustment applied (params/brass_pot_01.json)

- brass_pot_01: cls bare metal, Lgain 1.156, Cgain 0.4, Dgain 0.581, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/brass_pot_01.jpg
