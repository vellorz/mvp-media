# wooden_broom (`wooden_broom`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_broom (CC0 1.0, by ?); fetch: `phfetch.py model wooden_broom 1k`
- Size (mm): None; polycount None
- Rick parallel: **tool** (T029 census class); default material class `raw wood`; overrides {'wooden_broom_bristles': 'trim'}
- Use: `alib.place("wooden_broom", loc=(x,y,0), rot=deg)` or `alib.place_class("tool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_014.jpg box [225, 1035, 285, 1052]: tool, plastic, yellow-green, wear none, grain none, gloss no
- r22_002.jpg box [230, 580, 300, 650]: tool, painted metal, black, wear none, grain none, gloss yes
- r23_031.jpg box [20, 575, 170, 660]: knife, raw wood, tan orange, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_broom | raw wood | 56/34/6.5 | 53.3/15.8/9.0/63.4 | 56.5/33.0/8.6/72.6 |
| wooden_broom_bristles | trim | - | 28.2/3.2/12.6/71.6 | 25.9/3.2/11.8/71.6 |

## Adjustment applied (params/wooden_broom.json)

- wooden_broom: cls raw wood, Lgain 1.1, Cgain 1.906, Dgain 0.687, smooth 0.6, hue 6.611
- wooden_broom_bristles: cls trim

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_broom.jpg
