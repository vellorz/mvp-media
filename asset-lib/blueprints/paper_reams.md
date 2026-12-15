# paper_reams (`paper_reams`)  status: **ok**

- Source: ownbuilt/ownbuilt.py (own (MVP), no credit needed, by ?); fetch: `blender -b -P ownbuilt/ownbuilt.py -- BUILT paper_reams`
- Size (mm): None; polycount None
- Rick parallel: **paper prop** (T029 census class); default material class `paper`; overrides {'ob_rope': 'trim', 'ob_ink': 'trim', 'ob_ream': 'paper'}
- Use: `alib.place("paper_reams", loc=(x,y,0), rot=deg)` or `alib.place_class("paper prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ob_ink | trim | - | - | 28.2/3.2/7.1/-71.6 |
| ob_ream | paper | 72/37/2.6 | - | 72.5/34.1/0.4/85.0 |
| ob_rope | trim | - | - | 64.7/21.0/7.0/84.6 |

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/paper_reams.jpg
