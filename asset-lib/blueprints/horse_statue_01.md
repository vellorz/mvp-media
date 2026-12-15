# Horse Statue 01 (`horse_statue_01`)  status: **near**

- Source: https://polyhaven.com/a/horse_statue_01 (CC0 1.0, by Rico Cilliers); fetch: `phfetch.py model horse_statue_01 1k`
- Size (mm): [163.80367428064346, 107.79086500406265, 219.97890953571186]; polycount 22388
- Rick parallel: **statue** (T029 census class); default material class `bare metal`; overrides {'horse_statue_01_base': 'stone'}
- Use: `alib.place("horse_statue_01", loc=(x,y,0), rot=deg)` or `alib.place_class("statue", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| horse_statue_01 | bare metal | 47/10/2.0 | 91.8/2.0/1.7/0.0 | 69.0/2.2/2.0/45.0 |
| horse_statue_01_base | stone | 55/15/5.0 | 36.1/28.4/2.3/53.5 | 38.4/37.6/1.9/51.6 |

## Adjustment applied (params/horse_statue_01.json)

- horse_statue_01: cls bare metal, Lgain 0.541, Cgain 1.324, Dgain 1.061, smooth 0
- horse_statue_01_base: cls stone, Lgain 5.0, Cgain 0.4, Dgain 1.5, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/horse_statue_01.jpg
