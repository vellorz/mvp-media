# Detroit round 10 (final candidate): verifier slice 3 of 6, TEXT AND SAFE AREAS

Audited file: `/root/det/out/det_r10_2k.mp4`, sha256 4f0c4164...5dae (matches COMMON), 1440x2560, 1652 frames.
Post record: `det_r10_2k.mp4.post.json` has 164 cards and font_px 102. `capbase.json` gives the per-card baselines; its start/text/end values are identical to post.json for all 164 cards.
Spec: master guide sha256 cdd746f3... (v1.18, confirmed). Rulebook through 335a: sha256 ae7c8414... (confirmed from `origin/claude/project-thread-idjjf0`). Sections read: guide a.12, d (typography table), l.4, m.4 and x.7; rules 54, 186, 212, 288 [C], 314 and 327 [C].
Note: the prompt names `det_r3_2k.mp4.post.json` for rule 314. I measured the r10 record, which is the one for this video.

## Method (my own evidence only)
- **Full 2K pixel scan** of all 1652 frames. A caption pixel is white (min RGB >= 235) within 2 px of black (max RGB <= 35). For each card I kept the pixels present on >= 80 % of its frames, in a window from baseline -200 px to +80 px, and measured the fill box.
- **Swap check.** A second full pass measured the caption-mask XOR between consecutive frames in both bands (rows 350-600 and 1350-2000). All 164 record swaps show a pixel change, and there are 0 large changes off a record boundary.
- **Timing.** Lag = card start - (word onset + 0.1 s) x 30. Words come from `vo_final.wav.words.json`, aligned by difflib.
- **Faces (T7).** Every-frame clearance between the measured caption boxes (fill +9 px top/left, +16 px right/bottom for the stroke and shadow) and `frozen_r10/faceboxes.json`. Poster clearance was checked against `posterquad.json`.
- **Viewing.** I viewed all 276 sixth-frame samples on 12 contact sheets. I also took 2K crops of 70 extracted frames: 108-140, 342-474, 552-570, 636-666, 768, 780, 870, 894, 1008-1062, 1080, 1222-1230, 1302, 1308, 1320-1446, 1600, 1607, 1636, 1646 and 1651.

## Round-3 FAILs re-checked

| Round-3 FAIL | Status | New evidence |
|---|---|---|
| T1 baseline: 31 cards off the band, 29 jumps outside S21 [CRITICAL] | **Mostly fixed, NOT fully fixed** | 158 of 164 cards are on 0.7168. Outside S21, **3 cards are off the band**: "baseball" (405-413) has its fill bottom at 76.48 % H, while "town," (414-429) and "the Tigers" (430-440) sit at 60.59 / 60.74 % H. That makes 2 jumps out and 1 back, over 36 frames. S06 (431-475) now has the caption on the band from "were" (441) onward. The S18 bounce is gone, and every S18 card is on the band. |
| In-world text: S18 year calendars missing [CRITICAL] | **FIXED** | 2K crops show the calendar in frame through S18 with legible headers and correct spelling. The sequence is: NOVEMBER 1934 / 29 (circled) / THANKSGIVING at f1320-1340; THANKSGIVING 1935 / GAME DAY at f1344; 1937 at f1365; 1938 at f1374-1380; grey NO GAME for 1939 (f1392), 1940 (f1398), 1942 (f1404), 1943 (f1410) and 1944 (f1416-1422); THANKSGIVING 1945 / GAME DAY at f1428-1440; THANKSGIVING 2026 / GAME DAY at f1446-1458. The wall is never bare. |
| S8 five numbers [minor, known] | NOT FIXED (known, needs a new VO) | There are still 5 numbers: 1934, 8,000, 94, 26,000 and 19-16. |

## Full audit

| ID | PASS/FAIL | Evidence |
|---|---|---|
| T1 caption box bottom 71.7 +-0.5 % H | **FAIL (CRITICAL)** | **On the band:** 158/164 cards are at baseline 0.7168. The measured fill bottom of the 110 band cards without descenders is 71.64-71.68 % (median 71.68). **Off the band (outside S21):** "baseball" at 76.48 %, then "town," and "the Tigers" at 60.6-60.7 %. So the caption drops 5 % H, then jumps 16 % H up, then comes back down at f441. The jump crosses the S05/S06 cut. Why the builder moved them: at the band position, "baseball" would hit small crowd faces on 9 frames (405-413, face at y 65-70 %), "town," on 5 frames (425-429), and "the Tigers" **on only 1 frame (430)**. "the Tigers" nevertheless stays at 60 % for 10 frames of S06 (431-440), where the 2K crops at f432 and f438 show only the newsboy's body and satchel in the band. Rick has "no baseline shift" in 19/19 videos (guide d; m.4; x.7). Faces are meant to be cleared by staging. This is far better than round 3 (31 cards), but a viewer still sees the caption hop over the S05 crowd and into S06. COMMON describes this as "S05's last frames"; in fact it also covers S06 f431-440. |
| T1 S21 exception (top band) | PASS | "its" (1601-1606), "turkey" (1607-1616) and "around." (1617-1636) have their fill at 16.25-20.23 % H. Including the stroke, the top is about 15.98 % H, clear of the 12 % top UI zone. Poster image top minus caption box bottom (posterquad) is +177 px at f1601 and +83 px at f1636, never negative. The gilt frame top is 21.21 % H at f1636 (column profile) against a box bottom of about 20.1 %, so the box does not touch the frame. "plans" (1591-1600) is on the band, below the poster (gap +64 to +128 px at f1598-1600; the 2K crop at f1600 shows it on the turkey). A bottom-band card would sit on the poster (frame bottom 80.0 % H at f1646), so the move is justified and happens once, with no 1-frame flicker. |
| T2 cap height 70-84 px @2560 | PASS | Measured fill heights: "NFL" 70 px, "94" 73 px and "In 1934" 73 px. Words with a dotted i or an ascender ("Detroit", "Lions", "Ohio") measure 83 px; comma cards ("8,000", "26,000") measure 88 px. font_px is 102. |
| T3 centred 50 +-0.5 % | PASS | Fill-box centres over all 164 cards: median 49.93 %, range 49.72-50.14 %. 0 cards are outside 49.5-50.5. |
| T4 <= 3 words; median width <= 50 % W | PASS (max noted) | 149 cards have 1 word, 15 have 2, and the maximum is 2. Median fill width is **19.9 % W**. **Max 54.1 % W ("Thanksgiving,", f1340-1365)**; 4 cards are over 50 %: Thanksgiving 51.7 (x2), the unbeaten 51.2 and Thanksgiving, 54.1. All are under Rick's widest (about 62 %). Cards per spoken word = 164/186 = 0.88, against guide l.4's 0.77-0.85 [guidance; report only]. |
| T5 lag <= +2 f; on screen >= 79 % | PASS | Lag over 164 cards: max **0.0 f**, min -3.0 f (card 0, "Detroit", forced to f0 for the hook), median -0.4 f. Distribution: 161 cards in (-1, 0] f, 2 in (-2, -1] and 1 at -3. **0 cards later than 0 f**, so 0 are over +2 f. Pixel swaps match all 164 record boundaries, with 0 stray swaps, 0 gaps and 0 overlaps. Number cards: "19-16," starts at 1228 against the "19" onset at 1228.8; "94" at 891 against 891.9; "26,000" at 1080 against 1080.6; "8,000" at 271 against 271.8. On screen: **1637/1652 = 99.1 %** (frames 1637-1651, the poster hold, carry 6-29 stray mask px and no caption). |
| T6 Montserrat Black white, black outline, shadow, crisp above dissolves | PASS | `post.py` l.78-80 loads Montserrat.ttf with `set_variation_by_name('Black')`. Measured fill (254.5-254.7) x3; stroke (0,0,0). Outline runs have a median of 7 px at f300 and f1310, which is 5.25 px @1080 (rule 186: 4-6 @1080). The shadow (+4,+5, blur 2, alpha 150) is visible at the lower right in every 2K crop. The caption is present at full strength through all 6 dissolves: the per-frame caption pixel count never drops under 482 (the smallest card, "a"; median 2159). Crops at f527 and f1590 (sample) show "“Football" and "country" crisp over the ghosted images. |
| T7 caption never covers a face or the poster [C], rule 288 | PASS | Measured caption boxes against `faceboxes.json` on all 1637 captioned frames: **0 overlap frames**. Tightest clearances: f413 "baseball" 17.7 px, f414 "town," 31 px, f1040 "The stadium" 42 px, f473-475 "and the" 48 px, f878-899 "NBC,"/"radio" 50 px. 2K crops of the tight cases are clear: f408/f413 ("baseball" beside the orange-cap boy, not touching), f552-570 (grandpa's chin above "Folks'll"), f636-660 ("radio-guy"/"thing" on the bow tie), f666, f870, f894 (on the operator's belt), f1008-1038 (S12 family; "hear." on the boy's shirt), f1040/f1050, f1302/f1308, f1440/f1446. Poster: see the S21 row. |
| S8 1-4 concrete numbers | FAIL (minor; known exception) | 5 numbers (1934, 8,000, 94, 26,000, 19-16). R24 also counts "Richards" said twice (words file: "Richards" at 6.3 s and 20.4 s). A new VO is needed. |
| R11 numbers as digits | PASS | Captions read "In 1934", "8,000", "94", "26,000" and "19-16,". None is spelled out. |
| R09 not too big | PASS | Cap height is 70-73 px @2560 (= 53-55 @1920), on Rick's 53-55. |
| R10 not too wide | PASS | Median width is 19.9 % W (Rick 24-49 %, Dresden 52-55 %). 91 % of cards are 1 word. |
| Rule 314 dwell | PASS | Mean **0.333 s** (0.32-0.35), median 0.267 s, P10 0.167 s, **P90 0.533 s** (<= 0.57). Shortest card 4 f, longest 38 f ("19-16,", spanning "nineteen to sixteen"). |
| Rule 186 / 212 text and punctuation | PASS | Script against caption tokens, diffed by difflib: the only differences are digits (eight thousand > 8,000; ninety-four > 94; twenty-six thousand > 26,000; nineteen to sixteen, > 19-16,) and curly quotes (“Football ... eat!”). Hyphen compounds (small-town, radio-guy) stay one token, and "!" and "?" are kept. |
| Text matches speech | PASS (1 uncertain) | Against the 186-token word file, after allowing for digit and hyphen joins, the one mismatch is **"Folks'll"**: the word file has "Folks" + "will". The caption follows the script. [uncertain]; same as round 3. I did not run a new ASR. |
| Safe areas (bottom 20 %, top 12 %) | **FAIL (minor)** | **Captions:** the band box ends at about 72.3 %, the lowest card ("baseball") at about 77.1 %, and the top-band box starts at about 15.98 %. All clear. **Subjects:** (1) the **BALL PARK sign**, the S05 key prop, is cut off at the top of the frame at f366-372. The green sign spans 0-3.0 % H at f366, 0-4.6 % at f372 and 0-9.6 % at f380; the 2K crop shows the lettering cut by the frame edge. It is inside the top 12 % zone until about f395 and clear from 12.4 % at f402. That makes about 1 s of the shot's lead text under the UI and partly out of frame (in round 3 it was at 8.0 % at f366). (2) The **poster's gilt frame bottom** is at **80.0-80.1 % H** at f1646 and f1651 (column-400 profile), which touches the 80 % line. MICHIGAN is at about 75-76 % H, inside the safe area. (3) The S18 calendars' top edge is at about 15 % H (f1344, f1392, f1428), and the newspaper top is 13.4 % at f450. Both are clear. |
| In-world text, legibility and spelling | PASS | **ON AIR** is whole and legible from f126. At f108-114 the foreground pillar cuts it to "ON AI" (a small note). **LION > LIONS** with the painter: f342 shows LION, f354 and f360 show LIONS. **BALL PARK** reads whole from f380 to f430 (cut at f366-372, see safe areas). **Newspaper:** THE MOTOR CITY EVENING POST / SEPTEMBER 1934 3 CENTS / TIGERS WIN PENNANT / Whole town goes baseball crazy (f450, f462, f474), and no caption crosses it now. **TICKETS / SOLD OUT** (f1056). **Scoreboard:** HOME 0 VISITORS 0 1ST QTR to f1227, then HOME 16 VISITORS 19 FINAL from f1228 (VO "19" at 1228.8). **Calendars:** NOVEMBER 1934 / 29 circled / THANKSGIVING (f768, f780, f1320-1340), then THANKSGIVING 1935-1945 / GAME DAY or grey NO GAME, then THANKSGIVING 2026 (see the r3 re-check). The year sequence skips 1936 and 1941 in my sampled frames; whether those appear on unsampled frames was not checked. **Poster:** DETROIT is whole; the bottom line MICHIGAN matches the shop file `Detroit, United States.png` bottom crop letter for letter (f1651). |
| No caption over a black or empty frame | PASS | The darkest captioned frame is f721 (mean 0.302). The maximum black share (max RGB <= 20) on a captioned frame is 2.06 % (f1223). The uncaptioned tail 1637-1651 is the bright poster hold (mean >= 0.569). |
| Owner must-have 1 (scene time), text-slice numbers only | PASS (partial) | VO pace 186 / 54.18 s = **3.43 w/s** (3.4-4.1). From `frozen_r10/shots.json` with dissolve midpoints: under 2 s 8/21 = **38.1 %**; over 4 s 5/21 = **23.8 %**; median **2.10 s**; dissolves **6, 9, 7, 11, 11, 11 f**, all within 5-12. Camera motion and still runs were not measured (shots slice). |
| Owner must-haves 2 (music) and 3 (bodies) | not scored | These belong to other slices. |

## Other defects noticed
- f431-440: the S05 fallback card "the Tigers" carries into S06 at 60 % H, printed across the newsboy's satchel (2K f432, f438). The band position would have been clear there.
- f405-429: the S05 crowd's small faces sit at 65-76 % H, which is the reason for the baseline moves. The crowd staging (or the camera tilt) is the real fix.
- f108-114: ON AIR is still cut by the foreground pillar ("ON AI") for the first ~0.6 s of S02.
- f1340-1365: "Thanksgiving," is 54.1 % W, the widest card, over 50 % (Rick allows up to about 62 %).
- f1050: during the roll-down, the top edge of the SOLD OUT blind shows as a thin garbled red strip over TICKETS for a few frames (the blind is moving; it reads clean at f1056).
- Calendar headers (THANKSGIVING 19xx) have a cap height of only about 30 px @2560 (about 15 px on a 1280-high phone). They are legible in 2K crops but small. The big GAME DAY / NO GAME words carry the beat.
- Grey NO GAME pages (f1392-1422) have moderate contrast (tan on pale pink). They are legible.

## Count

| ID | Result |
|---|---|
| T1 baseline | **FAIL (CRITICAL)**: 3 cards off the band, f405-440 |
| T1 S21 exception | PASS |
| T2 | PASS |
| T3 | PASS |
| T4 | PASS (max 54.1 % W) |
| T5 | PASS (max lag 0 f; 99.1 % on screen) |
| T6 | PASS |
| T7 | PASS (0 overlap frames) |
| S8 | FAIL (minor, known exception) |
| R11 | PASS |
| R09 | PASS |
| R10 | PASS |
| Rule 314 | PASS (mean 0.333 s, P90 0.533 s) |
| Rule 186/212 text | PASS |
| Text vs speech | PASS (Folks'll uncertain) |
| Safe areas | FAIL (minor): BALL PARK cut at the top f366-372; poster frame at 80.0 % |
| In-world text | PASS |
| No caption on black | PASS |
| Owner must-have 1 (partial) | PASS (partial) |
| Owner must-haves 2, 3 | not scored |

PASS 16, FAIL (CRITICAL) 1, FAIL (minor) 2, not scored 1.
Round-3 FAILs: in-world calendars FIXED; T1 mostly fixed (31 cards to 3) but still FAIL; S8 NOT FIXED (known).
