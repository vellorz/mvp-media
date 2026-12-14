# Wooden Axe (`wooden_axe`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_axe (CC0 1.0, by Ulan Cabanilla); fetch: `phfetch.py model wooden_axe 1k`
- Size (mm): [47.16496914625168, 214.3455445766449, 630.3347498178482]; polycount 3348
- Rick parallel: **tool** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_axe", loc=(x,y,0), rot=deg)` or `alib.place_class("tool", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_025.jpg box [90, 732, 180, 752]: stool, raw wood, tan, wear light, grain fine, gloss no
- r21_014.jpg box [225, 1035, 285, 1052]: tool, plastic, yellow-green, wear none, grain none, gloss no
- r22_002.jpg box [230, 580, 300, 650]: tool, painted metal, black, wear none, grain none, gloss yes
- r23_031.jpg box [20, 575, 170, 660]: knife, raw wood, tan orange, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_axe | raw wood | 56/34/6.5 | 52.2/26.6/9.3/72.3 | 56.5/33.8/7.8/72.6 |

## Adjustment applied (params/wooden_axe.json)

- wooden_axe: cls raw wood, Lgain 1.161, Cgain 1.244, Dgain 0.707, smooth 0.6, hue -0.853

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_axe.jpg
