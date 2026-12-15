# Metal Tool Chest (`metal_tool_chest`)  status: **ok**

- Source: https://polyhaven.com/a/metal_tool_chest (CC0 1.0, by Yann Kervran, John Hutcheson); fetch: `phfetch.py model metal_tool_chest 1k`
- Size (mm): [685.3884160518646, 407.15324878692627, 651.8355906009674]; polycount 14576
- Rick parallel: **chest** (T029 census class); default material class `painted metal`
- Use: `alib.place("metal_tool_chest", loc=(x,y,0), rot=deg)` or `alib.place_class("chest", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_044.jpg box [245, 845, 410, 862]: chest, leather, tan brown, wear light, grain fine, gloss no
- r23_045.jpg box [250, 790, 430, 840]: chest, leather, tan, wear light, grain fine, gloss no
- r23_047.jpg box [480, 870, 700, 925]: chest, leather, red-brown, wear light, grain fine, gloss no
- r23_048.jpg box [470, 955, 700, 1015]: chest, leather, red-brown, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| metal_tool_chest | painted metal | 45/25/2.5 | 41.6/40.7/4.9/27.8 | 55.3/40.2/5.4/28.5 |

## Adjustment applied (params/metal_tool_chest.json)

- metal_tool_chest: cls painted metal, Lgain 1.964, Cgain 0.901, Dgain 0.3, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/metal_tool_chest.jpg
