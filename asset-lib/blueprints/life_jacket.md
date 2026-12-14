# life_jacket (`life_jacket`)  status: **ok**

- Source: https://polyhaven.com/a/life_jacket (CC0 1.0, by ?); fetch: `phfetch.py model life_jacket 1k`
- Size (mm): None; polycount None
- Rick parallel: **harbour prop** (T029 census class); default material class `fabric`
- Use: `alib.place("life_jacket", loc=(x,y,0), rot=deg)` or `alib.place_class("harbour prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| life_jacket | fabric | 48/54/2.0 | 64.3/56.4/1.2/38.5 | 48.6/53.6/1.2/38.2 |

## Adjustment applied (params/life_jacket.json)

- life_jacket: cls fabric, Lgain 0.527, Cgain 0.952, Dgain 1.5, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/life_jacket.jpg
