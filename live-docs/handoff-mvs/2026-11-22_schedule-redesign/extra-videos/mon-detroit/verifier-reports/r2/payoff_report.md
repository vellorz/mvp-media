# Detroit round 2: payoff and script verifier (slice 4 of 6)

Video: /root/det/out/det_r2_2k.mp4. sha256 20a24705795c42bd... matches COMMON.md. ffprobe: 1440x2560, 30 fps, 1647 frames, video 54.900 s, audio 54.900 s.
Word times: /root/det/audio_r2/vo_final.wav.words.json (184 tokens, 0.00-54.00 s). I measured the mix delay myself by cross-correlating vo_final.wav against frozen_r2/audio/mix.wav: **0.102 s**, which confirms the +0.1 s.
Shop file: "posters/Detroit, United States.png" is 4096x6144 (aspect 0.6667, sha256 0d10d152...). /root/det/poster_2k.png (1366x2048) equals the shop file downscaled (Lanczos MAE 0.0).
Post record: identical to the frozen copy (cmp). Poster quad: frozen_r2/posterquad.json covers frames 1593-1647 and is identical to bridge/posterquad.json. shots.json is also identical in bridge/ and frozen_r2/.

My tools are in the scratchpad (not in the project). pay.py decodes every frame from 1560 to 1646 at full 2K. On each frame it rectifies the poster quad back to file space, then measures pixel similarity (Pearson r and MAE at 171x256), occlusion (per-cell residual after a gain fit), sharpness (Laplacian variance at 683x1024 against the file), quad bounds and aspect, rule-320 luma, and white caption rows. A second script re-runs the postprobe rule-320 metric on every frame at 720x1280.

## Round-1 FAILs re-checked

| Round-1 item | Status | New evidence |
|---|---|---|
| E3 end 1.867 s after the last word | **FIXED** | "around." starts at 53.66 + 0.102 = 53.76 s (caption from frame 1612). The video ends at 54.900 s, so the gap is **1.14 s**, inside the 1.2 s limit. |
| D1 one-frame poster colour pop at 1594→1595 | **FIXED** | The paste now ramps in over 1593-1602. In a fixed poster box (500x700 px at x 470, y 850), mean R goes 203, 200, 194, 185, 176, 166, 157, 150, 146, 145. The largest step is 10/255 per frame, against 59 in a single frame on round 1. Saturation rises 0.36 → 0.56 over the same 10 f. |
| S2 world rule outside 3-8 s | NOT FIXED (minor) | "Problem was" starts at 12.08 s. |
| S7 name twice | NOT FIXED (known exception) | "Richards" is spoken at 6.22 s and 20.04 s. Captions at frames 186-199 and 601-610. |
| S8 five numbers | NOT FIXED (known exception) | The captions show 1934, 8,000, 94, 26,000 and 19-16. |
| S9 contested $8,000 | NOT FIXED (known exception); source list partly fixed | The SI Vault link was replaced with Hour Detroit (fetched: the page exists, by Bill Dow, Oct 25 2024, and gives no price). detroithistorical.org/node/4771 is still listed, now with a note to open it in a browser. |
| R24 names/numbers | NOT FIXED (CRITICAL, [C]) | Same counts as S7 and S8. |
| D4 script says the push lands on "turkey" | NOT FIXED (minor, docs) | script.md says it "lands on 'turkey' (1602)". Measured, the poster is still growing 1.05 % W per frame at 1602, and the push settles at 1620-1624 (table below). |
| D2 nothing changes in the ending hold | NOT FIXED (minor, guidance) | See the "other defects" list. |
| D3 render-colour poster before the paste | Partly fixed | The render texture is visible through the dissolve from about 1585, and the paste ramps from 1593. |

## Item table

| ID | Result | Evidence |
|---|---|---|
| E1 poster in-world, never "on your wall" | PASS | Frames 1590-1646 show the poster in a cream-matted frame with a thin gilt edge on the blue and white wainscot wall, above the sideboard. The turkey, pumpkins and candles are on the sideboard, and the turkey stays in the foreground to 1646. The last line is "plans its turkey around." There is no "on your wall", no end card and no CTA. The last caption is "around." (1612-1632). |
| E2 whole poster, never cropped, nothing covering it (S21 1580-1647) | PASS | Quad bounds 1593-1646: x 0.168-0.832 W, y 0.228-0.778 H. At 1646 the frame's outer edge is about 30-40 px further out on every side and still in frame. Crops at 1605 and 1613 show the full top border. A crop at 1646 shows MICHIGAN and the full bottom border, with the frame's bottom at about y 2055 and the turkey's top at about y 2085: a 30 px gap, no overlap. From 1600 on, the per-cell residual after a gain fit stays at most 0.053 every frame, so nothing crosses the poster. (It is higher over 1593-1599 only because of the paste ramp; frames 1593 and 1596 checked by eye, clear.) S21 captions: white rows 418-517 px (16.3-20.2 % H). They sit on the cornice above the frame, whose top is about 610 px at 1605 (crop). Frames 1585-1592 (dissolve and pre-quad): the poster is whole inside the frame, the "plans" caption sits at rows 1883-1976 below the poster bottom (about 1640 px), and the bean-head at the left edge (1590, 1593) ends at about 0.12 W, well left of the frame. |
| E3 [C] end ≤ 1.2 s after the last word starts | PASS | Last word 53.76 s; end 54.900 s; gap **1.14 s**. No fade, logo or card: the poster's mean luma is 0.577-0.578 over 1620-1646. Against Rick's measured range of 0.27-0.89 s (guide line 845, guidance) this is 0.25 s long. Ending hold: the push lands at about 1620-1624 and a slow drift follows to 1646, so a quasi-hold of about 27 f. That is inside the guide's 23-86 f hold range, but it is not a true still and no face or FX changes in it (see D2). |
| E4 final move lands on the poster during the last line | PASS | The last line "plans its turkey around." runs 52.86-54.10 s (frames 1586-1623). Poster width growth per frame: 1.42 % W (1598), 1.05 (1602), 0.45 (1610), 0.17 (1616), 0.072 (1620), minimum 0.052 (1622-1624). It lands during "around." (1612-1623). After that it eases into a drift of up to 0.116 % W per frame (1634), then 0.009 at 1647. |
| E5 real shop file at true aspect | PASS | The paste source is poster_2k.png, which equals the shop file (MAE 0.0). Quad aspect is 0.6678 at 1600-1646, against the file's 0.6667 (+0.17 %). Pixel similarity, rectified 2K crop downscaled to 171x256 against the file: Pearson r (luma) **0.9924-0.9930** and MAE 0.037-0.038 on every frame 1600-1646. The gain fit is 1.04, consistent with paste gain 1.09 and the bay dim. During the ramp (1593-1599), r is 0.909-0.991. |
| Payoff readability | PASS | Poster width at the end is **65.3 % W** (1646; 63.1 % at landing 1620), and its height is 55.0 % H. Sharpness, Laplacian variance against the file at 683x1024, is 0.68-0.73 over 1605-1646. There is no depth-of-field blur, and the DETROIT and MICHIGAN lettering are crisp in the crops. |
| Rule 320 poster brightness ([G]) | **FAIL (minor)** | Frozen postprobe.py on det_r2: poster 0.591, rest 0.573, p98 0.918, ring 0.813, PASS. Its "last 10 frames" with step 6 are 1596, 1602, ..., 1644, which include the paste-ramp frames 1596-1602, where the poster is still the brighter render texture (poster luma 0.69-0.58). With the same masks at 720 on every frame, 1596-1644 averages 0.585 / 0.577. The end is different. Over the **last 10 frames, 1637-1646: poster 0.5777, rest 0.5814**. From 1613 to 1646: 0.5779 against 0.5819. From about 1610 on, the poster is darker than the rest of the frame on every frame. My own 2K measure (inner eroded 8 px, ring 40 px) agrees: 0.5774-0.5782 against 0.5815-0.583. p98 is 0.895-0.901 (≤ 0.95, pass) and the gilt ring is 0.800 (≤ 0.9, pass). The miss is small (-0.004) and a viewer would not see it. But the rule is not met at the end, and the builder's PASS is a probe artifact. Fix: a paste gain of about 1.12, or a bay dim of about 0.85 (p98 has headroom to 0.95), and a probe that averages the true last 10 frames. |
| S1 first sentence states the oddity | PASS | "Detroit plays football every Thanksgiving because of a stunt that lost." It is not date-first and not a "did you know". |
| S2 "You see," world rule in 3-8 s | FAIL (minor) | There is no "You see,". The world rule "Problem was, Detroit was a baseball town" starts at **12.08 s**. |
| S3 doubter, one quoted mocking line | PASS | "“Football on a holiday? Folks'll stay home and eat!”" starts at 17.38 s. The caption cards carry the quote marks (521 “Football ... 586 eat!”). |
| S4 2-3 escalations with time markers | PASS | 1) "So Richards ... he booked the champs" (19.88 s); 2) "then called in every favor ... NBC, 94 radio stations" (26.18 s); 3) "The stadium sold out, 26,000" (34.70 s). |
| S5 reveal at 50-85 % | PASS | "And the Lions lost" starts at **39.52 s = 72.0 %** of 54.90 s. "Didn't matter" starts at 43.22 s = 78.7 %. Both are also inside the newer 70-90 % window. |
| S6 [C] last sentence is the payoff | PASS | "So a stunt that lost its very first game became the one game a whole country plans its turkey around." No tag, CTA or place line. |
| S7 a real name at most once | FAIL (minor) | "George Richards" at 5.88 s and "Richards" at 20.04 s: **2**. |
| S8 1-4 numbers, digits in captions | FAIL (minor) | **5 numbers**: 1934, 8,000, 94, 26,000, 19-16, all shown as digits. |
| S9 facts sourced | FAIL (minor) | 9 of 10 claims confirmed (fact table below). The $8,000 price is contested: a Detroit sportswriter's account (Eddie Hayes) gives a $15,000 franchise fee plus $7,952 of debts, and Wikipedia gives about $15,000. script.md now flags this as CONTESTED. One listed source URL (detroithistorical.org/node/4771) is still noted as refusing automated fetch. |
| S10 trend-led, no logos, likeness or endorsement | PASS | Trend: NFL Thanksgiving games, Thu Nov 26 2026; the true link is the 1934 origin. In f6 frames 330, 342, 498, 1236 and 1272 the players wear leather helmets and plain numbered jerseys (22, 7, 3). There are no logos or modern uniforms. "LIO..." is painted banner text. The radio man (120, 600, 1338, 1488) is a generic fedora and bow-tie bean-head. The scoreboard reads VISITORS / FINAL with no team marks. |
| R14 [C] date-first hook | PASS | It opens "Detroit plays ..."; "In 1934" is the second sentence (3.98 s + 0.1). |
| R15 [C] no doubter | PASS | Doubter line at 17.38 s. |
| R16 [C] no escalation | PASS | 3 escalations (S4). |
| R17 [C] no reveal | PASS | Reveal at 72.0 %. |
| R18 [C] "on your wall" / CTA ending | PASS | S6, E1. |
| R24 [C] too many names/numbers | **FAIL (CRITICAL, [C])** | 1 real name spoken twice and 5 numbers, against limits of once and 4. Better than Dresden (3 names, 9 numbers), but both counts are still over. The builder reports it to the owner as a judged exception that needs a new VO; I do not score that as a pass. |
| Owner must-have 1: VO pace 3.4-4.1 w/s | PASS (marginal) | Rick's method: 184 whisper tokens / speech span 0.00-54.00 s = **3.407 w/s**. Fragile: 6 tokens are split fragments ("-town", ",000," "-to", "-coast,", ",000", "-16"). Counting whole words, 178/54.0 = 3.30, and the script's 183 words give 3.39. Both are under 3.4. |

### Fact table (S9), web-checked Nov 22

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Richards (WJR) bought the Portsmouth Spartans in 1934 and moved them to Detroit as the Lions | Confirmed | PFHOF "Thanksgiving and the NFL" (fetched: "George A. Richards, had purchased the Portsmouth (Ohio) Spartans and moved the team to Detroit"). Hour Detroit (Bill Dow, 2024): "WJR Radio owner G.A. Richards bought the NFL's Portsmouth Spartans". The franchise was formally awarded on Apr 10 1934. |
| 2 | About $8,000 | **Contested** | DHS ($7,952.08) and SI ($8,000) support it. Eddie Hayes's account (vintagedetroit.com) gives a $15,000 franchise fee plus $7,952 of debts, and Wikipedia says about $15,000. |
| 3 | Baseball town, poor attendance | Confirmed | PFHOF: "taking a back seat to the baseball Tigers on the sports pages". |
| 4 | Tigers won the 1934 AL pennant | Confirmed | Baseball-Reference: clinched Sept 24 1934, 101-53; Michigan Daily. They lost the World Series 4-3 to St. Louis. |
| 5 | Unbeaten Bears (champs) on Thanksgiving | Confirmed | PFHOF: Chicago had 11 straight wins (11-0), Lions 10-1. The Bears were the 1933 champions. |
| 6 | NBC, 94 stations, first national NFL broadcast | Confirmed | PFHOF: "set up a 94-station network"; History.com and other search results: the first NFL game broadcast nationally. |
| 7 | Sellout, 26,000, University of Detroit Stadium | Confirmed | PFHOF: "The 26,000 tickets ... in the University of Detroit Stadium ... sold out two weeks in advance". |
| 8 | Bears won 19-16 | Confirmed | PFHOF: "The Bears edged out the Lions 19-16". |
| 9 | Played again the next Thanksgiving | Confirmed | PFHOF: played without interruption apart from the gap (1935 game held). |
| 10 | Break during the war years | Confirmed, loose wording | PFHOF: "a six-season gap from 1939 to 1944". 1939-41 predate US entry into the war, so "a few war years" is loose but defensible. |

## Other defects noticed

- **D-320 probe artifact (minor, tooling):** postprobe.py's `post[-10:]` with STEP 6 averages 1596-1644, including the paste ramp. It reported PASS where the true last frames fail (rule 320 row). It also still reads /root/det/bridge/ paths; they are identical to frozen_r2 today.
- **D2 (minor, guidance; guide rule 12 / line 845):** the ending hold (about 1620-1646) is a slow drift (0.05-0.12 % W per frame, which re-accelerates after the landing at 1624 and peaks at 1634). There is no face or FX change: no faces in frame after about 1595, and frame-to-frame luma change is 0.006-0.02, all explained by the drift. The end is 1.14 s after the last word, outside Rick's 0.27-0.89 s.
- D4 (minor, docs): script.md's S21 row says the push lands on "turkey" (1602). It actually lands at 1620-1624, on "around.".
- D5 (minor): over 1593-1602 the poster visibly shifts from the washed-out render texture (box mean RGB 203,178,148, saturation 0.36) to true colours (145,147,120, saturation 0.56). The ramp is smooth (at most 10/255 per frame), but it is still a 0.33 s colour change during "its"/"turkey".
- Note (text slice, not scored here): the caption "8,000" (265-295) also covers the spoken "bucks", and there is a 13 f caption gap between "NBC:" (ends 879) and "94" (892).

## Count

25 rows: **19 PASS, 6 FAIL: 1 CRITICAL (R24) and 5 minor (rule 320, S2, S7, S8, S9).**
Round-1 CRITICALs: E3 FIXED, D1 FIXED, R24 NOT FIXED (known exception).
