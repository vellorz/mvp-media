# Payoff and script verifier, Cape Cod round 4 (slice 5 of 5)

**Video:** /root/cc/out/cc_r4_2k.mp4. ffprobe gives 1440x2560, 30/1 fps, 1817 video frames, video 60.567 s, audio 60.566 s, format 60.567 s.

## How I measured

- **Frames:** I decoded 2K frames 1692-1816 to /tmp/claude-verify-payoff/fr/. I checked the numbering against `select=eq(n,1759)` and `select=eq(n,1793)`: MAE 0.0 on the matching frame and 8-68 on its neighbours. I also decoded single 2K frames 1010, 1030, 1050, 1070, 1090, 1116, 1140, 1200 and 1222.
- **Poster quad:** I re-ran the probe posterquad_cc.py on the frozen /root/cc/out/cc4b.blend, read-only and never saved, from a copy in /tmp. Its output matches /root/cc/bridge/posterquad.json exactly (max diff 0.0 over 58 frames). The paste quad is therefore the r4 camera's quad.
- **Poster in each frame:** for each of 1759-1816 I warped the quad back to 400x600 and compared it with /root/cc/poster_2k.png. I also measured the inner-poster Laplacian, the luma inside the poster against the rest of the frame (caption band excluded), 160 px luma tiles outside the poster, and the row-ratio spread in 50-row blocks.
- **Caption box:** measured from pixels (pure white and black stroke rows), and cross-checked with bridge/capboxes.json.
- **Word times:** vo_trim.wav.words.json plus 0.1 s. Percentages use 60.567 s.
- **Shop file:** `cmp` shows /root/cc/poster_src.png is byte-identical to the shop file "Cape Cod, Massachusetts.png".
- **Rules 323-325:** they are NOT in the checked-out /home/user/mvp-media/engine/cartoon-3d/RULES_CONSOLIDATED.md (409 lines, branch p4mk68). They are on origin/claude/project-thread-idjjf0, lines 413-416, and I scored them from that text. Rule 325's last sentence says: "Cape Cod (doubter at about 23 s, a group as protagonist) and Detroit were accepted by the owner as they are; this binds from the next script." For that reason I mark every 323-325 FAIL as NOT critical.

## Poster payoff (S19, 1759-1816)

| ID | PASS/FAIL | evidence |
|---|---|---|
| E1 [C] | PASS | **In-world object:** the poster is the scene plane `poster` (scene_cc.py:374). It has a cream mat `poster_frame` (371) and sits on an easel in the lit display bay of a shingled "PRINTS & POSTERS" shop. Seen at 1759 (wide facade), 1779 (bay with bulbs), 1793 and 1816 (easel close-up).<br>**Nothing implies a home wall:** no wall-at-home framing, no CTA text and no "on your wall" in the VO or captions. The only S19 captions are "But Cape / Cod / got / them / first.". |
| E2 [C] | PASS | **All 58 frames fully in frame.** The quad bbox at its largest (1811-1816) is x 348-1093, y 567-1685. The mat quad, extrapolated from the plane plus 0.06 m, is also inside the frame in every frame.<br>**Border and bottom text whole:** the cream border and the "MASSACHUSETTS" line are whole at 1759, 1779, 1793 and 1809 (zoom checked).<br>**Nothing covers it:** the paste is the last scene layer before captions.<br>**Caption gap:** the caption stroke top is at y 1745 (1793-1809) and y 1755-1760 (1759-1787). Gap to the artwork bottom: 1745 - 1685 = 60 px at worst. Gap to the mat bottom, measured in pixels: about 42 px at 1793 (mat bottom ≈ 1703) and about 11 px at 1809 (mat bottom ≈ 1734). The caption overlaps only the easel legs, not the poster or the mat. No caption appears 1810-1816. |
| E3 [C] | PASS | The last word "first." starts at 59.68 + 0.1 = 59.78 s and ends at 60.10 s. The video ends at 60.567 s, a gap of 0.787 s (≤ 1.2). Frame 1816 is the poster close-up: no end card, fade or logo. Luma outside the poster is a flat 0.555 for 1810-1816. |
| E4 | PASS | **Speed:** the poster's growth peaks at 1786-1787 (+1.76 and +1.75 % W per frame), then +0.97 at 1792, +0.65 at 1793 and +0.43 at 1794. The ease-out lands on "first." (onset 59.78 s = f1793.4).<br>**Framing on the word:** at 1793 the poster is 48.0 % W, which is 93 % of its final 51.6 %, centred at x 0.501.<br>**Settle and hold:** a slow settle under 0.25 % W per frame runs to 1809; the frame is still 1813-1816 (4 f). |
| E5 | PASS | **Real file:** /root/cc/poster_src.png is byte-identical to the shop file, and poster_2k.png is its 2048x3072 scene copy (aspect 0.6667).<br>**Aspect:** the projected quad aspect is 0.6652-0.6664 in all 58 frames (within 0.25 % of the file).<br>**Frame against file:** frame crop vs file at 400x600 gives luma correlation 0.961-0.970 and RGB MAE 0.040-0.045 in all 58 frames. |
| PAY-width | PASS | **Width:** 16.7 % W at 1759, 27.6 % at 1779, 48.0 % at 1793 and 51.6 % at 1810-1816. With the mat it is about 56 % W.<br>**Largest object:** the poster is the largest single object from about 1785 on. Before that the facade and bay dominate (the reveal). |
| PAY-focus / sharpest | PASS | **Against the frame:** the poster's mean Laplacian is 2.8-4.3 times the rest of the frame (1759: 2.92; 1793: 4.22; 1816: 4.21).<br>**Against the file:** relative to the file at the same pixel size it reads 1.32-1.91. In round 1 it read 0.51-0.88. The round-4 unsharp on the payoff (post_cc.py:194) fixed the softness; at most it is a slight over-sharpen, with no visible halo at 1809. |
| PAY-brightest (rule 320 [G]) | FAIL (not critical, guidance) | **Poster against the frame:** poster mean luma is 0.517-0.521 in every frame. The rest of the frame is 0.443-0.499 for 1759-1785 (pass), but 0.527-0.571 for 1786-1816, 31 frames including the whole landing (fail).<br>**Brighter areas:** the brightest 160 px tile outside the poster is 0.75-0.86 (bulbs, mat, bay wall).<br>**Not fixed since round 1.** |
| PAY-light band | PASS | **Row ratio:** the 50-row ratio of frame crop over file luma has a spread of 0.011-0.017 in every frame 1759-1816. There is no band. |

## Script items (script.md + word times)

| ID | PASS/FAIL | evidence |
|---|---|---|
| S1 | PASS | Line 1, "America's most famous landing spot was just the Pilgrims' second stop.", states the oddity. It is not date or place first and has no "did you know". |
| S2 | PASS | "You see," starts at 4.12 s (f123), inside 3-8 s. |
| S3 | PASS | One quoted mocking line from the sailors: "Pick a spot soon, or you're living on the beach!" (23.38-25.62 s; caption f701-765). Its timing fails under rule 325 (below). |
| S4 | PASS | **Three escalations:**<br>• five weeks of griping sailors (19.48 s), marker "five weeks"<br>• the Corn Hill corn (25.52 s), marker "the next year" at 31.08 s<br>• the arrows (33.84 s), no marker<br>**Markers:** two carry time markers, inside "2-3". |
| S5 | PASS | "The Pilgrims never wrote one word about it" starts at 48.12 s, 79.4 %, inside 50-85 %. The elder's identification runs 50.46-56.90 s. |
| S6 [C] | PASS | The last sentence, "But Cape Cod got them first." (58.66-60.10 s), is the payoff: "second stop" in the hook against "got them first". It has no "on your wall", no CTA and no "Cape Cod, Massachusetts" tag line in the VO or captions (post.json captions 1759-1810). |
| S7 | PASS | **Real person names in the VO: 0.** Faunce is "a 94-year-old church elder". The rest are group and place names only. |
| S8 | FAIL (not critical) | **Count passes:** 4 concrete numbers (1620, five weeks, 121, 94).<br>**Captions fail:** "five" is still a word in the caption (post.json `[595, 'five', 606]`). 1620, 121 and 94-year-old are digits.<br>**Not fixed since round 1.** |
| S9 | PASS | **Fact table checks out.** My web check supports all 10 claims:<br>• the identification is 1741, by elder Faunce, aged 94 (some sources say 95; flagged)<br>• neither first-hand Pilgrim account mentions a rock (Wikipedia, history.com, Smithsonian, Pilgrim Hall)<br>• First Encounter, Eastham, 8 Dec 1620 O.S.: arrows and shot, no one injured (Britannica, WGBH, 1920 marker)<br>• Corn Hill, Truro, ~16 Nov 1620: corn taken, with "full satisfaction" made to the owners in 1621 via the Nauset (Bradford via plymrock.org and LitCharts), so "the next year" holds<br>• Provincetown first anchorage, Compact signed on board, Hudson destination turned back by shoals (as in round 1)<br>**Tied to the poster place:** Cape Cod.<br>**Minor:** the elder's "That's the one." is captioned in quotes but is not flagged as a dramatization in the fact table (row 5 flags only the sailors). Unchanged from round 1. |
| S10 | PASS (note) | **Trend:** named in the brief (Thanksgiving, Thu Nov 26), and the Pilgrims link is true.<br>**No logos or likenesses:** only the generic "PRINTS & POSTERS" sign appears in S19.<br>**Note:** script.md has no trend line. |
| R14 [C] | PASS | The hook is not date-first. "1620" first comes at 4.64 s, in sentence 2. |
| R15 [C] | PASS | A doubter is present (the sailors' quoted line). |
| R16 [C] | PASS | Three escalations (S4). |
| R17 [C] | PASS | A reveal is present at 79.4 % (S5). |
| R18 [C] | PASS | No "X, on your wall" and no poster-card CTA (E1, S6). |
| R24 [C] | PASS | 0 person names and 4 numbers. |

## Rules 323-325 (text from the idjjf0 branch), at actual VO timing

Runtime is 60.567 s, so 70 % = 42.40 s, 75 % = 45.43 s and 90 % = 54.51 s.

| ID | PASS/FAIL | evidence |
|---|---|---|
| 325 hook 0-3 s | FAIL (NOT critical; rule 325 exempts Cape Cod) | The 11-word hook runs 0.10-3.80 s. Its oddity words "second stop." fall at 3.18-3.80 s, 0.8 s late. Unchanged since round 1 (audio not re-recorded). |
| 325 "You see," 3-8 s | PASS | 4.12 s. |
| 325 doubter quoted line 8-15 s | FAIL (NOT critical, owner-accepted) | The quoted line is at 23.38-25.62 s, 8.4 s past the window. The owner accepted it ("This is okay, but make sure we follow the reference guide outline more strictly next time around"), and rule 325 names it. |
| 325 escalations with time markers 15-35 s | FAIL (NOT critical; rule 325 exempts Cape Cod) | **In the window:** escalation 1 at 19.48 s (marker "five weeks") and escalation 2 at 25.52 s (marker "the next year", 31.08 s).<br>**Outside it:** escalation 3, "Down the shore", starts at 33.84 s with no time marker. Its action ("met them with arrows" 38.02-39.04; "no one got hurt" 41.24) and its close ("First Encounter" 43.66) run past 35 s.<br>**Not fixed since round 1.** |
| 325 turn 70-75 % | PASS (marginal) | **As scored:** "Only then did they sail across the bay to Plymouth" at 44.44 s is 73.4 %.<br>**Alternative:** if "And the famous rock?" (47.16 s, 77.9 %) is taken as the turn, this row FAILs. |
| 325 reveal 70-90 % | PASS | "The Pilgrims never wrote one word about it" at 48.12 s is 79.4 %. The elder line runs 50.46-56.90 s (83.3-94.0 %); its tail runs past 90 %. |
| 325 payoff on last word | PASS | The last word "first." is the payoff, at 59.78 s = f1793.4 (98.7 %). The camera lands at 1793 (E4). |
| 325 one protagonist with a goal | FAIL (NOT critical, owner-accepted) | A group protagonist ("they", "the Pilgrims", "the men") and no single goal-holder. Owner-accepted and named in rule 325. |
| 324 pace gate on the recording | PASS | 208 words over 0.0-60.0 s = 3.47 w/s, inside 3.4-4.1. Gaps over 0.8 s: 0. The largest gap is 0.54 s (themselves. → Then, at 18.94 s). The doubter and reveal times on the real audio are as above. |
| 323 script gate (SCRIPT_GATE.md before recording) | INFO, not scored | The rule binds from the next script (rule 325's last sentence). The Cape Cod VO predates the rule. |

## Owner must-haves and story owner items

| ID | PASS/FAIL | evidence |
|---|---|---|
| OWN-1 scene time | PASS (cut-length parts; camera-moving share not measured by me) | **Shot lengths at dissolve midpoints:** under 2 s = 4/19 = 21.1 % (10-53 ok). Over 4 s = 4/19 = 21.1 % (20-47 ok): S01 4.13, S09 8.10, S10 4.40 and S17 4.55. Median 2.88 s (ok). Dissolves 8-11 f (ok).<br>**Fixed since round 1** (was 15.8 % over 4 s by this method).<br>**Not measured:** the camera-moving share, which is the shots verifier's job. |
| OWN-2 music bed | NOT SCORED | Outside my slice. |
| OWN-3 bodies and ink | NOT SCORED | Outside my slice. |
| OWN-Wampanoag and Nauset respect | **FAIL [C] critical** | **VO wording passes:** "corn the Wampanoag people had saved for the cold, and took it. They paid it back the next year" owns the taking. "Nauset men, who had good reason not to trust English ships" gives their motive. "no one got hurt" is accurate. "Wampanoag" is the correct broader name for the Pamet owners.<br>**The round-4 render fails it, for two reasons.**<br>(1) **Orange-red skin.** The Nauset men render with saturated orange heads: median RGB (233, 83, 14) at f1116. Their orange mantles (1030-1140) blend in with the skin. The Pilgrims in the same dawn set and grade are cream: RGB (252, 215, 170) at f1200. cast.json asks for tan Nauset skin (206,160,122 / 188,140,104 / 220,176,138), so the render does not match its build. Orange-red skin reserved for the Native characters reads as the "red-skin" caricature the owner item forbids.<br>(2) **Grass on the heads.** At 1026-1074, dune-grass tufts sit exactly on top of the Nauset heads and read as a feathered crest or headdress: 1044, 1050 (two men crowned at once), 1056, 1062, 1068 and 1074. Parallax at 1070-1090 shows these are separate grass objects, but the read on screen is the headdress cliché.<br>**Feathers or paint as items:** no feather objects and no war paint. |
| OWN-generic Pilgrims, no logos, uniforms or likenesses | PASS | Generic bean Pilgrims with buckle-less capotains (990, 1200). The elder is unnamed. The shop sign is generic text. |
| OWN-poster whole in the payoff, not "on your wall" | PASS | See E1 and E2. |
| INFO rule 326 | info only | The S09 and S18 Pilgrims have a long brown goatee beard (990, 1758). Report only. |

## Round-1 FAILs and defects: status in round 4

| Round-1 item | Round 4 |
|---|---|
| PAY-brightest (rule 320 G) | **Not fixed.** Poster 0.521 against rest 0.527-0.571 for 1786-1816. |
| S8 "five" as a word | **Not fixed.** Caption `[595,'five',606]`. |
| 323-hook 0.8 s late | **Not fixed.** Audio unchanged; now scored under 325, exempt and not critical. |
| 323-escalations (third unmarked, spills past 35 s) | **Not fixed.** Exempt and not critical. |
| Doubter late | Unchanged. Owner-accepted. |
| Group protagonist | Unchanged. Owner-accepted. |
| OWN-1 scene time (15.8 % over 4 s) | **Fixed.** 21.1 % over 4 s. |
| Defect: mat nearly touches the caption (4-8 px) | **Slightly better.** About 11 px at 1809; still tight. |
| Defect: cropped figure at the payoff cut | **Not fixed.** At 1759 a character's red hat and plum limbs are cut by the right edge (x ≈ 1400-1440, y ≈ 1700-2000). It is gone by 1766. |
| Defect: poster soft | **Fixed.** 1.32-1.91 of the file's sharpness, against 0.51-0.88 before. |
| Defect: "dune-top" shop is on flat sand | Not fixed. Cosmetic. |
| Defect: elder quote not flagged as dramatized | Not fixed. Fact-table wording. |

## Other defects noticed in my slice

1. **Respect problem in the render (1026-1140, S10-S11).** This is the main new defect: the Nauset have orange-red skin and grass tufts crown their heads like a headdress (detail in OWN-Wampanoag above). Likely fixes:
   - Render the Nauset tan skin as built; check the r4 rule-335 skin compensation and the S10 satk 2.4 grade.
   - Make the mantle a deerskin brown distinct from the skin.
   - Move the grass tufts off the head line in S10.
2. **Cropped character edge at 1759,** the first frame of the payoff (above).
3. **Tight mat-to-caption gap at 1809,** about 11 px. The caption sits on the easel legs; the poster itself is clear.

## Count

- **Rows scored:** 38 PASS/FAIL. Not counted: 2 NOT SCORED, 1 INFO for rule 323 and 1 INFO for rule 326.
- **PASS: 31.**
  - Poster: E1-E5, PAY-width, PAY-focus, PAY-light band.
  - Script: S1-S7, S9, S10, R14-R18, R24.
  - Rules: 325 "You see", 325 turn, 325 reveal, 325 payoff, 324 pace.
  - Owner: OWN-1, OWN-generic, OWN-poster.
- **FAIL: 7.**
  - PAY-brightest (G, not critical).
  - S8 (not critical).
  - 325 hook (not critical).
  - 325 doubter (NOT critical, owner-accepted).
  - 325 escalations (not critical).
  - 325 protagonist (NOT critical, owner-accepted).
  - **OWN-Wampanoag and Nauset respect [C] CRITICAL:** orange-red Nauset skin (233,83,14) at 1030-1140, e.g. f1116; grass "headdress" crest at 1026-1074, e.g. f1050.
- **Critical FAILs: 1.**
