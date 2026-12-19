# Detroit round 3: payoff and script verifier (slice 4 of 6)

Video: /root/det/out/det_r3_2k.mp4. The sha256 f4d263cf...898a2e matches COMMON.md. ffprobe: 1440x2560, 30 fps, 1652 frames, video 55.0667 s, audio 55.066 s.
Word times: /root/det/audio_r3/vo_final.wav.words.json, 186 tokens, 0.00-54.18 s. I measured the mix delay myself by cross-correlating vo_final.wav against frozen_r3/audio/mix.wav (10-30 s): **0.102 s**.
Shop file: "posters/Detroit, United States.png" is 4096x6144 RGB (aspect 0.6667, sha256 0d10d152...). /root/det/poster_2k.png (1366x2048) is the shop file downscaled (Lanczos MAE 0.0). post.py truepost() pastes poster_2k.png at gain 1.12.
Probe inputs: postprobe.py and post.py still read /root/det/bridge/posterquad.json and shots.json, and post.py reads /root/det/audio/mix.wav. I checked all three with cmp: each is identical to its frozen_r3 copy.

Method: I decoded every frame from 1560 to 1651 at full 2K. For each frame 1598-1651 (the quads in posterquad.json), my script (in the scratchpad, payr3/pay.py) does the following:
- rectifies the quad back to file space
- measures Pearson r (luma) and MAE at 171x256 against the file, a gain fit, and the maximum per-cell residual after that gain fit (an occlusion test)
- measures sharpness as Laplacian variance at 683x1024 against the file
- records quad bounds, width in % W, and aspect
- measures rule 320: poster inner area (eroded 8 px) against the rest of the frame, excluding an 80 px ring, plus p98 and the ring's mean

I also re-ran the frozen postprobe.py on the video, and checked crops by eye.

## Round-2 FAILs re-checked

| Round-2 item | Status | New evidence |
|---|---|---|
| Rule 320 poster darker than the rest at the end (0.578 vs 0.581) | **FIXED** | True last 10 frames, 1642-1651, at 2K: poster **0.5899** vs rest **0.5691** (each frame: poster 0.5895-0.5904, rest 0.5686-0.5695), p98 max 0.9185, ring 0.7924. The poster is brighter than the rest on every frame from 1598 to 1651; the smallest margin is +0.020 from 1605 on. |
| D-320 probe artifact (every 6th frame, including the ramp) | **FIXED** | postprobe.py now adds every frame with f >= TOTAL-10 (TOTAL = 1652, so frames 1642-1651). My re-run gives poster 0.59, rest 0.568, p98 0.91, ring 0.793, PASS, which agrees with my 2K numbers. It still reads /root/det/bridge/ paths; these are identical to frozen_r3 today. |
| S2 no "You see," / world rule outside 3-8 s | NOT FIXED (minor) | "Problem was" starts at 12.20 s (12.10 + 0.102). |
| S7 name twice | NOT FIXED (known exception) | "George Richards" is spoken at 6.10 s and "Richards" at 20.38 s. The captions show "Richards" at frames 192-205 and 608-618. |
| S8 five numbers | NOT FIXED (known exception) | Captions: "In 1934" (123-157), "8,000" (271-289), "94" (891-899), "26,000" (1080-1112), "19-16," (1228-1266). |
| S9 contested $8,000 | NOT FIXED (known exception) | See the fact table. script.md flags the price as CONTESTED. |
| R24 names/numbers | NOT FIXED (CRITICAL, [C]) | Same counts as S7 and S8. |
| D4 script.md says the push lands on "turkey" | NOT FIXED (minor, docs) | script.md S21 says "lands on 'turkey' (1607)". At 1607 the poster is still growing **1.12 % W per frame**. It decelerates to 0.10 at 1624 and 0.05 at 1628, so it lands during "around." (1618-1628). |
| D2 nothing changes in the ending hold | NOT FIXED (minor, guidance) | See E3 and the defect list. |
| D5 render-texture to true-colour shift | NOT FIXED (minor) | Box at the poster centre, mean RGB: (206,187,161) at 1598 falls to (149,145,111) at 1607. That is a smooth ramp (largest step 8.6/255 per frame, 1602-1603), but it is still a visible darkening over 0.33 s during "its"/"turkey". After 1607 the change is at most 0.5/255 per frame. |

## Item table

| ID | Result | Evidence |
|---|---|---|
| E1 [C] poster is an in-world object in the payoff scene, never "on your wall" | PASS | In frames 1594-1651 the poster hangs in a cream-matted, gilt-edged frame on the blue and white wainscot wall, above the sideboard with the turkey, pumpkins and candles. The turkey stays in the foreground to 1651. The VO ends "...plans its turkey around."; there is no "on your wall", end card, logo or CTA. The last caption, "around.", runs 1617-1637, and nothing is shown after it. |
| E2 [C] whole poster incl. border and bottom text, never cropped or covered (S21 1585-1651) | PASS | Quad bounds 1598-1651: x 0.168-0.832 W, y 0.228-0.778 H, well inside the frame. The frame moulding is also fully in shot (frame top at about y 545-650 px, bottom at about y 2045 px at 1651). Captions sit on the cornice above the frame: white rows 416-518 px against a frame top of at least about 550 px, a gap of at least 30 px in every caption frame 1601-1637. "plans" (1591-1601) sits on the turkey, below the frame. Per-cell residual after the gain fit is at most **0.044** on every frame 1605-1651 (higher at 1598-1604 only because of the paste ramp), so nothing crosses the artwork. Crops at 1600, 1606, 1612, 1624 and 1651 show the full top border, the full bottom border and MICHIGAN. 1585-1597 (dissolve and pre-quad), checked at 1588, 1591, 1594 and 1597: the poster is whole inside its frame. The side bean-heads (1591-1600) are well outside the frame. Note: at 1595-1601 the turkey's top outline is tangent to the frame's bottom moulding lip, with a 0-3 px overlap (2K zoom). It does not reach the poster's own cream border or MICHIGAN. Listed as minor defect P1. |
| E3 [C] end <= 1.2 s after the last word starts, no end card, fade or logo | PASS | "around." starts at 53.82 + 0.102 = **53.92 s** (caption from frame 1617). The video ends at 55.067 s, so the gap is **1.145 s** (limit 1.2). Margin check: the VO energy envelope shows the onset of "around." at about 53.75-53.79 s, which would make the gap 1.17-1.21 s. So the pass depends on the whisper time and has almost no margin. There is no video fade: the poster's mean luma is 0.590 on every frame 1608-1651. Audio has a 0.4 s fade. Against the guide (line 845 / rule 12, guidance), the end should come 0.27-0.89 s after the last word. This is **0.26 s longer**. The "hold" runs from about 1626 to 1651 (26 f, inside the 23-86 f range), but it is a slow drift, not a stop, and no face or FX changes in it (see D2). |
| E4 final camera move lands on the poster during the last line | PASS | The last line "plans its turkey around." runs 53.04-54.28 s (frames 1591-1628). Poster width growth per frame: 1.43 % W (1603), 1.12 (1607), 0.76 (1610), 0.41 (1616), 0.22 (1620), 0.097 (1624), 0.051 (1628). It lands during "around." (1618-1628). A drift follows: 0.05 → 0.118 % W per frame at 1640, then 0.026 at 1651. |
| E5 real shop file at true aspect | PASS | The paste source poster_2k.png equals the shop file (MAE 0.0). Quad aspect is 0.6678-0.6682 against the file's 0.6667 (+0.17-0.23 %). Rectified 2K crop against the file at 171x256: Pearson r **0.9977-0.9983**, MAE 0.042-0.064 (0.042-0.043 from 1607 on), gain 1.07, on every frame 1605-1651. During the ramp (1598-1604), r is 0.916-0.996. |
| Payoff readability | PASS | Poster width **65.3 % W** at 1651 (62.4 % at 1620, 59.3 % at 1612); height 55.0 % H. In focus: Laplacian variance against the file is 0.49-0.52 from 1610 on. A 2K side-by-side of DETROIT and MICHIGAN with the file shows crisp letter edges and no DOF blur. The loss is in the painterly fine texture (x264 / 4:2:0), not in the letterforms. The render is slightly lighter and warmer than the file (paste gain 1.12). |
| Rule 320 (poster mean >= rest, p98 <= 0.95, gilt ring <= 0.9), true last 10 frames | PASS | My 2K measure on frames 1642-1651: poster 0.5899, rest 0.5691, p98 max 0.9185, ring 0.7924. The frozen postprobe.py (720p, frames 1642-1651) gives 0.590 / 0.568 / 0.91 / 0.793, PASS. Over the ramp, p98 peaks at 0.950 (exactly at the cap) and the ring at 0.884, both at 1598-1599 only. |
| S1 first sentence states the oddity | PASS | "Detroit plays football every Thanksgiving because of a stunt that lost." It is not date-first and not a "did you know". |
| S2 "You see," world rule in 3-8 s | FAIL (minor) | There is no "You see,". The world rule "Problem was, Detroit was a baseball town" starts at **12.20 s**. |
| S3 doubter, one quoted mocking line | PASS | "Football on a holiday? Folks'll stay home and eat!" starts at 17.54 s. The caption cards carry the quote marks ("“Football" 526-535 ... "eat!”" 592-603). |
| S4 2-3 escalations with time markers | PASS | 1) "So Richards ... booked the champs ... for Thanksgiving Day" (20.12 s); 2) "then called in every favor ... NBC, 94 radio stations, coast to coast" (26.22 s); 3) "The stadium sold out, 26,000 ... on a holiday" (34.66 s). |
| S5 reveal at 50-85 % | PASS | "And the Lions lost" starts at **39.62 s = 72.0 %** of 55.07 s (frame 1189). "Didn't matter" starts at 43.38 s = 78.8 %. Both also fit the v1.7 window of 70-90 %. |
| S6 [C] last sentence is the payoff, no tag or CTA | PASS | "So a stunt that lost its very first game became the one game a whole country plans its turkey around." No place line, CTA or "on your wall". |
| S7 a real name at most once | FAIL (minor) | "George Richards" (6.10 s) and "Richards" (20.38 s): **2**. |
| S8 1-4 numbers, digits in captions | FAIL (minor) | **5 numbers**: 1934, 8,000, 94, 26,000, 19-16. All are shown as digits (caption frames above). |
| S9 facts true and sourced | FAIL (minor) | 9 of 10 claims confirmed (fact table below). The $8,000 price is contested: one Detroit sportswriter's account gives a $15,000 franchise fee plus $7,952 of debts, and the Bleacher Report / DHS figure is $7,952.08. script.md labels it CONTESTED. |
| S10 trend-led, no logos, likeness or endorsement | PASS | Trend: NFL Thanksgiving games, with the 1934 origin as the true link. In the f6r3 frames 330, 498, 1236 and 1272, the players wear leather helmets and plain numbered jerseys (22, 7, 3), with no logos or modern uniforms. The scoreboard reads HOME/VISITORS 16 19 FINAL. The radio man (126, 1488) is a generic fedora and bow-tie bean-head. |
| R14 [C] date-first hook | PASS | It opens "Detroit plays..."; "In 1934" is the second sentence (4.12 s). |
| R15 [C] no doubter | PASS | Doubter at 17.54 s (S3). |
| R16 [C] no escalation | PASS | 3 escalations (S4). |
| R17 [C] no reveal | PASS | Reveal at 72.0 % (S5). |
| R18 [C] "on your wall" / CTA ending | PASS | S6 and E1. |
| R24 [C] too many names/numbers | **FAIL (CRITICAL, [C])** | 1 real name spoken twice and 5 numbers, against limits of once and 4. The builder reports it as a judged exception that needs a new VO; I do not score that as a pass. |
| Owner must-have 1: VO pace 3.4-4.1 w/s (Rick's method) | PASS (marginal) | 186 whisper tokens / speech span 0.00-54.18 s = **3.433 w/s**. Fragile: 3 tokens are split fragments ("-town", ",000", ",000"). Counting whole words, 183/54.18 = 3.38 w/s, under 3.4. |

### Fact table (S9), web-checked Nov 22 2026

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Richards (WJR) bought the Portsmouth Spartans in 1934, moved them to Detroit, and they became the Lions | Confirmed | PFHOF "Thanksgiving and the NFL" (fetched): "a local radio executive, George A. Richards, had purchased the Portsmouth (Ohio) Spartans and moved the team to Detroit". Search results (Hour Detroit, Wikipedia): bought March 1934, franchise formally granted April 1934. |
| 2 | For about $8,000 | **Contested** | Bleacher Report: $7,952.08. Vintage Detroit (Eddie Hayes): a $15,000 franchise fee plus $7,952 to pay off the Spartans' debts. No source settles it. |
| 3 | Baseball town; Lions overshadowed, seats empty | Confirmed | PFHOF: the Lions were "taking a back seat to the baseball Tigers on the sports pages". |
| 4 | Tigers won the 1934 AL pennant | Confirmed | Baseball-Reference / Michigan Daily: clinched Sept 24 1934, 101-53, first pennant since 1909. They lost the World Series 4-3 to St. Louis. |
| 5 | Thanksgiving Day game against the unbeaten champion Bears | Confirmed | PFHOF: Chicago had "11 straight wins", Lions 10-1. The Bears were the 1933 champions. |
| 6 | NBC, 94 stations, first national NFL broadcast | Confirmed | PFHOF: Richards and NBC "set up a 94-station network". History.com and others: the first NFL game broadcast coast to coast. |
| 7 | Sold out, 26,000, University of Detroit Stadium | Confirmed | PFHOF: "The 26,000 tickets ... in the University of Detroit Stadium" sold out two weeks ahead. |
| 8 | Bears won 19-16 | Confirmed | PFHOF: the Bears won 19-16. |
| 9 | Played again the next Thanksgiving | Confirmed | PFHOF: the tradition continued from 1934. |
| 10 | "except for a few war years" | Confirmed, loose wording | PFHOF: "a six-season gap from 1939 to 1944". 1939-41 predate US entry into the war, so "a few war years" is loose but defensible. |

Sources: profootballhof.com/football-history/thanksgiving-and-the-nfl/; vintagedetroit.com/sportswriter-eddie-hayes-recalls-the-detroit-lions-of-the-1930s/; bleacherreport.com/articles/180111; baseball-reference.com/bullpen/1934_Detroit_Tigers; history.com/articles/thanksgiving-football-nfl-lions-bears-tradition; hourdetroit.com/the-way-it-was-articles/the-way-it-was-the-detroit-lions/.

## Other defects noticed

- **P1 (minor, new):** frames 1595-1601. The turkey's top outline is tangent to the gilt frame's bottom moulding lip, overlapping it by 0-3 px in 2K zooms at 1595, 1598 and 1601. It clears the frame from 1604 (about 2 px of wall) and settles at 30-40 px of wall from 1613. The poster artwork itself is untouched, but the near-tangent reads as the turkey touching the frame during "plans".
- **D2 (minor, guidance; guide line 845 / rule 12):** the end comes 1.145 s after the last word starts, against Rick's 0.27-0.89 s. The final 26 f (1626-1651) are a drift of 0.03-0.12 % W per frame. It re-accelerates to 0.118 at 1640 after landing at 0.05 at 1628. It is not a held frame, and no face or FX changes in it.
- **D4 (minor, docs):** script.md S21 still says the push lands on "turkey" (1607). Measured, it lands at about 1624-1628, on "around.".
- **D5 (minor):** the visible render-texture to true-colour darkening of the poster over 1598-1607 (centre RGB 206,187,161 → 149,145,111), during "its"/"turkey". The ramp is smooth.
- **E3 margin (minor, note):** acoustically, "around." begins about 0.03-0.07 s before whisper's 53.82 s. By onset, the end gap is 1.17-1.21 s, right at the 1.2 s limit.
- Note for the visual/shots slice (not scored here): in f6r3 frame 126 (S02), the "ON AIR" sign reads "ON AI": the last letter is hidden behind the dark vertical door edge or pillar, although round 3 claims ON AIR is fully in frame. Check at 2K.

## Result table

| ID | Result | Evidence |
|---|---|---|
| E1 | PASS | In-world gilt frame above the holiday sideboard, 1594-1651; no "on your wall" or CTA |
| E2 | PASS | Quad x 0.168-0.832, y 0.228-0.778; captions >= 30 px above the frame; residual <= 0.044 from 1605 on; turkey tangent to the moulding at 1595-1601 (P1, minor) |
| E3 | PASS | Last word 53.92 s, end 55.067 s, gap 1.145 s (guidance 0.27-0.89 s exceeded by 0.26 s) |
| E4 | PASS | Push decelerates 1.43 → 0.05 % W per frame and lands at 1624-1628, during "around." |
| E5 | PASS | Aspect 0.6678-0.6682 vs 0.6667; r 0.9977-0.9983, MAE 0.042 |
| Readability | PASS | 65.3 % W at the end, crisp letterforms, sharpness 0.49-0.52 |
| Rule 320 | PASS | Last 10 frames: poster 0.590 vs rest 0.569, p98 0.918, ring 0.792 (postprobe agrees) |
| S1 | PASS | The oddity is in the first sentence |
| S2 | FAIL (minor) | No "You see,"; world rule at 12.20 s |
| S3 | PASS | Quoted doubter at 17.54 s |
| S4 | PASS | 3 escalations at 20.12, 26.22 and 34.66 s |
| S5 | PASS | Reveal at 39.62 s = 72.0 % |
| S6 | PASS | Payoff is the last sentence |
| S7 | FAIL (minor) | Richards spoken 2 times |
| S8 | FAIL (minor) | 5 numbers |
| S9 | FAIL (minor) | $8,000 contested; 9 of 10 claims confirmed |
| S10 | PASS | No logos or likeness; leather helmets |
| R14 | PASS | Not date-first |
| R15 | PASS | Doubter present |
| R16 | PASS | 3 escalations |
| R17 | PASS | Reveal present |
| R18 | PASS | No tag or CTA |
| R24 | FAIL (CRITICAL) | 2x name, 5 numbers |
| Owner VO pace | PASS (marginal) | 3.433 w/s (186 tokens / 54.18 s); 3.38 by whole words |

**Count: 24 rows: 19 PASS, 5 FAIL: 1 CRITICAL (R24) and 4 minor (S2, S7, S8, S9).** Other defects, not scored: P1 (new), D2, D4 and D5, all minor.
Round-2 FAILs: rule 320 FIXED, the probe artifact FIXED; S2, S7, S8, S9 and R24 NOT FIXED (known exceptions); D2, D4 and D5 NOT FIXED (minor).
