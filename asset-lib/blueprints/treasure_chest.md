# Treasure Chest (`treasure_chest`)  status: **ok**

- Source: https://polyhaven.com/a/treasure_chest (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model treasure_chest 1k`
- Size (mm): [959.0365290641785, 522.853434085846, 618.9745217561722]; polycount 103330
- Rick parallel: **chest** (T029 census class); default material class `raw wood`
- Use: `alib.place("treasure_chest", loc=(x,y,0), rot=deg)` or `alib.place_class("chest", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_044.jpg box [245, 845, 410, 862]: chest, leather, tan brown, wear light, grain fine, gloss no
- r23_045.jpg box [250, 790, 430, 840]: chest, leather, tan, wear light, grain fine, gloss no
- r23_047.jpg box [480, 870, 700, 925]: chest, leather, red-brown, wear light, grain fine, gloss no
- r23_048.jpg box [470, 955, 700, 1015]: chest, leather, red-brown, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| treasure_chest | raw wood | 56/34/6.5 | 37.6/16.3/3.7/47.5 | 56.1/34.5/3.7/73.1 |

## Adjustment applied (params/treasure_chest.json)

- treasure_chest: cls raw wood, Lgain 2.293, Cgain 1.821, Dgain 1.0, smooth 0.6, hue 22.117

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/treasure_chest.jpg
