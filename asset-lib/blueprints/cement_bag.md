# Cement Bag (`cement_bag`)  status: **ok**

- Source: https://polyhaven.com/a/cement_bag (CC0 1.0, by PierreB3D); fetch: `phfetch.py model cement_bag 1k`
- Size (mm): [462.4738246202469, 699.5841264724731, 179.9098700284958]; polycount 844
- Rick parallel: **sack** (T029 census class); default material class `fabric`
- Use: `alib.place("cement_bag", loc=(x,y,0), rot=deg)` or `alib.place_class("sack", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| cement_bag | fabric | 48/54/2.0 | 65.9/47.9/3.5/27.6 | 50.2/51.6/1.9/30.0 |

## Adjustment applied (params/cement_bag.json)

- cement_bag: cls fabric, Lgain 0.417, Cgain 1.076, Dgain 0.621, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/cement_bag.jpg
