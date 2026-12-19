# Outline width, real items: measurer A (frozen v2.2 tool)

The tool is `outline_frozen.py`. Its sha256 at freeze was 95946f9d…, and after two post-freeze crash fixes it is 251a4d8b…; see `frozen_sha256.txt`. Neither crash fix changes a rule: (1) an empty seed label after opening now returns "no fill" instead of crashing; (2) an empty run window now drops the scan as nodark.

- Runner: `runreal.py`. It decodes frames sequentially (1-based → 0-based), sets the caption band to y 1190–1536 and checks the centre point. Seeds are placed within 80 px. A candidate fill must touch at most 1 side of its ±420 px crop and have solidity ≥ 0.6. A small region (width < 0.4×, eye whites or teeth) lying inside another region's hull is skipped. The nearest remaining seed is used, and `seed_moved` is recorded.
- Results: `results.json`; full detail in `results_full.json`. Debug images: `dbg_real/<vid>_sNN.jpg`.
- Counts: 64 numeric, 1 unreadable (22_s11), 6 too small, 0 no fill.

## 1. Systematic, definition-driven: most values measure a thin dark rim at the inner edge of the ink, not the ink line
The real ink line has a very dark rim of about 2 px (luma about 3–8) where it meets the white fill, and a body at luma about 30–35. Example: 23_s05 (fill 250 → rim 5 → ink 34 for about 18 px → background 97).

v2.1 closes the run at the first plateau after the darkest point. For these heads that plateau is the ink body itself, which is more than 12 levels above the rim. So the width is the rim (about 2 px), and almost every item reads 1.25–3.5 px.

`diag_real.py` → `diag_inner_rim.json` gives, for each item, the share of near-value scans whose far level is still ink-dark (below 0.55 × fill). It is at least 0.5 on 62 of 66 numeric items. The known set had no such rim. Values are NOT changed. **I consider the numeric real values as measuring the ink line unproven [uncertain] until the definition handles this.**

## 2. Items where the mode scans sit on something other than the ink line
- **21_s08:** the fill leaked into the car interior and glare (fill 398 px); 8 mode scans on car and window edges.
- **22_s01:** the fill is a grey signboard/object, not a head.
- **23_s13:** the seed moved into a spectacle lens; the fill is the lens (68 px); the scans are on the glasses rim.
- **21_s03:** the fill includes the steering-wheel occluder in the lower half; some mode scans are on the occluder edge.
- **24_s17:** the face is glowing (lit); most scans are dropped and the mode is on the bright-to-dark halo.
- **22_s19:** 9 kept scans in total, mostly blocked by the caption band; weak.
- **24_s05, 24_s09:** 10 and 24 mode scans on blurred edges; weak.
- **24_s01:** a red/yellow object at the chin; the sides are on the ink, but the value is still the inner rim.

Images viewed (25): 21_s01 s03 s04 s08 s10 s12 s16; 22_s01 s03 s04 s12 s19; 23_s04 s05 s06 s13 s17; 24_s01 s04 s05 s09 s17; 25_s01 s06 s08.

## Per-item table
| item | status | width_px | fill_w | mode/kept | seed | frac far-level still ink-dark (med dark, med far) |
|---|---|---|---|---|---|---|
| 21_s01 | numeric | 2.25 | 357.25 | 74/82 | moved | 1.00 (5, 30) |
| 21_s02 | numeric | 2.5 | 108.25 | 29/30 |  | 0.54 (63, 118) |
| 21_s03 | numeric | 2.0 | 168.25 | 56/61 | moved | 0.72 (20, 106) |
| 21_s04 | numeric | 2.25 | 88.75 | 66/73 |  | 0.42 (5, 154) |
| 21_s05 | numeric | 2.0 | 172.75 | 61/99 | moved | 0.81 (4, 35) |
| 21_s06 | numeric | 2.25 | 102.0 | 47/75 | moved | 0.91 (5, 44) |
| 21_s07 | numeric | 3.0 | 161.0 | 45/74 |  | 0.60 (7, 121) |
| 21_s08 | numeric | 2.0 | 397.75 | 8/31 |  | 0.38 (85, 147) |
| 21_s09 | numeric | 2.25 | 89.75 | 92/108 |  | 0.65 (18, 90) |
| 21_s10 | numeric | 2.5 | 188.0 | 13/78 | moved | 0.98 (3, 26) |
| 21_s11 | too small | None | 9.0 | 0/0 |  |  |
| 21_s12 | numeric | 2.25 | 368.0 | 93/114 |  | 0.90 (4, 32) |
| 21_s13 | numeric | 2.25 | 341.25 | 80/85 |  | 0.84 (3, 33) |
| 21_s14 | numeric | 3.5 | 185.25 | 106/120 | moved | 0.81 (3, 39) |
| 21_s15 | numeric | 2.0 | 259.0 | 73/86 |  | 0.80 (34, 66) |
| 21_s16 | numeric | 2.25 | 110.5 | 80/84 |  | 0.28 (16, 143) |
| 21_s17 | numeric | 2.25 | 293.0 | 75/79 | moved | 0.99 (2, 28) |
| 21_s18 | numeric | 2.25 | 624.75 | 85/89 |  | 1.00 (2, 25) |
| 21_s20 | numeric | 2.0 | 416.5 | 95/102 |  | 0.93 (64, 100) |
| 22_s01 | numeric | 2.0 | 109.5 | 96/108 |  | 0.11 (25, 172) |
| 22_s02 | numeric | 2.5 | 148.25 | 91/110 |  | 0.71 (3, 61) |
| 22_s03 | numeric | 2.5 | 236.0 | 37/72 |  | 0.84 (3, 31) |
| 22_s04 | numeric | 2.25 | 311.75 | 71/91 |  | 0.99 (3, 32) |
| 22_s05 | numeric | 2.5 | 241.75 | 67/73 |  | 0.91 (5, 49) |
| 22_s06 | numeric | 2.25 | 280.25 | 60/91 |  | 1.00 (7, 33) |
| 22_s07 | numeric | 2.25 | 184.25 | 98/116 | moved | 0.86 (4, 28) |
| 22_s08 | numeric | 3.5 | 161.75 | 79/93 |  | 0.54 (3, 84) |
| 22_s09 | numeric | 2.5 | 132.75 | 84/127 | moved | 0.59 (4, 88) |
| 22_s10 | numeric | 2.25 | 199.25 | 57/95 | moved | 0.86 (3, 45) |
| 22_s11 | unreadable | None | 327.5 | 0/1 |  |  |
| 22_s12 | numeric | 2.5 | 95.25 | 45/65 | moved | 0.76 (5, 46) |
| 22_s13 | numeric | 2.62 | 243.25 | 40/62 |  | 0.97 (3, 35) |
| 22_s14 | numeric | 2.25 | 194.75 | 53/90 |  | 0.78 (2, 63) |
| 22_s16 | numeric | 2.25 | 206.25 | 70/85 |  | 0.97 (4, 33) |
| 22_s19 | numeric | 2.0 | 307.0 | 9/9 |  | 1.00 (3, 32) |
| 23_s02 | numeric | 2.25 | 256.0 | 95/96 |  | 1.00 (7, 31) |
| 23_s03 | numeric | 2.25 | 357.75 | 102/107 |  | 1.00 (7, 31) |
| 23_s04 | numeric | 2.5 | 223.0 | 49/112 |  | 0.93 (7, 33) |
| 23_s05 | numeric | 2.25 | 403.5 | 113/117 |  | 1.00 (8, 32) |
| 23_s06 | numeric | 2.25 | 110.0 | 104/108 | moved | 0.51 (5, 85) |
| 23_s07 | numeric | 2.25 | 214.25 | 91/105 |  | 0.85 (7, 33) |
| 23_s08 | numeric | 2.25 | 343.25 | 90/93 |  | 0.95 (8, 32) |
| 23_s09 | numeric | 2.5 | 317.25 | 63/97 |  | 0.94 (6, 33) |
| 23_s13 | numeric | 2.25 | 68.25 | 30/77 | moved | 0.96 (41, 64) |
| 23_s14 | numeric | 2.25 | 465.25 | 74/76 |  | 0.97 (7, 33) |
| 23_s15 | numeric | 2.25 | 314.25 | 99/102 | moved | 1.00 (7, 31) |
| 23_s16 | numeric | 2.25 | 219.0 | 55/98 | moved | 0.87 (7, 32) |
| 23_s17 | numeric | 2.25 | 682.5 | 57/64 |  | 0.95 (8, 31) |
| 23_s20 | too small | None | 4.0 | 0/0 | moved |  |
| 23_s22 | numeric | 2.5 | 174.25 | 61/108 | moved | 0.91 (6, 32) |
| 23_s23 | numeric | 2.25 | 444.0 | 93/98 | moved | 0.90 (6, 32) |
| 24_s01 | numeric | 2.25 | 125.25 | 60/92 |  | 0.51 (27, 97) |
| 24_s03 | numeric | 1.75 | 133.0 | 75/98 |  | 0.64 (24, 50) |
| 24_s04 | numeric | 2.0 | 205.25 | 21/106 |  | 0.84 (25, 50) |
| 24_s05 | numeric | 1.38 | 292.75 | 10/30 |  | 0.98 (14, 38) |
| 24_s07 | numeric | 1.5 | 382.5 | 65/100 | moved | 1.00 (24, 47) |
| 24_s09 | numeric | 1.62 | 260.75 | 24/63 | moved | 0.90 (26, 46) |
| 24_s11 | numeric | 1.5 | 168.5 | 68/100 |  | 0.93 (25, 48) |
| 24_s12 | too small | None | 48 | 0/0 |  |  |
| 24_s17 | numeric | 1.25 | 575.0 | 34/47 | moved | 0.99 (36, 54) |
| 25_s01 | numeric | 2.0 | 313.75 | 101/105 |  | 1.00 (3, 32) |
| 25_s03 | numeric | 2.0 | 241.0 | 97/104 |  | 0.94 (3, 33) |
| 25_s04 | too small | None | 38.0 | 0/0 | moved |  |
| 25_s05 | numeric | 2.25 | 221.75 | 93/102 |  | 1.00 (3, 32) |
| 25_s06 | numeric | 2.25 | 233.5 | 61/70 |  | 0.95 (3, 33) |
| 25_s07 | numeric | 3.25 | 201.5 | 91/94 |  | 0.84 (2, 38) |
| 25_s08 | numeric | 2.25 | 356.25 | 69/96 | moved | 0.95 (3, 30) |
| 25_s09 | numeric | 2.0 | 331.25 | 66/75 |  | 1.00 (3, 29) |
| 25_s10 | numeric | 2.25 | 260.75 | 76/105 |  | 0.97 (3, 30) |
| 25_s12 | numeric | 2.25 | 183.25 | 79/81 |  | 0.87 (3, 37) |
| 25_s13 | numeric | 3.0 | 160.0 | 78/82 |  | 0.85 (2, 34) |
