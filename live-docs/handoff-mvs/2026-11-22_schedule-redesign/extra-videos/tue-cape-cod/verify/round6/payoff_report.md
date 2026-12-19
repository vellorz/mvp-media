# Payoff and script verifier, Cape Cod round 6 (slice 5 of 5)

**Video:** /root/cc/out/cc_r6_2k.mp4. ffprobe: 1440x2560, 30/1 fps, 1817 video frames, video 60.567 s, audio 60.566 s, format 60.567 s.

## How I measured (all my own, round 6)

- **Frames.** I decoded 2K frames 1690-1816 to /tmp/claude-verify-payoff6/fr/. I checked the numbering with `select=eq(n,1793)`: MAE 0.0 on the same frame, 16.1 and 13.2 on its neighbours. For S10 I looked at the 360x640 samples in /root/cc/out/r6/f6 (f_172-f_200, frames 1032-1200).
- **Poster quad.** S19 comes from cc5, so I re-projected the `poster` plane and the `poster_frame` mat on /root/cc/out/cc5.blend. I ran Blender headless from a /tmp script, read-only and never saved.
  - Result: 58 frames, max diff **0.0** against /root/cc/bridge/posterquad.json.
  - The blend gives: S19 is 1759-1816, cam_S19 lens 34 mm, DOF on with focus object `tgt_S19` at f/11, and the poster image is `//../poster_2k.png` (2048x3072).
  - The scene objects are `poster`, `poster_frame` (with ink), `G_easel±1`, `G_bulb0-12`, `G_sign`, `G_bay*`, `G_front*`, `G_roof`, `G_chim` and `G_dunes`.
- **Poster against the file.** For each frame 1759-1816 I warped the quad to 400x600 and compared it with the shop file, downscaled with INTER_AREA. I measured:
  - inner Laplacian against the rest of the frame
  - sharpness against the file resampled to the same pixel size
  - poster luma against the rest of the frame, with the caption band y 1700-1900 excluded
  - the brightest 160 px tile outside the poster and mat
  - the spread of the 50-row luma ratio
  - caption white and stroke rows from pixels
- **Post record.** `captions` and `payoff_grade` are identical to round 5. The S19 shot grade changed slightly: sat 0.343 → 0.428, mean 0.499 → 0.500.
- **Word times.** vo_trim.wav.words.json plus 0.1 s. Percentages use 60.567 s.
- **Rules 323-325.** From /root/cc/verify/round6/RULES_CONSOLIDATED_idjjf0.md, lines 413, 414 and 416.

## Poster payoff (S19, 1759-1816)

| ID | PASS/FAIL | evidence |
|---|---|---|
| E1 [C] | PASS | **In-world object:** the poster is the scene plane `poster` with its cream mat `poster_frame`. It stands on the easel `G_easel±1` in the lit display bay (`G_bulb0-12`) of a shingled "PRINTS & POSTERS" shop (`G_sign`).<br>**Frames seen:** 1759 and 1762 (shop facade on sand), 1779 (bay with bulbs and plank floor), 1793, 1809 and 1816 (easel close-up).<br>**No home-wall reading:** there is no room, home wall or CTA. The VO ends "...rock, but Cape Cod got them first." and the S19 captions are "But Cape / Cod / got / them / first." (1759-1810). |
| E2 [C] | PASS | **Fully in frame in all 58 frames.** The quad bbox at its largest (1811-1816) is x 348-1093, y 567-1685. The projected mat bbox is at most x 294-1148, y 513-1739, inside 1440x2560.<br>**Border and bottom text:** the cream mat, the paper border and "MASSACHUSETTS" are whole at 1759, 1779, 1793, 1809 and 1816 (zoom at 1809).<br>**Nothing covers it:** truepost() pastes the file after the grade (post_cc.py:209), so only captions could cover it.<br>**Caption clearance:** stroke top is y 1755 at 1759, y 1753-1760 at 1769-1787 and **y 1745 at 1793-1809**. Mat bottom is y 1707 at 1793 (gap 38 px) and y 1738 at 1809 (**gap about 7 px**, tight but clear, confirmed in the zoom). No captions at 1810-1816. |
| E3 [C] | PASS | The last word "first." starts at 59.68 + 0.1 = 59.78 s (f1793.4) and ends at 60.10 s. The video ends at 60.567 s, a gap of **0.787 s** (≤ 1.2).<br>Frame 1816 is the poster close-up: no end card, fade or logo. Luma outside the poster holds at 0.562-0.563 over 1808-1816. |
| E4 | PASS | **Growth:** poster width goes 38.6 % W (1786) → 40.3 (1787, +1.7/f) → 45.1 (1790) → 47.4 (1792, +1.0) → **48.0 (1793, +0.6)** → 48.5 (1794, +0.5). It then settles below 0.3 %/f to 51.7 at 1811. The bbox is constant at 1812-1816.<br>**On the word:** at "first." (f1793.4) the poster is at 93 % of its final width, centred at x 0.501. The ease-out lands on the last word. |
| E5 | PASS | **Real file:** `cmp` shows /root/cc/poster_src.png is byte-identical to "Cape Cod, Massachusetts.png" (4096x6144, aspect 0.6667). poster_2k.png (2048x3072) gives MAE 0.0005 against the shop file at 400x600.<br>**Aspect:** the projected quad aspect is 0.6652-0.6664 in all 58 frames, within 0.25 %.<br>**Frame crop against the file at 400x600:** luma correlation 0.960-0.969 and RGB MAE 0.041-0.046 in every frame 1759-1816. |
| PAY-width | PASS | **Width:** 16.7 % W at 1759, 27.7 % at 1779, 48.0 % at 1793 and 51.7 % at 1811-1816 (the mat is about 59 % W).<br>**Area:** 2.4 % at 1759, 19.5 % at 1793 and 22.6 % at the end.<br>**Largest object:** the poster is the largest single object from about 1786 on. Before that the facade and bay dominate, which is the reveal. |
| PAY-focus / sharpest | PASS | **Against the frame:** the inner Laplacian is 2.80-4.38 times the rest of the frame (1759 2.81, 1783 4.16, 1793 4.27, 1816 4.20). The DOF focus object is tgt_S19.<br>**Against the file:** sharpness against the file at the same pixel size reads 0.95-1.75 over 1759-1779 and 0.57-0.88 over 1788-1816, so the poster is a little softer than the file at the landing. It is still clearly the sharpest region in the frame. |
| PAY-brightest (rule 320 [G]) | **FAIL (not critical, guidance)** | **Poster against the frame:** poster mean luma is 0.522-0.524 in every frame.<br>• Rest of the frame (caption band excluded): 0.433-0.497 over 1759-1785 (pass), but **0.531-0.581 over 1786-1816**, 31 frames including the whole landing (1793: 0.523 against 0.577).<br>• Brightest 160 px tile outside the poster: 0.75-0.86 (bulbs, bay wall). |
| PAY-light band | PASS | The spread of the 50-row crop/file luma ratio is 0.013-0.024 in every frame 1759-1816. There is no band across the poster. |

## Script items (script.md + word times)

The script, VO and captions are unchanged from round 5 (`captions` equal in post.json). I re-measured from words.json.

| ID | PASS/FAIL | evidence |
|---|---|---|
| S1 | PASS | Line 1, "America's most famous landing spot was just the Pilgrims' second stop.", states the oddity. It is not date or place first and has no "did you know". |
| S2 | PASS | "You see," starts at 4.12 s (f123.6), inside 3-8 s. |
| S3 | PASS | One quoted mocking line, "Pick a spot soon, or you're living on the beach!". "pick" starts at 23.38 s (f701.4) and the caption runs f701-765. Its window fails rule 325 (below). |
| S4 | PASS | **Three escalations:**<br>• five weeks of griping ("Then for five weeks", 19.48 s)<br>• Corn Hill (25.52 s; marker "the next year", 31.22 s)<br>• the arrows ("Down the shore", 33.84 s; no marker)<br>**Markers:** two of the three carry time markers. |
| S5 | PASS | The reveal, "The Pilgrims never wrote one word about it", starts at about 48.12 s ("Pilgrims" 48.30 s) = 79.4-79.7 %, inside 50-85 %. |
| S6 [C] | PASS | The last sentence, "But Cape Cod got them first." (58.66-60.10 s), is the payoff and mirrors the hook ("second stop"). There is no "on your wall", no CTA and no "Cape Cod, Massachusetts" tag line in the VO or captions. |
| S7 | PASS | **Real person names in the VO: 0.** Faunce is "a 94-year-old church elder". The rest are group and place names. |
| S8 | **FAIL (not critical)** | **Count passes:** 4 concrete numbers (1620, five weeks, 121, 94).<br>**Captions fail:** "five" is still a word, `[595,'five',606]`. The other three are digits: `[135,'in 1620',165]`, `[1513,'121',1543]`, `[1575,'a 94-year-old',1605]`. |
| S9 | PASS (notes) | **My web check supports every fact-table claim:**<br>• **Provincetown first anchorage, 11 Nov 1620 O.S., Compact signed aboard by 41 men before going ashore:** NPS Cape Cod "pilgrims", WGBH 2020-11-11, Britannica, history.com.<br>• **Corn Hill corn taken 16 Nov 1620:** hmdb 156633, Wikipedia "Corn Hill (Massachusetts)" (Payomet seed corn). Repayment from the harvest: UGA Extension page. Bradford's "full satisfaction" wording was not in my search hits; I know it from Bradford, so it is single-sourced in my check.<br>• **First Encounter, 8 Dec 1620:** arrows and the Pilgrims' shot, no one harmed (Atlas Obscura placard, theclio.com, Eastham Historical Society, Mourt's Relation).<br>• **Rock:** Bradford and Winslow never mention it; first written reference 1715 (Wikipedia, Pilgrim Hall). Identified 1741 by elder Thomas Faunce aged 94 (Wikipedia, history.com, Smithsonian, Britannica, NEHS). Some sources say 95, which the table already flags ±1.<br>**Notes:**<br>• "121 years later" counts 1620-1741.<br>• The elder's "That's the one." is captioned as a quote but not flagged as dramatized in the fact table.<br>• Britannica places the encounter near Wellfleet Harbor entrance. The VO's "that beach is still called First Encounter" is still true. |
| S9-respect (wording) | PASS | **Corn Hill:** "corn the Wampanoag people had saved for the cold, and took it. They paid it back the next year". This owns the taking and states the repayment. Pamet/Payomet were part of the Wampanoag nation, so the broader name is correct.<br>**First Encounter:** "Nauset men, who had good reason not to trust English ships" gives their motive (Hunt's 1614 kidnappings, fact row 8). "No one got hurt" is accurate.<br>**Captions:** "Nauset" is spelled correctly (ASR "Nosset").<br>**Tone:** no slur, no "savages", no "Indians attacked" framing.<br>**Render (S10 samples 1032-1116):** brown faces, an orange mantle with a dark strap, tied hair, no feathers, headdress or paint. |
| S10 | PASS (note) | Thanksgiving week, and the Pilgrims link is true. The only signage is the generic "PRINTS & POSTERS". script.md still has no explicit trend line. |
| R14 [C] | PASS | The hook is not date-first. "1620" first appears at 4.64 s, in sentence 2. |
| R15 [C] | PASS | The doubter is present (S3). |
| R16 [C] | PASS | 3 escalations (S4). |
| R17 [C] | PASS | The reveal is present, at 79.4 % (S5). |
| R18 [C] | PASS | No "X, on your wall" and no poster-card CTA (E1, S6). |
| R24 [C] | PASS | 0 person names and 4 numbers. |

## Rules 323-325 at actual VO timing

At a runtime of 60.567 s: 70 % = 42.40 s, 75 % = 45.43 s and 90 % = 54.51 s.

| ID | PASS/FAIL | evidence |
|---|---|---|
| 325 hook 0-3 s | **FAIL (not critical; owner-accepted script, rule 325 exempts Cape Cod)** | The hook runs 0.10-3.80 s, and the oddity "second stop." falls at 3.18-3.80 s, 0.8 s late. The word count (11) is inside 9-21. |
| 325 "You see," 3-8 s | PASS | 4.12 s. |
| 325 doubter quoted line 8-15 s | **FAIL (NOT critical, owner-accepted)** | The quote starts at 23.38 s, 8.4 s past the window. The owner accepted it ("This is okay, but make sure we follow the reference guide outline more strictly next time around"), and rule 325 names it. |
| 325 escalations with time markers 15-35 s | **FAIL (NOT critical, owner-accepted script)** | Escalations 1 (19.48 s) and 2 (25.52 s, marker 31.22 s) are in the window.<br>Escalation 3 starts at 33.84 s with no time marker, and runs to "First Encounter." at 44.08 s. |
| 325 turn 70-75 % | PASS (marginal) | **As scored:** "Only then did they sail across the bay to Plymouth" at 44.44 s = 73.4 %.<br>**Alternative:** if "And the famous rock?" (47.16 s = 77.9 %) is taken as the turn, this row fails. |
| 325 reveal 70-90 % | PASS | "The Pilgrims never wrote one word about it" at about 48.12 s = 79.4 %. "pointed" is at 54.12 s = 89.4 %, and the quote at 56.22 s (92.8 %) runs past 90 %. |
| 325 payoff on last word | PASS | The last word "first." is at 59.78 s = f1793.4 (98.7 %). The camera lands at 1793 (E4). |
| 325 one protagonist with a goal | **FAIL (NOT critical, owner-accepted)** | Group protagonist ("they", "the Pilgrims", "the men") and no single goal-holder. Owner-accepted and named in rule 325. |
| 324 pace gate | PASS | 208 words over 0.00-60.00 s = 3.47 w/s, inside 3.4-4.1. Gaps over 0.8 s: 0. The largest are 0.54 s ("themselves." → "Then") and 0.42 s ("Cod." → "So"). |
| 323 script gate (SCRIPT_GATE.md before recording) | INFO, not scored | The VO predates the rule, and rule 325 says it binds from the next script. |

## Owner items in my slice

| ID | PASS/FAIL | evidence |
|---|---|---|
| OWN-poster whole in the payoff, not "on your wall" | PASS | See E1 and E2. |
| OWN-Wampanoag and Nauset respect | PASS | Wording passes (S9-respect).<br>**S10 samples 1032, 1050, 1074, 1098, 1116 (cc6b re-render):** medium-brown faces and no feathers, headdress or paint. The mantle is now orange with a dark strap, so it is distinct from the skin (the round-5 residual of mantle and skin as one brown mass is resolved). |
| OWN-generic Pilgrims, no logos | PASS | Generic bean Pilgrims (sample 1200: no buckle). The elder is unnamed and the shop sign is generic text. |

## Round-5 FAILs and defects: status in round 6

| Round-5 item | Round 6 |
|---|---|
| PAY-brightest (rule 320 G) | **Not fixed.** Poster 0.522-0.524 against the rest at 0.531-0.581 over 1786-1816. The new grade did not change it. |
| S8 "five" as a word | **Not fixed.** `[595,'five',606]` (captions identical to round 5). |
| 325 hook 0.8 s late | **Not fixed.** Audio unchanged; exempt, not critical. |
| 325 escalations (third unmarked, spills past 35 s) | **Not fixed.** Exempt, not critical. |
| 325 doubter late | Unchanged. Owner-accepted. |
| 325 group protagonist | Unchanged. Owner-accepted. |
| Defect: cropped figure at the payoff cut | **Not fixed.** At 1759-1763 a red hat and a plum arm or leg are cut by the right edge (x ≈ 1420-1440, y ≈ 1500-1880). Gone at 1764. |
| Defect: tight mat-to-caption gap | **Not fixed.** About 7 px at 1809 (mat y 1738, stroke top 1745). |
| Defect: "dune-top" shop on flat sand | **Not fixed.** 1759 shows the shop on flat sand. Cosmetic. |
| Defect: elder quote not flagged as dramatized | **Not fixed.** Fact-table wording. |
| Defect: Nauset mantle close to the skin hue | **Fixed** (S10 re-render: orange mantle, brown skin). |

## Other defects noticed in my slice

1. **Cropped figure at the payoff cut, frames 1759-1763.** A figure's hat and limb are sliced by the right frame edge. It does not touch the poster.
2. **Mat-to-caption gap about 7 px at 1793-1809.** Clear, but tight.
3. **Poster slightly softer than the file at the landing.** Same-size Laplacian ratio 0.57-0.88 over 1788-1816. It is still the sharpest region.
4. **Info, not my slice:** in the S10 360 px sample at 1116 ("English"), the close-up Nauset face reads worried or sad rather than skeptical. The shots verifier should confirm at 2K.

## Count

- **Rows scored:** 40 PASS/FAIL, plus 1 INFO (rule 323).
- **PASS: 34.**
  - Poster: E1-E5, PAY-width, PAY-focus, PAY-light band.
  - Script: S1-S7, S9, S9-respect, S10, R14-R18, R24.
  - Rules: 325 "You see", turn, reveal, payoff; 324.
  - Owner: OWN-poster, OWN-respect, OWN-generic.
- **FAIL: 6.**
  - PAY-brightest (guidance, not critical).
  - S8 (not critical).
  - 325 hook (not critical, exempt).
  - 325 doubter (NOT critical, owner-accepted).
  - 325 escalations (not critical, owner-accepted script).
  - 325 protagonist (NOT critical, owner-accepted).
- **Critical FAILs: 0.** E1-E3 [C], S6 [C] and R14-R18/R24 [C] all PASS.
