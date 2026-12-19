# Outline width, real items, measurer A, frozen v2.3 tool

Tool: outline_frozen23.py, sha256 in frozen23_sha256.txt. Runner: runreal23.py (frozen23 tool + the same centre-point search as before, caption band y 1190-1536). Debug images: dbg_real23/<vid>_sNN.jpg. Full detail: results23_full.json.

Status counts: {'numeric': 62, 'unreadable': 5, 'too small': 4}.

## Do the mode scans now sit on the ink body edge to edge?
On the items I checked closely (zoomed: 21_s01, 21_s05, 21_s12, 21_s18, 23_s03, 23_s06, 23_s04): YES, the mode scans start at the fill/ink edge and end at the ink/background edge, i.e. they span the whole ink body, not the 2 px halo rim (v2.2). 23_s04 shows the outline itself is a calligraphic stroke (thin right side about 5 px, thick left side about 16 px); the lowest mode takes the thin side.
Caveat: on the real items the kept widths are spread out; the qualifying lowest mode often holds only 15-25 % of kept scans (e.g. 23_s05: 17 of 81 scans, value 14.25 px, while the orchestrator saw about 18 px on a raw row). Values with mode_scans under about 20 are weak.

## Flagged items (values NOT changed)
- 21_s08: fill leaked into car interior/glare (unreadable anyway)
- 22_s01: fill is a grey signboard/object, not a head (wrong region)
- 23_s13: fill is a spectacle lens (seed moved into glasses); mode scans on glasses rim, not head outline (wrong region)
- 24_s07: mode scans sit on an eye ring that the fill contour wraps (not the head outline)
- 22_s07: part of the mode scans sit on a microphone/hand at the lower right of the face
- 23_s08: 24.0 px from 18 scans on the lower left where a dark hose/arm touches the ink; likely ink+object
- 25_s12: 12.5 px from 19 scans next to dark beard/armour on the lower sides; may include beard
- 21_s03: fill includes the steering-wheel occluder; some scans on the occluder edge
- 24_s17: glowing face, scans mostly dropped (unreadable)

Debug images viewed (24): 21_s01 s05 s06 s12 s18; 22_s03 s04 s06 s07 s13; 23_s04 s05 s06 s08 s13 s15; 24_s03 s04 s07 s11; 25_s01 s07 s12 s13 (plus zoom crops).

## Per-item table

| item | status | width_px | fill_w | ratio % | mode/kept | seed moved | flag |
|---|---|---|---|---|---|---|---|
| 21_s01 | numeric | 25.25 | 357.25 | 7.07 | 29/84 | yes |  |
| 21_s02 | unreadable | None | 108.25 | None | 0/18 |  |  |
| 21_s03 | numeric | 2.75 | 168.25 | 1.63 | 11/46 | yes | fill includes the steering-wheel occluder; some scans on the occluder edge |
| 21_s04 | numeric | 2.75 | 88.75 | 3.1 | 46/70 |  |  |
| 21_s05 | numeric | 6.0 | 172.75 | 3.47 | 26/98 | yes |  |
| 21_s06 | numeric | 8.0 | 102.0 | 7.84 | 43/59 | yes |  |
| 21_s07 | numeric | 4.0 | 161.0 | 2.48 | 25/67 |  |  |
| 21_s08 | unreadable | None | 397.75 | None | 0/28 |  | fill leaked into car interior/glare (unreadable anyway) |
| 21_s09 | numeric | 2.5 | 89.75 | 2.79 | 16/51 |  |  |
| 21_s10 | numeric | 6.25 | 188.0 | 3.32 | 47/92 | yes |  |
| 21_s11 | too small | None | 9.0 | None | 0/0 |  |  |
| 21_s12 | numeric | 9.0 | 368.0 | 2.45 | 20/96 |  |  |
| 21_s13 | numeric | 2.25 | 341.25 | 0.66 | 19/85 |  |  |
| 21_s14 | numeric | 4.0 | 185.25 | 2.16 | 58/122 | yes |  |
| 21_s15 | numeric | 2.25 | 259.0 | 0.87 | 14/42 |  |  |
| 21_s16 | numeric | 2.75 | 110.5 | 2.49 | 75/80 |  |  |
| 21_s17 | numeric | 7.25 | 293.0 | 2.47 | 32/71 | yes |  |
| 21_s18 | numeric | 11.62 | 624.75 | 1.86 | 22/89 |  |  |
| 21_s20 | numeric | 9.75 | 416.5 | 2.34 | 39/101 |  |  |
| 22_s01 | numeric | 3.0 | 109.5 | 2.74 | 56/67 |  | fill is a grey signboard/object, not a head (wrong region) |
| 22_s02 | numeric | 3.25 | 148.25 | 2.19 | 40/91 |  |  |
| 22_s03 | numeric | 5.5 | 236.0 | 2.33 | 32/74 |  |  |
| 22_s04 | numeric | 7.0 | 311.75 | 2.25 | 19/88 |  |  |
| 22_s05 | numeric | 3.0 | 241.75 | 1.24 | 11/65 |  |  |
| 22_s06 | numeric | 15.5 | 280.25 | 5.53 | 37/98 |  |  |
| 22_s07 | numeric | 4.0 | 184.25 | 2.17 | 42/117 | yes | part of the mode scans sit on a microphone/hand at the lower right of the face |
| 22_s08 | numeric | 4.25 | 161.75 | 2.63 | 56/92 |  |  |
| 22_s09 | numeric | 3.0 | 132.75 | 2.26 | 22/102 | yes |  |
| 22_s10 | numeric | 4.38 | 199.25 | 2.2 | 26/92 | yes |  |
| 22_s11 | unreadable | None | 327.5 | None | 0/1 |  |  |
| 22_s12 | numeric | 3.25 | 95.25 | 3.41 | 37/65 | yes |  |
| 22_s13 | numeric | 3.62 | 243.25 | 1.49 | 30/61 |  |  |
| 22_s14 | numeric | 5.75 | 194.75 | 2.95 | 25/89 |  |  |
| 22_s16 | numeric | 7.5 | 206.25 | 3.64 | 25/87 |  |  |
| 22_s19 | unreadable | None | 307.0 | None | 0/8 |  |  |
| 23_s02 | numeric | 7.5 | 256.0 | 2.93 | 33/98 |  |  |
| 23_s03 | numeric | 12.25 | 357.75 | 3.42 | 9/55 |  |  |
| 23_s04 | numeric | 5.25 | 223.0 | 2.35 | 52/116 |  |  |
| 23_s05 | numeric | 14.25 | 403.5 | 3.53 | 17/81 |  |  |
| 23_s06 | numeric | 2.75 | 110.0 | 2.5 | 61/104 | yes |  |
| 23_s07 | numeric | 5.5 | 214.25 | 2.57 | 28/112 |  |  |
| 23_s08 | numeric | 24.0 | 343.25 | 6.99 | 18/81 |  | 24.0 px from 18 scans on the lower left where a dark hose/arm touches the ink; likely ink+object |
| 23_s09 | numeric | 6.25 | 317.25 | 1.97 | 18/91 |  |  |
| 23_s13 | numeric | 7.75 | 68.25 | 11.36 | 73/75 | yes | fill is a spectacle lens (seed moved into glasses); mode scans on glasses rim, not head outline (wrong region) |
| 23_s14 | numeric | 12.0 | 465.25 | 2.58 | 19/75 |  |  |
| 23_s15 | numeric | 7.25 | 314.25 | 2.31 | 21/102 | yes |  |
| 23_s16 | numeric | 6.25 | 219.0 | 2.85 | 41/93 | yes |  |
| 23_s17 | numeric | 11.5 | 682.5 | 1.68 | 17/63 |  |  |
| 23_s20 | too small | None | 4.0 | None | 0/0 | yes |  |
| 23_s22 | numeric | 5.0 | 174.25 | 2.87 | 31/102 | yes |  |
| 23_s23 | numeric | 9.5 | 444.0 | 2.14 | 31/100 | yes |  |
| 24_s01 | numeric | 3.0 | 125.25 | 2.4 | 25/75 |  |  |
| 24_s03 | numeric | 2.5 | 133.0 | 1.88 | 15/88 |  |  |
| 24_s04 | numeric | 4.75 | 205.25 | 2.31 | 45/97 |  |  |
| 24_s05 | numeric | 4.0 | 292.75 | 1.37 | 17/25 |  |  |
| 24_s07 | numeric | 11.0 | 382.5 | 2.88 | 44/85 | yes | mode scans sit on an eye ring that the fill contour wraps (not the head outline) |
| 24_s09 | numeric | 7.5 | 260.75 | 2.88 | 21/72 | yes |  |
| 24_s11 | numeric | 4.75 | 168.5 | 2.82 | 13/79 |  |  |
| 24_s12 | too small | None | 48 | None | 0/0 |  |  |
| 24_s17 | unreadable | None | 575.0 | None | 0/17 | yes | glowing face, scans mostly dropped (unreadable) |
| 25_s01 | numeric | 7.0 | 313.75 | 2.23 | 20/88 |  |  |
| 25_s03 | numeric | 9.62 | 241.0 | 3.99 | 40/102 |  |  |
| 25_s04 | too small | None | 38.0 | None | 0/0 | yes |  |
| 25_s05 | numeric | 10.0 | 221.75 | 4.51 | 45/101 |  |  |
| 25_s06 | numeric | 8.5 | 233.5 | 3.64 | 13/63 |  |  |
| 25_s07 | numeric | 4.0 | 201.5 | 1.99 | 53/100 |  |  |
| 25_s08 | numeric | 7.75 | 356.25 | 2.18 | 37/90 | yes |  |
| 25_s09 | numeric | 6.38 | 331.25 | 1.93 | 20/68 |  |  |
| 25_s10 | numeric | 7.75 | 260.75 | 2.97 | 31/102 |  |  |
| 25_s12 | numeric | 12.5 | 183.25 | 6.82 | 19/63 |  | 12.5 px from 19 scans next to dark beard/armour on the lower sides; may include beard |
| 25_s13 | numeric | 3.75 | 160.0 | 2.34 | 44/76 |  |  |
