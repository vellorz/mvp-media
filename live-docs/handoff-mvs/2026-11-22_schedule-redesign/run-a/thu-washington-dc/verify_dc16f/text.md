# dc16f verifier: TEXT / CAPTIONS slice
Video: /root/dc/out/dc16f/dc16f_2k.mp4. sha256 913154c5...24ce88 (matches COMMON), 2087 frames.

Evidence I produced myself:
- The post record `captions` (194 cards) are **byte-identical to dc16** (the JSON compares equal; only `grade` differs). Words, timing, dwell, gaps and punctuation therefore cannot have changed.
- The frozen facebox15.json differs from dc16's on frames 190-234, 280-302, 369-410, 536-559, 1103-1118, 1151-1179, 1217-1230, 1484-1598 and 1726-1980 (the new boxes). I ran the frozen `capbase()` with the frozen font on all 194 cards: **4 cards are off 0.717 H**, and **0 cards have a glyph box that meets a face box** on any frame.
- VO offset in the dc16f mix, by envelope cross-correlation against vo_trim.wav: +0.10 s (dc16 was +0.102). The remix did not move the VO.
- I looked at 2K frames 192, 196, 200, 205, 230, 237, 245, 249, 1153, 1158, 1162, 1164, 1167, 1170, 1176, 1221, 1224, 1226, 1470, 1484, 1486, 1488, 1491, 1690, 1991, 1992, 1993, 1996 and 2060, plus every 12th f6f frame (0-2076, six contact sheets of the caption band 0.42-0.86 H).

| ID | PASS/FAIL | evidence |
|---|---|---|
| T1 Caption words = VO/script | PASS | The cards are identical to dc16, which had 237 = 237 words in order. The script says "seventeen" and the card shows "17", as the script note asks. |
| T2 Caption timing vs VO | FAIL (minor), not fixed | The cards are identical and the VO offset is the same (+0.10 s vs +0.102). So the dc16 numbers stand: 0 cards late on the word file, and 2 cards over +2 f on acoustic onsets ("a land" 1749, "Then a" 980). |
| T3 Hard swaps, no gaps; dwell 4-16 f | FAIL (minor), not fixed | Identical cards: 18 gaps (84 f, the largest 1480-1492 = 12 f) and 24 cards at 17 f. |
| T4 Words per card | PASS | 151 of 194 cards (77.8 %) hold 1 word; the maximum is 2. |
| T5 Punctuation follows the script | FAIL (minor), not fixed | Identical cards, so the same 7 differences: "back then," / "groan." / "Each time," / "thing," / "the same day" / "writing." + "For 17" / "Thursday." + "All". |
| T6 Style and size | PASS | Unchanged Montserrat Black, white with a black stroke, single line, centred. Checked on the sheets and at 2K (245, 1224, 1993). |
| T7 Baseline stays at 0.717 H | FAIL (minor), **worse** | Now 4 cards are off the line (dc16 had 2). "nope." 1153-1166 is at 0.763, "Then the" 1167-1175 at 0.816, "and went" 1219-1227 at 0.657 and "because" 1990-1998 at 0.804. The new S11 boxes make the line hop three times in 23 frames: 0.763 to 0.816 to 0.717 ("whole", 1176). That is 118 px down, then 136 px back up, and it is visible at 2K on 1158, 1167 and 1176. |
| T8 No caption glyph on any face (344/288 [C]) | PASS | Recomputed with the new boxes, 0 of 194 cards clash. At 2K: S03 196/200/205 "each state" sits on the vest, with face box bottom 1725 px and white glyph top 1760 px. S03 237/245/249 "for"/"Thanksgiving," is on the vest under the chin. S11 1153-1164 "nope." is on the desk/torso, clear of the goatee and pipe. 1167/1170 "Then the" is clear of the head. 1221-1226 "and went" is on the wallpaper above the hat. S16 1484-1491 falls in a caption gap (1480-1492), so no card is on screen. S21 1991-1996 "because" is on the tablecloth, below the kid's chin. My sheet pass found no glyph on a face. |
| T9 Rule 344 staging: column 0.37-0.63 W faces end above 0.665 H; move baselines only as a last resort | FAIL (CRITICAL by the [C] label; low viewer impact), **worse** | On the new boxes, 50 frame-faces break the staging test (dc16 had 21): S03 192-205 (bottoms 0.673-0.675) and 237-249 (0.668), S11 1158-1164 (0.666) and 1221-1226 (0.84-0.86), S16 1484-1491 (0.665-0.668, no card on screen), S21 1991-1992 (0.671-0.684). The camera was not restaged. The fix moves the baseline again (T7). |
| T10 Caption vs props | FAIL (minor), partly fixed | Fixed: "writing." at 2060 now sits clear under the poster frame's bottom moulding (2K crop), with the poster and "USA" untouched. Not fixed: "years." at 1470 still overlaps the bottom border of the 1863 calendar card (2K crop). |
| T11 Year markers follow the narration (327 [C]) | PASS | The calendar runs 1846 (f6f 1440), 1854 (1452), 1861 (1464) and 1863 (1476) under "For 17 years" (1437-1479). That matches SCRIPT_GATE fact 9 (1846-1863). The S18 desk calendar runs SEPT 28 (f6f 1680-1704), 30 (1716) and OCT 3 (1728) under "yes in less than a week", which matches fact 11 (Sept 28 letter, Oct 3 proclamation). |
| T12 Sign spelling and period sense | PASS | "THE UNITED STATES" (1176, 1188), "LADY'S BOOK / NOVEMBER" (f6f 588-624), "PROCLAMATION / A DAY OF THANKSGIVING / the last Thursday of November" (1690) and the poster's "USA" (2060). No misspellings. |
| T13 Planned on-screen text (map card, YES stamp) | FAIL (minor), not fixed | S08 is unchanged: the note is blank at f6f 720, with no "ONE DAY OF THANKS". S18 at 1690 (2K) still shows a white puff on the president's chest and no legible YES. |
| T14 No logos / real-brand text | PASS | None in the 174 sheet frames or the 2K frames. The poster is the shop's own art. |
| T15 No real-person likeness / names | PASS | The re-rendered shots S03, S04, S16, S19 and S20 add generic clerk, mailman, townsfolk and family faces only (sheets 192-410, 1484-1598, 1740-1980). No one is named on screen. |
| T16 Script facts vs screen | PASS | Hook "One" from frame 0. The years and dates on screen match FINDINGS/SCRIPT_GATE facts 9-11. "Mary Had a Little Lamb" appears as "Mary / a Little / Lamb." (f6f 636-660), which fits the script. |
| OWNER 1 (text-slice part) | PASS (partial) | VO pace 3.451 w/s (the VO is unchanged). The shot table was not re-scored here. |

## dc16 FAILs re-checked
| dc16 ID | Was | Now |
|---|---|---|
| T2 timing | minor | **Not fixed**: the cards are identical and the VO offset is the same. |
| T3 gaps/dwell | minor | **Not fixed**: identical. |
| T5 punctuation | minor | **Not fixed**: identical. |
| T7 baseline hops | minor | **Not fixed, worse**: 4 cards, with a triple hop at S11 1153-1176. |
| T9 rule 344 staging | CRITICAL (label) | **Not fixed, worse**: 50 frame-faces vs 21. |
| T10 caption vs props | minor | **Partly fixed**: the poster frame is clear at 2060; "years." still sits on the calendar border at 1470. |
| T13 map card / YES | minor | **Not fixed**. |

## Regressions / other defects
- S11 1153-1176: the caption line jumps 0.763, then 0.816, then 0.717 within 23 frames. This is new in dc16f.
- S16 1484-1491: the new townswoman's face sits in the caption column at 0.665-0.668 H. It is harmless only because the 12 f caption gap covers it.
- S18 1684-1698: the white puff in place of the YES stamp is unchanged.
- I found no new spelling, logo or face clash in the five re-rendered shots.

Count: 17 rows (T1-T16 plus OWNER1). 9 PASS (T1, T4, T6, T8, T11, T12, T14, T15, T16), 1 partial (OWNER1) and 7 FAIL. The 7 FAILs are 1 CRITICAL by label (T9) and 6 minor (T2, T3, T5, T7, T10, T13).

VERDICT: FAIL
Criticals: T9 rule 344 staging [C] (the camera was not restaged and the fix moves baselines; 50 frame-faces). No caption touches a face, so viewer impact is low and owner acceptance of the last-resort clause would clear it.
Minors: T2 timing, T3 gaps/dwell, T5 punctuation, T7 baseline hops (worse, triple hop at S11 1153-1176), T10 "years." on the calendar border at 1470, T13 missing map-card/YES text.
