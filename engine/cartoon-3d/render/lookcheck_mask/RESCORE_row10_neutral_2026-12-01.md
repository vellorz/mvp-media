# Row 10 torso falloff: neutral garments and multi-bin plaids (Dec 1)

Stockholm's two misreads on 0c8b4e0: (1) a grey/black coat over a white shirt shares one neutral chroma bin, so the coat-to-shirt
luma step read as 27-37 % falloff; (2) a magenta plaid split over several chroma bins lost the mode to its thin white lines (1 %).

Change (_modal_chroma, lookcheck_mask/lookcore.py), only when the chroma peak is NEUTRAL (within ~0.02 of grey); coloured peaks
are measured exactly as before. Band unchanged (cylinder 10-15 %, cel >= 10 %).
- (a) A coloured garment wins if its hue, summed over 3x3 neighbouring chroma bins (neutral bins excluded), holds >= 60 % of the
  neutral bin's count; the material is then those bins plus pixels within tol 0.045 of their median chroma.
- (b) Otherwise, _neutral_split: Otsu on luma, kept only when the class means differ by > 30 % of the brighter AND the valley
  (middle third) is near-empty (< 15 % of the smaller class's density); the larger class is kept. One garment's own shading,
  even a too-dark 37 % one, is one connected hump and is never split.

Synthetic (cylinder shading; the measurer reads p90-p10 of column medians, ~0.8x the true multiplier):

| case | before (0c8b4e0) | after |
|---|---|---|
| grey coat + white shirt, true 12 % | 61.8 | 10.6 |
| black coat + white shirt, true 12 % | 87.8 | 10.2 |
| single grey suit, true 12 % | 9.5 | 9.5 |
| magenta plaid + white lines, true 12 % | 9.8 | 9.4 |
| single red robe, true 12 % | 9.9 | 9.9 |
| cel crescent x0.87, red | 13.4 | 13.4 |
| grey coat + white shirt, true 37 % | 66.9 | 32.0 |
| black coat + white shirt, true 37 % | 89.2 | 33.4 |
| single grey suit, true 37 % | 30.5 | 30.5 |
| magenta plaid + white lines, true 37 % | 31.0 | 29.5 |
| single red robe, true 37 % | 30.4 | 30.4 |
| cel crescent x0.87, grey | 13.4 | 13.4 |
| 8-shade magenta plaid + clipped white lines, true 12 % | 0.0 | 20.4 |
| 8-shade magenta plaid + clipped white lines, true 37 % | 0.0 | 28.6 |

Real Lyon r14 frames with character masks (only rows that changed; every case had a neutral peak before):

| scene char | before | after |
|---|---|---|
| S04 arch | 0.0 | 60.7 | NEWPASS
| S10 kid | 10.2 | 15.8 |
| S11 mc | 1.1 | 17.3 | NEWPASS
| S15 kid | 39.5 | 33.2 |
| S17 kid | 0.4 | 19.1 | NEWPASS
| S17 tw | 0.6 | 52.9 | NEWPASS
| S19 c2 | 12.4 | 44.8 |

Checked by eye: S19 c2 now reads the rust knit (56 % of the torso) instead of the white yoke, and its shadow side is really
dark, so 44.8 % is a true fail, not a measurer error. S10 kid reads the peach knit body. "NEWPASS" on arch/S17 is cel >= 10 %.

Stockholm: no masks on the mount, so I could only test with box-only selection (background included), which isn't conclusive:
S10 lawyer 36.6 -> 12.6, S14 laureate 34.5 -> 17.5; S06 nephew 13.5 -> 55.9 and S16 witB 13.1 -> 47.3 changed too (the coloured
coat or the wall behind now wins over the white shirt). Re-run with the torso masks before trusting those two.
