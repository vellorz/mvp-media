# pot_enamel_01 (`pot_enamel_01`)  status: **ok**

- Source: https://polyhaven.com/a/pot_enamel_01 (CC0 1.0, by ?); fetch: `phfetch.py model pot_enamel_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **pot** (T029 census class); default material class `painted metal`
- Use: `alib.place("pot_enamel_01", loc=(x,y,0), rot=deg)` or `alib.place_class("pot", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_030.jpg box [120, 630, 220, 690]: pan, painted metal, speckled blue-grey, wear light, grain fine, gloss yes
- r23_031.jpg box [300, 760, 500, 860]: pan, painted metal, blue-grey, wear light, grain fine, gloss yes
- r23_005.jpg box [95, 725, 140, 770]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes
- r23_008.jpg box [20, 800, 80, 870]: kettle, painted metal, grey-blue enamel, wear light, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| pot_enamel_01 | painted metal | 45/25/2.5 | 22.7/10.8/1.5/36.9 | 31.0/8.1/1.4/35.5 |

## Adjustment applied (params/pot_enamel_01.json)

- pot_enamel_01: cls painted metal, Lgain 2.503, Cgain 0.614, Dgain 1.5, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/pot_enamel_01.jpg
