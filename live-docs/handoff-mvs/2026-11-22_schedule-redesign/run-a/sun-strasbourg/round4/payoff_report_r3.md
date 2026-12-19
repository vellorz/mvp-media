# Slice 5: poster payoff scene and story/script. Strasbourg sb_r3 (round 3)

Verifier: independent, slice 5 of 5. All inputs were read only. I streamed the full video /root/sb/out/sb_r3_2k.mp4 and kept frames 1900-2036 at 2K. ffprobe: 1440x2560, 30 fps, 2037 frames, format, video and audio all 67.900 s.

Inputs I used:
- frozen_sb3/posterquad_sb.json (cmp identical to /root/sb/bridge/posterquad_sb.json, the copy post_sb.py reads)
- post_sb.py: l.140-158 and 193-215, `CAPUP` l.146, `truepost`
- scene_sb.py: l.323-361 and 614-618
- sb_r3_q1..q4.mp4.post.json (captions are identical in all four)
- vo_final.words.json (+0.1 s)
- vo_final.wav, and the video's audio by cross-correlation (VO offset +0.102 s at 10, 40 and 62 s)
- bed.wav
- the shop poster file (pixel-identical to tex/poster.png: max abs diff 0, 1024x1536; the md5 differs only by container)
- script.md (unchanged since r2: Nov 24 21:55)
- FINDINGS.md "Still open after r2"

Facts: I re-fetched fr.wikipedia "Marché de Noël de Strasbourg" and ran a web search on the 1605 chronicle and Sélestat 1521.

## Item table

| ID | Result | Evidence |
|---|---|---|
| E1 the poster is an in-world object | PASS | **Scene:** scene_sb.py l.347-361 puts the `poster` plane (0.80x1.20 m) on chalet `E_pch` at PCH. It has a cream `poster_frame` box and its own area light `E_posterL`. **Frames:** 2K frames 1926, 1944, 1956, 1964, 1990, 2007 and 2036 show it hung on the chalet's plank wall. Above it are the red roof band and a string of bulbs. Below it, two red mugs stand on each side of the counter. The visitor stands in front and points at it (f1956, f1964). It is never shown as a wall print or a mock-up. |
| E2 whole poster visible, never cropped, nothing covering it (1920-2036) | **FAIL (CRITICAL, new regression from the r2b caption fix)** | **The caption covers the poster at the start of S22.** The r2b fix raised the S21 cards with `CAPUP=[...,((1888,1928),0.50)]`, which puts the baseline at 1280 px, and that window runs into S22. The S22 dissolve is 1920-1928 (DL 8). The poster quad there spans rows 1024-1433 and x 584-857, so the raised card lands right on the poster's "STRASBOURG" title and sky. **Measured:** the shop file has 0 pixels at or above 245 in every channel. Inside the projected quad there are 5,703-5,705 such caption-white pixels at f1920-1925 ("on.") and 10,423-10,522 at f1926-1928 ("All because"), against 0 on every frame from 1929 to 2036. The quad-vs-file correlation drops to 0.65-0.70 at f1926-1928, against 0.960 at f1929. **Visible:** sheet 1920/1924/1926/1928/1929/1932 shows "All because" across the poster title at f1926 and f1928. The poster is clearly visible under it from about f1923 (S22 weight 0.58 at f1924, 0.87 at f1926). **Caption jump:** "All because" (card 1926-1939) then jumps from 50 % H to 71.7 % H mid-card at f1929. **Otherwise clean:** <br>- *Crop:* the quad stays inside the frame on every frame, art x 415-1025 and y 701-1609. With the frame box it is x 370-1071 and y 655-1654. <br>- *Border:* the white border ring between the art and the frame box has a 10th-percentile luminance of 194-229 on every 4th frame from 1928 to 2036, so it is unoccluded on all four sides. <br>- *Mug (r2 issue):* the r2 mug overlap is **fixed**. The centre mug was removed (scene l.331 builds mugs k=0,1,3,4 only), and the mugs sit beside and below the frame (f1944-2036 sheets). <br>- *Captions from f1929:* they sit at baseline 1835, about 100 px below the frame box's lowest edge (1654). <br>- *Snow:* none falls on the poster (`xex` band). |
| E3 video ends ≤ 1.2 s after the last word starts | PASS (narrow) | ffprobe gives 67.900 s (ENDV 2036). In words.json, "Nicholas." is zero-length at 66.9, so I took the onset from the VO envelope in mix time. The /t/ closure is at 66.66-66.70 (−30.8 to −33.3 dB), and "Ni" rises at 66.72 (−26.0, then −19.9 at 66.74 and −16.4 at 66.76). Tail = 67.90 − 66.72 = **1.18 s**. |
| E4 the final move lands on the poster on the last line | PASS | Poster art width as % of frame width: 18.5 (1920), 24.5 (1954), 34.3 (1975), 39.8 (1989, 95 % of the final 41.9), 39.9 (1990), 41.3 (2007), 41.9 (2036). The maximum corner speed is 7.35 px/f at f1973-1974. It then eases to 1.95 at 1990, 0.77 at 2007 and 0.20 at 2036: it lands by 1990 and still drifts, with no freeze. The "Nicholas." caption runs 2001-2018. The "Ni" onset is 66.72 s = f2002. The poster is centred (x 420-1021, centre 720.5) and landed. |
| E5 real shop file at true aspect | PASS | **Aspect:** the file is 1024x1536 = 0.6667, and the scene plane is 0.80/1.20 = 0.667. The on-screen quad (top width / left height) is 0.669-0.674 over 1920-2036, the < 1.1 % perspective of a slightly low camera, not a stretch. **Similarity:** I warped the 2K quad back to the file and downscaled both to 64x96. Before the paste (f1929-1953, render only), the correlation is 0.959-0.963 and the MAD 21.8-25.8/255. After the f1954 paste (`truepost`, k=0.96), the correlation is 0.9968-0.9980 and the MAD 7.2-7.5/255. Caveat: the near-perfect figure comes from the post paste. |
| Payoff readability | PASS | The art is 39.9 % of frame width at f1990, 41.3 % at 2007 and 41.9 % at 2036 (about 600 px of 1440). With the white frame it is about 48.6 % (370-1071). "STRASBOURG" and "FRANCE" are legible at f1990, 2002, 2007, 2020, 2030 and 2036 (sheet). |
| Payoff frame-edge distraction (PC flag: vendor head at the right edge) | Right: PASS. Left: **FAIL (minor, not fixed since r2)** | **Right:** there is no vendor in the scene (scene l.616 builds only `S22_tA`). The right 300 px crops at f1966, 1974, 1980, 2007 and 2036 show plank wall, counter and whole mugs only, with no head, hat or face sliver. The PC flag does not apply to this video. **Left:** visitor tourA leaves through the left edge during the push. Her face is cut in half at f1966, her beret and ear show at f1974, and a dark body sliver remains at f1980. It is clear by about f1982, before the landing. This happens under "tried / to fire" while the eye should go to the poster. |
| Hook in sentence 1, from t=0 | PASS | "One" at 0.10 s (f3). "One preacher got so mad at Saint Nicholas that he tried to take his job away" gives the protagonist, the conflict and the stakes in the first 4 s. |
| "You see," world rule at 3-8 s | PASS | "You see," at 4.34 s, then "back then kids got their toys on Saint Nicholas Day, at a big fair" (to about 8.2 s). |
| Doubter's quoted line at 8-15 s | PASS | "Then who brings the toys? You?" at 11.82 s (word 45, f355). |
| Escalations at 15-35 s | PASS | "He preached" 15.60 → "whole town heard" 17.42 → "in one sermon" 18.84 → "did not laugh" 25.44 → "the saint is out" 27.68 → "called it off" 30.62 → "No saint" 31.44 → "Done." 33.02 s. |
| Turn at 70-75 % | PASS (margin 0.9 pt) | "But then the town did something nobody saw coming" at 48.14 s = 70.9 % of 67.90 s (72.2 % of the last-word onset). |
| Reveal at 70-90 % | PASS | "They brought fir trees" 51.02 s (75.1 %); "one of the first" 55.94 s (82.4 %); "oldest Christmas market" 61.12 s (90.0 %, at the edge). |
| Payoff on the last word | PASS | "All because one preacher tried to fire Saint Nicholas" runs 64.22-67.28 s. "Fire" calls back "take his job away". "Nicholas" lands on the landed poster (E4). |
| One protagonist with a goal | PASS | The preacher wants Saint Nicholas out (0.10 s). It is resolved at "The preacher had won" (46.82 s). The kids, the council and the town react to him. |
| F1 Klausemärik, gifts on St Nicholas Day before 1570 | PASS | fr.wiki (re-fetched): the "Klausemärik" was held "quelques jours avant" Saint-Nicolas. |
| F2 Flinner's 1570 sermon | PASS (secondary sources only) | fr.wiki: Flinner, in the cathedral then used for Protestant worship, "s'éleva en chaire contre l'usage de remettre des cadeaux aux enfants" and gave the role to the Christ Child. script.md notes that no primary text exists. |
| F3 council decision of 4 Dec 1570 | PASS | fr.wiki: the Conseil des XXI "décida le 4 décembre 1570 de supprimer la Saint-Nicolas". "Two days before Saint Nicholas Day" is right. The "They did not laugh. They said, fine" paraphrase is labelled in row 3. |
| F3b "moved the whole fair to just before Christmas" | **FAIL (minor, not fixed; builder accepted)** | fr.wiki: "autoriser les commerçants à tenir leur marché trois jours avant cette date". "Cette date" is ambiguous and reads most naturally as the suppressed Saint-Nicolas. No cited source states a 1570 move to just before Christmas. The VO (38.26 s) is unchanged, and row 3 still says "Verified". The later Christmas timing of the Christkindelsmärik is real, so this is an implied compression, not a false claim. |
| F4 dolls and sweets | PASS | fr.wiki: "marchands de poupées et d'autres jouets", "pain d'épices et de sucreries", plus candle makers. |
| F5 gifts on Christmas Eve from the Christ Child | PASS | fr.wiki: the gift-giving "pour se faire la veille de Noël". The Christ Child replaced Saint Nicholas. |
| F6 dramatised line labelled | PASS | script.md fact row 6: "Then who brings the toys? You?" / "none: comic dramatization" / "DRAMATIZED, labelled". |
| F7 1604/1605 chronicle (paper roses, apples, wafers, sugar) | PASS | Search: the anonymous *Memorabilia quaedam Argentoratensia observata* (about 1605) gives "roses cut out of many-coloured paper, apples, wafers, gold foil, sweets" (another translation: "gilt, sugar"). Sources: bcpahistory.org and the Mary Evans "First authenticated Christmas tree, Strasbourg" print. The VO's "paper roses, apples and sugar" matches. |
| F8 "one of the first written records"; Sélestat 1521 | PASS | Sélestat 1521 (selestat-haut-koenigsbourg.com, christmas.alsace) records payment for guarding firs: a mention, not a decorated-tree description. The hedge "one of the first written records of a decorated Christmas tree" holds. "The first" is not used. |
| F9 France's oldest Christmas market, 450 years | PASS | fr.wiki: "depuis 1570", "a été longtemps le seul en France", "l'un des plus anciens". 2026 − 1570 = 456, which fits "four hundred fifty years on". "Oldest in Europe" is not claimed. |
| Overclaim by implication: tree beat | **FAIL (minor, not fixed; builder accepted)** | The VO runs "The preacher had won. But then the town did something nobody saw coming. They brought fir trees indoors" (46.82-52.7 s), straight on from 1570. The record is about 1605, 35 years later, and firs are mentioned before 1570 (Sélestat 1521). Neither the VO nor the S18/S19 picture carries a hedge. |
| Religious content accurate and respectful | PASS | It is accurate per F2-F5: a Lutheran preacher in the then-Protestant cathedral, the saint's day suppressed, the Christ Child as gift-bringer. The tone is playful and mocks neither faith; the preacher is comic but not demeaned. No Christ Child figure is shown: the S15 samples in f6r3 (1314-1386) show kids, gifts and a starlit window. |
| M1 owner: scene time | PASS (partial, my slice; pace at the floor) | **Pace:** 230 script words ("450" counts as 3) over 0.10-67.28 s = 3.42 w/s. The 228 ASR tokens give 3.39, just under 3.4, so the result depends on the counting method. **Shots** (22 shots, boundaries at dissolve midpoints and hard cuts): under 2 s 22.7 % (10-53), over 4 s 22.7 % (20-47), median 3.10 s (1.93-3.97). **Dissolves:** 5-8 f (DL cycle; S22 8). **S22 camera:** the quad moves on every frame 1921-2036 (minimum 0.10 px/f, 0.20 at 2036). I did not measure still runs over the whole video. |
| M2 owner: music | FAIL (minor, method-dependent; the audio verifier rules) | **Passes:** the final audio measures −14.0 LUFS, LRA 2.8 LU and true peak −2.0 dBFS. The bed is louder into the payoff: bed.wav RMS 0-6 s vs 60-67 s is +1.8 dB. **Fails:** the bed level std over 22 non-overlapping 3 s windows is **2.06 dB** (range 7.8 dB), under the 2.3 floor. **Not measured:** the bed-under-VO gap (the stems have different sample rates; left to the audio slice). |
| M3 owner: sets and bodies | PASS (partial, S22 only) | Ink near the visitor, as the median of the darkest 3 %: f1948 (51,25,25) and f1960 (46,24,18). Both are maroon, not black and not violet. The visitor has mitten hands and curved arms (f1956, f1964). Bodies and outline direction belong to other slices. |

## r2 FAILs and r1 criticals in my slice: fixed or not
- r2 E2, mug over the poster's bottom border f1924-1989: **fixed.** The centre mug is gone, the border is unoccluded on every frame, and the mugs sit clear beside the frame. A new E2 fault was introduced by the r2b caption raise (see above).
- r2 left-edge half face (visitor), f1966-1980: **not fixed.** It is unchanged (f1966, 1974, 1980).
- r2 F3b "just before Christmas": **not fixed** (accepted by the builder).
- r2 tree-beat compression: **not fixed** (accepted by the builder).
- r2 M2 bed std 2.07: **not fixed**, now 2.06 dB by my method.
- r1 criticals in my slice, all still fixed:
  - E3 tail: now 1.18 s.
  - Vendor head at the right edge: there is no vendor, and the right edge is clean.
  - Late "Nicholas." caption: now 2001 against the f2002 onset.
  - Paste cutting objects / snow: the paste starts at f1954 and nothing crosses the quad.
  - F7 citations: corrected.

## Other defects (frame numbers)
- **S21→S22 f1920-1928, caption over the poster:** the raised "on." and "All because" cards sit over the poster title. Then "All because" jumps from 50 % to 71.7 % H at f1929, mid-card. Suggested fix: end the second `CAPUP` window at 1919, and either hold "on." to f1919 or let it drop to the base line at the cut start. Check that S21's tree area is still clear at 1888-1919.
- **S22 f1964-1982, left edge:** the visitor's half face, then her beret, leave the frame during the push.
- **S22, the shot list's tilt_talk is missing:** only the visitor's point (from 1946) plays, and she has left the frame by about 1982. The landed hold 1982-2036 is the poster alone. That is acceptable for a payoff, but it has no character beat on "Nicholas".
- **f1974, mugs merge:** two left counter mugs overlap and read as one double mug briefly while passing (minor, cosmetic).

## Summary table

| ID | Result |
|---|---|
| E1 in-world poster | PASS |
| E2 whole, uncropped, uncovered | **FAIL (CRITICAL)**: raised caption over the poster f1920-1928 (5.7-10.5 k caption pixels in the quad, poster visible from about f1923), plus a caption jump at f1929; mug overlap fixed; border and crop clean 1929-2036 |
| E3 tail ≤ 1.2 s | PASS (1.18 s) |
| E4 landing by about 1990 / "Nicholas" f2002 | PASS |
| E5 real file, true aspect | PASS (aspect 0.669-0.674 vs 0.667; correlation 0.960 render-only, 0.998 after the paste) |
| Readability | PASS (39.9-41.9 % of width) |
| Edge distraction | Right PASS (no vendor) / Left FAIL (minor), visitor half face f1964-1982 |
| Hook | PASS |
| "You see" 3-8 s | PASS (4.34 s) |
| Doubter 8-15 s | PASS (11.82 s) |
| Escalations 15-35 s | PASS |
| Turn 70-75 % | PASS (70.9 %) |
| Reveal 70-90 % | PASS (75.1-90.0 %) |
| Payoff on the last word | PASS |
| One protagonist | PASS |
| F1 | PASS |
| F2 | PASS (secondary) |
| F3 | PASS |
| F3b "just before Christmas" | FAIL (minor) |
| F4 | PASS |
| F5 | PASS |
| F6 dramatised label | PASS |
| F7 | PASS |
| F8 | PASS |
| F9 | PASS |
| Tree-beat compression | FAIL (minor) |
| Religious content | PASS |
| M1 scene time | PASS (partial; pace 3.42 w/s, 3.39 by ASR tokens) |
| M2 music | FAIL (minor, method-dependent; bed std 2.06 dB) |
| M3 sets/bodies | PASS (partial) |

Count: 30 rows, 25 PASS and 5 FAIL. **1 CRITICAL** (E2, caption over the poster f1920-1928, a new regression from the r2b CAPUP change) and **4 minor** (left-edge visitor f1964-1982, F3b, tree-beat compression, M2 bed std).
