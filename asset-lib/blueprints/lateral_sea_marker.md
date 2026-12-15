# lateral_sea_marker (`lateral_sea_marker`)  status: **ok**

- Source: https://polyhaven.com/a/lateral_sea_marker (CC0 1.0, by ?); fetch: `phfetch.py model lateral_sea_marker 1k`
- Size (mm): None; polycount None
- Rick parallel: **harbour prop** (T029 census class); default material class `painted metal`
- Use: `alib.place("lateral_sea_marker", loc=(x,y,0), rot=deg)` or `alib.place_class("harbour prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| lateral_sea_marker | painted metal | 45/25/2.5 | 51.8/58.0/3.0/35.9 | 55.7/41.2/2.8/37.1 |

## Adjustment applied (params/lateral_sea_marker.json)

- lateral_sea_marker: cls painted metal, Lgain 1.24, Cgain 0.688, Dgain 0.492, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/lateral_sea_marker.jpg
