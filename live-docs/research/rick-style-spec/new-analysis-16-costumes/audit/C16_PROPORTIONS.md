# C16 torso proportions: Rick vs ours (MEASURED)

**Label: MEASURED** (by eye, one method, both groups on the same sheet). Error about ±5 % per reading; n=8 per group.
Sheet: `c16_proportions_rick_vs_ours.jpg` (top row Rick, bottom row ours; the lines drawn are the readings).

## Method
- Rick: 1080x1920 frames from the reference videos. Ours: rvk6 Blender renders (customs and hats sheets from the project stills, rvk6d sheet from tegld4).
- Every figure is cropped and scaled so the head width is about 110 px. All 16 readings were taken on that one sheet, so both groups use the same method.
- HW = head width (outer ink edge). HH = HW/1.04 (T019 head W:H).
- Torso top = chin (the bottom of the head disc). Hem = the bottom of the body shape. Foot = the bottom of the sole.
- Widest = the widest torso span, outline included, arms and props left out. Chest = the span about 25 % of the way down the torso.
- Ratios: wide/HW, chest/HW, torsoH/HH, legs/HH (hem to sole), torso H/W = (torsoH/HH)/(wide/HW)/1.04.

## Table (median [IQR])
| | wide/HW | chest/HW | torsoH/HH | legs/HH | torso H/W |
|---|---|---|---|---|---|
| Rick capsule n8 | .77 [.74-.83] | .69 [.67-.74] | 1.04 [.98-1.09] | **1.28** [1.18-1.33] | 1.35 [1.30-1.41] |
| Ours rvk6 n8 | .78 [.75-.83] | .71 [.68-.76] | 1.02 [1.01-1.10] | **1.11** [1.03-1.19] | 1.28 [1.10-1.38] |

Rick: farmer05 .79/.70/.99/1.37, doctor21 .73/.64/1.03/1.18, tophat23a .78/.68/1.08/1.09, small23 .94/.86/.89/1.37, tophat23b .65/.60/.95/1.29, cap24 .75/.69/1.05/1.27, guard02 .75/.70/1.13/1.32, capt25 .95/.88/1.41/1.18.
Ours: customsA .90/.85/1.03/1.09, sailorB .74/.69/1.16/1.20, vestC .75/.67/1.01/1.03, vestD .77/.71/1.01/1.03, blueF .78/.71/1.08/1.20, greenG(round) 1.04/.93/1.00/1.18, sailorI .67/.64/1.15/1.13, greenK .81/.73/.92/.97.
Rick tunic/flare class (#22, read in the earlier crop pass, not on this sheet): wide about .86, torsoH about 1.34, legs about 1.07. Our "round" kind (greenG, 1.04) is wider than any Rick capsule (max .95).

## Verdict
- **Torso width matches** (+1 % widest, +3 % chest, both inside the IQR). Ours is **not narrower**. The earlier findings that ours was narrower (F2 .51-.64; T008/T019 .65-.71) do not hold on these rvk6 renders.
- **Torso height matches** (-2 %). Our torso is slightly squatter in H/W (1.28 vs 1.35, inside the IQR).
- **Legs are about 13 % short** (1.11 vs 1.28 HH, about 0.17 HH). This is the only real gap. Caveat: the shortest legs (vestC/D, greenK) are low-angle or indoor shots, so foreshortening may account for part of the gap.
- Superseded: my first pass read each figure on its own crop and gave Rick torsoH .94 against ours 1.13. That pass used different chin and sole points for each crop. Do not use those numbers.

## Proposal (cast.py not edited)
1. GB widths and WK: **no change** for kid/tall/short.
2. WK['round'] 0.80 → about 0.72, so the round kind falls back to Rick's top end (.95). n=1, low confidence.
3. HEMY: **no change** (545). Torso height already matches. Lowering the hem would also force HIP_ROW to change.
4. Legs: lengthen by about 0.15 HH. That is about 0.06 m, or about 60 texture rows at head 0.43 m. Suggested: cast.LEGX / lib.LEGX -50 → about -110 (H1 1050 → 990 rows). This is INFERRED: the direction (more negative = taller legs) comes from the code comments. Check it with one still before adopting it.
5. lib.py HEADW 0.43: no change. All ratios are relative to the head.
