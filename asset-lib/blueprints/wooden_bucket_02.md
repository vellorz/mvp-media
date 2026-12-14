# Wooden Bucket 02 (`wooden_bucket_02`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_bucket_02 (CC0 1.0, by James Ray Cock); fetch: `phfetch.py model wooden_bucket_02 1k`
- Size (mm): [615.3266429901123, 616.3034439086914, 350.42548179626465]; polycount 7252
- Rick parallel: **washtub** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_bucket_02", loc=(x,y,0), rot=deg)` or `alib.place_class("washtub", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_028.jpg box [250, 885, 282, 920]: washtub, raw wood, golden, wear light, grain fine, gloss no
- r23_030.jpg box [270, 835, 450, 862]: washtub, painted metal, dark navy, wear none, grain none, gloss no
- r23_047.jpg box [100, 875, 155, 895]: washtub, raw wood, golden, wear light, grain fine, gloss no
- r23_048.jpg box [35, 955, 125, 985]: washtub, raw wood, golden, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_bucket_02 | raw wood | 56/34/6.5 | 30.6/18.9/2.5/53.7 | 52.9/36.1/3.6/72.1 |

## Adjustment applied (params/wooden_bucket_02.json)

- wooden_bucket_02: cls raw wood, Lgain 3.5, Cgain 1.511, Dgain 1.0, smooth 0.6, hue 16.555

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_bucket_02.jpg
