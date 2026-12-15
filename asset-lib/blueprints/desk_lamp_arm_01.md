# desk_lamp_arm_01 (`desk_lamp_arm_01`)  status: **ok**

- Source: https://polyhaven.com/a/desk_lamp_arm_01 (CC0 1.0, by ?); fetch: `phfetch.py model desk_lamp_arm_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **lamp** (T029 census class); default material class `painted metal`; overrides {'desk_lamp_arm_01_light': 'glass'}
- Use: `alib.place("desk_lamp_arm_01", loc=(x,y,0), rot=deg)` or `alib.place_class("lamp", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| desk_lamp_arm_01 | painted metal | 45/25/2.5 | 54.9/63.6/3.4/45.0 | 56.1/43.9/2.3/48.7 |

## Adjustment applied (params/desk_lamp_arm_01.json)

- desk_lamp_arm_01: cls painted metal, Lgain 0.964, Cgain 0.612, Dgain 0.543, smooth 0.6
- desk_lamp_arm_01_light: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/desk_lamp_arm_01.jpg
