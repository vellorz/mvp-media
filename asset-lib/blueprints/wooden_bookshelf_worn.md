# Wooden Bookshelf Worn (`wooden_bookshelf_worn`)  status: **near**

- Source: https://polyhaven.com/a/wooden_bookshelf_worn (CC0 1.0, by Ulan Cabanilla); fetch: `phfetch.py model wooden_bookshelf_worn 1k`
- Size (mm): [1373.95179271698, 581.3020169734955, 2063.442051410675]; polycount 10106
- Rick parallel: **shelf** (T029 census class); default material class `raw wood`
- Use: `alib.place("wooden_bookshelf_worn", loc=(x,y,0), rot=deg)` or `alib.place_class("shelf", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_010.jpg box [420, 720, 510, 800]: cabinet, painted wood, tan, wear none, grain fine, gloss no
- r23_023.jpg box [160, 348, 340, 385]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r23_046.jpg box [210, 355, 320, 390]: sign board, painted wood, cream, wear light, grain fine, gloss no
- r24_012.jpg box [291, 530, 309, 680]: sign board, painted metal, black, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wooden_bookshelf_worn | raw wood | 56/34/6.5 | 48.6/8.5/9.6/45.0 | 56.1/23.1/7.7/72.3 |

## Adjustment applied (params/wooden_bookshelf_worn.json)

- wooden_bookshelf_worn: cls raw wood, Lgain 1.375, Cgain 2.6, Dgain 0.524, smooth 0.6, hue 20.838

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wooden_bookshelf_worn.jpg
