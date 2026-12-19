# Detroit round 3: verifier slice 3 of 6, TEXT AND SAFE AREAS

Audited file: `/root/det/out/det_r3_2k.mp4`. sha256 f4d263cf...8a2e (matches COMMON). The file is 1440x2560 at 30/1 fps, and ffprobe counts 1652 frames.
Post record: `det_r3_2k.mp4.post.json` has 164 cards and font_px 102. `det_r3_2k.mp4.capbase.json` gives the per-card baselines.
Master guide sha256 is 37670bcf3b3f... (confirmed). Rules read: guide d, l.4, m.4 and x.7; rulebook 9/186 (clone revision), 54, 212, 288 [C] and 314; scorecard T1-T7, S8, R09-R11 and R24.

## Method (all of my own; no builder probe is used as evidence)
- **Full 2K pixel scan.** I decoded all 1652 frames at 1440x2560. A caption pixel is white (min RGB >= 235) within 2 px of black (max RGB <= 35). For each card I kept the pixels present on >= 80 % of its frames, searched a window of baseline -160 to +60 px, and measured the fill box (top, bottom, left, right). Per frame I checked that each card's box carries caption pixels and that uncaptioned frames carry none.
- **Timing.** Lag is card start minus (word onset + 0.1 s) x 30. I confirmed the 0.1 s mix delay by cross-correlating `vo_final.wav` against `mix.wav`: 0.102 s. Caption words were aligned to `vo_final.wav.words.json` by difflib.
- **Speech.** I ran my own faster-whisper small.en transcription of `vo_final.wav` with word times.
- **Faces (T7).** I viewed all 276 sixth-frame samples on the 18 contact sheets. I took 2K crops (800 px tall, full width) of 74 frames where a face, the newspaper or the poster is near the caption, plus a per-frame clearance check of the measured caption boxes against `faceboxes.json` (all 1652 frames).
- **In-world text.** 2K crops at f126, f140, f354, f360, f1062, f1222-1232 and f1646 (poster bottom against the shop PNG). I made a montage of every 3rd frame of S18 (1314-1460).

## Round-2 FAILs re-checked

| Round-2 FAIL | Status | New evidence |
|---|---|---|
| T1 baseline (11 cards off the band) | **NOT FIXED, worse** | **31 of 164 cards** are off the 71.7 % band (28 outside S21): 10 at 76.5 %, 3 at 78.5 %, 2 at 65.5 %, 3 at 52.0 %, 2 at 45.0 % and 3 at 19.5 % (S21). That makes 29 baseline jumps outside S21, and 286 frames (17 %) with the caption off the band. Details are in the T1 row. |
| T5b gap 879-891 | **FIXED** | There are 0 gaps and 0 overlaps between cards (record and pixels agree). Every one of the 1637 card frames carries its caption pixels. The 15 tail frames 1637-1651 have at most 30 stray mask pixels (no caption). |
| T7 captions on faces [C] (S06, S09, S11, S14, S17, S18) | **FIXED** | 2K crops show the face clear in every case: S06 f444, f450, f456, f462 and f468; S09 f642 and f648 ("radio-guy" sits on the bow tie, below the chin); S11 f864, f870, f894, f900, f912 and f918 (on the belt); S14 f1122, f1128 and f1134; S17 f1302, f1308 and f1314 (on the bow tie); S18 f1320, f1344, f1350, f1434 and f1440. |
| S8 five numbers | NOT FIXED (known exception) | 1934, 8,000, 94, 26,000 and 19-16 are still 5 numbers. |
| Text vs speech ("bucks" missing, "champ") | **FIXED** | "bucks," now has its own card (289-301). My ASR places "bucks," at 9.56 s. "champs," is heard as "champs" at 23.00 s in my ASR run and in the word file. |
| Rule 212 punctuation (6 differences) | **FIXED** | The caption text matches the script word for word and mark for mark, except the deliberate digit forms (8,000 / 94 / 26,000 / 19-16,) and typographic quotes (“Football ... eat!”). |
| In-world text: ON AIR unreadable | **FIXED** | At f140 (2K crop) ON AIR reads whole. The sign is whole from about f132 to the end of S02. At f108-126 the right end is still hidden by the foreground pillar (f126 reads "ON AI"). |
| Scoreboard flip 4-6 f late | **FIXED** | The board reads 0 0 1ST QTR on f1222-1227 and 16 19 FINAL from f1228. The VO "19" onset is 1228.8 f and the "19-16," card starts at 1228. |
| Grey NO GAME low contrast (S18) | **Superseded by a new CRITICAL defect** | The S18 year calendars are no longer in the frame at all (see the in-world text row). |
| Other r2 defect: "8,000" on the cash hand-off | Fixed (prop) | No cash is in the band at f276 or f284. The seller's mitten hand touches the "8" at f284 (hand, not a prop or face). |

## Full audit

| ID | Result | Evidence |
|---|---|---|
| T1 caption box bottom 71.7 +-0.5 % H | **FAIL (CRITICAL)** | **On the band:** 133 of 164 cards. The measured fill bottom of the 97 band cards with no descender is 71.64-71.68 % (median 71.68). **Off the band:** 28 cards outside S21: was, a, were, radio-guy, thing, NBC,, 94, radio, stations,, people, on, a, Didn't, matter., They played, again and next at **76.5 %**; Thanksgiving,, the next, and except at **78.5 %**; baseball, holiday, and with at **65.5 %**; winning, pennant, and they never at **52.0 %**; and the and a few at **45.0 %** (mid-screen). That gives **29 jumps outside S21** (list: 393, 405, 414, 441, 450, 455, 461, 473, 480, 633, 664, 863, 929, 1112, 1131, 1147, 1301, 1332, 1336, 1344, 1364, 1369, 1384, 1389, 1395, 1401, 1408, 1428 and 1441) on 286 frames. In S18 the caption bounces 76.5 > 71.7 > 76.5 > 78.5 > 71.7 > 78.5 > 71.7 > 78.5 > 71.7 > 45.0 > 71.7 > 52.0 > 71.7 between f1325 and f1441, with some swaps every 4-6 f. Rick's baseline is 71.67 % "in every shot, no baseline shift" (guide d, m.4, x.7; 19/19). Faces should be cleared by staging, as T7 itself was cleared here. A viewer sees the caption hop around the S06 newspaper and the S18 office. |
| T1 S21 exception (top band) | PASS | "its", "turkey" and "around." (1601-1637) have a measured fill of 16.25-20.23 % H, and their outlined box ends at <= 20.9 %. The poster quad top runs 32.8 % (f1601) > 26.5 % (f1607) > 22.8 % (f1636). The measured outer frame top is 21.1 % H at f1646 (column profile, row 540), so the box never touches the frame. The card "plans" (1591-1600) is on the 71.7 % band over the sideboard, below the poster (quad bottom 73 %; it sits on the turkey and sideboard at f1596). A bottom-band caption would cover the poster (quad bottom 77.2 % at f1651), so the move is justified. The top 12 % UI zone is clear (box top 16.0 %). |
| T2 cap height 70-84 px @2560 | PASS | Measured fill heights: "NFL" 71 px and "94" 74 px. The font's 'H' is 72 px at 102 px. Cards with commas measure 89 px including the comma, as expected. |
| T3 centred 50 +-0.5 % | PASS | Over all 164 cards the fill-box centre has a median of 49.93 %, range 49.62-50.14 %. One measurement read 43.8 % ("fill"); the 2K crop at f501 shows the white jersey "7" was caught in the box, and the word itself is centred at about 49.8 %. |
| T4 <= 3 words; median width <= 50 % W | PASS (max noted) | 149 cards have 1 word and 15 have 2; the maximum is 2. Fill width median **20.1 % W** (builder 21.4 % with stroke). **Max 54.1 % fill ("Thanksgiving," at 78.5 %), about 55.3 % with the outline**, under Rick's widest of about 62 %. 4 cards are over 50 % (Thanksgiving x2 at 51.7, the unbeaten 51.2, Thanksgiving, 54.1). Cards per spoken word = 164/186 = 0.88, above guide l.4's 0.77-0.85 [guidance]. |
| T5 lag <= +2 f; on screen >= 79 % | PASS | Lag over 164 cards: 98 cards at 0 f, 65 at -1 f, and 1 at -3 f (card 0, "Detroit", forced to f0 for the hook). The maximum lag is **0.0 f**; 0 cards are later than +2 f (guide x.7: 0-1 f before the word). On screen: **1637 of 1652 frames = 99.1 %**. Hard swaps, 0 gaps, 0 overlaps. |
| T6 Montserrat Black white, outline, shadow, crisp above dissolves | PASS | post.py loads Montserrat.ttf with the 'Black' variation. Measured fill (254.7, 254.7, 254.7); stroke pixel (0, 0, 0); outline runs of 7 px on the mid row of "matter." (f1308), which is 5.25 px @1080, within 4-6. The soft shadow is visible at the lower right in every 2K crop. The caption is fully present in all 6 dissolves: 522 (S07/08), 992 (S11/12), 1170 (S15/16), 1455 (S18/19), 1516 (S19/20) and 1586 (S20/21). The box signal there is 818-3334 mask pixels (the median of all frames is 2155; 818 is the short word "at"). The 2K crop at f527 shows "“Football" crisp over the ghosted S07 player. |
| T7 caption never covers a face or the poster [C], rule 288 | PASS | No face is covered in the 276 sixth-frame samples (18 sheets) or the 74 2K crops (frames listed above, plus 504-522, 528, 552-600, 1008-1050 and 1236). The per-frame clearance between measured caption boxes (with stroke and shadow) and `faceboxes.json` is never 0; the tightest per shot is S06 12 px (f455), S18 15 px (f1428), S07 22 px (f527, a ghost face in the dissolve), S05 25 px (f392) and S13 30 px. I checked those 4 tightest in 2K crops: at f392 "Detroit" sits about 20-40 px under two fans' chins without touching, and the others are clear. The poster is never covered (see T1 S21). |
| S8 1-4 concrete numbers, digits | FAIL (minor; known exception) | 5 numbers: 1934, 8,000, 94, 26,000 and 19-16 (R24 also counts "Richards" twice). |
| R11 numbers as digits (not repeated) | PASS | Captions read "In 1934", "8,000", "94", "26,000" and "19-16,"; none is spelled out. |
| R09 not too big (not repeated) | PASS | Cap height is 71-74 px @2560 (= 53-55 @1920), against Dresden's 61-66 @1920. |
| R10 not too wide (not repeated) | PASS | Median width 20.1 % W (Dresden 52-55 %); 91 % of cards are 1 word, with a maximum of 2. |
| Rule 314 dwell | PASS | Mean **0.333 s** (0.32-0.35), median 0.267 s, P10 0.167 s, **P90 0.533 s** (<= 0.57). Shortest card 4 f, longest 38 f ("19-16,", 1228-1266, across "nineteen to sixteen"). |
| Rule 186 timing / rule 9 | PASS | Every card is on the word or 1 f before it (see T5). The mix delay was measured at 0.102 s. |
| Text matches speech | PASS (1 uncertain note) | All 183 merged word-file tokens match the captions once digits and hyphen joins are allowed for. My own ASR run gives the same text (186 tokens to the last word). The one difference is that **"Folks'll"**: ASR hears "Folks will" ("will" 18.94-19.06 s, 120 ms). The caption follows the script, and the 120 ms token reads as a contraction, so this is [uncertain] and not failed. (My ASR added a hallucinated "For more information..." line on the silent tail after 54.2 s; that is an ASR artifact, not VO.) |
| Rule 212 script punctuation | PASS | The script against the caption words differs only in digits and curly quotes (difflib: 6 replace ops, all number or quote forms). |
| Safe areas (bottom 20 %, top 12 %) | PASS (marginal) | **Bottom:** the band cards' outlined box ends at about 72.3 %; the 76.5 % cards at about 77.1 %; the **78.5 % cards (Thanksgiving,, the next,, except, f1344-1395) end at 79.8 %**, 0.2 % H from the 80 % UI line. **Top:** the S21 cards start at 16.0 %, clear of 12 %. **Subjects:** the poster's gilt frame bottom is at **80.0 % H** at f1646 (column profile), which touches the line; MICHIGAN is at about 76 %. **BALL PARK** sits at 8.0-18.6 % H at f366 and 9.6-19.9 % at f372 (inside the top zone at the start of S05), and at 14.7-24.1 % by f380. |
| In-world text, legibility and spelling | **FAIL (CRITICAL)** | **The S18 year calendars are missing.** The every-3rd-frame montage of 1314-1460 shows the NOVEMBER 1934 / 29 / THANKSGIVING calendar only on 1320-1341. From f1344 to f1458 the frame holds the radio man in front of an empty panelled wall, so no 1935-1945 headers, no grey NO GAME and no 2026 appear in any frame. The shot list's "years flip 1935-1938, grey NO GAME 1939-1944, 1945, then 2026" beat is lost, and with it the visual proof of "they never stopped". This is likely a side effect of change (d), "S18 keeps the radio man in frame". **Legible and spelled correctly:** ON AIR (f140, whole; partly hidden by the pillar at f108-126); LION > LIONS with the painter (f342-360); BALL PARK (f366-426); THE MOTOR CITY EVENING POST / SEPTEMBER 1934 3 CENTS / TIGERS WIN PENNANT / Whole town goes baseball crazy (f450, f462, f468); TICKETS and SOLD OUT (f1056-1080); HOME 16 / VISITORS 19 / FINAL from f1228 (16-19 = the Lions lost, as the Bears were visitors); NOVEMBER 1934 / 29 circled / THANKSGIVING (f738-786); poster DETROIT and MICHIGAN, identical to the shop file's bottom line (2K crop at f1646 against `Detroit, United States.png`). **Also:** the card "and the" (f473-479, at 45 % H) is printed straight across "TIGERS WIN PENNANT" (2K crop f474), and "winning" and "pennant," (f450-472, at 52 % H) sit on the front page. |
| No caption over a black or empty frame | PASS | The darkest captioned frame is f721 (mean luma 0.316); the black share (max RGB <= 20) on captioned frames is at most 2.1 % (f1218). Uncaptioned frames (1637-1651) are the bright poster hold (luma >= 0.588). |
| Owner must-have 1 (scene time), text-slice numbers only | PASS (partial) | VO pace 186 tokens / 54.18 s = 3.43 w/s (3.4-4.1). Shots (frozen `shots.json`, dissolve midpoints): under 2 s 8/21 = 38.1 %; over 4 s 5/21 = 23.8 %; median 2.10 s; dissolves 6, 9, 7, 11, 11 and 11 f. All are in range. Camera motion was not measured here (shots slice). |
| Owner must-haves 2 (music) and 3 (bodies) | not scored | Other slices. |

## Other defects noticed
- f474: the caption "and the" covers the TIGERS WIN PENNANT headline, and the caption runs across the newspaper (a held prop) at f450-479. This is in the caption zone of rule 54 and is mostly caused by the off-band baselines.
- S18 f1325-1441: the caption baseline changes 13 times in 116 frames, sometimes every 4-6 f ("and" 71.7 / "the next," 78.5 / "and" 71.7 / "except" 78.5 / "for" 71.7 / "a few" 45.0).
- f108-126: the right end of ON AIR is still behind the foreground pillar for the first ~0.7 s of S02 (it reads whole from about f132).
- f284: the seller's mitten hand touches the "8" of "8,000" (hand, not a face or a prop).
- `shots.json` in frozen_r3 (S02 105-180, S03 181-308, ...) differs from the table in COMMON.md (S02 105-173, S03 174-302, ...). I used the frozen file; it matches script.md.
- My probes are in my scratchpad (`.../scratchpad/r3`, `.../scratchpad/t`), which is not delivered.

## Count
| ID | Result |
|---|---|
| T1 baseline | **FAIL (CRITICAL)** |
| T1 S21 exception | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS (max about 55 % noted) |
| T5 (incl. hard swaps, no gaps) | PASS |
| T6 | PASS |
| T7 | PASS |
| S8 | FAIL (minor, known exception) |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Rule 314 | PASS |
| Rule 186 timing | PASS |
| Text vs speech | PASS (Folks'll uncertain) |
| Rule 212 | PASS |
| Safe areas | PASS (marginal) |
| In-world text | **FAIL (CRITICAL)** |
| No caption on black | PASS |
| Owner must-have 1 (partial) | PASS (partial) |
| Owner must-haves 2, 3 | not scored |

PASS 17, FAIL (CRITICAL) 2, FAIL (minor) 1, not scored 1.
