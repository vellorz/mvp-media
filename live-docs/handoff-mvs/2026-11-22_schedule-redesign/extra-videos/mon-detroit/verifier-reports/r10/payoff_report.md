# Detroit round 10 (final candidate): payoff and script verifier (slice 4 of 6)

## Inputs checked

- **Video:** /root/det/out/det_r10_2k.mp4. The sha256 4f0c4164...5dae matches COMMON.md. ffprobe: 1440x2560, 30/1 fps, 1652 frames, video 55.0667 s, audio 55.066 s.
- **Shop poster:** "posters/Detroit, United States.png" is 4096x6144 RGB, aspect 0.6667, sha256 0d10d152...2ba9. /root/det/poster_2k.png (1366x2048) is that file Lanczos-downscaled: MAE 0.0, measured by me.
- **Probe inputs:** post.py and postprobe.py still read /root/det/bridge/shots.json, /root/det/bridge/posterquad.json and /root/det/audio/mix.wav. I checked each with `cmp`: all three are identical to their frozen_r10 copies.
- **VO words:** /root/det/audio_r3/vo_final.wav.words.json, 186 tokens, 0.00-54.18 s. I measured the mix delay myself by cross-correlating vo_final.wav against frozen_r10/audio/mix.wav over 10-30 s: **0.102 s**.

## Method

I decoded frames 1560-1651 at full 2K. For every frame 1598-1651 (every frame in posterquad.json), my script (scratchpad pay10/pay.py, the round-3 script repointed to frozen_r10) does the following:

- rectifies the quad back to file space
- measures Pearson r (luma), MAE, a gain fit and the maximum per-cell residual after that gain fit (an occlusion test), at 171x256 against the file
- measures sharpness as Laplacian variance against the file, at 683x1024
- records quad bounds, width in % W and aspect
- measures rule 320: the poster interior (eroded 8 px) against the rest of the frame, excluding an 80 px ring, plus p98 and the ring's mean

I re-ran frozen_r10/postprobe.py on the video. I looked at 2K crops of 1585-1651 (montage, frame-bottom and turkey zone, caption gap, corners, letterforms) and at f6r10 frames 126, 330, 498, 714, 1236, 1272, 1488 and 1500.

## Round-3 FAILs and defects re-checked

| Round-3 item | Status | New evidence (r10) |
|---|---|---|
| R24 [C]: name twice and 5 numbers | **NOT FIXED (CRITICAL, [C])** | The VO is unchanged (same vo_final.wav, sha256 93b154c2...). "George Richards" is spoken at 6.10 s and "Richards" at 20.28 s (20.18 + 0.10). Captions "Richards" run 192-205 and 608-618. Numbers spoken: 1934, 8,000, 94, 26,000, 19-16. Captions: "In 1934" 123-157, "8,000" 271-289, "94" 891-899, "26,000" 1080-1112, "19-16," 1228-1266. |
| S2: no "You see," / world rule outside 3-8 s | NOT FIXED (minor) | "Problem was," starts at 12.20 s. |
| S7: name twice | NOT FIXED (minor) | As in R24. |
| S8: 5 numbers | NOT FIXED (minor) | As in R24. |
| S9: $8,000 contested | NOT FIXED (minor) | See the fact table: $7,952.08 (DHS, Fox 2) against about $15,000 (Wikipedia, George A. Richards). |
| P1: turkey tangent to the frame's bottom moulding | NOT FIXED (minor) | 2K crops x 600-840, y 1450-1930: the turkey's top outline touches the bottom edge of the gilt moulding at 1594-1595. A sliver of wall shows at 1596-1597. Column scan at x 700-740: only **6 px** of wall at 1601-1603, 12 px at 1604, 17 px at 1605, clear after that. The poster's cream border and MICHIGAN are never touched. |
| D2: ending hold not a hold, nothing changes | NOT FIXED (minor, guidance) | After landing (0.051 % W per frame at 1628) the camera drifts back up to 0.118 % W per frame at 1640, then down to 0.026 at 1651. There are no faces in shot after about 1601, and I saw no FX change in 1628-1651 (montage 1630/1637/1644/1651). Guide line 845 / rule 12: hold "while a face or FX still changes". |
| D4: script.md says the push lands on "turkey" (1607) | NOT FIXED (minor, docs) | At 1607 the poster is still growing 1.115 % W per frame. script.md also still says the radio man wears "a fedora and bow tie"; in r10 he wears a bowler (f6r10 126, 1488, 1500). |
| D5: render-texture to true-colour darkening of the poster | NOT FIXED (minor) | Poster-centre 80x80 box mean RGB: 214,178,147 (1598) → 153,126,79 (1607). Largest step is 0.042 per frame (1603). After 1608 it changes by at most 0.005 per frame. The shift is smooth but visible during "its"/"turkey". |
| E3 margin note | NOT FIXED (note) | The VO RMS envelope (10 ms) rises from -50 dB at 53.74 s to -36 dB at 53.76 s and -18 dB at 53.80 s. The acoustic onset of "around." is therefore about 53.76 s (53.86 s in the mix), which makes the gap about **1.205 s**. By whisper time the gap is 1.147 s. See E3. |
| Visual note: "ON AI" sign in S02 | FIXED (not my slice) | f6r10 frame 126 reads "ON AIR" in full. |

## Item table

| ID | Result | Evidence |
|---|---|---|
| E1 [C]: poster is an in-world object in the payoff scene, never "on your wall" | PASS | Frames 1594-1651: the poster hangs in a cream-matted, gilt-edged frame on the blue and white wainscot wall, under the cornice, above the sideboard with the turkey, squash and candles. The turkey stays in the foreground through 1651. The VO ends "...plans its turkey around." with no "on your wall" line, end card, logo or CTA. The last caption, "around.", runs 1617-1637; frames 1637-1651 have no text. |
| E2 [C]: whole poster incl. border and bottom text, never cropped or covered (S21 1585-1651) | PASS | Quad bounds 1598-1651: x 0.168-0.832 W, y 0.228-0.778 H. Crops at 1651 show all four gilt frame corners and the full moulding, with MICHIGAN and the bottom cream border whole. The maximum per-cell residual after the gain fit is **≤ 0.042** on every frame 1605-1651 (0.233 at 1598 falling to 0.065 at 1604, only during the paste ramp), so nothing crosses the artwork. Caption white rows are y 431-498 at 1601-1636. The frame moulding starts at about y 550-560, a gap of about 50 px (crops at 1604, 1620, 1636). "plans" (1591-1600) sits on the turkey, below the frame. Frames 1594-1597 (pre-quad): the frame is whole in the montage. 1588-1593 is the S20 → S21 dissolve, where the poster is double-exposed with S20's faces; this is the declared dissolve, not an occluder. Minor: P1 tangent at 1594-1595, and the moulding top abuts the cornice at 1620-1651 (about 5-10 px), but it is not cut. |
| E3 [C]: end ≤ 1.2 s after the last word starts | PASS (marginal) | "around." starts at 53.82 + 0.102 = **53.922 s** (caption from 1617). ffprobe end is 55.067 s, so the gap is **1.145 s** (limit 1.2). By acoustic onset (about 53.86 s in the mix) the gap is about 1.205 s, at the limit. There is no video fade: poster mean is 0.5895-0.5913 on 1608-1651. The audio tail decays (mix RMS -21.7 dB at 54.4 s, -37.0 dB at 55.0 s). Against the guide's ending-hold range (line 845 / rule 12, guidance), 0.27-0.89 s, this is **0.26 s too long**. The settle is 1628-1651 (24 f, inside the 23-86 f range), but it is a drift, not a stop, and nothing changes in it (D2). |
| E4: final camera move lands on the poster while the last line is spoken | PASS | Last line "plans its turkey around." runs 53.04-54.28 s in the mix (frames 1591-1628). Poster width growth in % W per frame: 1.43 (1603), 1.115 (1607), 0.763 (1610), 0.412 (1616), 0.221 (1620), 0.097 (1624), 0.051 (1628). It lands during "around." (1618-1628). |
| E5: real shop file at true aspect | PASS | The paste source equals the shop file (MAE 0.0). Quad aspect is 0.6678-0.6682 against the file's 0.6667 (+0.2 %). Rectified 2K crop against the file: Pearson r **0.9977-0.9983**, MAE 0.042-0.044, gain 1.07, on every frame 1605-1651. |
| Payoff readability | PASS | Poster width is **65.26 % W** at 1651 (62.4 % at 1620, 59.3 % at 1612). Sharpness against the file is 0.49-0.52 from 1610 on. The 2K crop of DETROIT and MICHIGAN at 1651 shows crisp letter edges and no DOF blur. |
| Rule 320 (true last 10 frames, 1642-1651) | PASS | My 2K measure: poster **0.5899** vs rest **0.5693**, p98 max **0.9185**, ring 0.7926. The poster is brighter than the rest on every frame from 1598 on. Frozen postprobe.py: "poster mean 0.59 rest 0.569 poster p98 0.91 frame ring 0.793 PASS". Over the ramp, p98 peaks at 0.9498 (1598) and the ring at 0.884 (1599), both under the caps. |
| S1: first sentence states the oddity | PASS | "Detroit plays football every Thanksgiving because of a stunt that lost." First word at 0.10 s in the mix. |
| S2: "You see," world rule in 3-8 s | FAIL (minor) | There is no "You see,". The world rule "Problem was, Detroit was a baseball town" starts at 12.20 s. (The guide says "You see," appears in 2 of 5, so it is optional.) |
| S3: doubter, one quoted mocking line | PASS | "Football on a holiday? Folks will stay home and eat." starts at 17.54 s. The captions carry quote marks: "“Football" 526-535 and "eat!”" 592-603. |
| S4: 2-3 escalations with time markers | PASS | Three escalations: (1) booked the champs for Thanksgiving Day, 22.60 s; (2) "then called in every favor ... NBC, 94 radio stations", 26.22 s; (3) "The stadium sold out, 26,000", 34.66 s. |
| S5: reveal at 50-85 % | PASS | "And the Lions lost" starts at **39.62 s = 72.0 %** of 55.07 s. "Didn't matter" starts at 43.38 s = 78.8 %. Both are also inside 70-90 %. |
| S6 [C]: last sentence is the payoff, no tag or CTA | PASS | "So a stunt that lost its very first game became the one game a whole country plans its turkey around." |
| S7: a real name at most once | FAIL (minor) | Richards is spoken **2 times** (6.10 s, 20.28 s). |
| S8: 1-4 numbers, shown as digits | FAIL (minor) | **5 numbers**, all shown as digits (caption frames above). |
| S9: facts true and sourced | FAIL (minor) | 9 of 10 claims confirmed; the price is contested (fact table). |
| S10: trend-led, no logos, likeness or endorsement | PASS | The trend is NFL Thanksgiving games. f6r10 frames 330, 498, 714, 1236 and 1272 show leather helmets and plain numbered jerseys (22, 7, 3) with no logos. The scoreboard reads HOME 16, VISITORS 19, FINAL. The radio man (126, 1488, 1500) is a generic bowler-hat bean-head with a bow tie, not a likeness. |
| R14 [C]: date-first hook | PASS | It opens "Detroit plays..."; "In 1934" comes at 4.12 s. |
| R15 [C]: no doubter | PASS | S3. |
| R16 [C]: no escalation | PASS | S4. |
| R17 [C]: no reveal | PASS | S5, 72.0 %. |
| R18 [C]: "on your wall" / CTA ending | PASS | S6 and E1. |
| R24 [C]: too many names or numbers | **FAIL (CRITICAL, [C])** | Richards is spoken twice and there are 5 numbers; the limits are once and 4. The VO is unchanged since round 3. It is listed as a known exception that needs a new VO; I do not score it as a pass. |
| Owner must-have: VO pace 3.4-4.1 w/s (Rick's method) | PASS (marginal) | 186 whisper tokens over a 54.18 s span = **3.433 w/s**. This is fragile: 3 tokens are fragments ("-town", ",000", ",000"); by whole words it is 183 / 54.18 = 3.378, under 3.4. |

### Fact table (S9), web-checked Nov 23 2026

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Richards (WJR) bought the Portsmouth Spartans in 1934, moved them to Detroit, and they became the Lions | Confirmed | PFHOF "Thanksgiving and the NFL" (fetched): Richards "had purchased the Portsmouth (Ohio) Spartans and moved the team to Detroit". The sale was announced March 24 1934 (search: Wikipedia, sportsteamhistory). |
| 2 | "for about $8,000" | **Contested** | Detroit Historical Society and Fox 2 Detroit: $7,952.08. Wikipedia's History of the Detroit Lions and the SI Vault: $8,000. Wikipedia's George A. Richards article: about $15,000. |
| 3 | Detroit was a baseball town; the Lions could not fill seats | Confirmed | PFHOF: the Lions were "taking a back seat to the baseball Tigers on the sports pages". |
| 4 | Tigers won the 1934 AL pennant | Confirmed | Baseball-Reference: clinched Sept 24 1934, 101-53. Michigan Daily archive. |
| 5 | Thanksgiving 1934 against the unbeaten champion Bears | Confirmed | PFHOF: the Bears had won 11 straight; the Lions were 10-1. Search summary: the Bears entered 11-0. The Bears were the 1933 champions. |
| 6 | NBC, 94 stations, first NFL game heard nationwide | Confirmed | PFHOF: "94-station network" with NBC. History.com and Sports Business Daily: the first NFL game broadcast coast to coast. |
| 7 | Sold out, 26,000, University of Detroit Stadium | Confirmed | PFHOF: "The 26,000 tickets ... in the University of Detroit Stadium" sold out two weeks in advance. |
| 8 | Bears won 19-16 | Confirmed | PFHOF and History.com. |
| 9 | Played again the next Thanksgiving | Confirmed | PFHOF: the series has run since 1934 except the gap. |
| 10 | "except for a few war years" | Confirmed, loose wording | PFHOF: "a six-season gap from 1939 to 1944". 1939-41 predate US entry into the war. |

Sources:
- https://www.profootballhof.com/football-history/thanksgiving-and-the-nfl/
- https://detroithistorical.org/blog/2015-11-25-first-thanksgiving-day-football-game-detroit
- https://fox2detroit.com/mornings/ever-wonder-why-the-lions-play-on-thanksgiving
- https://en.wikipedia.org/wiki/George_A._Richards
- https://en.wikipedia.org/wiki/History_of_the_Detroit_Lions
- https://aws.baseball-reference.com/bullpen/1934_Detroit_Tigers
- https://www.history.com/articles/thanksgiving-football-nfl-lions-bears-tradition
- https://www.sportsbusinessdaily.com/Journal/Issues/2019/11/25/People-and-Pop-Culture/Closing-Shot.aspx

## Other defects noticed

- **P1 (minor, carried over):** the turkey's top touches the gilt moulding at 1594-1595, with only 6 px of wall at 1601-1603.
- **D2 (minor, guidance):** the end comes 1.145 s after the last word starts, against Rick's 0.27-0.89 s. The final 24 f are a re-accelerating drift (0.05 → 0.118 → 0.026 % W per frame) with no face or FX change.
- **D5 (minor):** the poster visibly darkens from render colour to true colour over 1598-1607, during "its"/"turkey".
- **D4 (minor, docs):** script.md S21 says the push "lands on 'turkey' (1607)"; measured, it lands at 1624-1628. script.md also says "fedora" for the radio man, who now wears a bowler.
- **P2 (minor, new):** in 1594-1600 two side bean-heads are cut in half by the frame edges: the left character at 1594, and the kid on the right edge at 1597 and 1600, showing half-faces. They are well away from the poster.
- **P3 (minor, new):** the poster frame's top moulding abuts the cornice bottom (about 5-10 px) at 1620-1651. It reads as tight framing, not cropping.
- **E3 note:** by acoustic onset the end gap is about 1.205 s, so the pass relies on the whisper word time.
- **Ink (shared, for the visual slice):** frozen postprobe reports INK_OUT 15, including S21 ink rgb (65,53,12) sat 0.82 OUT. This matches the builder's report.

## Result table

| ID | PASS/FAIL (CRITICAL/minor) | Evidence |
|---|---|---|
| E1 | PASS | In-world gilt frame above the sideboard, 1594-1651; no "on your wall" or CTA |
| E2 | PASS | Quad x 0.168-0.832, y 0.228-0.778; residual ≤ 0.042 from 1605; captions about 50 px above the frame; 4 corners and MICHIGAN whole at 1651 |
| E3 | PASS (marginal) | 53.922 → 55.067 s = 1.145 s (about 1.205 s by acoustic onset); guide hold 0.27-0.89 s exceeded |
| E4 | PASS | 1.43 → 0.051 % W per frame; lands at 1624-1628 on "around." |
| E5 | PASS | Aspect 0.6678-0.6682 vs 0.6667; r 0.9977-0.9983, MAE 0.042 |
| Readability | PASS | 65.26 % W at the end; sharpness 0.49-0.52; crisp letterforms |
| Rule 320 | PASS | 0.590 vs 0.569, p98 0.9185, ring 0.793 (postprobe agrees) |
| S1 | PASS | Oddity in sentence 1 |
| S2 | FAIL (minor) | No "You see,"; world rule at 12.20 s |
| S3 | PASS | Quoted doubter at 17.54 s |
| S4 | PASS | 3 escalations at 22.60, 26.22 and 34.66 s |
| S5 | PASS | Reveal at 39.62 s = 72.0 % |
| S6 | PASS | Payoff is the last sentence |
| S7 | FAIL (minor) | Richards spoken 2 times |
| S8 | FAIL (minor) | 5 numbers |
| S9 | FAIL (minor) | $8,000 contested; 9 of 10 claims confirmed |
| S10 | PASS | Leather helmets, plain jerseys, generic radio man |
| R14 | PASS | Not date-first |
| R15 | PASS | Doubter present |
| R16 | PASS | 3 escalations |
| R17 | PASS | Reveal at 72 % |
| R18 | PASS | No tag or CTA |
| R24 | FAIL (CRITICAL) | Richards spoken twice; 5 numbers |
| Owner VO pace | PASS (marginal) | 3.433 w/s (186 / 54.18 s); 3.378 by whole words |

**Count: 24 rows: 19 PASS, 5 FAIL: 1 CRITICAL (R24) and 4 minor (S2, S7, S8, S9).** Other defects, not scored: P1, P2, P3, D2, D4, D5, all minor.
