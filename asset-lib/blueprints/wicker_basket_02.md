# Wicker Basket 02 (`wicker_basket_02`)  status: **ok**

- Source: https://polyhaven.com/a/wicker_basket_02 (CC0 1.0, by Kuutti Siitonen); fetch: `phfetch.py model wicker_basket_02 1k`
- Size (mm): [374.6650815010071, 270.6727311015129, 218.15226320177317]; polycount 17850
- Rick parallel: **basket** (T029 census class); default material class `raw wood`
- Use: `alib.place("wicker_basket_02", loc=(x,y,0), rot=deg)` or `alib.place_class("basket", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_005.jpg box [75, 952, 240, 1030]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_008.jpg box [20, 1015, 230, 1100]: crate, painted wood, pale yellow, wear light, grain fine, gloss no
- r23_028.jpg box [595, 470, 640, 520]: crate, raw wood, pale yellow, wear light, grain fine, gloss no
- r23_030.jpg box [370, 150, 485, 192]: crate, painted wood, pale yellow, wear light, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wicker_basket_02 | raw wood | 56/34/6.5 | 58.4/32.2/9.4/65.9 | 56.5/34.0/5.2/72.6 |

## Adjustment applied (params/wicker_basket_02.json)

- wicker_basket_02: cls raw wood, Lgain 0.882, Cgain 1.033, Dgain 0.915, smooth 0.6, hue 6.064

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wicker_basket_02.jpg
