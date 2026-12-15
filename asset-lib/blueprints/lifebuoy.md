# Lifebuoy (`lifebuoy`)  status: **ok**

- Source: https://polyhaven.com/a/lifebuoy (CC0 1.0, by Hank Kaamura); fetch: `phfetch.py model lifebuoy 1k`
- Size (mm): [783.1282019615173, 155.11851012706757, 841.1934077739716]; polycount 10728
- Rick parallel: **harbour prop** (T029 census class); default material class `plastic`
- Use: `alib.place("lifebuoy", loc=(x,y,0), rot=deg)` or `alib.place_class("harbour prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| lifebuoy | plastic | 70/35/2.0 | 43.5/42.9/7.0/24.8 | 50.6/44.7/2.5/26.6 |

## Adjustment applied (params/lifebuoy.json)

- lifebuoy: cls plastic, Lgain 1.253, Cgain 0.972, Dgain 0.584, smooth 0.8

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/lifebuoy.jpg
