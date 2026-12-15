# Large Iron Gate (`large_iron_gate`)  status: **ok**

- Source: https://polyhaven.com/a/large_iron_gate (CC0 1.0, by Josh Dean); fetch: `phfetch.py model large_iron_gate 1k`
- Size (mm): [2950.09183883667, 97.33648598194122, 2928.6537868902087]; polycount 38140
- Rick parallel: **gate** (T029 census class); default material class `painted metal`
- Use: `alib.place("large_iron_gate", loc=(x,y,0), rot=deg)` or `alib.place_class("gate", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| large_iron_gate | painted metal | 45/25/2.5 | 20.0/1.4/5.1/0.0 | 27.5/2.2/6.2/45.0 |

## Adjustment applied (params/large_iron_gate.json)

- large_iron_gate: cls painted metal, Lgain 4.83, Cgain 2.6, Dgain 0.497, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/large_iron_gate.jpg
