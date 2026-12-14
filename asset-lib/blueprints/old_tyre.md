# Old Tyre (`old_tyre`)  status: **ok**

- Source: https://polyhaven.com/a/old_tyre (CC0 1.0, by MP); fetch: `phfetch.py model old_tyre 1k`
- Size (mm): [600.0000238418579, 164.99999910593033, 600.0000238418579]; polycount 2880
- Rick parallel: **tire** (T029 census class); default material class `rubber`
- Use: `alib.place("old_tyre", loc=(x,y,0), rot=deg)` or `alib.place_class("tire", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r24_012.jpg box [405, 780, 440, 870]: tire, other, dark grey rubber, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| old_tyre | rubber | 22/3/1.5 | 17.6/1.0/1.9/0.0 | 19.6/1.4/1.7/90.0 |

## Adjustment applied (params/old_tyre.json)

- old_tyre: cls rubber, Lgain 1.651, Cgain 1.837, Dgain 0.879, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/old_tyre.jpg
