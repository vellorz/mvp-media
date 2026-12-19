# Detroit round 2: verifier slice 3 of 6, TEXT AND SAFE AREAS

Audited file: `/root/det/out/det_r2_2k.mp4`. sha256 20a24705...c942 (matches COMMON). The file is 1440x2560 at 30 fps, and ffprobe counts 1647 frames.
Post record: `det_r2_2k.mp4.post.json` has 157 cards and font_px 102. `capbase.json` gives the per-card baselines.
Master guide sha256 is 37670bcf... (confirmed). Rules read: guide sections d, l.4, m.4 and x.7; rulebook 186 (clone revision: 0-1 f before the word, never later than +2 f; hard swaps; no gaps), 212, 288 [C] and 314; scorecard T1-T7, S8 and R09-R11.

Method:
- **Pixel scan.** I decoded all 1647 frames at 2K. A caption pixel is white >= 235 next to black <= 35. For each card I built a mask of the pixels present on >= 80 % of its frames, and measured geometry inside the box that Montserrat Black 102 px predicts for that card.
- **Record vs video.** A second scan at half resolution checked every frame for caption pixels against the post record.
- **Timing.** Lag is card start minus (word onset + 0.1 s mix delay; `adelay=100` in mix.py) x 30, with caption words aligned to the word file by difflib.
- **Speech.** I re-transcribed the disputed VO segments with faster-whisper small.en and no prompt, and ran an STFT check on "champ(s)".
- **Faces (T7).** I made caption-band contact sheets of every 6th frame (275 frames) and took 2K crops of 31 frames.

## Round-1 FAILs re-checked

| Round-1 FAIL | Status | New evidence |
|---|---|---|
| T5b gaps (22 gaps, 57 f) | **Partly fixed** | 1 gap remains: **879-891 (13 f)** between "NBC:" and "94". It is one frame over post.py's 12 f bridge. The video has no caption pixels on those frames (scan sums are 0). The tail 1632-1646 has no caption and no VO, which is acceptable. |
| T7 captions on faces [C] | **NOT FIXED** (S05 fixed) | S05 (f384, f390) is now clear. Still on faces: S06, S09, S11, S14, S17 and S18. The T7 row below has the frames. |
| S8, 5 numbers | NOT FIXED (known exception) | 1934, 8,000, 94, 26,000, 19-16 = 5, against an allowed 1-4. |
| Rule 212 punctuation | **Partly fixed** | Fixed: "Bears," and "lost, / 19-16, / on". Still different from the script: "In 1934," (the script has no comma); "NBC:" (script "NBC,"); "stations" (script "stations,"); "coast to coast. / The first" (script comma and lower case); "out." (script "out,"); "years," (the script has no comma). |
| In-world text (ON AIR, LIONS) | **Partly fixed** | LIONS is fixed: the lamppost is off the letters and LIONS reads whole at f354 and f360. ON AIR is NOT fixed: in the 2K frame at f140, only a cut-off red "O" shows at the top right edge, in every S02 sample (f108-168). |
| Owner must-have 1 (partial) | **Fixed** (text-slice numbers) | Over 4 s is now 5 of 21 = 23.8 %. Dissolves are 5/9/7/11/12/11 f, all <= 12. |
| f1597 "its" jump (minor note) | **Fixed** | Per-frame scan: f1595 has the caption in the bottom band ("plans"); from f1596 on, "its" is in the top band only (sum 555; bottom band 0). |

## Full audit

| ID | Result | Evidence |
|---|---|---|
| T1 caption box bottom 71.7 +-0.5 % H | **FAIL (minor)** | 143 of 157 cards are on the band: the fill bottom of the 100 no-descender cards measures 71.64-71.68 % H (median 71.68). **11 cards are off the band**: "In 1934,", "a radio", "man" and "named" (f118-175) at **78.48 %**; "the whole country could hear." (992-1036), "Didn't" (1296) and "plans" (1585) at **76.48 %**. That is 6.8 % and 4.8 % below the band, against Rick's "71.67 % in every shot" (guide m.4 and x.7, 19/19). The caption visibly drops at f118 and jumps back up at f176 ("George"), and drops again at 992 and 1296. The move was made to clear faces (T7), but Rick keeps the band fixed and clears it by staging. |
| T1 S21 exception (top band over the poster) | PASS | "its", "turkey" and "around." (1596-1631) have a measured baseline of 19.49 % H. The box is 15.9-20.8 % H (font prediction), clear of the top 12 % UI zone. The poster's gilt frame starts at about 24-25 % H (f1600, f1646), so the poster is never covered. Without the move, the poster (bottom edge at about 80 % H at f1646) would sit under the 71.7 % band, so the exception is justified. During the top-band cards the bottom band carries no caption pixels (max sum 1). |
| T2 cap height 70-84 px @2560 | PASS | Measured fill height for cards with only capitals or digits: "NFL" 71 px, "NBC:" 74, "94" 74, "And" 75 (round overshoot). Font 'H' = 72 px at 102 px. Cards with ascenders measure 84 px. |
| T3 centred 50 +-0.5 % | PASS | Over all 157 cards the fill-box centre has a median of 49.93 %, range 49.62-50.14 %. 0 cards are outside +-0.5. |
| T4 <= 3 words; median width <= 50 % W | PASS (max noted) | Words per card: 137 cards have 1 word, 19 have 2 and 1 has 3 ("coast to coast."). Width median 21.6 % W. **Max 66.3 % W ("for Thanksgiving")**, which is wider than Rick's widest of about 62 % (guide d). 6 cards are over 50 %: Thanksgiving, Problem was, the unbeaten, for Thanksgiving, coast to coast., Thanksgiving,. Cards per spoken word: 157 / 184 = 0.853, just over guide l.4's 0.77-0.85. |
| T5 lag <= +2 f; on screen >= 79 % | PASS | Lag over 157 cards: 68 round to -1 f and 86 to 0 f; card 0 is -3 f (forced to f0, the hook). Max lag is 0.0 f, and 0 cards are later than +2 f. "Folks'll" is -0.2 f and "champs," 0.0 f. Captions are on screen for 1619 of 1647 frames = **98.3 %**. The video matches the post record frame for frame: 0 caption pixels on the 28 frames with no card, and caption pixels on every card frame (minimum band sum 239). |
| T5b hard swaps, no gaps (x.7, rule 186 revision) | FAIL (minor) | One 13 f gap remains at 879-891 (see above). All other swaps are hard swaps on one frame, with 0 overlaps. |
| T6 Montserrat Black white, outline, shadow, above dissolves | PASS | post.py uses Montserrat.ttf with the 'Black' variation. Fill is (254.7, 254.7, 254.7). Stroke is (1.4-1.9) RGB, with a dark ring 3.8 px median and 6.7-7.6 px p90 from the fill. That is 7 px @1440 = 5.25 @1080, within 4-6. Shadow (+4, +5) @1440 = (+3, +3.75) @1080 at alpha 150/255. The caption stays crisp and opaque inside the dissolves (f522, f990, f1170, f1518, f1584 and f1586 in the 2K crop). |
| T7 caption never covers a face or the poster [C], rule 288 | **FAIL (CRITICAL)** | The poster is never covered (S21 top band; "plans" at 76.5 % sits on the sideboard below the poster at f1590). **Faces are covered**, confirmed in 2K crops: **S06** f462 "pennant," overlaps the right edge of the newsboy's face disc, and at f468 "pennant," sits inside the face (f456 "the" touches it). **S09** f636 "radio-guy" touches the chin line, and at f648 "thing" sits inside the lower face disc. **S11** f870 "NBC:", f900 "94" and f918 "stations" overlap the operator's chin edge. **S14** f1122 "on" covers a small fan's face (only the hat shows), and f1116 "people" touches the striped fan's face. **S17** f1302 and f1308 "matter." sit on the lower half of the radio man's face. **S18** f1320 "They played" touches the lower left of the face, f1326 "again" touches it, and at f1350 and f1356 the comma of "Thanksgiving," overlaps the face disc. That is 6 shots. The per-card baseline move cleared S02, S05 and S12 but not these. |
| S8 1-4 concrete numbers, digits | FAIL (minor; known exception) | 5 numbers: 1934, 8,000, 94, 26,000, 19-16. All are shown as digits. |
| R11 numbers as digits (not repeated) | PASS | The captions read "In 1934,", "8,000", "94", "26,000" and "19-16,". No number is spelled out. |
| R09 not too big (not repeated) | PASS | Cap height is 71-74 px @2560 (= 53-55 @1920), against Dresden's 61-66 @1920. |
| R10 not too wide (not repeated) | PASS | Median width 21.6 % W (Dresden 52-55 %); 87 % of cards are 1 word and the max is 3. |
| Rule 314 dwell | PASS (borderline) | Mean **0.344 s** (target 0.32-0.35), median 0.300, P10 0.167, **P90 0.567 s** (limit 0.57); min 4 f, max 37 f ("In 1934,", across a real pause). |
| Text matches speech | **FAIL (minor)** | 1. **"bucks" is spoken but not captioned.** The script says "about eight thousand bucks". The word file shows "$8 ,000," (9.04-9.44 s), and my re-transcription hears "...$8,000 buck(s)" at **9.48-9.66 s**, while the card "8,000" (265-295) shows no unit. 2. **"champs,"** (card 690): the VO says "champ". Both ASR runs hear "champ", and the STFT shows no /s/ fricative after the /p/ release at 23.17 s; the caption follows the script. 3. "Folks'll": ASR hears "Folks will" (18.54/18.78 s), which is uncertain because "will" is 80 ms, likely a contraction; the caption follows the script. Every other caption word matches the word file once number formatting and hyphen joins are allowed for (small-town, radio-guy, coast to coast, 19-16). |
| Rule 212 script punctuation | FAIL (minor) | The 6 differences are listed above. |
| Safe areas (bottom 20 %, top 12 %) | PASS (marginal notes) | Bottom-band captions: box (with shadow) at most 73.0 % H; the 76.5 % cards reach 77.8 %; the **78.5 % cards reach 79.6 %**, just 0.4 % above the 80 % UI line. Top cards are at 15.9-20.8 %, clear of 12 %. BALL PARK is at about 11-13 % H at f366 (in the top zone while the camera tilts; it is lower, at about 13-15 %, at f402 and f426). Poster at f1646: MICHIGAN at about 75.8 % H, but the **gilt frame's bottom edge is at about 80.3 % H**, touching the bottom UI zone. The scoreboard, SOLD OUT, the calendars and the newspaper sit at 20-55 % H. |
| In-world text, legibility and spelling | FAIL (minor) | Legible and spelled correctly: **BALL PARK** (f366, f402, f426); **LIONS** whole with the painter on a ladder (f354, f360); **TIGERS WIN PENNANT** and THE MOTOR CITY EVENING POST (f438, f462); TICKETS and **SOLD OUT** (f1062, f1074); **HOME 16 / VISITORS 19 / FINAL** (f1224, f1236; it matches Bears 19-16 as the visitors); **NOVEMBER 1934 / 29** circled / **THANKSGIVING** (f744, f768); S18 headers THANKSGIVING 1935, 1936, 1937, 1938 (GAME DAY), 1939, 1940, 1941, 1943, 1944 (grey, NO GAME), 1945 and **2026** GAME DAY (f1344-1446); poster **DETROIT** and **MICHIGAN**, identical to the shop file's bottom line (2K crop at f1646 against the shop PNG). Failures: **ON AIR is never readable** (f140: only a cut-off red "O" at the right edge, the same as round 1). The S18 year headers are small (about 1 % H), and the grey **NO GAME** is beige on beige, low contrast (f1404). The scoreboard still reads **0 0 1ST QTR at f1218 and f1221** while "19-16," is on screen and spoken (VO "19" at 1218.6 f); it reads 16/19 FINAL by f1224, so the flip is about 4-6 f late. |
| No caption over a black or empty frame | PASS | The darkest captioned frame has a mean luma of 0.296 (f718), and the black share on captioned frames is at most 1.91 %. All 275 sampled frames show captions over picture. The 28 frames with no caption (879-891, 1632-1646) carry no caption pixels. |
| Owner must-have 1 (scene time), text-slice numbers only | PASS (partial) | VO pace: 184 tokens / 54.0 s = 3.41 w/s (range 3.4-4.1). From shots.json with dissolve mid-points: under 2 s 7 of 21 = 33.3 %; over 4 s 5 of 21 = 23.8 %; median 2.08 s; dissolves 5, 9, 7, 11, 12 and 11 f (5-12). All are in range. Camera motion was not measured here (shots slice), so this row does not cover it. |
| Owner must-haves 2 (music) and 3 (bodies) | not scored | These are other slices. I took no measurements, so they are not marked PASS. |

## Other defects noticed
- S03, f276-294: the "8,000" card sits right on the cash hand-off (the bill and the receiving hand touch the "8" at f282 and f288). This is a held key prop in the caption band (rule 54).
- The caption baseline visibly changes position mid-sentence at f118, f176, f992, f1037, f1296 and f1302 (the T1 off-band cards).
- f1038-1050: the right end of "The stadium" runs into the clerk's collar and body (not the face).
- The scoreboard flip lands about 4-6 f after "19" is spoken (f1218-1221 still read 0-0).
- Builder probes were not re-run except as noted. My own probes are in my scratchpad, which is not delivered.

## Count
| ID | Result |
|---|---|
| T1 baseline | FAIL (minor) |
| T1 S21 exception | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS (max 66.3 % noted) |
| T5 | PASS |
| T5b gaps | FAIL (minor) |
| T6 | PASS |
| T7 | **FAIL (CRITICAL)** |
| S8 | FAIL (minor, known exception) |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Rule 314 | PASS |
| Text vs speech | FAIL (minor) |
| Rule 212 punctuation | FAIL (minor) |
| Safe areas | PASS (marginal) |
| In-world text | FAIL (minor) |
| No caption on black | PASS |
| Owner must-have 1 (partial) | PASS (partial) |
| Owner must-haves 2, 3 | not scored |

PASS 13, FAIL (CRITICAL) 1, FAIL (minor) 6, not scored 1.
