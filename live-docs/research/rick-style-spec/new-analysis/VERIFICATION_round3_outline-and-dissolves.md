# Verification round 3: outline ring and dissolve fits

Date 2026-11-19. Tools unmodified. Scratch and evidence: `/root/work/verify3/` (debug images `dbg/`, frame strips `strips/`, my blendfit re-runs `blend/VID/`, extracted frames `frames/`).

## Summary

| check | counted | agree |
|---|---|---|
| outline status/median/fill (own box) | 18 | 17 (94.4 %) |
| blendfit_auto re-run = recorded auto (exact) | 17 | 17 |
| by-eye vs auto (start and len within 2 f) | 17 | 11 |
| by-eye vs record (joins.verified.csv) | 17 | 15 |

Median dissolve length: by eye 5 f, auto 7 f, record 7 f. My eye is systematically about 2 f shorter than the auto fit [definition: auto counts w 0.03-0.97 including eased tails].

## Part 1: outline, sampled shots

| video | shot | frame | my box | same head | recorded (status, clean, median px, fill %W) | mine | agree |
|---|---|---|---|---|---|---|---|
| 21 | 1 | 19 | [95, 345, 490, 710] | yes | ok, 12, 22.5, 32.13 | ok, 12, 22.5, 32.13 | yes |
| 21 | 3 | 121 | [365, 275, 545, 440] | yes | unreadable, 7, 5.0, 15.46 | unreadable, 7, 5.0, 15.46 | yes |
| 21 | 13 | 1131 | [325, 775, 715, 1150] | yes | unreadable, 4, 25.0, 30.09 | unreadable, 4, 25.0, 30.09 | yes |
| 21 | 18 | 1671 | [195, 655, 890, 1245] | yes | unreadable, 5, 17.0, 57.59 | unreadable, 5, 17.0, 57.59 | yes |
| 22 | 1 | 70 | [934, 850, 978, 905] | NO | ok, 25, 2.0, 4.26 | unstable, 11, 21.0, 2.04 | yes |
| 22 | 4 | 315 | [255, 760, 590, 995] | yes | unreadable, 0, None, 28.8 | unreadable, 0, None, 28.8 | yes |
| 22 | 7 | 987 | [255, 765, 465, 935] | yes | ok, 26, 4.0, 16.76 | ok, 26, 4.0, 16.76 | yes |
| 22 | 14 | 1489 | [108, 795, 328, 955] | yes | ok, 11, 5.0, 17.96 | ok, 11, 5.0, 17.96 | yes |
| 23 | 2 | 168 | [398, 780, 680, 985] | yes | unreadable, 7, 11.0, 23.52 | unreadable, 7, 11.0, 23.61 | yes |
| 23 | 5 | 525 | [640, 735, 1075, 1015] | yes | ok, 8, 18.0, 37.41 | ok, 8, 18.0, 37.41 | yes |
| 23 | 8 | 780 | [715, 690, 1080, 955] | yes | unreadable, 4, 5.5, 32.31 | unreadable, 4, 5.5, 32.31 | yes |
| 23 | 20 | 1627 | [355, 625, 725, 895] | yes | unreadable, 4, 18.0, 24.72 | unreadable, 6, 19.0, 31.48 | yes |
| 24 | 1 | 142 | [308, 860, 442, 967] | yes | ok, 24, 9.5, 11.57 | unstable, 32, 3.0, 9.07 | NO |
| 24 | 4 | 590 | [590, 865, 815, 1112] | yes | ok, 12, 5.0, 18.89 | ok, 12, 5.0, 18.89 | yes |
| 24 | 17 | 1595 | [245, 640, 820, 1080] | yes | unreadable, 0, None, 53.24 | unreadable, 0, None, 53.15 | yes |
| 25 | 1 | 13 | [370, 730, 712, 995] | yes | unreadable, 3, 9.0, 29.07 | unreadable, 3, 9.0, 29.07 | yes |
| 25 | 5 | 508 | [285, 735, 520, 940] | yes | ok, 12, 10.5, 20.46 | ok, 12, 10.5, 20.46 | yes |
| 25 | 7 | 584 | [362, 795, 582, 990] | yes | ok, 10, 6.0, 18.43 | ok, 10, 6.0, 18.43 | yes |

Notes per shot:

- 21 s1 f19: ok/ok identical; green scans only on right cheek, plain ink outline (thick ~22 px). (debug `/root/work/verify3/dbg/21_s1_f19.png`)
- 21 s3 f121: both unreadable (7 clean). (debug `/root/work/verify3/dbg/21_s3_f121.png`)
- 21 s13 f1131: both unreadable (4 clean). (debug `/root/work/verify3/dbg/21_s13_f1131.png`)
- 21 s18 f1671: both unreadable (5 clean). (debug `/root/work/verify3/dbg/21_s18_f1671.png`)
- 22 s1 f70: Two tiny back-of-head figures (far crowd). My box was the right figure (22 px fill): unstable. Record head = left grey-helmet figure (box 790,840,870,920). Tool on my by-eye box 798,843,852,914 around the record head: ok, 25 clean, median 2.0 px, fill 46 px = 4.26 %W, identical to the record, so the tool reproduces. But the debug image shows the fill is stone wall + helmet (leaked into the wall), the 25 green scans are on a mortar line / wall edge, not on a head outline: I judge the recorded ok to be a false positive. (debug `/root/work/verify3/dbg/22_s1_f70.png`)
- 22 s4 f315: both unreadable, 0 clean (armour/helmet general, no plain outline passes). (debug `/root/work/verify3/dbg/22_s4_f315.png`)
- 22 s7 f987: ok/ok identical (26 clean). Top-row greens lie on the thin ink line between face and headband (ink, not hair); left and lower-right greens on plain outline [uncertain on top row]. (debug `/root/work/verify3/dbg/22_s7_f987.png`)
- 22 s14 f1489: ok/ok identical (11 clean); chose left general (slightly larger fill); same head as record. Greens: right cheek and lower-left, plain ink. (debug `/root/work/verify3/dbg/22_s14_f1489.png`)
- 23 s2 f168: both unreadable (7 clean), fill 254 vs 255. (debug `/root/work/verify3/dbg/23_s2_f168.png`)
- 23 s5 f525: ok/ok identical (8 clean). Greens lie on plain ink on lower-left and one at hat/face junction on top right. (debug `/root/work/verify3/dbg/23_s5_f525.png`)
- 23 s8 f780: both unreadable (4 clean). (debug `/root/work/verify3/dbg/23_s8_f780.png`)
- 23 s20 f1627: both unreadable (record 4 clean, mine 6). Record box (340-580 wide) is narrower than the head (355-725), fill 267 vs 340 px; same class. (debug `/root/work/verify3/dbg/23_s20_f1627.png`)
- 24 s1 f142: Same head. My box included the cap, so the fill segmentation locked onto the white cap crown (debug image), jitter 3/10/10 = unstable. Record box (280,850,450,1030) covers the face: ok 9.5. With my own second by-eye box on the face (296,848,455,985) the tool gives ok, 24 clean, median 9.5, fill 125 (= record), but there the right-side greens lie on the hair crescent. Cause: box choice (box dependence of the fill) plus known hair limit. I believe the record number is reproducible but contaminated by hair. (debug `/root/work/verify3/dbg/24_s1_f142.png`)
- 24 s4 f590: ok/ok identical (12 clean). Greens on plain outline vs chair/grass. (debug `/root/work/verify3/dbg/24_s4_f590.png`)
- 24 s17 f1595: both unreadable, 0 clean (wide hat, brown-on-dark). (debug `/root/work/verify3/dbg/24_s17_f1595.png`)
- 25 s1 f13: both unreadable (3 clean). (debug `/root/work/verify3/dbg/25_s1_f13.png`)
- 25 s5 f508: ok/ok identical (12 clean). Greens left (vs sky) and lower right, plain ink; one at hat brim junction. (debug `/root/work/verify3/dbg/25_s5_f508.png`)
- 25 s7 f584: ok/ok identical (10 clean). 8 of 10 greens plain ink vs sky/clouds; 2 on hair/hat edge (upper-left hair/face junction, upper-right hat band end). (debug `/root/work/verify3/dbg/25_s7_f584.png`)

### Disagreements (outline)

- **22 s1 (different head)**: my box was the right of two tiny back-of-head figures, record is the left grey-helmet figure. On the record head (my own by-eye box 798,843,852,914) the tool returns the recorded numbers (ok, 25 clean, 2.0 px, 4.26 %W), so by the stated rule it agrees (counted agree). Cause: box choice. I believe the recorded value is NOT a valid outline: the debug image `/root/work/verify3/dbg/22_s1_leftHead.png` shows the fill leaked into stone wall, the green scans lie on a mortar/wall edge. Tool defect (fill leak), not a human judgement.
- **24 s1 (same head, counted disagree)**: my box included the cap, so the fill locked onto the white cap crown (`dbg/24_s1_f142.png`): unstable (3/10/10). Cause: box choice and box sensitivity of the fill segmentation. With a face-centred by-eye box (296,848,455,985) the tool gives the recorded ok 9.5 px, 125 px fill. I believe the record reproduces with a face box, but its green scans there include the hair crescent (`dbg/24_s1_loose.png`), so the 9.5 px is contaminated.
- 23 s20 agrees in class (both unreadable) but the record box is narrower than the head (fill 267 vs 340 px).

### Green scans: plain ink or hair/hat/collar (from my debug images)

Of my 7 ok heads (21 s1, 22 s7, 22 s14, 23 s5, 24 s4, 25 s5, 25 s7): **6 have green scans only on plain ink outline** (22 s7: its top-row scans lie on the thin ink line between face and headband, counted as ink [uncertain]) and **1 includes hair/hat** (25 s7: 2 of 10 scans on hair/hat edge, minority; the median stays on ink). Counting the two record-ok heads that were ok only in the record or on the record box: 24 s1 (face box) greens partly on the hair crescent, and 22 s1 is not a head outline at all. So 6 of 9 distinct ok heads are clean, 1 has a hair/hat minority, 1 is hair-contaminated, 1 is a false positive. Sample is small; the ok heads are mostly those where outline meets sky or plain background.

## Part 2: dissolves

n = joins whose type contains dissolve and len_f > 3 (10, 18, 3, 3, 4; seed 20261122+n; 21 and 24 have one more len>3 join that is not a dissolve [uncertain which n the brief meant]). Samples: 3, 5, 3, 3, 3 = 17.

| video | join | record [start,len] | auto recorded | auto re-run (flag) | by eye | auto reproduces | eye vs auto | eye vs record |
|---|---|---|---|---|---|---|---|---|
| 21 | 3 | [143, 7] | [143, 6] | [143, 6] (ok) | [144, 5] | yes | yes | yes |
| 21 | 8 | [557, 6] | [557, 5] | [557, 5] (ok) | [557, 5] | yes | yes | yes |
| 21 | 11 | [965, 8] | [965, 8] | [965, 8] (ok) | [966, 7] | yes | yes | yes |
| 22 | 1 | [140, 9] | [141, 8] | [141, 8] (ok) | [142, 6] | yes | yes | NO |
| 22 | 3 | [236, 6] | [235, 7] | [235, 7] (ok) | [236, 5] | yes | yes | yes |
| 22 | 7 | [1100, 10] | [1101, 10] | [1101, 10] (ok) | [1101, 9] | yes | yes | yes |
| 22 | 9 | [1210, 9] | [1210, 8] | [1210, 8] (ok) | [1212, 5] | yes | NO | NO |
| 22 | 18 | [1961, 7] | [1961, 8] | [1961, 8] (low) | [1963, 5] | yes | NO | yes |
| 23 | 5 | [567, 7] | [566, 8] | [566, 8] (ok) | [568, 5] | yes | NO | yes |
| 23 | 11 | [1005, 5] | [1004, 8] | [1004, 8] (low) | [1005, 4] | yes | NO | yes |
| 23 | 12 | [1038, 6] | [1038, 7] | [1038, 7] (ok) | [1039, 4] | yes | NO | yes |
| 24 | 2 | [362, 8] | [362, 7] | [362, 7] (ok) | [362, 7] | yes | yes | yes |
| 24 | 3 | [517, 6] | [517, 6] | [517, 6] (ok) | [517, 4] | yes | yes | yes |
| 24 | 4 | [658, 6] | [658, 4] | [658, 4] (ok) | [658, 4] | yes | yes | yes |
| 25 | 2 | [266, 10] | [266, 9] | [266, 9] (ok) | [267, 8] | yes | yes | yes |
| 25 | 5 | [543, 6] | [542, 7] | [542, 7] (ok) | [544, 4] | yes | NO | yes |
| 25 | 12 | [1736, 7] | [1738, 7] | [1738, 7] (low) | [1736, 6] | yes | yes | yes |

By-eye rule: first frame where the incoming picture is visible, last frame where the outgoing one is still visible, judged on strips `/root/work/verify3/strips/VID_jN.jpg` (8 frames before to 8 after; `z22_j9`, `z24_j4` enlarged). Re-run CSVs: `/root/work/verify3/blend/VID/joins_blendfit_auto.csv`.

### Disagreements (dissolves)

- 22 join 1 (record [140, 9], auto [141, 8], eye [142, 6]): eye 142-147 (6 f); record 140-148 (9 f); auto 141,8. Eased tails; eye length 3 f shorter than record -> not within +-2 on length.
- 22 join 9 (record [1210, 9], auto [1210, 8], eye [1212, 5]): eye 1212-1216 (5 f); record 1210,9, auto 1210,8 (eased S-curve w 0.05 at 1210..0.99 at 1218). First/last 2-3 frames are w<0.2 and not visible to me. Definition/threshold, not motion.
- 22 join 18 (record [1961, 7], auto [1961, 8], eye [1963, 5]): Fireball in both pictures; auto flag low (not monotonic). Eye judged outgoing by the foreground rim (last visible 1967) and incoming by the figure (first 1963).
- 23 join 5 (record [567, 7], auto [566, 8], eye [568, 5]): eye 568-572 (5); auto 566,8 (w 0.03 at 566, 0.15 at 567...). Faint ends only.
- 23 join 11 (record [1005, 5], auto [1004, 8], eye [1005, 4]): auto flag low (B not clean, w overshoots to 1.08). Eye 1005-1008 (4 f); record 1005,5.
- 23 join 12 (record [1038, 6], auto [1038, 7], eye [1039, 4]): eye 1039-1042 (4 f); auto 1038,7; record 1038,6.
- 25 join 5 (record [543, 6], auto [542, 7], eye [544, 4]): eye 544-547 (4 f); auto 542,7; record 543,6.

Cause for all of them: **definition/threshold** (auto counts the eased 0.03-0.2 tails, which I cannot see), plus two low-confidence auto fits (22 j18, 23 j11, 25 j12) where the tool itself flagged problems. No motion-compensation failure seen. Which side: for "visible dissolve length" I believe my eye values (about 2 f shorter); for a reproducible w-threshold length I believe the auto fit, which reproduced exactly 17/17. Neither is wrong; they measure different things. Record and auto differ on 22 j1 (140,9 vs 141,8) and 22 j9 only by the same tail effect.
