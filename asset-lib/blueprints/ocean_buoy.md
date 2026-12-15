# Ocean Buoy (`ocean_buoy`)  status: **ok**

- Source: https://polyhaven.com/a/ocean_buoy (CC0 1.0, by Mateusz Sadek); fetch: `phfetch.py model ocean_buoy 1k`
- Size (mm): [1066.6102766990662, 952.1479606628418, 2656.234323978424]; polycount 12240
- Rick parallel: **harbour prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("ocean_buoy", loc=(x,y,0), rot=deg)` or `alib.place_class("harbour prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| buoy | painted metal | 45/25/2.5 | 47.8/48.3/4.4/31.4 | 56.1/37.7/3.0/32.0 |

## Adjustment applied (params/ocean_buoy.json)

- buoy: cls painted metal, Lgain 1.173, Cgain 0.74, Dgain 0.3, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ocean_buoy.jpg
