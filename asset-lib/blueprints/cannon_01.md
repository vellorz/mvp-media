# Cannon 01 (`cannon_01`)  status: **ok**

- Source: https://polyhaven.com/a/cannon_01 (CC0 1.0, by Yann Kervran, James Ray Cock); fetch: `phfetch.py model cannon_01 1k`
- Size (mm): [1233.32679271698, 2302.3523092269897, 786.8735939264297]; polycount 41444
- Rick parallel: **cannon** (T029 census class); default material class `painted metal`
- Use: `alib.place("cannon_01", loc=(x,y,0), rot=deg)` or `alib.place_class("cannon", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| cannon_01 | painted metal | 45/25/2.5 | 17.6/4.2/5.1/45.0 | 30.2/11.0/4.8/50.2 |

## Adjustment applied (params/cannon_01.json)

- cannon_01: cls painted metal, Lgain 2.61, Cgain 2.4, Dgain 0.753, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/cannon_01.jpg
