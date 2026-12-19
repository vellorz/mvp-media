# Payoff and script verifier, Cape Cod round 1 (slice 5 of 5)

**Video:** /root/cc/out/cc_r1_2k.mp4. ffprobe gives 1440x2560, 30 fps, 1817 frames, 60.567 s.

**How I measured**
- I extracted 2K frames 1700-1816 with ffmpeg to /tmp/claude-verify-payoff/ (outside the project).
- I read the poster quad for 1759-1816 from bridge/posterquad.json.
- I warped each frame's quad back to a rectangle and compared it with /root/cc/poster_2k.png.
- Word times are vo_trim.wav.words.json + 0.1 s. Runtime is 60.567 s.
- `cmp` shows that /root/cc/poster_src.png and the shop file "Cape Cod, Massachusetts.png" are byte-identical.

**Rules 323-325 are missing from the rulebook.** /home/user/mvp-media/engine/cartoon-3d/RULES_CONSOLIDATED.md (409 lines, mtime 07:35) ends at rule 322, and grep finds no 323-325 anywhere in the repo. I scored those rows from the definitions in prompt_payoff.txt.

## Poster payoff (S19, 1759-1816)

| ID | PASS/FAIL | evidence |
|---|---|---|
| E1 [C] | PASS | **In-world object:** the poster sits on an easel in the lit display bay of a shingled "PRINTS & POSTERS" shop. It is a plane called `poster` in scene_cc.py:359-366 (white mat `poster_frame`, bulbs, easel). Seen in frames 1759, 1779, 1793 and 1816.<br>**Paste tracks the plane:** the quad tracks the 3D plane every frame, so the post paste (post_cc.py `truepost`) follows the camera move.<br>**Nothing implies a wall at home:** no "on your wall", no wall-in-a-home framing, no CTA text. |
| E2 [C] | PASS | **All 58 frames are fully in frame.** The quad spans x 348-1093 and y 567-1685 px at its largest (1809-1816).<br>**Caption gap:** the caption top (font bbox + stroke) is at y 1744-1759. Minimum gap to the poster artwork is 59 px (1809-1816); to the mat bottom (y 1736-1740 at 1816) it is 4-8 px.<br>**Whole and uncovered:** the file's cream border and "MASSACHUSETTS" line are whole in 1759, 1779, 1793 and 1816. Nothing covers the poster, because the paste is the last layer before captions and the captions never reach it. |
| E3 [C] | PASS | The last word "first." starts at 59.78 s (59.68 + 0.1) and the video ends at 60.567 s, a gap of 0.787 s (≤ 1.2). There is no end card, fade or logo; frame 1816 is the poster close-up with the caption. |
| E4 | PASS | **Push speed:** poster width grows fastest at 1786 (+1.76 % W per frame), then +0.97 at 1792, +0.65 at 1793 and +0.43 at 1794. The main move lands on "first." (onset frame 1793).<br>**Settle:** a slow settle under 0.25 % W per frame runs to about 1811, then holds still 1812-1816 (5 f).<br>**Framing on the word:** at 1793 the poster is 48.0 % W, which is 93 % of the final 51.7 % W, and centred at x 0.501. The script's target is "first" at about f1793. |
| E5 | PASS | **Real shop file:** poster_2k.png against the shop file downscaled gives MAE 0.0025 and correlation 0.9997.<br>**Frame against file:** the in-frame crop against the file (400x600) gives correlation 0.961-0.970 and MAE 0.040-0.045 over all 58 frames.<br>**Aspect:** the projected quad aspect is 0.6652-0.6664 against the file's 0.6667 (2048x3072). That is within 0.25 %. |
| PAY-width | PASS (note) | **Width over the shot:** 16.7 % W at 1759 (the wide shop establisher), 27.7 % at 1779, 48.0 % at 1793, and 51.7 % at 1811-1816.<br>**Hero by size:** the poster plus mat is the largest single object from about 1785 on. Before that the shop facade dominates, which is the intended reveal. |
| PAY-focus / sharpest | PASS | **Sharpest object:** mean Laplacian magnitude in the poster is 3.1-3.2 times the rest of the frame (1760: 0.084 vs 0.027; 1816: 0.055 vs 0.018).<br>**Against the file:** sharpness relative to the file at the same pixel size is 0.51-0.88 after landing (1793-1816). It reads a little soft, from encode and warp, but nothing in the frame is sharper. |
| PAY-brightest (rule 320 [G]) | FAIL (not critical, guidance) | **Poster against the frame:** poster mean luma is 0.523-0.526 in every frame. The rest of the frame reads 0.437-0.471 for 1759-1784 (pass), then 0.535-0.555 for 1785-1816 (fail, every frame once the push fills the frame with the bright bay wall, mat and bulbs).<br>**Not lifted:** the paste uses gain k = 0.96 (post_cc.py `truepost`), while rule 320 allows up to 1.25 with p98 ≤ 0.95. The file's mean luma is 0.552 and its p99 is 0.773.<br>**Brighter areas:** the brightest 160 px tile outside the poster is 0.77-0.86 (bulbs and mat). |
| PAY-light band | PASS | **Row ratio:** per 50-row block, frame-crop luma over file luma is 0.941-0.957 at 1760, 1779, 1793 and 1816, a flat spread of 0.016.<br>**Column ratio:** 0.943-0.956.<br>**Scene fixes:** no band, matching the scene fixes (the area light is hidden from camera, and the facade shadow fix is in place). |

## Script items (script.md + word times)

| ID | PASS/FAIL | evidence |
|---|---|---|
| S1 | PASS | Line 1, "America's most famous landing spot was just the Pilgrims' second stop.", states the oddity. It does not lead with a date or place and has no "did you know". |
| S2 | PASS | "You see," starts at 4.12 s (frame 123), inside 3-8 s. |
| S3 | PASS | One quoted mocking line, from the sailors: "Pick a spot soon, or you're living on the beach!" (23.38-25.62 s). Its timing fails under rule 323 (below). |
| S4 | PASS | **Three escalations:** griping sailors after "Then for five weeks" (19.48 s); the corn taken on Corn Hill, with "the next year" (30.62 s); arrows after "Down the shore" (33.84 s).<br>**Markers:** two carry time markers, which meets "2-3". |
| S5 | PASS | **Reveal start:** "The Pilgrims never wrote one word about it" starts at 48.12 s, 79.4 % of 60.567 s, inside 50-85 %.<br>**Full reveal:** the elder's identification runs 50.46-56.90 s. |
| S6 [C] | PASS | The last sentence, "But Cape Cod got them first." (58.66-60.10 s), pays off the hook ("second stop" against "got them first"). It has no "on your wall", no CTA and no "Cape Cod, Massachusetts" tag line. |
| S7 | PASS | **Real person names in the VO: 0.** Faunce is "a 94-year-old church elder"; the other people are "the sailors" and "the men".<br>**Group and place names only:** Pilgrims, Wampanoag, Nauset, Mayflower, Cape Cod, Plymouth, Corn Hill, First Encounter, Hudson, New York. |
| S8 | FAIL (not critical) | **Count passes:** 4 concrete numbers (1620, five weeks, 121, 94), inside 1-4.<br>**Captions fail:** "five" is shown as a word (caption card [595, 'five', 606] in post.json). The item asks for numerals as digits; 1620, 121 and 94-year-old are digits. |
| S9 | PASS | **Facts check out.** All 10 fact-table claims match my web check and Bradford/Mourt-based secondaries:<br>• Provincetown first anchorage, 11 Nov 1620<br>• bound for the Hudson and turned back by shoals<br>• Compact signed on board<br>• about five weeks to Plymouth (11-16 Dec)<br>• Corn Hill, Truro, corn taken 16 Nov 1620 and repaid (hmdb 156633)<br>• First Encounter, Eastham, 8 Dec 1620: arrows and shot, no one hurt (WGBH, historynet)<br>• Hunt's 1614 kidnappings<br>• neither first-hand account mentions a rock (Wikipedia, history.com, Pilgrim Hall)<br>• 1741 and Faunce at 94; some sources say 95, which the table flags as uncertain<br>**Tied to the poster place:** the story is anchored to Cape Cod.<br>**Minor:** the elder's "That's the one." is shown in quote marks but is a dramatized paraphrase. Only the sailors' line is flagged as a paraphrase in the fact table. |
| S10 | PASS (note) | **Trend:** the brief names it ("trend: Thanksgiving, Thu Nov 26"). The Pilgrims-to-Thanksgiving link is true.<br>**No logos or likenesses:** the only on-screen text in S19 is the generic shop sign "PRINTS & POSTERS"; the Pilgrims are generic.<br>**Note:** script.md itself carries no trend note. |
| R14 [C] | PASS | The hook is not date-first. The date "1620" first comes at 4.64 s, in sentence 2. |
| R15 [C] | PASS | A doubter is present (sailors, quoted). |
| R16 [C] | PASS | Three escalations (S4). |
| R17 [C] | PASS | A reveal is present at 79.4 % (S5). |
| R18 [C] | PASS | No "X, on your wall" and no poster-card CTA. The poster is an in-world object (E1). |
| R24 [C] | PASS | 0 person names and 4 numbers (Dresden had 3 names and 9 numbers). |

## Rules 323-325: beat windows at actual VO timing

I scored these from the prompt's definitions, because the rule text is missing from RULES_CONSOLIDATED.md.

| ID | PASS/FAIL | evidence |
|---|---|---|
| 323-hook 0-3 s | FAIL (not critical) | **Timing:** the hook sentence runs 0.10-3.80 s. Its oddity words "second stop" fall at 3.18-3.80 s, 0.18-0.80 s past the 3 s window.<br>**Owner acceptance:** not covered by the owner's note. |
| 323-"You see," 3-8 s | PASS | 4.12 s. |
| 323-doubter line 8-15 s | FAIL (NOT critical, owner-accepted) | **Timing:** the sailors' quoted line is at 23.38-25.62 s, 8.4 s after the window closes.<br>**Owner acceptance:** owner accepted "doubter late". |
| 323-escalations with time markers 15-35 s | FAIL (not critical) | **Inside the window:** escalation 1 starts at 19.48 s ("Then for five weeks") and escalation 2 at 25.52 s ("On one hill", with marker "the next year" at 31.08 s).<br>**Outside it:** escalation 3 ("Down the shore", 33.84 s) has no time marker, and its action ("met them with arrows", 38.02-39.04 s; "no one got hurt", 41.5 s) lands after 35 s. |
| 324-turn 70-75 % | PASS (marginal) | **As scored:** the turn "Only then did they sail across the bay to Plymouth" starts at 44.44 s, 73.4 %.<br>**Alternative:** if the question "And the famous rock?" (47.16 s, 77.9 %) is taken as the turn, this row FAILs. |
| 324-reveal 70-90 % | PASS | 48.12 s, 79.4 %. |
| 325-payoff on last word | PASS | **Last word:** "first." is the payoff word (onset 59.78 s, frame 1793, 98.7 %).<br>**Camera:** the push lands at 1793-1794 (E4). |
| 325-one protagonist with a goal | FAIL (NOT critical, owner-accepted) | **What the script has:** a group protagonist ("they", "the Pilgrims", "the men") with no single goal-holder.<br>**Owner acceptance:** owner accepted it ("follow the reference guide outline more strictly next time"). |

## Owner must-haves and story owner items

| ID | PASS/FAIL | evidence |
|---|---|---|
| OWN-1 scene time | FAIL by one method [C], to confirm with the shots verifier | **Durations at dissolve midpoints:** under 2 s 4/19 = 21 % (ok); median 2.88 s (ok); dissolves 8-11 f (ok). Over 4 s is 3/19 = 15.8 %, below the 20-47 % range. S01 measures exactly 4.00 s.<br>**Full ranges including overlaps:** over 4 s is 6/19 = 31.6 % (ok).<br>**Method:** the result depends on the method, so I score it FAIL until the shots verifier fixes the method.<br>**Camera moving:** I did not measure it independently; the builder reports 98.4 %. |
| OWN-2 music bed | NOT SCORED | Outside my slice (see audio_report.md). |
| OWN-3 bodies and ink | NOT SCORED | Outside my slice (see visual_report.md). |
| OWN-Wampanoag and Nauset respect | PASS | **Drawing:** in frames 1080 and 1116 the Nauset man has the same white head card and build as the Pilgrims, with a deerskin mantle and tied hair, and no feathers, headdress or war paint.<br>**VO wording:** "the Wampanoag people had saved for the cold, and took it. They paid it back" owns the taking. "Nauset men, who had good reason not to trust English ships" gives their motive. "no one got hurt" is accurate.<br>**Name used:** "Wampanoag" is the correct broader name for the Pamet/Payomet owners. |
| OWN-generic Pilgrims, no logos, uniforms or likenesses | PASS | Generic bean Pilgrims with buckle-less capotains (frames 924, 948). Faunce is unnamed and generic. The shop sign is generic text. |
| OWN-poster whole in the payoff, not "on your wall" | PASS | See E1 and E2. |

## Other defects noticed (with frames)

1. **S09 CORN HILL sign never reads.** In 948-1002 ("still called Corn Hill") the signboard is edge-on or flat: a thin horizontal bar on the post at 948, 972, 990 and 1002. This conflicts with rule 316 and the shot list ("the CORN HILL sign"). It belongs to the shots/visual slice, but it hurts the Corn Hill fact beat.
2. **Mat almost touches the caption.** The S19 caption top (y 1744) sits only 4-8 px under the bottom edge of the white mat (y 1736-1740) at 1809-1816. It does not overlap, but the two nearly touch; lowering the camera target slightly would give air.
3. **Cropped figure at the payoff cut.** At 1759 a maroon-outlined character limb is cut by the right frame edge (x ≈ 1430, y ≈ 1500-1830).
4. **Poster slightly soft.** It reads at 0.51-0.88 of the file's sharpness at the same pixel size during the landing (1793-1816). This is acceptable, but a stronger unsharp or a 4K paste source would help.
5. **"Dune-top" is not what is shown.** The scene comment calls it a "dune-top" print shop, but 1759 shows it on flat sand. This is cosmetic only.
6. **Unflagged dramatized quote.** The elder's quoted "That's the one." is dramatized and is not flagged as a paraphrase in the fact table.

## Count

- **Rows scored:** 36, with 2 more NOT SCORED (outside the slice).
- **PASS: 30.** E1-E5, PAY-width, PAY-focus, PAY-light band, S1-S7, S9, S10, R14-R18, R24, 323-You see, 324-turn, 324-reveal, 325-payoff, and 3 owner story items.
- **FAIL: 6.**
  - PAY-brightest (rule 320, guidance).
  - S8 ("five" as a word in the caption).
  - 323-hook (0.8 s late).
  - 323-escalations (third has no time marker and spills past 35 s).
  - 323-doubter: NOT critical, owner-accepted.
  - 325-protagonist: NOT critical, owner-accepted.
- **Critical FAILs in my slice: 0.**
- **OWN-1 scene time:** strict FAIL [C] by the midpoint method (over 4 s is 15.8 %), PASS by the full-range method (31.6 %). It needs the shots verifier's method to settle.
