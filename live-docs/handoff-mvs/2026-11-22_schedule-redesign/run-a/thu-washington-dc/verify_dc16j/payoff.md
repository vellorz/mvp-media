# dc16j verifier: PAYOFF / STORY / POSTER (fix round 3)

Video: /root/dc/out/dc16j/dc16j_2k.mp4.
- sha256 fa7116344e5c... matches COMMON.
- 2087 frames, 69.57 s.

Evidence files are in /tmp/claude-0/-home-user/877f8fa9-7000-5716-b5f5-ac1a726c6b02/scratchpad/p16j/:
- S18: s18_strip.jpg, s18_crop.jpg, s18_zoom2.jpg, yes_1700.png, sm.jpg (phone size);
- writing: write_ov.jpg, w_crop.jpg, c14.jpg;
- other shots: s15.jpg, s11.jpg, s19*.jpg, g19.jpg (dc16g S19), sheetA/B.jpg;
- poster: res.json, an.out, full*.png, unw*.png, end.jpg.

## Unchanged inputs (verified)
- **Audio:** the decoded audio of dc16j is identical to dc16g (16 kHz mono md5 8635e233... for both).
- **post.json:** captions, font_px and payoff_grade are identical to dc16g; only the grade block differs.
- **posterquad.json:** frozen_dc16j and frozen_dc16g are byte-identical (cmp).
- **VO and caption beat times** are therefore unchanged from dc16g (VO offset 0.102 s).

## Captions vs VO
- The caption words were compared with the script VO (difflib, after normalising "seventeen" to "17"): 237 of 237 words, 0 differences.
- The clerk line is in curly quotes and "17" is shown as digits, as the script says.

## S7b (the dc16g CRITICAL): S18 stamps YES, now FIXED
Frames below were checked at full 2K (crops in s18_crop.jpg and s18_zoom2.jpg).
- **The proclamation now lies flat.** It is a foreshortened sheet with "PROCLAMATION" and ruled lines, lying on a dark leather blotter pad on the desk top (f1674-1724).
- **Wind-up (f1678):** the stamp is raised and tilted, with its red rubber face pointing down.
- **Contact (f1680):** the stamp block sits level on the sheet, face down, with the red face on the paper.
- **Imprint:** there is no red mark on the sheet at 1674-1680. A red circled "YES" is under the stamp from f1682. The dust puff hides part of it from 1682 to 1690. It is clearly readable at 2K from 1694 to 1724: letters about 10 px tall, ring about 96x28 px at 2K (f1700).
- The stamp then hovers just above the imprint, and the desk calendar runs 28 > 29 > 30 > Oct 2 > Oct 3.
- **Script row S18 ("stamps YES on 'yes'")** is now met. The caption "yes" runs f1682-1692, on the contact and imprint frames.
- **Phone size (dc16j_small.mp4, f1690/1700/1712, sm.jpg):**
  - The imprint is about 36x10 px and the letters are about 4 px tall.
  - At normal viewing it reads as a small red oval stamp mark next to the calendar; "YES" can be made out only when magnified 4x.
  - The caption "yes" carries the word.
  - From about 1712 the calendar and the inkwell quill cover the right end of the imprint (the "S" is hidden at 1724).
  - Minor FAIL (S7c).

## Writing actions
| Shot | Frames checked at 2K | What happens |
|---|---|---|
| S01 | 6, 30, 54 | The mitten is held above the page and the quill tip touches the sheet. The ink lines under the tip grow from 1 short line (f6) to 2 (f30) to several (f54). |
| S10 | 900, 930, 966 | The tip is on the right-hand sheet and the lines grow under it. The finished "Dear Sir," sheet lies beside it and the stack grows on each "wrote". |
| S13 | 1320, 1350, 1380 | The tip is on the page and the lines under it grow. Her face goes from worried to determined by "Not her" (f1386). |
| S14 | 1394, 1414, 1436 | Close-up: the tip is on "Dear Sir," and the dashed words grow from 1 dash to 2 rows to 4 rows, each ending at the tip. |

Minor cosmetic note, not counted: the S14 dashes have a stitched or jagged top edge at 2K (f1414, f1436).

## Shot list rows vs pictures
Checked on the f6j samples (sheetA, sheetB, s11, s15, s19):
- **Shown as written:** S01, S02 (letters thrown, crumpled balls in the bin at f144), S03 (crosses on the board at "had"), S04, S05, S06, S07 (lamb), S08, S09, S10, S11 (presidents toss, "Nope", the map tears in two at 1194-1218, the window flares red at 1230 on "war"), S12, S13, S14, S15 (1846 > 1854 > 1861 > 1863), S18, S20, S21.
- **S19 is not as written:** "a woman brings a pie; lands wide on 'table'".
  - The pie is already on the table from about f1776.
  - The woman appears empty-handed at the far end of the table from about f1848 (f1870 at 2K). She does not carry or bring anything.
  - At "table" (f1880-1890) the frame is the foreground blue soldier medium shot with the table behind, not a wide landing.
  - dc16g staged S19 the same way (g19.jpg), so this is not a regression; it was not raised in the dc16g payoff report.
  - Minor.

## Year markers (rule 327)
- The VO names no calendar year; it says "for 17 years".
- S15: the wall calendar reads 1846 (1440) > 1854 (1452) > 1861 (1464) > 1863 (1476). It holds through the dissolve into S16 (1488) and the wall is never bare.
- S18: the desk calendar runs Sept 28 (1674-1690) > 29 > 30 (1700) > Oct 2 (1712) > Oct 3 (1724-1732), matching "less than a week".
- PASS.

## Poster ending (S21 re-rendered: turkey texture)
Same an.py as the dc16g round:
- **In frame:** 2031-2086 (56 f). At 2086 the quad spans x 304-1138 and y 433-1687, the same as dc16g. The cream border, "WASHINGTON, D.C." and "U S A" are visible (end.jpg, f2086). The poster is in the dining-room scene past her framed "Dear Sir" letter (f1990), with no "on your wall".
- **Colour vs the shop file:**
  - mean |RGB| 4.47-6.16;
  - dE76 3.44-4.53;
  - dE95 11.5-14.1;
  - SSIM 0.913-0.930;
  - correlation 0.990-0.993;
  - 0 % clipped;
  - bias at 2086 (-1.71, -2.15, -1.61);
  - block max 10.5-12.4;
  - sharpness 0.38-0.66.
- **Landing:** speed 0.16 % W/f at 2054, then 0.10 or less. The caption "writing." starts at 2053. The poster is held 33 f and the video ends 1.107 s after "writing".
- **Brightness 2030-2086:** p98 0.869-0.909, with 0 of 57 frames under 0.86. Mean luma 0.510-0.529, largest step 0.0026, near-black 0.49 % or less.
- **Violet:** 0.451 % at 2086 (dc16g 0.457 %). Not worse; accepted.

## dc16g FAILs re-checked
| dc16g row | dc16j evidence | Status |
|---|---|---|
| S7b CRITICAL: upright card, no YES | Flat sheet on a blotter. Face-down contact at f1680. Red circled YES from f1682, clear at 2K 1694-1724. | **FIXED** |
| P11 poster brightest (320 [G]) minor | Poster 0.451 vs room 0.559 (2077-2086), unchanged | NOT fixed |
| P12 lamp over the frame corner, globe unoutlined, minor | Lamp still overlaps the bottom-left frame corner at 2086 (end.jpg) | NOT fixed |

No regressions found in the payoff slice for the 15 re-rendered shots.

## Table
| ID | Result | Evidence |
|---|---|---|
| S7b S18 stamps YES on a flat proclamation | PASS (dc16g CRITICAL fixed) | flat sheet on blotter; face-down contact f1680; YES imprint from f1682, legible at 2K 1694-1724 (~96x28 px) |
| S1 Hook in line 1 from t=0 | PASS | caption "One" f0; VO 0.10 s; editor writing f6-54 |
| S2 "You see" 3-8 s | PASS | 5.42 s (caption f162) |
| S3 Doubter 8-15 s | PASS | "Oh no, it's the turkey lady again." 14.06 s (f421), S05 |
| S4 One person with a goal | PASS | editor writes in S01/S10/S13/S14; pins "ONE DAY OF THANKS" in S08 |
| S5 Escalations | PASS | 39.9/47.5/57.2 % (audio identical); S11 Nope x3, map tears 1194-1218, red window 1230 |
| S6 Turn | PASS | 72.5 %; S13 worried > determined (1320 > 1386); S14 writing grows |
| S7 Reveal 70-90 % | PASS | "yes" 80.6 % = f1682; contact f1680; imprint f1682 |
| S7c YES readable at phone size | FAIL (minor) | 540x960: ring ~36x10 px, letters ~4 px, reads as a red stamp mark; calendar/quill hide the "S" from ~1712 (1724) |
| S8 Payoff on last word, on the poster | PASS | "writing." f2053; landing 0.16 % W/f at 2054 |
| W1 S01 writing | PASS | tip on sheet; lines grow f6 > 30 > 54 |
| W2 S10 writing | PASS | tip on sheet; lines grow f900 > 930 > 966 |
| W3 S13 writing | PASS | tip on sheet; lines grow f1320 > 1350 > 1380 |
| W4 S14 writing close-up | PASS | dashes end at the tip, 1 > 8 > 16+ dashes (1394/1414/1436) |
| SL Shot list rows as written | FAIL (minor) | S19: pie already on the table (~1776); woman empty-handed at 1848-1886; no wide landing on "table" (f1880-1890); same in dc16g |
| Y1 Year markers (327) | PASS | S15 1846 > 1854 > 1861 > 1863 (1440-1476); S18 Sept 28 > Oct 3 |
| C1 Captions match VO | PASS | 237/237 words, 0 differences |
| P1 In scene, no "on your wall" | PASS | S21 dining-room wall, past the framed letter (f1990) |
| P2 Whole poster incl. border + bottom text | PASS | in frame 2031-2086; border, title, "U S A" |
| P3 No crop or zoom | PASS | full file projected, 834 px wide at 2086 |
| P4 True colour vs shop file | PASS | dE 3.44-4.53, SSIM 0.913-0.930, corr 0.990 or more, bias 2.2 or less, 0 % clip |
| P5 Sharp | PASS | 0.38-0.66 |
| P6 Held | PASS | 33 f settled |
| P7 End within 1.2 s of the last word | PASS | 1.107 s |
| P9 Ending p98 0.86 or more | PASS | 0.869-0.909, 0/57 under |
| P10 No flash or black | PASS | step 0.0026, near-black 0.49 % or less |
| P11 Poster brightest (320 [G]) | FAIL (minor) | 0.451 vs room 0.559; not fixed |
| P12 Frame unobstructed / lamp | FAIL (minor) | lamp over the bottom-left frame corner at 2086; not fixed |
| V1 Violet ink | accepted (not worse) | 0.451 % vs 0.457 % in dc16g |

Count: 29 rows: 24 PASS, 1 accepted, 4 FAIL.
- 0 CRITICAL.
- 4 minor: S7c, SL, P11, P12.

The dc16g CRITICAL S7b is fixed.

**Verdict: PASS for the payoff slice, with minors.** The reveal now reads (stamp face-down on a flat proclamation, YES imprint). At phone size the YES is a small red mark, and the word is carried by the caption.
