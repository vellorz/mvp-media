# Payoff and script verifier, Cape Cod round 3 (slice 5 of 5)

**Video:** /root/cc/out/cc_r3_2k.mp4. ffprobe gives 1440x2560, 30/1 fps, 1817 frames, 60.567 s (format and video stream).

## How I measured

**Frames:**
- I extracted 2K frames 1737-1816 with ffmpeg into /tmp/claude-verify-payoff-r3/fr/.
- I checked the numbering against `select=eq(n,1793)`: the MAE is 0.0 at 1793 and 13-16 at the neighbouring frames.

**Poster quad:**
- I re-projected the `poster` and `poster_frame` planes from the frozen blend (/home/user/mvp-media/render-test/cc1/cc.blend, sha256 178332ce…, opened read-only, never saved) with `cam_S19`, for 1759-1816.
- The re-projection agrees with /root/cc/bridge/posterquad.json to 0 px in every frame. That file dates from 08:27, so it is from round 1, but the round-3 S19 camera is unchanged and the quad is still valid.

**Poster comparison:**
- For every S19 frame I warped the poster quad back to 400x600 and compared it with the shop file downscaled with INTER_AREA.
- `cmp` shows that /root/cc/poster_src.png and "posters/Cape Cod, Massachusetts.png" are byte-identical (4096x6144). poster_2k.png (2048x3072) against the shop file gives MAE 0.0023 and correlation 0.9998.

**Word times:** words.json + 0.1 s.

**Rules 323-325 are missing.** /home/user/mvp-media/engine/cartoon-3d/RULES_CONSOLIDATED.md (409 lines, branch claude/project-thread-p4mk68 @ ae2f2cf) ends at rule 322. They are also absent from origin/claude/project-thread-idjjf0, and commit 58e9902 is not in the local clone. I scored them from the definitions in the prompt.

**Note on post_cc.py:** it was modified at 20:53, after the round-3 encode at 20:40. Its comments already say "r4" (CLAR 0.55/14 px, not the 0.8/24 the round-3 notes describe). The source on disk is therefore not exactly the one that made cc_r3, so I judged only from the rendered video.

## Poster payoff (S19, 1759-1816)

| ID | PASS/FAIL | evidence |
|---|---|---|
| E1 [C] | PASS | **In-world object:** the poster stands on an easel in the lit display window of a shingled shop with a "PRINTS & POSTERS" sign. In the scene it is the `poster` plane (scene_cc.py:374), with a `poster_frame` mat, a bay floor, bulbs and `G_easel±1`. Seen in frames 1759, 1779, 1793 and 1816.<br>**No "on your wall":** no wall-in-a-home framing and no CTA. The S19 captions are "But Cape / Cod / got / them / first." (post.json). |
| E2 [C] | PASS | **All 58 frames fully in frame (1759-1816):**<br>• poster quad x 348-1093 and y 566-1684 at its largest (1811-1816)<br>• mat x 296-1146 and y 516-1737<br>**Caption gap:** the caption box top, from the font bbox with stroke (102 px Montserrat Black, baseline 1835), is at y 1742-1757. Gaps:<br>• to the artwork bottom: ≥ 58 px<br>• to the mat bottom: 5-6 px at 1809-1810, while "first." is shown<br>No overlap (the crop at f1800 shows a clear strip of back wall between them).<br>**No caption at the end:** "first." leaves at 1810 (17 f dwell cap), so 1810-1816 carry no caption.<br>**Whole and uncovered:** the cream border and the "MASSACHUSETTS" line are whole in 1759, 1779, 1793 and 1816. S19 starts on a hard cut, so there is no dissolve over it. The paste is the top scene layer, and no foreground object reaches the quad (the grass at 1759 is at x < 150, y > 1500). |
| E3 [C] | PASS | The last word "first." starts at 59.78 s and the video ends at 60.567 s, a gap of 0.787 s (≤ 1.2). There is no end card, fade or logo: frame 1816 is the poster close-up with rest-of-frame luma 0.552. |
| E4 | PASS | **Push speed:** poster width grows fastest at 1786 (+1.76 % W per frame), then +0.97 at 1792, +0.65 at 1793 and +0.43 at 1794.<br>**Framing on the word:** the "first." onset is frame 1793, where the poster is 48.0 % W, which is 93 % of the final 51.7 % W, and centred at x 0.501.<br>**Settle and hold:** a slow settle of 0.25 % W per frame at 1800 eases to 0.02 at 1810, and frames 1814-1816 are still. The camera lands on the poster during "But Cape Cod got them first." (1760-1803). |
| E5 | PASS | **Real shop file:** poster_2k.png is the shop file at MAE 0.0023 and correlation 0.9998.<br>**Frame against file:** the in-frame crop against the file at 400x600 gives luma correlation 0.963-0.972 and RGB MAE 0.040-0.044 over all 58 frames.<br>**Aspect:** the projected quad is 0.6652-0.6664 against the file's 0.6667, within 0.25 %. |
| PAY-width | PASS (note) | **Width over the shot:** 16.7 % W at 1759 (the shop establisher), 27.7 % at 1779, 48.0 % at 1793, and 51.7 % at 1811-1816.<br>**Hero by size:** the poster plus mat is the largest object from about 1786 on. Before that the facade dominates, which is the intended reveal. |
| PAY-focus / sharpest | PASS | **Sharpest object:** mean Laplacian in the poster (eroded) is 2.33-2.99 times the area outside the mat in every frame.<br>**Against the file:** sharpness relative to the file at the same pixel size is 0.63-1.34, and 0.63-0.82 after landing (1793-1816). It reads slightly soft, but nothing in the frame is sharper. |
| PAY-brightest (rule 320 [G]) | FAIL (not critical, guidance) | **Poster against the frame:** poster mean luma is 0.525-0.528. The rest of the frame (outside the mat) reads 0.459-0.486 for 1759-1785 (pass), then 0.533-0.572 for 1786-1816 (fail, 31 frames, every landing frame).<br>**Brighter areas:** the brightest 160 px tile outside the mat is 0.79-0.87 (bulbs and the lit bay).<br>**Not lifted:** the paste is still not lifted (truepost k = 0.96). |
| PAY-light band | PASS | **Row ratio:** per 50-row block, crop luma over file luma runs 0.941-0.957, a within-frame spread of 0.005-0.013.<br>**Column spread:** 0.002-0.008.<br>**Visual check:** no band seen at 1759, 1779, 1793 or 1816. |

## Script items (script.md + word times; the VO is unchanged since round 1)

| ID | PASS/FAIL | evidence |
|---|---|---|
| S1 | PASS | "America's most famous landing spot was just the Pilgrims' second stop." It states the oddity, does not open with a date or place, and has no "did you know". |
| S2 | PASS | "You see," at 4.12 s (frame 124), inside 3-8 s. |
| S3 | PASS | One quoted mocking line, from the sailors: "Pick a spot soon, or you're living on the beach!" (23.38-25.52 s). Its timing fails rule 323 (below). |
| S4 | PASS | **Three escalations:** sailors gripe after "Then for five weeks" (19.48 s); Corn Hill, with "the next year" (31.08 s); arrows after "Down the shore" (33.84 s).<br>**Markers:** two carry time markers, which meets "2-3". |
| S5 | PASS | **Reveal start:** "The Pilgrims never wrote one word about it" starts at 48.12 s, 79.4 % of 60.567 s, inside 50-85 %. |
| S6 [C] | PASS | The last sentence, "But Cape Cod got them first." (58.66-60.10 s), pays off the hook ("second stop" against "got them first"). It has no "on your wall", no CTA and no place tag line; the final caption is "first.". |
| S7 | PASS | **Real person names in the VO: 0.** Faunce is "a 94-year-old church elder".<br>**Group and place names only:** Pilgrims, Wampanoag, Nauset, Mayflower, Hudson, New York, Cape Cod, Corn Hill, First Encounter, Plymouth. |
| S8 | FAIL (not critical) | **Count passes:** 4 numbers (1620, five weeks, 121, 94).<br>**Captions fail:** caption [595, 'five', 606] in cc_r3 post.json shows a word, not a digit; 1620, 121 and 94-year-old are digits.<br>**Round 1:** not fixed (fixwords() has no five→5). |
| S9 | PASS | **Fact table:** all 10 claims are supported. My web check this round:<br>• Plymouth Rock: Faunce in 1741, aged about 94 (95 in some sources), and no first-hand account mentions a rock (Wikipedia, Britannica, Smithsonian, Pilgrim Hall, history.com, Snopes)<br>• First Encounter, Eastham, 8 Dec 1620 (Old Style): arrows and shots, nobody hurt (Mourt's Relation via Atlas Obscura, theclio, Eastham Historical Society)<br>• Corn Hill, Truro: corn taken 16 Nov 1620 (hmdb 156633, Wikipedia)<br>• Corn repaid: Bradford says "they gave full satisfaction to those whose corn they had found and taken", in summer 1621 via Aspinet. "the next year" is correct.<br>• From round 1, unchanged script: Provincetown first anchorage, bound for the Hudson, Compact signed on board, about 5 weeks.<br>**Tied to the poster place:** the story is about Cape Cod.<br>**Minor:** the elder's "That's the one." is dramatized and not flagged as a paraphrase in the fact table. |
| S10 | PASS (note) | **Trend:** Thanksgiving is in the brief, and the Pilgrims link is true.<br>**No logos or likenesses:** the only signage is generic.<br>**Note:** script.md itself has no trend note. |
| R14 [C] | PASS | The hook is not date-first; "1620" first comes at 4.64 s, in sentence 2. |
| R15 [C] | PASS | A doubter is present (the sailors' quoted line). |
| R16 [C] | PASS | Three escalations (S4). |
| R17 [C] | PASS | A reveal is present at 79.4 %. |
| R18 [C] | PASS | No "on your wall" and no CTA card; the poster is an in-world object (E1). |
| R24 [C] | PASS | 0 person names and 4 numbers (Dresden had 3 and 9). |

## Rules 323-325: beat windows at actual VO timing (scored from the prompt's definitions; rule text absent)

| ID | PASS/FAIL | evidence |
|---|---|---|
| 323-hook 0-3 s | FAIL (not critical) | **Timing:** the hook sentence runs 0.10-3.80 s, and its oddity words "second stop." fall at 3.18-3.80 s, past the window.<br>**Owner acceptance:** not covered by the owner's note. |
| 323-"You see," 3-8 s | PASS | 4.12 s. |
| 323-doubter line 8-15 s | FAIL (NOT critical, owner-accepted) | **Timing:** the quoted line is at 23.38-25.52 s.<br>**Owner acceptance:** owner accepted "doubter late". |
| 323-escalations with time markers 15-35 s | FAIL (not critical) | **Inside the window:** escalation 1 at 19.48 s ("five weeks") and escalation 2 at 25.52 s ("the next year", 31.08 s).<br>**Outside it:** escalation 3 starts at 33.84 s with no time marker, and its action ("met them with arrows", 38.02-39.04 s; "no one got hurt", 40.76-41.50 s) lands after 35 s. |
| 324-turn 70-75 % | PASS (marginal) | **As scored:** "Only then did they sail across the bay to Plymouth" starts at 44.44 s, 73.4 % (window 42.40-45.43 s).<br>**Alternative:** if "And the famous rock?" (47.16 s, 77.9 %) is taken as the turn, this row fails. |
| 324-reveal 70-90 % | PASS | 48.12 s, 79.4 %. |
| 325-payoff on last word | PASS | **Last word:** "first." at 59.78 s, frame 1793, 98.7 %.<br>**Camera:** the push lands at 1793 (E4). |
| 325-one protagonist with a goal | FAIL (NOT critical, owner-accepted) | **What the script has:** a group protagonist ("they", "the Pilgrims", "the men") with no single goal-holder.<br>**Owner acceptance:** owner accepted it. |

## Owner must-haves and story owner items

| ID | PASS/FAIL | evidence |
|---|---|---|
| OWN-1 scene time | PASS (partial) | **Dissolve-midpoint durations:** under 2 s is 4/19 = 21 % (S14 0.90, S16 1.93, S18 1.72, S19 1.93); over 4 s is 4/19 = 21 % (S01 4.13, S09 8.10, S10 4.40, S17 4.55); median 2.88 s.<br>**Full ranges:** under 2 s 15.8 %, over 4 s 31.6 %, median 3.03 s.<br>**Dissolves:** 8-11 f (13 of 14 are 8-9 f).<br>**Every measured value is in range by both methods.**<br>**Not measured here:** I did not measure camera-moving % or still runs (shots slice). |
| OWN-2 music bed | NOT SCORED | Outside my slice. |
| OWN-3 bodies and ink | NOT SCORED | Outside my slice. |
| OWN-Wampanoag and Nauset respect | PASS | **Drawing:** the Nauset man (frames 1074, 1110 and 1128) has the same white head card and build as the Pilgrims, an orange-brown mantle and dark tied hair. He has no feathers, headdress or war paint, and a wary but neutral face.<br>**Shooting:** nobody is shown hurt; the Pilgrims at 1170 and 1200 are startled, with arrows in the barricade.<br>**VO wording:** "dug up corn the Wampanoag people had saved for the cold, and took it. They paid it back" names the taking honestly. "Nauset men, who had good reason not to trust English ships" gives their motive (Hunt's 1614 kidnappings).<br>**Name used:** "Wampanoag" is the broader name for the Pamet/Payomet owners, and acceptable. |
| OWN-generic Pilgrims, no logos, uniforms or likenesses | PASS | **Pilgrims:** generic bean figures with buckle-less hats (frames 900, 948, 1170).<br>**People and signs:** the elder is unnamed, and the only signs are generic (CORN HILL, PRINTS & POSTERS). |
| OWN-poster whole in the payoff, not "on your wall" | PASS | See E1 and E2. |
| info: rule 326 (beards and hair) | info | **Seen:** no beards or mustaches on the S19 or S09-S11 figures I viewed. The Nauset man's long dark hair is tied, not a slab behind the head.<br>**Not scored.** |

## Round 1 FAILs: are they fixed in round 3?

| Round 1 FAIL | Fixed in round 3? |
|---|---|
| PAY-brightest (rule 320) | **No.** The rest of the frame is still brighter than the poster from 1786 on (0.533-0.572 against 0.525). |
| S8 ("five" as a word) | **No.** The caption at 595 still reads "five". |
| 323-hook | **No.** The VO is unchanged; the oddity words end at 3.80 s. |
| 323-escalations | **No.** The VO is unchanged. |
| 323-doubter | **No,** owner-accepted. |
| 325-protagonist | **No,** owner-accepted. |
| OWN-1 (round 1 split by method) | **Now passes by both methods.** Over 4 s is 21 % by midpoints, up from 15.8 %, because S01 now measures 4.13 s. |

## Other defects noticed (with frames)

1. **Mat almost touches the caption.** The mat bottom is at y 1737 and the "first." caption top at y 1742, a gap of 5-6 px at 1793-1809. There is no overlap, but it looks cramped. This is the same as round 1 and is not fixed.
2. **Cropped figure at the payoff cut, still present.** At 1759-1765 a white head card and dark leg of a figure is cut by the right frame edge (x ≈ 1420-1440, y ≈ 1490-1840). It has left frame by about 1768. Round 1 reported the same.
3. **Poster slightly soft.** It reads at 0.63-0.82 of the file's sharpness at the same pixel size during 1793-1816.
4. **Not on a dune top.** script.md and scene_cc.py say "dune-top print shop", but 1759 shows the shop on flat sand. This is cosmetic only.
5. **Unflagged dramatized quote.** "That's the one." is dramatized and is not flagged in the fact table.
6. **Fixed since round 1:** the CORN HILL sign now reads face-on at 948 and 978.
7. **Process notes:**
   - posterquad.json dates from round 1. It is still exact for the round-3 blend (0 px), but it was not regenerated.
   - post_cc.py on disk was modified after the round-3 encode.

## Count

- **Rows scored:** 38. Two more are NOT SCORED (outside the slice) and one is info only (rule 326).
- **PASS: 32.**
  - E1-E5, PAY-width, PAY-focus, PAY-light band.
  - S1-S7, S9, S10.
  - R14-R18, R24.
  - 323-You see, 324-turn, 324-reveal, 325-payoff.
  - OWN-1 and 3 owner story items.
- **FAIL: 6.**
  - PAY-brightest (rule 320, guidance).
  - S8 ("five" in the caption).
  - 323-hook.
  - 323-escalations.
  - 323-doubter: NOT critical, owner-accepted.
  - 325-protagonist: NOT critical, owner-accepted.
- **Critical FAILs: 0.**
