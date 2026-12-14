# modular_wooden_pier (`modular_wooden_pier`)  status: **near**

- Source: https://polyhaven.com/a/modular_wooden_pier (CC0 1.0, by ?); fetch: `phfetch.py model modular_wooden_pier 1k`
- Size (mm): None; polycount None
- Rick parallel: **pier** (T029 census class); default material class `raw wood`; overrides {'modular_wooden_pier_poles.001': 'tree trunk'}
- Use: `alib.place("modular_wooden_pier", loc=(x,y,0), rot=deg)` or `alib.place_class("pier", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| modular_wooden_pier_planks | raw wood | 56/34/6.5 | 31.0/2.8/4.8/63.4 | 56.5/16.1/10.7/75.1 |
| modular_wooden_pier_poles.001 | tree trunk | 55/18/12.9 | 21.2/3.6/5.5/90.0 | 22.4/4.5/5.6/90.0 |

## Adjustment applied (params/modular_wooden_pier.json)

- modular_wooden_pier_planks: cls raw wood, Lgain 4.358, Cgain 2.6, Dgain 0.463, smooth 0.6, hue 1.252
- modular_wooden_pier_poles.001: cls tree trunk, Lgain 5.0, Cgain 2.6, Dgain 1.3, smooth 0.3, hue -40

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/modular_wooden_pier.jpg
