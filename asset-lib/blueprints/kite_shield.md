# Kite Shield (`kite_shield`)  status: **ok**

- Source: https://polyhaven.com/a/kite_shield (CC0 1.0, by Ulan Cabanilla); fetch: `phfetch.py model kite_shield 1k`
- Size (mm): [543.2499945163727, 134.73660126328468, 1394.1335678100586]; polycount 10306
- Rick parallel: **armor stand** (T029 census class); default material class `painted wood`; overrides {'kite_shield_clamps_and_trim': 'bare metal'}
- Use: `alib.place("kite_shield", loc=(x,y,0), rot=deg)` or `alib.place_class("armor stand", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r25_013.jpg box [175, 490, 235, 560]: armor stand, fabric, red, wear none, grain fine, gloss no
- r25_017.jpg box [545, 625, 600, 680]: armor stand, fabric, red, wear none, grain fine, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| kite_shield_body | painted wood | 56/40/1.7 | 64.7/3.6/11.3/18.4 | 64.1/4.1/3.5/33.7 |
| kite_shield_clamps_and_trim | bare metal | 47/10/2.0 | 24.7/5.1/6.6/53.1 | 31.8/5.1/5.2/53.1 |

## Adjustment applied (params/kite_shield.json)

- kite_shield_body: cls painted wood, Lgain 1.014, Cgain 0.908, Dgain 0.382, smooth 0.8
- kite_shield_clamps_and_trim: cls bare metal, Lgain 1.809, Cgain 0.976, Dgain 0.472, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/kite_shield.jpg
