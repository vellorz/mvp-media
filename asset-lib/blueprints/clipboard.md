# clipboard (`clipboard`)  status: **ok**

- Source: https://polyhaven.com/a/clipboard (CC0 1.0, by ?); fetch: `phfetch.py model clipboard 1k`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `raw wood`
- Use: `alib.place("clipboard", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| clipboard | raw wood | 56/34/6.5 | 45.5/23.3/0.6/59.0 | 56.5/34.8/0.8/73.1 |

## Adjustment applied (params/clipboard.json)

- clipboard: cls raw wood, Lgain 1.609, Cgain 1.307, Dgain 1.0, smooth 0.6, hue 9.883

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/clipboard.jpg
