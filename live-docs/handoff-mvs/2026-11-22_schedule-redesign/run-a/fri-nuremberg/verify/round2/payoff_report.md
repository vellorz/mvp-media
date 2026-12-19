# Verify r2, slice 5/5: poster payoff scene and story/script (nb_r2_2k.mp4)
Verifier: payoff (independent). Inputs read-only; work files in /tmp/claude-verify-payoff2/. Date 2026-11-24.

## Method (evidence I produced)
- ffprobe: video 1440x2560, 30/1 fps, 1906 frames, 63.533 s; audio 63.533 s.
- Frames 1788-1905 dumped at full 2K (input seek 59.6 s). Numbering checked against r2/f6 samples (best match = same frame number at 1794, 1800, 1878, 1902). Hard cut at 1800: mean abs diff 65.0 against 0.2-5.4 for the frames around it.
- VO delay in the final video's own audio track: cross-correlation of vo_trim.wav and vo_comp.wav (48 kHz) at 0.5 s, 30 s and 60.5 s = 0.102 s each (peak r 0.86-0.98). "short." starts 62.50 s VO = 62.602 s video = f1878.1. Acoustic check: >3 kHz energy of the "sh" rises at 62.55 s VO (36.6 -> 59.3 dB) = 62.652 s video = f1879.6.
- Poster: posterquad.json (normalised, y up) used for every S18 frame 1800-1905, on the finished video (all 106 frames) and on the raw nb2 render clips2/S18_1800_ and S18_1860_ (29 sampled frames). Rectified 512x768 crops vs the file: MAE, grey correlation, SSIM, per-channel linear fit and 9x9 residual-blob search; 31-row smoothed row ratio for light bands. White-frame ring (quad scaled 1.012-1.055) checked for occlusion in all 106 frames; white-frame bounding box and caption glyph rows measured.
- Sources fetched now: City of Nuremberg PM Nr. 1168 (PDF, text extracted), sonntagsblatt/epd article, city timeline 26_a_market_timeline.pdf (text extracted), PM 1168 Leichte Sprache page, a search for ckm_26 information / tourismus pages (opening 27 Nov 2026 17:30, prologue from the Frauenkirche balcony).

## Round 1 FAILs: before / after
| R1 item | before (r1) | after (round 2 evidence) | status |
|---|---|---|---|
| S8 digits as words in captions | post.json [680,'a two?'], [712,'seven?'], [1525,'seven.'] | r2 post.json: [680,'a 2?',703], [712,'7?',729], [1525,'7.',1555]; seen on screen f690 "a 2?", f720 "7?", f1530 "7." | FIXED |
| S9 two details single-sourced (ink blot; grave No. 54) | "Tintenkleks" and "Grab Nr. 54" only in PM 1168 | script.md unchanged (mount time Nov 24 05:16). Re-fetched: sonntagsblatt says only "die dritte Ziffer ist verschmiert und fast unleserlich" and "mit ihren Eltern auf dem Friedhof St. Johannis bestattet", no ink blot, no grave number; timeline has neither; Leichte-Sprache PM has neither. Search for a second source for either found none. "Grab No. 54" still on screen (S10 f1110 slab "54", S11 f1200 "...ab No. 54"); "ink blot" is still the hook. | NOT FIXED |
| Rule 323 [C] gate dated before VO not shown | SCRIPT_GATE.md self-stamp 04:50Z after VO_PACE 04:43Z / vo_A_raw 04:39 | Same files, same stamps: SCRIPT_GATE.md line 2 "Written 2026-11-24T04:50Z, BEFORE any VO generation", mount time 04:38:30; VO_PACE.txt "written 2026-11-24T04:43Z", mount time 04:43:58. No new record. | NOT FIXED (record only; not render-level) |

## Scored items
| ID | Result | Evidence |
|---|---|---|
| E1 poster in-world in payoff scene, never "on your wall" | PASS | f1800-1905: framed poster on a wooden easel in front of the prints stall ("KUNSTDRUCK" sign f1800-1860, "KUNST" at landing), cobbles, "350 JAHRE" banner on the church behind; party man with candles beside it 1800-1866. Last VO line has no "on your wall"/CTA; no end card (last caption ends f1895, frames 1895-1905 stay on the poster). |
| E2 whole poster, never cropped, nothing covering it | PASS | Quad (whole file incl. cream border and GERMANY) inside the frame on all 106 frames: f1800 x 619-1020 y 875-1481; f1905 x 333-1110 y 530-1696. White frame bbox inside on all: f1800 x 588-1048 y 846-1508; f1878 x 287-1156 y 493-1740; f1905 x 279-1165 y 477-1748. White-frame ring fill 0.999-1.000 in every frame 1800-1905 (no hand, candle, snowflake on the frame). Occluder search on the finished video: max 9x9 residual 39.6 (f1830), every frame's max sits at rect row 739/768 = the GERMANY text row (texture), residual map viewed at 1800/1830/1878/1905: no blob. Raw render (before paste): grey corr 0.963-0.976, max residual 33.5-41.1, always at row 370/384 (GERMANY row), so the paste hides no occluder. Captions: glyph outline rows 1750-1859 (1843-1890); frame bottom 1740 at f1878 (gap 14 px), 1746 at f1890 (gap 8 px): no caption on the poster or frame. No caption 1895-1905. |
| E3 video ends <= 1.2 s after last word starts | PASS | "short." 62.602 s (word time + measured 0.102 s) or 62.652 s acoustically; video 63.533 s -> 0.93 s (0.88 s). Poster mean luma 0.516-0.517 in 1878-1905, no fade. |
| E4 final move lands on poster on "short" (~f1878) | PASS | Artwork width % of frame: 27.9 (1800) -> 29.5 (1842) -> 32.9 (1856) -> 41.8 (1866) -> 46.5 (1870) -> 52.9 (1878) -> 54.0 (1905). Growth peaks 1.20 %/frame at f1869, falls to 0.45 (1877), 0.24 (1878), <= 0.11 from 1879, 0.00-0.01 from 1897. Landing f1878 = "short" f1878.1 (acoustic 1879.6). |
| E5 real shop file at true aspect | PASS | sha256 poster_2k.png = posters/nuremberg.png = bc755636...abafafc; file 1024x1536 = 1.500; on-screen quad aspect 1.501-1.508 (all 106 frames). Rectified 2K crop vs file (512x768): MAE 9.7-10.6; grey corr 0.981-0.990 (0.990 at 1878-1905); SSIM 0.826 (f1800, poster 28 % wide) rising to 0.906-0.910 at 1878-1905. Side-by-side viewed (resid.jpg): same artwork, gain 0.943-0.947. |
| Payoff readability (width, focus, hero, no light band) | PASS (see rule 292 row) | f1878: artwork 52.9 % of frame width, frame 60.3 %; poster area 23.5 % (29.5 % with frame), largest object. Sharpest: mean abs Laplacian 22.3 inside vs 9.1 outside. Brightest (rule 320 metric): poster mean luma 0.517 vs rest 0.404. Rule 200: 0.00 % pixels >= 250, grey SSIM 0.906 at landing. Light band: 64-row blocks of row ratio / global gain 0.969-1.009; the only deviation is a 3 % DARK dip in the water rows (512-576 of 768), no light band. Note: the KUNST sign (1.7 % of frame) has a higher per-pixel mean (0.753) than the artwork; the poster with its frame averages 0.579. |
| Rule 292 p98 outside quad | FAIL | Finished video f1878-1905: 0.858-0.863 (>= 0.84 PASS). Raw render (clips2 S18_1860_, f1878 and f1905): 0.839 against >= 0.86. Much better than r1's raw (0.682 at f1878, measured now on clips/S18_1860_), but under the rule. Not render-level: finished video passes. |
| S1 hook oddity, no date/place first | PASS | Line 1 "A whole city almost threw its Christmas market a 400th birthday party, all because of one ink blot." from 0.10 s, 19 words; no date, place or "did you know". |
| S2 "You see," 3-8 s | PASS | "You see," 6.46 s. |
| S3 doubter, one quoted mocking line | PASS | "It says 1628! Print the banners!" starts 14.16 s (8-15 s), "Print the" 15.96 s; S04 setup B single of partyA (cut 423). |
| S4 2-3 escalations with time markers | PASS | "So the museum tried..." 27.28 s, "Then she went..." 31.30 s (both 15-35 s). Weak marker on the first ("So"). |
| S5 reveal | PASS | "...had to be a seven" 50.38 s = 79.3 %; "1678!" 52.18 s = 82.1 % (70-90 % and 50-85 %). On screen the 7 shows f1572 (viewed). |
| S6 last sentence is payoff, no CTA/place tag | PASS | "...the party's still on. It's just 50 candles short." Last word "short." f1878. |
| S7 roles not names | PASS | 212 word tokens: no personal names; "Nuremberg's" once; "Christkind" a role; protagonist "an archivist". |
| S8 1-4 numbers, numerals as digits in captions | PASS | Captions digits: "a 400th", "1628!", "a 2?", "7?", "7.", "1628.", "1678!", "50", "50". Quantities/years: 400, 1628, 1678, 50 = 4. The 2 and 7 are the digit being tested, not extra quantities (my judgement; counted as numbers it would be 6). |
| S9 story true, facts sourced (2 sources each) | FAIL | Rows 1-3, 5, 7-11 each supported by two sources (details below). Row 4 (ink blot) and the on-screen "Grab No. 54" (S10/S11) have one source only (PM 1168); the second cited source (sonntagsblatt) says only "verschmiert" and "Friedhof St. Johannis". The sources are also not independent (epd restates the city release). Not render-level: the facts are true per the official city release. |
| S9b no living person shown/named; 1678 names historic | PASS | On screen: Regina Susanna Harßdörfferin and Susanna Eleonora Elbsin (box f162/690/1530/1572), Georg Sebastian Elbs and Eleonora Elbs geb. Kraus (church book f1200/1236). PM 1168: Regina 1663-1731, Susanna d. 1721, Georg Sebastian d. 1666, Eleonora d. 1682: all historic. Mayor and current Christkind from the sources are not used. Christkind f1746: generic cartoon girl with crown. |
| S10 trend-led, true link, no logos | PASS | Market opening Fri 27 Nov 2026, 17:30 (city 2026 information sheet; tourismus page Nov 27-Dec 24 2026). No logos in S18 (frames viewed); "KUNSTDRUCK" is a generic word. |
| R14 [C] no date-first hook | PASS | See S1. |
| R15 [C] doubter present | PASS | See S3. |
| R16 [C] escalation not a list | PASS | See S4. |
| R17 [C] reveal present | PASS | See S5. |
| R18 [C] no on-your-wall / CTA ending | PASS | See S6, E1. |
| R24 [C] not too many names/numbers | PASS | 0 personal names in VO, 1 place name, 4 quantities. |
| Rule 173 script template | PASS | Hook 0.10 s, "You see," 6.46 s, doubter 14.16 s, escalations 27.28/31.30 s, reveal 79.3-82.1 %, payoff last word. |
| Rule 174 | PASS | See S1. |
| Rule 175 | PASS | See S7. |
| Rule 176 | PASS | See S8. |
| Rule 177 | PASS | See S6. |
| Rule 178 [C] poster ending | PASS | E1-E4. |
| Rule 179 VO pace | PASS | 216 script words / 62.88 s = 3.435 w/s; gaps > 0.8 s: 1 ("seven." -> "1678!" 1.06 s); > 1.2 s: 0. Raw take 3.18 w/s (F1) is the run lead's accepted exception, outside this slice. |
| Rule 323 [C] script gate before recording | FAIL (record only, not render-level) | See R1 table: the gate's own stamp (04:50Z) is after VO_PACE (04:43Z). Script content passes every 323 row on real timings. |
| Rule 324 [C] VO pace gate | PASS | VO_PACE.txt present; my recomputation matches (3.435 w/s, 1 gap > 0.8 s). |
| Rule 325 [C] beat windows + one protagonist (outline strictly) | PASS | Real timings (+0.102 s), runtime 63.533 s: hook from 0.10 s, 19 words (9-21); "You see," 6.46 s (3-8); doubter 14.16 s (8-15); escalations 27.28, 31.30 s (15-35); turn "That's when the big birthday fell apart" 44.58 s = 70.2 % (70-75, margin 0.13 s); reveal 79.3-82.1 % (70-90); payoff "short." last word. One protagonist (archivist, "she") with a goal, plus the doubter (party team). Note: escalation 1 is done by "the museum", not the protagonist. |
| Owner story items | PASS | 1628 only as the planned/tested year: "400 JAHRE 1628-2028" (f60), 2 tried on (f690), "1628 ?" (f1290), spoken "long after 1628" (f1236). Reveal 1678 (f1572, sign f1632) and 350 ("350 JAHRE 1678-2028" f1746, S18 left edge). 2028-1678 = 350 matches PM 1168 "350. Jubiläum". Poster whole in the payoff scene. |

## Fact table check (each row against its two sources)
1. 400th planned for 2028: PM 1168 ("Vorbereitungen für das Jubiläum ... 2028", "400 Jahre") + sonntagsblatt ("nicht aber sein 400-jähriges"). Supported.
2. Box ~20 cm, pencil-case size: PM ("knapp 20 Zentimeter lang ... Federmäppchen"), timeline ("19-centimeter-long bentwood box"), sonntagsblatt ("ähnlich groß wie ein Federmäppchen"). Supported.
3. Inscription on the bottom, Elbs -> Harsdörffer, Kindles marck: PM, timeline, sonntagsblatt (same wording). Supported; on-screen text matches.
4. Third digit smudged / ink blot: PM ("verschmiert und teilweise durch einen Tintenkleks verdeckt"); sonntagsblatt "verschmiert" only. Ink blot single-sourced.
5. Museum sources and photo tests inconclusive: PM + sonntagsblatt ("Weder Quellen des Museums noch fototechnische Untersuchungen"). Supported.
6. St. Johannis, grave 54, parents married 1651: PM all three; sonntagsblatt St. Johannis + 1651, no grave number. Grave 54 single-sourced.
7. Recipient 1663-1731: PM + sonntagsblatt. Supported.
8. 1678, 50 years younger: PM, timeline 2025 entry, sonntagsblatt. Supported.
9. Researcher framing: PM (GNM suspected, Stadtarchiv confirmed). Matches the stated [INFERRED] framing.
10. Christkind prologue from the Frauenkirche balcony: tourismus.nuernberg.de + Wikipedia (search results). Supported.
11. Opens Fri 27 Nov 2026, 17:30: ckm_26_information_en.pdf + city press page / tourismus. Supported.

## Other defects (not scored above)
- S18 f1866-1867: partyA and her candles leave frame just before "candles" is spoken (f1867-1878), so no candles are on screen on "50 candles short" (candles visible f1800-1865).
- S18 caption to frame clearance is tight: 14 px at f1878, 8 px at f1890 (caption "short." sits on the easel ledge).
- S18 landing: "KUNSTDRUCK" sign cut to "KUNST" by the poster and the right edge; "350 JAHRE" banner cut at the left edge from ~f1870.
- S15 f1530: caption "7." is on screen while the box still shows the blob; the 7 appears only at ~f1565 (the line itself says "had to be a seven", so it reads as anticipation, minor).
- Improved from r1: S18 bottom third no longer a dark void (mean luma 0.345 at f1878 vs 0.137 in r1).
- script.md still says the two 1678 names are the only names on screen; the S11 church book also shows the parents (historic, PM 1168). Documentation only.

## Summary table
| ID | Result |
|---|---|
| E1 | PASS |
| E2 | PASS |
| E3 | PASS |
| E4 | PASS |
| E5 | PASS |
| Payoff readability | PASS |
| Rule 292 (raw p98 0.839 < 0.86) | FAIL |
| S1 | PASS |
| S2 | PASS |
| S3 | PASS |
| S4 | PASS |
| S5 | PASS |
| S6 | PASS |
| S7 | PASS |
| S8 | PASS (R1 FAIL FIXED) |
| S9 | FAIL (R1 FAIL NOT FIXED) |
| S9b | PASS |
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
| Rule 323 | FAIL (record only, [C] rule but not render-level; R1 NOT FIXED) |
| Rule 324 | PASS |
| Rule 325 | PASS |
| Owner story items | PASS |

Count: 35 rows, 32 PASS, 3 FAIL (rule 292 raw p98, S9 sourcing, rule 323 dating record). Render-level criticals [C] (rule 365): 0.
