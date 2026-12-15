# ornate_mirror_01 (`ornate_mirror_01`)  status: **ok**

- Source: https://polyhaven.com/a/ornate_mirror_01 (CC0 1.0, by ?); fetch: `phfetch.py model ornate_mirror_01 1k`
- Size (mm): None; polycount None
- Rick parallel: **wall frame** (T029 census class); default material class `bare metal`
- Use: `alib.place("ornate_mirror_01", loc=(x,y,0), rot=deg)` or `alib.place_class("wall frame", ...)`

## Rick reference frames (patches marked on Rick #21-#25, 1 fps, 720x1280)
- none in the 265-patch set yet (INFERRED class match only)

## Measured look (lit side, calibrated look-dev: white = Rick white L~95; MEASURED)

| material | class | target L/C/hf | raw L/C/hf/hue | Rick-adjusted L/C/hf/hue |
|---|---|---|---|---|
| ornate_mirror_01 | bare metal | 47/10/2.0 | 80.8/2.2/1.5/90.0 | 80.0/2.2/1.4/90.0 |

## Adjustment applied (params/ornate_mirror_01.json)

- ornate_mirror_01: cls bare metal, Lgain 1.03, Cgain 1.001, Dgain 1.286, smooth 0

## Notes
- Rick props read clean (wear none/light 2/3 of patches): de-grime + bilateral smoothing remove scan stains/scratches; baked AO halved; roughness pulled to the class profile.
- hf (fine grain) on Rick wood comes mostly from plank seams and grain LINES, not scratches: we never amplify scan noise (Dgain <= 1 for wood).
- Sheet: sheets/ornate_mirror_01.jpg
