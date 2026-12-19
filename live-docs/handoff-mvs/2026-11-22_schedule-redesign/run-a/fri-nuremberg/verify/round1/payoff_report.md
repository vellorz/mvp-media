# Verify r1, slice 5/5: poster payoff scene and story/script (nb_r1_2k.mp4)
Verifier: payoff (independent). Inputs read-only; work files in /tmp/claude-verify-payoff/. Date 2026-11-24.

## Method (evidence I produced)
- ffprobe: video 1440x2560, 30 fps, 1906 frames, 63.533 s; audio 63.533 s.
- All S18 frames 1785-1905 dumped at full 2K (one seek pass); hard cut confirmed at 1800 (mean abs diff 74.2 vs 0.5-11 around it).
- VO delay in the mix measured by cross-correlating vo_trim.wav (resampled 44.1->48 k) with audio/mix.wav at 0.5 s, 30 s, 60.5 s: 0.102 s each. "short." starts 62.50 s in the VO = 62.602 s in the mix = f1878.1. Acoustic check: the "sh" fricative (>3 kHz energy) rises at 62.55 s VO = 62.65 s mix (f1879.5).
- Poster: posterquad.json (normalised, y up) warped from /root/nb/poster_2k.png into every S18 frame 1800-1905, both on the final video and on the raw render clips (clips/S18_1800_, S18_1860_), with a per-channel linear fit and a 9x9 residual blob search inside the quad; rectified 2K crops compared to the file at 256x384 and 512x768.
- Sources fetched: City of Nuremberg PM Nr. 1168 (23 Oct 2025, PDF text extracted), sonntagsblatt/epd article, city timeline 26_a_market_timeline.pdf (text extracted), ckm_26_information_en.pdf (text extracted), tourismus.nuernberg.de Christkindlesmarkt page, Wikipedia "Christkindlesmarkt, Nuremberg".

## Scored items
| ID | Result | Evidence |
|---|---|---|
| E1 poster in-world in payoff scene, never "on your wall" | PASS | f1800-1905: poster in a white frame stands on a wooden easel in front of the prints stall (sign "KUNSTDRUCK" above, cobbles, 350 JAHRE banner on the church behind); party man with candles beside it f1800-1850. Last VO line has no "on your wall"/CTA; no end card. |
| E2 whole poster, never cropped, nothing covering it | PASS | Artwork quad inside frame on all 106 frames: x 333-1110 / 1440, y 530-1696 / 2560 at the widest (f1905); at f1800 x 619-1020, y 875-1481. White frame and "GERMANY" bottom text visible in every sampled frame (1800, 1840, 1870, 1878, 1895, 1905 viewed). Occluder search: max 9x9 residual after grade fit 20.6 (threshold 40) on the final video, 29.0 on the RAW render (worst = GERMANY text row, a texture difference), so the post paste hides no snowflake, candle or hand. Caption band 1746-1866 px; poster frame bottom ~1735 px at f1878 (gap ~15 px, measured on 2K crop), earlier frames far above it. No caption, person, candle or snowflake on the poster in 1856-1905. |
| E3 video ends <= 1.2 s after last word starts | PASS | "short." starts 62.602 s (ASR+measured 0.102 s delay) or 62.65 s acoustically; video 63.533 s -> 0.93 s (0.88 s). Last frames 1895-1905 still on the poster, no fade (poster mean luma 0.516-0.517 constant). |
| E4 final move lands on poster on "short" (~f1878) | PASS | Artwork width % of frame: 27.9 (f1800) -> 29.2 (1840) -> 32.9 (1856) -> 46.5 (1870) -> 52.9 (1878) -> 54.0 (1905). Growth peaks ~1.2 %/frame at f1866-1871, falls to 0.2 % at 1877->1878 and <= 0.1 %/frame after; x0 steady at 333-334 from 1889. Landing f1878 = "short" (f1878.1). |
| E5 real shop file at true aspect | PASS | sha256 poster_2k.png = run-a/posters/nuremberg.png = bc755636...afc; file 1024x1536 = 1.500; on-screen quad aspect 1.499-1.510. Rectified 2K crop vs file (256x384): MAE 11.0-11.8, PSNR 24.1-24.8; greyscale corr 0.984-0.990, SSIM 0.908-0.913 in 1878-1905. Raw render (before paste) grey corr 0.971-0.988. Side-by-side at f1878 checked by eye: same artwork, ~5 % darker (mean ratio 0.948). |
| Payoff readability (width, focus, hero, no light band) | PASS | f1878: artwork 52.9 % of frame width (~55 % with frame), 23.5 % of frame area, largest object. Sharpest: mean |Laplacian| 21.8 on poster vs 6.2 rest. Brightest: poster mean luma 0.517 vs rest 0.325 (rule 320 PASS); rule 200: 0.00 % pixels >= 250, grey SSIM 0.908 >= 0.9; rule 292: p98 outside quad 0.863-0.867 >= 0.84. Light band: 31-row smoothed row-ratio to file 0.936-0.970 against a global 0.948 (+-1.5 %), no band. |
| S1 hook oddity, no date/place-first | PASS | Line 1 "A whole city almost threw its Christmas market a 400th birthday party, all because of one ink blot." starts 0.10 s, 19 words; no date, no place, no "did you know". |
| S2 "You see," 3-8 s | PASS | "You" 6.46 s (mix time). |
| S3 doubter, one quoted mocking line | PASS | "It says 1628! Print the banners!" starts 14.16 s (window 8-15 s, 0.84 s margin), ends 16.64 s; party team laughs, party man lip-syncs. |
| S4 2-3 escalations with time markers | PASS | "So the museum tried..." 27.28 s; "Then she went..." 31.30 s (both in 15-35 s); third "The girl who gave the box..." 35.58 s just outside. |
| S5 reveal 50-85 % | PASS | "had to be a seven" 50.00 s = 78.7 %; "1678!" 52.18 s = 82.1 % (runtime 63.533 s). On screen the 7 shows on f1565-1587 (viewed f1566/1572/1584). |
| S6 [C] last sentence is the payoff, no on-your-wall/CTA/place tag | PASS | "...the party's still on. It's just 50 candles short." Last word "short." f1878. |
| S7 roles not names | PASS | VO: no personal names; "Nuremberg's" once; "Christkind" is a role; protagonist "an archivist". |
| S8 1-4 numbers, numerals as digits in captions | FAIL | Spoken quantities 400th, 1628 (x2), 1678, 50 (x2) = 4 at the cap; but the digits "two"/"seven" are captioned as words: post.json [680,'a two?'], [712,'seven?'], [1525,'seven.'] while S06/S15 show them as the numerals 2 and 7. Counting them as numbers also gives 6 > 4. Fix: captions "a 2?", "7?", "7." |
| S9 story true, tied to poster place, facts sourced | FAIL | Every row of the fact table is supported (details below) and the story is tied to Nuremberg, the poster place. Two on-screen/spoken details have only one source: (a) "ink blot" (the hook word): PM 1168 says "Tintenkleks"; the cited sonntagsblatt text only says "verschmiert und fast unleserlich" (no ink blot). (b) "Grab No. 54" (on screen S10 and S11 f1158-1245): PM 1168 only; sonntagsblatt names St. Johannis but no grave number; the timeline has neither. Also the sources are not independent (epd and the timeline restate the city release). |
| S9b no real living person shown/named; 1678 names historic | PASS | On screen: Regina Susanna Harßdörfferin and Susanna Eleonora Elbsin (box, S02/S05/S15), parents Georg Sebastian Elbs and Eleonora Elbs geb. Kraus (church book S11, f1200/1230). PM 1168: Regina 1663-1731, Susanna d. 1721, Georg Sebastian d. 1666, Eleonora d. 1682: all historic. No living person named (the mayor and the current Christkind from the sources are not used). Christkind (S17 f1746) is a generic cartoon girl with crown. |
| S10 trend-led, true link, no logos/likeness/endorsement | PASS | Trend (brief): Christmas-market season opening; link true: opening Fri 27 Nov 2026, 5:30 pm (ckm_26_information_en.pdf "Friday, November 27, 2026, at 5.30 pm"; tourismus page "November 27 to December 24, 2026"). No logos seen in S18 or the text frames; "KUNSTDRUCK" is a generic word. |
| R14 [C] no date-first hook | PASS | Opens "A whole city..." |
| R15 [C] doubter present | PASS | See S3. |
| R16 [C] escalation not a list | PASS | See S4: narrative steps, no list of quantities/names. |
| R17 [C] reveal present | PASS | See S5. |
| R18 [C] no "X, on your wall"/card CTA ending | PASS | See S6, E1. |
| R24 [C] not too many names/numbers | PASS | VO: 0 personal names, 1 place name, 4 distinct numbers. |
| Rule 173 script template | PASS | Hook 0.10 s, "You see," 6.46 s, quoted doubter 14.16 s, escalations 27.28/31.30 s, reveal 78.7-82.1 %, payoff on last word. |
| Rule 174 | PASS | See S1. |
| Rule 175 | PASS | See S7. |
| Rule 176 | PASS | 4 quantities (400, 1628, 1678, 50); see S8 for the two/seven digit note. |
| Rule 177 | PASS | See S6. |
| Rule 178 [C] poster ending | PASS | E1-E4. |
| Rule 179 VO pace | PASS | 216 words / 62.88 s = 3.435 w/s (3.4-4.1); word-time gaps > 0.8 s: 1 ("seven." -> "1678!" 1.06 s), > 1.2 s: 0. Raw take 3.18 w/s is below the rule-338 floor (FINDINGS F1, accepted by the run lead, not the owner; outside my rule list). |
| Rule 323 [C] script gate before recording | **FAIL [C]** (records) | SCRIPT_GATE.md exists, every row PASS, beat marks estimated at 3.75 w/s. But the probe "dated before the VO file" is not shown: its header says "Written 2026-11-24T04:50Z, BEFORE any VO generation", while VO_PACE.txt says written 04:43Z and measures take A, vo_A_raw.mp3 on the mount is 04:39:11 and SCRIPT_GATE.md's own mount time is 04:38:30. The self-stamp puts the gate after the VO. The script content itself passes every 323 row on the real timings, so the video is not affected; the run lead should confirm the true order from the builder's original files. |
| Rule 324 [C] VO pace gate | PASS | VO_PACE.txt has w/s, gap list, doubter and reveal times; my recomputation matches (3.435 w/s, 1 gap > 0.8 s). |
| Rule 325 [C] beat windows + one protagonist | PASS | Real timings with +0.102 s delay, runtime 63.533 s: hook from 0.10 s (19 words); "You see," 6.46 s (3-8); doubter quote 14.16 s (8-15, ends 16.64 s); escalations 27.28 s, 31.30 s (15-35); turn "That's when the big birthday fell apart" 44.58 s = 70.2 % (70-75, 0.13 s margin); reveal 78.7-82.1 % (70-90); payoff "short." last word. One protagonist (the archivist, "she") with a goal (check the box's year) and a doubter (the party team). Note: escalation 1 is the museum's photo test, not the protagonist's act. |
| Owner story items | PASS | 1628 only as the planned year: "400 JAHRE 1628-2028" banner (S01 f60), "1628 ?" imagined sign (S12 f1290), the 2 tried on (S06); reveal reads 1678 (S15 f1566-1584, S16 "1678" sign f1632) and 350 (S17 "350 JAHRE 1678-2028" f1746; S18 left edge). 2028-1678 = 350 matches PM 1168 "350. Jubiläum". Poster whole inside the payoff scene (E1/E2). |

## Fact table check (each row against its two sources)
1. 400th jubilee planned for 2028: PM 1168 ("Vorbereitungen für das Jubiläum ... 2028", "400 Jahre") + sonntagsblatt (350 not 400 in three years). Supported.
2. Box ~20 cm, pencil-case size: PM ("knapp 20 Zentimeter lang ... Federmäppchen"), timeline ("19-centimeter-long bentwood box", GNM), sonntagsblatt ("ähnlich groß wie ein Federmäppchen"). Supported.
3. Inscription on the bottom, Elbs -> Harsdörffer, Kindles-Marck: PM ("Widmung auf der Unterseite ... Regina Susanna Harßdörfferin von der Jungfrau Susanna Eleonora Elbsin zum Kindles marck überschickt"), timeline (same, "Erbsin (oder Elbsin)"), sonntagsblatt (same). Supported; on-screen text matches PM word for word.
4. Third digit smudged / ink blot, 1628 or 1678: PM yes ("verschmiert und teilweise durch einen Tintenkleks verdeckt"); sonntagsblatt supports the smudge only. Ink blot single-sourced.
5. Museum sources and photo tests no answer: PM + sonntagsblatt. Supported.
6. Cemetery research, St. Johannis, grave 54, parents married 1651: PM all; sonntagsblatt St. Johannis + 1651, no grave number. Grave 54 single-sourced.
7. Recipient 1663-1731: PM + sonntagsblatt. Supported.
8. 1678, 50 years younger: PM, timeline 2025 entry ("50 years younger ... not 1628, but 1678"), sonntagsblatt. Supported (christkindlesmarkt.de not fetched; not needed).
9. Researcher framing: PM (GNM suspected 1678, Stadtarchiv confirmed). Matches the stated [INFERRED] framing.
10. Christkind prologue from the Frauenkirche balcony: tourismus ("the balcony of the Church of Our Lady"), Wikipedia ("from the balcony of the Frauenkirche church"). Supported.
11. Opens Fri 27 Nov 2026, 5:30 pm: ckm_26_information_en.pdf + tourismus page. Supported.

## Other defects (not scored above)
- S18 f1800-1855: the stall front's wood planks right of the poster are blotchy/posterized (mottled orange on dark plum, std 26.6 luma in x1150-1440 y1000-2400; crop at f1800 viewed). Reads as noise.
- S18 f1878-1905: the bottom ~third of the frame below and right of the poster is a nearly flat dark plum mass (mean luma 35/255 in y1900-2500); easel and stall read as a void. The poster wins the brightness rule partly through this darkness.
- S18 landing: the "KUNSTDRUCK" stall sign is cut by the poster and the right frame edge ("KUNST" only), and the "350 JAHRE" banner is cut at the left edge (rule 63 asks for whole lettering).
- S18 f1800-1850: the party man's handful of candles is tiny (a few coloured sticks at his hand), and he is out of frame from ~f1856, so no candles are on screen on "50 candles short".
- Caption "short." top sits ~15 px under the poster frame at f1878: clear, but tight.
- script.md says the two 1678 names are the only names on screen; the S11 church book also shows the parents (Georg Sebastian Elbs, Eleonora Elbs geb. Kraus). They are historic and sourced (PM 1168), so this is a documentation error only.
- The "So the museum tried..." escalation is carried by the museum, not the protagonist; "she" in "Then she went" refers back 30+ words to the archivist.

## Summary table
| ID | Result |
|---|---|
| E1 | PASS |
| E2 | PASS |
| E3 | PASS |
| E4 | PASS |
| E5 | PASS |
| Payoff readability | PASS |
| S1 | PASS |
| S2 | PASS |
| S3 | PASS |
| S4 | PASS |
| S5 | PASS |
| S6 | PASS |
| S7 | PASS |
| S8 | FAIL |
| S9 | FAIL |
| S9b living persons / historic names | PASS |
| S10 | PASS |
| R14 | PASS |
| R15 | PASS |
| R16 | PASS |
| R17 | PASS |
| R18 | PASS |
| R24 | PASS |
| Rule 173 | PASS |
| Rule 174 | PASS |
| Rule 175 | PASS |
| Rule 176 | PASS |
| Rule 177 | PASS |
| Rule 178 | PASS |
| Rule 179 | PASS |
| Rule 323 | FAIL [C] (records/dating only) |
| Rule 324 | PASS |
| Rule 325 | PASS |
| Owner story items | PASS |

Count: 34 rows, 31 PASS, 3 FAIL (1 critical: rule 323 dating record; S8 and S9 non-critical).
