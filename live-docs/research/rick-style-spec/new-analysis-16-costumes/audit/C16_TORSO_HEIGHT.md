# C16 torso height: one method, Rick vs our renders (Dec 7 2026 ~21:50Z, costume thread)
Label: MEASURED by eye on full-resolution labelled grids (one measurer, roughly ±3-5 % per reading). Ours is measured on the Reykjavik RENDERS (rvk6v hats sheet, rvk6s customs sheet), not on raw cast.py cards.
Sheet: audit/c16_torso_height_v1.jpg. Data and scripts: mvp-media costumes16/audit/torso_height/ (readings.py holds every reading; torso_height.json, grid.py, sheet.py).

## Method (use this from now on)
- FRONT-facing standing adults. Close or low-angle shots are kept for the torso but dropped for the legs.
- HW = head disc width, outer ink to outer ink, below any hat. HH = HW/1.04 (T019).
- Collar = the bottom of the head disc ink, where the head outline meets the torso (chin).
- Hem = the lowest torso-outline point, where the legs start.
- Sole = the bottom of the feet.
- Torso = (hem - collar)/HW. Legs = (sole - hem)/HH.

## Results (median [IQR])
| | n | torso / HW | torso / HH | legs / HH |
|---|---|---|---|---|
| Rick capsule (regular, slim, round), 10 videos (#02 #05 #07 #09 #13 #21 #22 #23 #24 #25) | 13 (legs 10) | **0.90** [0.81-0.94] | 0.94 | **1.20** [1.02-1.32] |
| Rick tunic / robe (white22, blue22, purple25) | 3 | 1.28 | | |
| Ours, rvk6 renders (customs x3, sailor x2, police, flatcap, vest x2; 5 kinds) | 9 (legs 7) | **1.05** [0.98-1.08] | 1.09 | **1.14** [1.11-1.19] |
- Chin to sole is about the same in both: Rick 0.94 + 1.20 = 2.14 HH, ours 1.09 + 1.14 = 2.23 HH.
- **Our hem sits about 0.15 HH too low.** That makes the torso 17 % too long. The legs come out 5 % short only as a side effect.

## Why the three earlier numbers differ
- **C16_TORSO_WIDTH 0.86 HW** (Rick only, n=17). This is the same method and agrees with this pass (0.90) within reading error; its hem reads sit slightly higher. It is in HW: 0.86 HW = 0.89 HH.
- **C16_PROPORTIONS 1.04 HH (= 1.00 HW).** It read a downscaled sheet (head ~110 px, so a 5 px slip = 5 %) with a mixed n=8 of front and 3/4 figures, including capt25 at 1.41 (long coat) and guard02 at 1.13. Its own first pass, superseded, gave Rick 0.94 vs ours 1.13, the same direction and size as this pass. That sheet pass is the outlier.
- **T019 1.14 HH.** Every view and every garment was pooled, so coats, tunics and armour (1.2-1.4 here) pull the median up.
- **cast.py history.** The HEMY comment shows round 5 measured Rick's torso at 0.86 H. r6det then lowered the hem to ~1.05 H from two Rick frames (f606/f771), most likely long-coat figures. That is how our torso got long.
- **Summary:** the spread comes from (1) mixing in coats, tunics and 3/4 bodies, (2) HW vs HH (4 %), (3) small-sheet reading error. The collar definition is not a cause: every source used the chin. The one exception is greenR22, whose beard hides the torso top; a "visible torso" read there gives 0.77 instead of 1.11.

## Verdict
- **Torso height: OFF by +17 %** (ours 1.05 vs Rick 0.90 HW, outside Rick's IQR). This is more than the 5 % threshold, and 3 of the 4 independent passes agree (C16_TW, the C16_PROPORTIONS first pass, this pass).
- **Legs: -5 %** (1.14 vs 1.20 HH, inside Rick's wide IQR). The LEGX -110 proposal (+13 %) is **NOT confirmed** as a separate fix. The leg gap is the same 0.15 HH that the torso has too much.

## Proposal (INFERRED mapping, no code changed)
- Raise the hem by ~0.15 HH and keep the feet where they are.
- cast.py notes 430 texture rows per head height (r8b), so this is about 65 rows: **HEMY 545 -> ~480 for all four kinds, HIP_ROW 520 -> ~455**.
- The legs then start 65 rows higher and gain the same 0.15 HH, reaching ~1.29 HH, in Rick's range.
- **Do not also apply LEGX -110.** Together the legs would reach ~1.45 HH.
- Check on one rvk still:
  - the visible torso reads ~0.90 HW and the legs 1.2-1.3 HH;
  - the outfit traces (v from the collar) still sit right: belts and pockets should compress with the torso;
  - the leg tops stay covered by the rounded hem when turning.
- Tunic / robe / long-coat roles keep a longer body (Rick 1.28 HW): use the sil classes (tunic_flare, robe_*) for them, not the capsule hem.
