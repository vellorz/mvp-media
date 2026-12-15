# Old Bed Frame (`old_bed_frame`)  status: **ok**

- Source: https://polyhaven.com/a/old_bed_frame (CC0 1.0, by Luca B); fetch: `phfetch.py model old_bed_frame 1k`
- Size (mm): [904.6578407287598, 2001.7260313034058, 1201.4837953575998]; polycount 49990
- Rick parallel: **bed** (T029 census class); default material class `painted metal`
- Use: `alib.place("old_bed_frame", loc=(x,y,0), rot=deg)` or `alib.place_class("bed", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- r21_014.jpg box [340, 745, 460, 785]: bed, plastic, white, wear none, grain none, gloss no

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| old_bed_frame | painted metal | 45/25/2.5 | 48.2/6.1/3.4/68.2 | 36.5/7.1/4.8/71.6 |

## Adjustment applied (params/old_bed_frame.json)

- old_bed_frame: cls painted metal, Lgain 0.545, Cgain 1.323, Dgain 0.702, smooth 0.6

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/old_bed_frame.jpg
