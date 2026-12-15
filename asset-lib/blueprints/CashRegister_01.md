# CashRegister_01 (`CashRegister_01`)  status: **ok**

- Source: https://polyhaven.com/a/CashRegister_01 (CC0 1.0, by ?); fetch: `phfetch.py model CashRegister_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **shop counter prop** (T029 census class); default material class `painted metal`; overrides {'CashRegister_01_glass': 'glass'}
- Use: `alib.place("CashRegister_01", loc=(x,y,0), rot=deg)` or `alib.place_class("shop counter prop", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| CashRegister_01 | painted metal | 45/25/2.5 | 74.9/2.2/5.4/90.0 | 68.2/3.2/5.4/90.0 |
| CashRegister_01_glass | glass | - | 25.9/4.1/2.2/-104.0 | 44.7/3.2/2.7/-108.4 |

## Adjustment applied (params/CashRegister_01.json)

- CashRegister_01: cls painted metal, Lgain 0.749, Cgain 0.877, Dgain 0.431, smooth 0.6
- CashRegister_01_glass: cls glass

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/CashRegister_01.jpg
