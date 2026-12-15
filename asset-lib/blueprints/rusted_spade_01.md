# Rusted Spade 01 (`rusted_spade_01`)  status: **ok**

- Source: https://polyhaven.com/a/rusted_spade_01 (CC0 1.0, by Blemonade); fetch: `phfetch.py model rusted_spade_01 1k`
- Size (mm): [168.1148111820221, 45.56426405906677, 1100.9047627449036]; polycount 11436
- Rick parallel: **tool** (T029 census class); default material class `painted metal`
- Use: `alib.place("rusted_spade_01", loc=(x,y,0), rot=deg)` or `alib.place_class("tool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_014.jpg box [225, 1035, 285, 1052]: tool, plastic, yellow-green, wear none, grain none, gloss no
- r22_002.jpg box [230, 580, 300, 650]: tool, painted metal, black, wear none, grain none, gloss yes
- r23_031.jpg box [20, 575, 170, 660]: knife, raw wood, tan orange, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| rusted_spade_01 | painted metal | 45/25/2.5 | 26.7/1.4/2.9/45.0 | 36.5/2.2/3.6/63.4 |

## Adjustment applied (params/rusted_spade_01.json)

- rusted_spade_01: cls painted metal, Lgain 1.768, Cgain 2.4, Dgain 0.91, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rusted_spade_01.jpg
