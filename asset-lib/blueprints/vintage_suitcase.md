# Vintage Suitcase (`vintage_suitcase`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_suitcase (CC0 1.0, by Maximilian Schuster); fetch: `phfetch.py model vintage_suitcase 1k`
- Size (mm): [1608.1829071044922, 239.17551338672638, 567.9050989929237]; polycount 16474
- Rick parallel: **chest** (T029 census class); default material class `leather`
- Use: `alib.place("vintage_suitcase", loc=(x,y,0), rot=deg)` or `alib.place_class("chest", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_044.jpg box [245, 845, 410, 862]: chest, leather, tan brown, wear light, grain fine, gloss no
- r23_045.jpg box [250, 790, 430, 840]: chest, leather, tan, wear light, grain fine, gloss no
- r23_047.jpg box [480, 870, 700, 925]: chest, leather, red-brown, wear light, grain fine, gloss no
- r23_048.jpg box [470, 955, 700, 1015]: chest, leather, red-brown, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_suitcase_01 | leather | 47/46/0.6 | 27.8/9.2/2.3/108.4 | 40.0/12.4/1.3/104.0 |
| vintage_suitcase_02 | leather | 47/46/0.6 | 32.5/8.9/7.4/104.0 | 41.6/12.4/6.3/104.0 |

## Adjustment applied (params/vintage_suitcase.json)

- vintage_suitcase_01: cls leather, Lgain 2.29, Cgain 1.051, Dgain 0.3, smooth 0.7
- vintage_suitcase_02: cls leather, Lgain 1.784, Cgain 1.137, Dgain 0.3, smooth 0.7

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_suitcase.jpg
