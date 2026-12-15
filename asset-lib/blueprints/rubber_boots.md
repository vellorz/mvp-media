# rubber_boots (`rubber_boots`)  status: **ok**

- Source: https://polyhaven.com/a/rubber_boots (CC0 1.0, by ?); fetch: `phfetch.py model rubber_boots 1k`
- Size (mm): None; polycount None
- Rick parallel: **boots** (T029 census class); default material class `rubber`
- Use: `alib.place("rubber_boots", loc=(x,y,0), rot=deg)` or `alib.place_class("boots", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| rubber_boots | rubber | 22/3/1.5 | 20.4/13.0/3.9/166.0 | 23.9/5.1/1.7/168.7 |
| rubber_boots_dirty | rubber | 22/3/1.5 | 23.5/12.4/4.0/166.0 | 24.3/4.1/0.8/166.0 |

## Adjustment applied (params/rubber_boots.json)

- rubber_boots: cls rubber, Lgain 0.94, Cgain 0.4, Dgain 0.518, smooth 0
- rubber_boots_dirty: cls rubber, Lgain 0.721, Cgain 0.4, Dgain 0.816, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rubber_boots.jpg
