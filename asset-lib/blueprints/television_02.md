# Television 02 (`television_02`)  status: **ok**

- Source: https://polyhaven.com/a/television_02 (CC0 1.0, by Benny Weimer); fetch: `phfetch.py model television_02 1k`
- Size (mm): [399.74847435951233, 350.19391775131226, 411.41476929375244]; polycount 2310
- Rick parallel: **monitor** (T029 census class); default material class `plastic`
- Use: `alib.place("television_02", loc=(x,y,0), rot=deg)` or `alib.place_class("monitor", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| television_02 | plastic | 70/35/2.0 | 25.9/1.4/4.2/90.0 | 40.0/2.2/2.7/90.0 |

## Adjustment applied (params/television_02.json)

- television_02: cls plastic, Lgain 2.582, Cgain 0.951, Dgain 0.683, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/television_02.jpg
