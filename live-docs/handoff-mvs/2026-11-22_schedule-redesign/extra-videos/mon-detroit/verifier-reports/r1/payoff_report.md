# Detroit round 1: payoff and script verifier (slice 4 of 6)

Video audited: /root/det/out/det_r1c_2k.mp4 (sha256 83bcc086b01e1845...; ffprobe: 1440x2560, 30 fps, 1670 frames, video 55.667 s, audio 55.666 s). Post record /root/det/out/det_r1c_2k.mp4.post.json (byte-identical to the frozen copy). Poster quad: /root/det/frozen_r1/posterquad.json (frames 1595-1670; identical to bridge/). Word times: /root/det/audio3/vo_final.wav.words.json (185 tokens, +0.1 s mix delay applied below). Shop file: "posters/Detroit, United States.png" 4096x6144 (aspect 0.6667); /root/det/poster_2k.png is 1366x2048 and equals the shop file downscaled (Lanczos MAE 0.0).

My own tools (scratchpad, not in the project): pay.py reads every frame 1560-1669 at full 2K, rectifies the poster quad back to file space, and measures pixel similarity, occlusion, sharpness, brightness and caption rows. postprobe_frozen.py is the frozen postprobe.py with its two /root/det/bridge/ paths pointed at /root/det/frozen_r1/. The frozen script reads bridge/shots.json, which has changed for round 2.

## Item table

| ID | Result | Evidence |
|---|---|---|
| E1 poster in-world | PASS | Frames 1590-1669: the poster sits in a gilt frame on the wainscot wall above the holiday sideboard with the turkey, candles and pumpkins (frames 1592-1620 show the sideboard; the turkey stays in the foreground to 1669). The text says nothing like "on your wall" and there is no end card. |
| E2 whole, never cropped, nothing covering it | PASS | Quad bounds over 1595-1669: x 0.168-0.832, rows 0.228-0.778 H (1669). Over 1595-1604 the top stays at rows ≥ 0.259 H and the bottom at ≤ 0.745 H. The gilt frame (0.06 m on a 1.35 m poster, about 60 px) is fully in frame. MICHIGAN is legible in the rectified crop at 1669. Occlusion: after a gain fit, the per-cell (8x8 at 171x256) residual against the file is at most 0.040 over 1595-1669, so nothing crosses the poster. The S21 captions sit above the poster: white text rows 416-499 ("its"/"around.") and 424-518 ("turkey", descender) against the gilt top at about 541 px or lower and the poster top at ≥ 584 px. Frames 1585-1594 (render texture, before the paste) show the poster whole in the contact sheet. |
| E3 end ≤ 1.2 s after the last word starts | **FAIL (CRITICAL, [C])** | "around." starts at 53.70 + 0.1 = 53.80 s (caption frame 1614). The video ends at 55.667 s, so the gap is **1.867 s** (limit 1.2 s; Rick 0.27-0.89 s, guide x / rule 12). As an ending hold, the camera is effectively still from about 1625 (poster edge moves ≤ 0.03 % W/f) to 1669, about 45 f. That is inside the 23-86 f hold range, but the hold does not excuse the end-time limit: it starts 0.37 s after the word ends (54.16 s) and the video then runs on. Fix: end at frame ≤ 1649 (53.80 + 1.2 s = 55.0 s); Rick's value 0.27-0.89 s gives frames 1622-1641. No fade or logo: the last frame's poster luma is stable at 0.579. |
| E4 final move lands on the poster during the last line | PASS | The last line "plans its turkey around." runs 52.92-54.16 s (f1588-1625). The S21 push runs from 1582. The poster's left-edge speed falls from 0.0075 W/f (1595) to 0.005 (1604, "turkey" onset f1604) and 0.0006 (1622), landing about 1620-1625, which is before the last word ends. |
| E5 real shop file at true aspect | PASS (with a defect, see D1) | The pasted artwork comes from poster_2k.png, which equals the shop file (MAE 0.0). Quad aspect at 1669: mean width 939.9 px / height 1408 px = 0.668 against the file's 0.6667 (+0.2 %), with keystone 3.3 % (top 0.642 W, bottom 0.663 W). Pixel similarity, 2K crop rectified and downscaled to 171x256 against the downscaled file: Pearson r (luma) **0.997-0.998** and MAE 0.033-0.036 on every frame 1595-1669. |
| Payoff readability (width, focus) | PASS | Poster width at the end is **65.3 % of frame width** (edges 64.2 / 66.3 %), with height 55.0 % H. Sharpness, Laplacian variance of the rectified crop against the file at the same 683x1024 scale: 0.67-0.73 over 1620-1669 (0.53 at 1595). In focus, with no depth-of-field blur. |
| Rule 320 poster brightness | PASS (thin margin) | Frozen postprobe on det_r1c: poster mean **0.578**, rest 0.562, p98 0.895, ring 0.802, PASS. My own 2K measure, last 10 frames (1660-1669), with a 40 px ring: poster mean 0.580 ≥ rest 0.561, p98 0.900 ≤ 0.95, gilt ring 0.799-0.800 ≤ 0.9. The margin over the rest is only +0.019. |
| S1 first sentence states the oddity | PASS | "Detroit plays football every Thanksgiving because of a stunt that lost." It states the oddity (a losing stunt became a tradition) and does not open on a date or a "did you know". It leads with the place name as the subject, but not as a "In X, 1934" setting. |
| S2 "You see," world rule in 3-8 s | FAIL (minor) | There is no "You see,". The script's world rule, "Problem was, Detroit was a baseball town", starts at 11.78 s, outside 3-8 s. The 3-8 s span holds the purchase setup. The guide's addendum says "You see," is optional (2 of 5), but the world rule still falls outside the window. |
| S3 doubter with one quoted mocking line | PASS | "Football on a holiday? Folks'll stay home and eat!" is tagged [mocking]. It starts at 17.18 s, with quote marks in the captions (frames 515-589). |
| S4 2-3 escalations with time markers | PASS | 1) "So Richards ... booked the champs" (19.68 s); 2) "then called in every favor ... NBC, 94 stations" (26.18 s); 3) "The stadium sold out, 26,000" (34.36 s). Markers: "So", "then". |
| S5 reveal at 50-85 % | PASS | The turn/reveal "And the Lions lost" starts at 39.38 s, **70.7 %** of 55.67 s. "Didn't matter" starts at 43.14 s (77.5 %). Both are inside 50-85 % and inside the newer 70-90 % window. |
| S6 [C] last sentence is the payoff, no tag/CTA | PASS | "So a stunt that lost its very first game became the one game a whole country plans its turkey around." There is no "on your wall", no CTA and no place tag. The captions end at 1633 with "around.". |
| S7 roles not names (a real name at most once) | **FAIL (minor)** | The real person's name is spoken twice: "George Richards" at 5.52 s and "Richards" at 19.74 s. The captions show "Richards" twice (frames 178-191 and 595-605). Fix: "So the radio man did ...". |
| S8 1-4 concrete numbers, digits in captions | **FAIL (minor)** | Five numbers: 1934, 8,000, 94, 26,000, 19-16 (six if 19 and 16 count apart). All are shown as digits in the captions. The limit is 4. |
| S9 facts sourced | FAIL (minor) | 9 of 10 claims confirmed by my web checks (see the fact table below). The price "about $8,000" is contested, and two of the script's source URLs return 404. |
| S10 trend-led, no logos, likeness or endorsement | PASS | Trend: NFL Thanksgiving games on Thu Nov 26 2026 (the brief; the 4th Thursday of Nov 2026 is the 26th). The true link is the 1934 origin. In frames 300, 324, 342, 714, 1266 and 1470 the players wear leather helmets and plain numbered jerseys (7, 22, 3), with no logos. "LIONS" appears as painted text only. The radio man is a generic fedora bean-head (1338, 1470), and the newspaper is a fictional "Motor City Evening Post". The light-blue jerseys echo the team colour (a note, not a logo). |
| R14 not repeated: date-first hook | PASS | The hook opens "Detroit plays football ..."; "In 1934" comes second (3.98 s). |
| R15 not repeated: no doubter | PASS | Doubter line at 17.18 s (S3). |
| R16 not repeated: no escalation | PASS | Three escalations (S4). |
| R17 not repeated: no reveal | PASS | Reveal at 70.7 % (S5). |
| R18 not repeated: "on your wall" / CTA | PASS | S6 and E1. |
| R24 not repeated: too many names/numbers | **FAIL (CRITICAL, [C])** | Better than Dresden (3 names, 9 numbers), but this video has 1 real name spoken twice and 5 numbers, so both S7 and S8, the items R24 is scored on, are over their limits. All R items are [C]. The owner may rule this a near-pass. To fix in the script: drop "Richards" at 19.74 s and drop one number (e.g. "8,000" becomes "pocket change", or drop "94"). |
| Owner must-have 1: VO pace 3.4-4.1 w/s | PASS (marginal) | Rick's method: 185 whisper tokens / speech span 0.00-54.06 s = **3.42 w/s**. Fragile: 6 of the 185 tokens are split fragments ("-town", ",000" twice, "-to", "-coast,", "-16,"). Counted as whole words, 179/54.06 = 3.31, and the script's 183 words give 3.39, both under 3.4. |

### Fact table (S9), checked on the web on Nov 22

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Richards (WJR) bought the Portsmouth Spartans in 1934, moved them to Detroit and named them the Lions | Confirmed | PFHOF "Thanksgiving and the NFL" ("George A. Richards, had purchased the Portsmouth (Ohio) Spartans and moved the team to Detroit"); Detroit Historical Society blog 2015-11-25. |
| 2 | About $8,000 | **Contested** | Detroit Historical Society blog ("$7,952.08") and Fox 2 support it. Wikipedia "George A. Richards" says "approximately $15,000" (cited to the NYT 1940 sale article), and the NY Sun (per search summary) says $15,000 plus $7,952.08 of debt. Safer wording: "a few thousand bucks", or keep it with the DHS source noted. |
| 3 | Detroit a baseball town; poor attendance | Confirmed | PFHOF: "taking a back seat to the baseball Tigers"; DHS: first-season attendance "never exceeded 15,000". |
| 4 | Tigers won the 1934 AL pennant | Confirmed | Baseball-Reference / Michigan Daily: clinched Sept 24 1934, 101-53, lost the World Series to St. Louis. |
| 5 | Bears unbeaten defending champions; Thanksgiving Nov 29 1934 | Confirmed | DHS: "the undefeated and defending World Champion Chicago Bears", finished 13-0; PFHOF: Bears had won 11 straight, Lions 10-1. |
| 6 | NBC, 94 stations, coast to coast, first national NFL broadcast | Confirmed | PFHOF: NBC set up "a 94-station network"; multiple sources call it the first national (network) radio broadcast of an NFL game. |
| 7 | Sellout, 26,000, University of Detroit Stadium | Confirmed | PFHOF: 26,000 tickets "sold out two weeks in advance", University of Detroit Stadium. |
| 8 | Bears won 19-16 | Confirmed | PFHOF and DHS. |
| 9 | Played again the next Thanksgiving | Confirmed | 1935 Lions beat the Bears 14-2 on Thanksgiving (search summary of PFHOF/History.com). |
| 10 | Break in a few war years | Confirmed, loose wording | PFHOF: "a six-season gap from 1939 to 1944". 1939-41 predate US entry to WWII, so "a few war years" is loose but defensible. |

Source links in script.md that are broken: https://detroithistorical.org/node/4771 (404) and https://vault.si.com/vault/1994/11/21/flashback (404). The working DHS page is https://detroithistorical.org/blog/2015-11-25-first-thanksgiving-day-football-game-detroit.

## Other defects noticed

- **D1 (CRITICAL, viewer-visible): the poster's colour jumps on one frame at 1594→1595.** Before 1595 the poster is the Blender-rendered texture, washed out. At 1595 the true-colour paste switches on in a single frame, with no ramp. Fixed poster-centre box (500x700 px at x 470, y 850): mean RGB goes from (204, 177, 145) to (145, 136, 100), saturation 0.369 → 0.587, luma std 0.176 → 0.239. This is on "plans", in the middle of the payoff push. The payoff grade ramps 1595-1606, but truepost() is applied at full strength from the first quad frame. It can be seen side by side in frames 1592-1597. Fix: start the paste at the S21 cut and ramp it, or ramp the paste alpha over 8-12 f, or match the render texture's exposure.
- D2 (minor): during the ending hold (about 1625-1669) nothing changes on screen. No faces are in frame after about 1600, and no FX are present. Guide x / rule 12 says Rick ends "on a held frame with one last face or FX change" (guidance).
- D3 (minor): frames 1587-1594 show the poster at render colours (washed out, p98 about 0.95) for 8 frames before the true colours appear. E5's "true artwork" holds only from 1595.
- D4 (minor, documentation): script.md says the push "lands on 'turkey' (1604)". Measured, the camera is still moving at 0.005 W/f at 1604 and settles about 1620-1625.
- D5 (note): the frozen postprobe.py reads /root/det/bridge/shots.json and posterquad.json. bridge/shots.json now differs from the frozen copy, so re-runs of the unmodified probe use round-2 shot ranges. The poster numbers are unaffected because posterquad.json is identical.
- Not my slice, recorded for completeness: the generic ink sampler on det_r1c reads 15 of 21 shots OUT. COMMON.md says this sampler is not the rule-308 method. Black share max 2.01 %, 0 frames over 3 %.

## Count

24 rows: **18 PASS, 6 FAIL: 2 CRITICAL (E3, R24) and 4 minor (S2, S7, S8, S9).**
Outside the table, defect **D1 (the poster's colour pop at 1594→1595) is CRITICAL** and must be fixed alongside E3.
