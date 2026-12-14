# picket_fence_2m (`picket_fence_2m`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT picket_fence_2m`
- Size (mm): None; polycount None
- Rick parallel: **fence** (T029 census class); default material class `raw wood`
- Use: `alib.place("picket_fence_2m", loc=(x,y,0), rot=deg)` or `alib.place_class("fence", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_038.jpg box [145, 665, 210, 712]: fence, painted wood, brown, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_wood | raw wood | 56/34/6.5 | - | 57.3/36.4/2.6/70.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/picket_fence_2m.jpg
