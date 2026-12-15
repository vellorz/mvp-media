# Planter Pot Clay (`planter_pot_clay`)  status: **ok**

- Source: https://polyhaven.com/a/planter_pot_clay (CC0 1.0, by Amal Kumar); fetch: `phfetch.py model planter_pot_clay 1k`
- Size (mm): [265.9967243671417, 263.4630501270294, 221.87034250237048]; polycount 3080
- Rick parallel: **pot** (T029 census class); default material class `plastic`
- Use: `alib.place("planter_pot_clay", loc=(x,y,0), rot=deg)` or `alib.place_class("pot", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [120, 630, 220, 690]: pan, painted metal, speckled blue-grey, wear light, grain fine, gloss yes
- r23_031.jpg box [300, 760, 500, 860]: pan, painted metal, blue-grey, wear light, grain fine, gloss yes
- r23_005.jpg box [95, 725, 140, 770]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes
- r23_008.jpg box [20, 800, 80, 870]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| planter_pot_clay | plastic | 70/35/2.0 | 43.9/22.7/2.8/46.8 | 49.4/30.6/1.1/47.6 |

## Adjustment applied (params/planter_pot_clay.json)

- planter_pot_clay: cls plastic, Lgain 1.311, Cgain 1.366, Dgain 1.106, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/planter_pot_clay.jpg
