# rollershutter_door (`rollershutter_door`)  status: **ok**

- Source: https://polyhaven.com/a/rollershutter_door (CC0 1.0, by ?); fetch: `phfetch.py model rollershutter_door 1k`
- Size (mm): None; polycount None
- Rick parallel: **door** (T029 census class); default material class `painted metal`; overrides {'rollershutter_door_graffiti': 'trim'}
- Use: `alib.place("rollershutter_door", loc=(x,y,0), rot=deg)` or `alib.place_class("door", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| rollershutter_door | painted metal | 45/25/2.5 | 78.8/3.6/18.0/-33.7 | 65.5/2.8/3.8/-26.6 |
| rollershutter_door_graffiti | trim | - | 69.0/4.1/22.7/-26.6 | 63.1/3.6/12.6/0.0 |

## Adjustment applied (params/rollershutter_door.json)

- rollershutter_door: cls painted metal, Lgain 0.905, Cgain 1.116, Dgain 0.318, smooth 0.6
- rollershutter_door_graffiti: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/rollershutter_door.jpg
