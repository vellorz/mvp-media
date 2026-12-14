# wooden_display_shelves_01 (`wooden_display_shelves_01`)  status: **ok**

- Source: https://polyhaven.com/a/wooden_display_shelves_01 (CC0 1.0, by ?); fetch: `phfetch.py model wooden_display_shelves_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **shelf** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_display_shelves_01", loc=(x,y,0), rot=deg)` or `alib.place_class("shelf", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_display_shelves_01 | raw wood | 56/34/6.5 | 62.7/38.9/1.5/63.4 | 56.9/33.8/0.8/72.6 |

## Adjustment applied (params/wooden_display_shelves_01.json)

- wooden_display_shelves_01: cls raw wood, Lgain 0.76, Cgain 0.901, Dgain 1.0, smooth 0.6, hue 8.428

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_display_shelves_01.jpg
