# Wine Bottles 01 (`wine_bottles_01`)  status: **ok**

- Source: https://polyhaven.com/a/wine_bottles_01 (CC0 1.0, by Rico Cilliers, Jurita Burger); fetch: `phfetch.py model wine_bottles_01 1k`
- Size (mm): [676.3246953487396, 80.56290075182915, 331.367195234634]; polycount 28848
- Rick parallel: **bottle** (T029 census class); default material class `glass`
- Use: `alib.place("wine_bottles_01", loc=(x,y,0), rot=deg)` or `alib.place_class("bottle", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r23_008.jpg box [145, 935, 172, 975]: jar, glass, clear/dark contents, wear none, grain none, gloss yes
- r25_013.jpg box [90, 690, 130, 740]: jar, other, brown ceramic, wear none, grain none, gloss yes
- r25_016.jpg box [390, 660, 430, 710]: jar, other, dark brown ceramic, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| wine_bottles_01_clearwater | glass | - | 99.6/0.0/12.2/0.0 | 99.2/0.0/13.4/0.0 |
| wine_bottles_01_ftero_vinea_01 | glass | - | 95.7/1.0/8.5/-90.0 | 93.3/0.0/9.3/0.0 |
| wine_bottles_01_ftero_vinea_02 | glass | - | 93.7/1.0/16.6/-90.0 | 93.7/1.0/12.6/0.0 |
| wine_bottles_01_glass_clear | glass | - | 28.6/24.4/2.0/16.9 | 28.6/27.3/2.5/17.1 |
| wine_bottles_01_glass_green | glass | - | 19.2/10.3/0.7/18.4 | 19.6/12.2/0.8/15.3 |
| wine_bottles_01_glass_orange | glass | - | 19.6/15.8/5.0/23.2 | 22.7/23.3/4.1/23.2 |
| wine_bottles_01_glass_yellow | glass | - | 48.2/14.6/2.0/105.9 | 49.0/14.6/2.5/105.9 |
| wine_bottles_01_intertwine | glass | - | 21.6/1.4/36.7/0.0 | 15.3/2.2/37.5/0.0 |
| wine_bottles_01_seal_cork | glass | - | 43.9/26.9/8.2/70.8 | 43.1/27.5/9.3/72.3 |

## Adjustment applied (params/wine_bottles_01.json)

- wine_bottles_01_clearwater: cls glass
- wine_bottles_01_ftero_vinea_01: cls glass
- wine_bottles_01_ftero_vinea_02: cls glass
- wine_bottles_01_glass_clear: cls glass
- wine_bottles_01_glass_green: cls glass
- wine_bottles_01_glass_orange: cls glass
- wine_bottles_01_glass_yellow: cls glass
- wine_bottles_01_intertwine: cls glass
- wine_bottles_01_seal_cork: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/wine_bottles_01.jpg
