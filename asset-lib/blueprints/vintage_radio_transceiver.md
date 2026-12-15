# Vintage Radio Transceiver (`vintage_radio_transceiver`)  status: **ok**

- Source: https://polyhaven.com/a/vintage_radio_transceiver (CC0 1.0, by Mateusz Sadek); fetch: `phfetch.py model vintage_radio_transceiver 1k`
- Size (mm): [618.1803643703461, 417.8741127252579, 434.39279100857675]; polycount 42350
- Rick parallel: **radio** (T029 census class); default material class `painted metal`
- Use: `alib.place("vintage_radio_transceiver", loc=(x,y,0), rot=deg)` or `alib.place_class("radio", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_034.jpg box [520, 855, 640, 895]: phone, plastic, black, wear none, grain none, gloss yes

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| vintage_radio_transceiver | painted metal | 45/25/2.5 | 37.3/9.2/4.4/110.6 | 36.1/7.1/3.3/108.4 |
| vintage_radio_transceiver_accessories | painted metal | 45/25/2.5 | 38.8/5.8/1.7/126.9 | 34.9/7.6/1.1/116.6 |

## Adjustment applied (params/vintage_radio_transceiver.json)

- vintage_radio_transceiver: cls painted metal, Lgain 0.877, Cgain 0.86, Dgain 0.692, smooth 0.6
- vintage_radio_transceiver_accessories: cls painted metal, Lgain 0.815, Cgain 1.357, Dgain 1.5, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/vintage_radio_transceiver.jpg
