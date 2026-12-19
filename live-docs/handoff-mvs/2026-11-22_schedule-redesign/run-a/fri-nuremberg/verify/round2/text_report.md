# Verifier slice 3 of 5: TEXT AND SAFE AREAS, Nuremberg round 2 (/root/nb/out/nb_r2_2k.mp4)

Inputs read: COMMON_nb_r2.md, script.md + vo_text.txt, FINDINGS.md F7, master guide v1.34 (sha256 a399538a155c..., caption rows a.12, baseline/safe-area rows, v1.7 dwell table), SCORECARD_ITEMS T1-T7/S8/R09-R11, rulebook idjjf0 rules 186, 196, 197, 212, 288, 314, 344, post record nb_r2_2k.mp4.post.json, post_nb.py caption code (lines 111-164), round 1 text_report.md.
Own measurements (scripts in /tmp/claude-verify-text2/): full-res pass over all 1906 frames (white fill next to black outline, band 40-97 % H, geo.py), rick-spec captions.py on the video, caption timing vs vo_trim.wav.words.json (word frame = (s+0.1) x 30), PIL render widths with the post font, 37 full 2K frames (frame-accurate: each matches its f6 sample, mean abs diff 1.2-1.3 vs 22-96 for neighbours), all 318 f6 samples viewed as caption-band montages (50-80 % H) plus targeted full-frame and 2x band crops.
Caption list vs round 1: identical except 3 cards ("a two?" -> "a 2?" 680-703, "seven?" -> "7?", "seven." -> "7." 1525-1555).

| ID | Result | Evidence |
|---|---|---|
| T1 box bottom / baseline 71.7 +-0.5 % H | PASS | Baseline (strong-row bottom) 1834 px = 71.64 % H median over 1237 caption frames without descenders; 1237/1237 inside 71.2-72.2 %, 0 outliers. captions.py: bottom 71.7 %. S17 f1740-1797 baseline 1834 in every 3rd frame checked: the round 1 caption move is gone (rule 344 obeyed). |
| T2 cap height 70-84 px @2560 | PASS | "1678!" fill height 74 px (2K f1572); font 'H' bbox 72 px at font_px 102; captions.py box 56 px @1920 = 74.7 px @2560. |
| T3 centred 50 +-0.5 % | PASS | Median centre 49.93 % W (1237 frames); captions.py 50.0 %; "1678!" f1572 49.86 %, "The market" f1600 49.93 %, "all" f160 50.0 %. |
| T4 <= 3 words, median width <= 50 % W | PASS | 126 one-word + 43 two-word cards, 0 three-word. Median width 20.3 % W (render with stroke), 21.2 % (captions.py, every 10th frame). MAX: "when Nuremberg's" f1705-1721 = 74.2 % W (render); next "its Christmas" 51.5 %, "the museum" 49.3 %. 74 % is wider than Rick's widest (~62 %): listed as a defect. |
| T5 lag <= +2 f; on screen >= 79 % | PASS | Card onset minus word frame over all 169 cards: min -3.0 f (card 0 at f0 by design), max 0.0 f; 135 in -1..0, 33 at 0, 0 late. On screen 1811/1906 = 95.0 %. Video matches record: every record frame has a detected caption, 0 detections on the caption line outside the record. 16 gaps (largest 466-478, 1555-1565): guidance only (Rick has none). |
| T6 Montserrat Black white, outline, shadow, crisp | PASS | post_nb.py: Montserrat.ttf variation 'Black' (getname confirms), fill (255,255,255), stroke 7 px @1440 (5.25 @1080), shadow +4/+5 px alpha 150. 2x crops of 2K f1572 "1678!" and f1200 "long": pure white fill, even black outline, soft offset shadow, no fringing. Hard cuts only, so no dissolve issue. |
| T7 [C] never covers a face, the poster or a story-fact banner/text | **FAIL [C]** | Faces: none touched (S01 f0-129, S04, S07 f726-810, S08, S13 f1338-1398, S16, S18 checked every 6th frame; faces end above the band, e.g. 2K f792, f1338). Poster clear (S18 f1854-1902, caption under the easel ledge). STORY TEXT COVERED: (1) S05 f522-560: "the bottom," crosses the "1" (f528), "under" sits on "1 6" (f540), "a" between the 6 and the blob (2K f546), "note from" touches the blob and the 8 (2K f552, f558). The hero digits "16?8" slide through the band. (2) S11: "they only" sits on "geb. Kraus" (2K f1170, f1166-1174); "long" covers the lower half of "1651" in "getraut 1651" (2K f1194, about f1189-1200). (3) S17 f1768-1799: the 350 JAHRE banner descends into the band and "from", "the church", "balcony," sit on "CHRISTKINDLESMARKT 1678 - 2028", covering "...LESMARKT 1" and touching "1678" (f6 1770, 1776, 1782, 1788, 1794). Removing the caption move fixed the jump but the staging (crane) does not keep the banner out of the band. |
| S8 1-4 concrete numbers, digits | PASS (note) | Caption numbers: 400th, 1628 (x2), 1678, 50 (x2) = 4 concrete facts, all digits. New in round 2: "2?" and "7?"/"7." as digits (the candidate third digit, not separate facts). Strict count of distinct numerals in captions is 6; judged as 4 facts. 54 and 1651 are in-world only, in digits. |
| R09 not too big | PASS | Cap 72-74 px @2560 = 54-56 px @1920, not 61-66. |
| R10 not too wide / 2-4 words | PASS | Median 20.3 % W render / 21.2-22.7 % measured; 1-2 words per card. |
| R11 numbers not spelled out | PASS | "four hundredth" -> 400th, "sixteen twenty-eight" -> 1628, "two" -> 2, "seven" -> 7 (x2), "Sixteen seventy-eight" -> 1678, "fifty" -> 50 (x2). No number as words in any card. |
| v1.7 cards per word 0.77-0.85 | PASS | 169 / 212 = 0.797. |
| v1.7 dwell mean 0.32-0.35 s | **FAIL** | 0.3572 s (10.7 f). Round 1 was 0.3535 at the edge; round 2 lengthened "a 2?" (680-697 -> 680-703) and "7." (1525-1542 -> 1525-1555), +19 f. Rule 314 [G]. |
| v1.7 dwell P90 0.53-0.57 s | PASS | P90 0.567 s. Median 0.333, P10 0.20 (Rick 0.10-0.13), max 1.00 s ("a 400th"). |
| Spelling vs script.md (rule 212) | FAIL | All 212 words match, quote marks on "It says ... banners!" (f424-506), "Nuremberg's" (f1705), "Christkind" (f1729). Same 3 punctuation differences as round 1: "box" f275-287 (script "box,"); "laughed." f406-422 (script "laughed,"); "1678!" f1565-1588 (script "Sixteen seventy-eight."). The record follows the speech-to-text punctuation (words.json has "laughed." and "box"). |
| Platform safe areas (bottom ~20 % / top ~12 %) | FAIL | Captions: all at 71.6 % H, none in the zones (S17 move gone). Faults: S05 f508-522 the note digits "1 6" ride at about 74-81 % H at the right edge (f6 510, 516), partly in the bottom 20 %; S11 "St. Johannis" header at about 3-10 % H in f1188-1206 (f6 1188, 1194); S17 f1692-1740 crowd heads sit at 83-92 % H while leaving through the bottom (intended crane exit, not a key subject). Poster (S18) and the 350 banner (S17, now ends at 63-73 % H) stay out of the bottom 20 %. |
| In-world text: spelling, facts, shown whole | FAIL | Correct: S01/S04/S07/S13 "400 JAHRE / CHRISTKINDLESMARKT 1628 - 2028" (2K f0; f6 366, 450, 768, 2K f792, S13 snapping banner 2K f1380). S17 "350 JAHRE / CHRISTKINDLESMARKT 1678 - 2028" (f6 1746-1764). Box note "Regina Susanna Harßdörfferin von der / Jungfrau Susanna Eleonora Elbsin zum / Kindles marck überschickt / 1 6 [blot] 8" (2K f132, f160; names agree with the sources). S06 trials red "2" (2K f704) and "7"; S15 yellow "7" = 1678 (2K f1572). S10 grave plaque "54" (2K f1130). S11 "St. Johannis", "Grab No. 54", "...g Sebastian Elbs", "...ora Elbs, geb. Kraus", "...a Eleonora Elbs", "getraut 1651" (f6 1158-1230, 2K f1194-1206). S12 "1628 ?" (2K f1270). S16 "1678" (2K f1600). S18 poster "NUREMBERG / GERMANY" whole with border (f6 1878-1902). FAULTS (rule 197): (a) S11: "No. 54" is now whole (f1158-1188) but the word "Grab" is cut by the left edge in every sample (f1158/1164 "b No. 54", f1182-1194 "rab No. 54"), so "Grab No. 54" is never whole. (b) S18 stall sign is "KUNSTDRU..." cut by the right frame edge f1800-1848 and hidden behind the poster after the push (f1878-1902 "KUNST"): never whole. (c) "geb. Kraus" (mother's maiden name) is not in script.md's fact table: cannot verify [uncertain]. |
| Reveal reads 1678 and 350 clearly | PASS | S17 f1746-1767: "350 JAHRE" and "1678 - 2028" whole and crisp above the caption (about 22 f); S15 "1678" with the 7 shown f1566-1587 (2K f1572); S16 sign "1678" (2K f1600). 1628 appears only as the planned year (banners, quote card, "1628 ?" sign, "after 1628"). Note: the banner's 1678 is then partly covered f1768-1799 (T7). |

## Round 1 FAILs: before / after

| R1 item | Before (round 1) | After (round 2 evidence) | Status |
|---|---|---|---|
| T7 (1) S01 hook cards on the party man's face f78-129 | "a 400th", "birthday", "party," across eyes/mouth | Faces end above the band in every f6 frame 0-126 (camera tilt); caption on the chest | FIXED |
| T7 (2) S13 cards on both party men's chins f1338-1398 | touching chins/faces | Faces end above the band (2K f1338, f6 1344-1398) | FIXED |
| T7 (3) S05 cards on the "8" and the blot f576-611 | "to", "another,", "the third" on the digits | f576-611 now clear, but the overlap moved earlier: f522-560 "the bottom,", "under", "a", "note from" on "1 6 [blot] 8" | NOT FIXED |
| T7 (4) S11 cards on "getraut 1651" f1200-1211 | "long", "after" on "t 1" | f1200-1206 clear, but "long" covers the bottom of "1651" at f1194 (f1189-1200) and "they only" sits on "geb. Kraus" f1166-1174 | NOT FIXED |
| T7 new in round 2 | (round 1 moved the caption above the banner) | S17 f1768-1799 captions sit on the banner's "1678 - 2028" line | NEW FAIL |
| Spelling: "box", "laughed.", "1678!" | 3 punctuation differences | Same 3 cards, same text | NOT FIXED |
| Safe area: S17 caption at 89.9 % H f1745-1759 | caption in bottom 20 % | Baseline 71.6 % every frame f1740-1797 | FIXED |
| Safe area: S05 digits at 80-82 % H f510-540 | hero digits in bottom 20 % | 74-81 % H only in f508-522, digits whole and higher from f540 | PARTLY FIXED (still FAIL) |
| Safe area: S11 header at 3-10 % H f1188-1206 | header in top 12 % | Same ("St. Johannis" at about 3-10 % H, f6 1188, 1194) | NOT FIXED |
| Safe area: S17 banner into bottom 20 % f1764-1799 | banner slides off the bottom | Banner ends at 63-73 % H (but now under the caption) | FIXED (moved to T7) |
| In-world (a) S11 "Grab No. 54" never whole ("4" cut) | "Grab No. 5" | "No. 54" whole f1158-1188; "Grab" cut at left ("rab") in all samples | PARTLY FIXED (still FAIL, rule 197) |
| In-world (b) S18 "KUNSTDRU..." never whole | cut by frame edge | Still cut f1800-1848, behind poster f1878+ | NOT FIXED |

## Other defects (not scored rows)
- "when Nuremberg's" f1705-1721 is 74.2 % W (Rick max about 62 %).
- Dwell P10 0.20 s against Rick 0.10-0.13; 16 caption gaps (guidance).
- S17 f1692-1740: the "350 JAHRE" banner is small (about 13 % W at f1692) until the crane rises; it reads whole only from about f1746.
- S18 f1830: "on." touches partyA's candle hand (not a face, not the poster).
- The round 2 probes (frameprobe2: heads in band) do not test in-world text against the caption band, so "band 0" does not cover the T7 faults above (rule 196 regionprobe would).

## Result table

| ID | Result |
|---|---|
| T1 | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS |
| T5 | PASS |
| T6 | PASS |
| T7 | **FAIL [C]** |
| S8 | PASS (note) |
| R09 | PASS |
| R10 | PASS |
| R11 | PASS |
| v1.7 cards/word | PASS |
| v1.7 dwell mean | FAIL |
| v1.7 dwell P90 | PASS |
| Spelling (212) | FAIL |
| Safe areas | FAIL |
| In-world text | FAIL |
| Reveal 1678/350 | PASS |

Count: 18 rows, 13 PASS, 5 FAIL; 1 critical [C] (T7: S05 f522-560, S11 f1166-1174/f1189-1200, S17 f1768-1799). Round 1 items: 4 FIXED (one moved into T7), 2 PARTLY FIXED, 5 NOT FIXED, plus 1 new T7 fault.
