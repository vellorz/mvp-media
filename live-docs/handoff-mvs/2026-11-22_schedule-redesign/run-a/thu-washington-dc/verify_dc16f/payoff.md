# dc16f verifier: PAYOFF / STORY / POSTER

Video /root/dc/out/dc16f/dc16f_2k.mp4, sha256 913154c5...ce88 (matches COMMON); 1440x2560, 2087 frames, video 69.5667 s, audio 69.566 s.
Method: every frame 1880-2086 decoded at full 2K and measured with the same script as the dc16 round (so dc16 and dc16f are like-for-like); posterquad.json in frozen_dc16f is byte-identical to frozen_dc16; the poster was un-warped per frame and compared with the shop file 0443_washington-dc.png (600x900, 4 px inset). VO delay by cross-correlation of the mp4 audio with vo_trim.wav: 0.102 s at 2 s, 30 s and 60 s (norm 0.95-0.98). Word times from /root/dc/vo/vo_trim.wav.words.json (+0.102 s). Code read: frozen_dc16f/post_dc.py vcap (lines 81-97, new dc16b lift), call order line 213 `vcap(finish(apply(raw,P)))`, line 218 vcap after the payoff blend.
Scratch evidence: /tmp/claude-0/-home-user/877f8fa9-7000-5716-b5f5-ac1a726c6b02/scratchpad/p16f/ (res.json, ink.py, unw*.png, full*.png, rail_cmp.png = dc16 top / dc16f bottom rail at 2086, lampz.png = dc16 left / dc16f right, beats.jpg, cap.jpg = 2040 and 2062).

## Story (rules 173-179)
| Beat | Evidence (video time = take + 0.102 s) |
|---|---|
| Hook, sentence 1 from t=0 | "One woman wrote to five presidents about one meal, and four of them did not do a thing" starts 0.10 s (f3); frame 0 shows the editor writing at her desk, caption "One" (beats.jpg) |
| "You see," world rule (3-8 s) | 5.42 s (f163) |
| Doubter, one quoted mocking line (8-15 s) | "Oh no, it's the turkey lady again." from 14.06 s (f422), on the clerk close-up S05 (frames 420/450 in beats.jpg) |
| One person with a goal | the editor (plum dress, bun) in S01, S06-S10, S13-S14; goal pinned as "ONE DAY OF THANKS" (S08) |
| Escalations with time markers | "year after year" 27.76 s (39.9 %); "Then a new president" 33.02 s (47.5 %); "Nope" x3, "Still nope", war split 39.80 s (57.2 %); "for 17 years" + calendar 1846 to 1863 (S15) |
| Turn | "Then, that fall" 50.42 s = 72.5 % (f1513, S16 street) |
| Reveal (70-90 %) | "this time, he said yes" with "yes" at 56.08 s = 80.6 % (f1682, S18 stamp); mechanism "You see, a land at war" 57.72 s = 83.0 % |
| Payoff on the last word | "writing." 68.46 s (f2054) = 98.4 %; camera lands on the poster on that frame |
| No CTA / no "on your wall" | captions end with "would / not / stop / writing." (2022-2070); no end card, no tag line |
| Numbers | five, four, 17, fifth (1-4 concrete numbers) |

## Poster ending
- In-world: framed shop poster on the S21 dining-room wall above a sideboard with an oil lamp, reached by tracking from the family table (1974) past the framed letter (beats.jpg 1974, 2034, 2052).
- Whole poster: quad fully in frame 2031-2086 (56 f, 1.87 s); at 2086 x 304-1138, y 433-1687, width 831 px = 58 % W. Cream border, "WASHINGTON, D.C." title and "U S A" bottom text visible (full2086s.jpg, cap.jpg). Largest 40x40 block difference 10.4-12.8, so nothing covers the print. The whole file is projected; no crop and no zoom.
- Captions "not" (2040) and "writing." (2062) sit below the frame moulding, clear of the poster (cap.jpg).
- Landing: quad-centre speed 1.03 % W/f at 2048, 0.48 at 2052, 0.16 at 2054 and under 0.1 from 2056. The poster is settled from 2054 for 33 f (1.10 s). Identical to dc16.
- End: 69.567 s, which is 1.107 s after the "writing" onset (68.46 s); limit 1.2 s (rule 178). The last word ends at 68.78 s.
- Colour vs the shop file (2031-2086), dc16f with dc16 in brackets:
  - mean |RGB| 4.47-6.10 (4.47-6.12)
  - bias R -1.2..-3.35, G -1.76..-3.79, B -1.16..-2.74; at 2086 (-1.72, -2.15, -1.62) [(-1.69, -2.13, -1.57)]
  - dE76 3.44-4.50, p95 11.5-14.1
  - greyscale SSIM 0.912-0.930
  - correlation 0.990-0.993
  - 0.00 % clipped
  - The source poster_2k.png is 0.73 mean |RGB| from the shop file.
- Sharpness: Laplacian ratio 0.38-0.64; 0.49 at 2086 (same as dc16; the ideal-paste ceiling measured last round is 0.50-0.51).
- Ending brightness:
  - p98 is 0.869-0.909 over 2030-2086, with 0 of 57 frames under 0.86.
  - Mean luma is 0.511-0.589 over 1974-2086.
  - The largest frame step is 0.0075.
  - Near-black is at most 0.48 %.
  - There is no flash and no fade.
- Last frame 2086: the framed poster is centred, the lamp is at lower left, there is no caption (the last caption ends at 2070), mean 0.528 and p98 0.869.

## Last-frame violet ink (claim: 0.81 % -> 0.39 %)
I measured with my own definitions on both builds at 2086 (hue 250-300 deg):

| Measure | dc16 | dc16f |
|---|---|---|
| S > 0.24 (my dc16 metric) | 0.507 % | 0.456 % |
| S > 0.46 (the new cap) | 0.485 % | 0.321 % |
| S > 0.50 (rule 308 limit) | 0.468 % | **0.159 %** |
| violet & G < 20 | 0.252 % | 0.013 % |
| median violet dark pixel | (40,20,47), S 0.59 | (40,23,45), S 0.48 |

- Over 2054-2086 the share is 0.42-0.53 % (dc16 0.48-0.64 %).
- Rail cores at 2086:
  - x600: (41,24,44), hue 291, S 0.45
  - x900: (39,23,48), hue 278, S 0.52
  - x1400: (36,23,42), hue 281, S 0.45
  - In dc16 they were S 0.58-0.62.
- **I cannot reproduce the exact 0.81 -> 0.39 figures.** The builder's metric is not recorded in post.log or post.json. The direction is confirmed: the violet share over the S 0.46 cap fell by 34 %, and over S 0.5 by 66 %.
- The hue did not move (about 280 deg, the same as Rick's plum sample (46,28,54) at 281 deg). Only the saturation was capped.
- To the eye, the wainscot lines still read dark indigo-violet against the brown wood, only slightly duller than dc16 (rail_cmp.png).
- The fix is a post key applied after grade and finish (line 213). Rule 341 [C] requires an unlit plum line material at render time, with any post key computed on the RAW frame.

## dc16 FAILs re-checked
| dc16 row | dc16 result | dc16f evidence | Status |
|---|---|---|---|
| P11 poster brightest at end (rule 320 [G]) | FAIL minor | poster 0.451 vs rest 0.559 (last 10 f, 2077-2086); the paste is still k=1.0 | **NOT fixed** |
| P12 frame unobstructed / lamp | FAIL minor | lamp chimney and globe still over the frame's bottom-left corner at 2040, 2062 and 2086 (lampz.png, cap.jpg); the globe has no ink outline and is flat, faceted white | **NOT fixed** |
| V1 no violet ink in last shots | FAIL CRITICAL | see above: saturation mostly inside rule 308 now (median S 0.48, 2 of 3 rail cores at or under 0.5), residual 0.159 % at S > 0.5, hue unchanged, still reads indigo, no render-time fix (rule 341) | **IMPROVED, NOT fixed** |
| OM3 ink not violet | FAIL CRITICAL | same as V1 | **IMPROVED, NOT fixed** |

## Other observations
1. Rule 308 sampler, darkest 2 % of S21 frames (ink.py), dc16f:
   - median (51,23,27) at 2086, hue about 276-330, S 0.54-0.65;
   - 62-88 % of these pixels are over S 0.5, against 72-94 % in dc16;
   - only 0-16 % are inside the 308 box.

   This is mostly maroon or plum ink, which the owner allows, plus dark wood. Rule 308's S ≤ 0.5 still fails broadly in S21. Minor here; it belongs to the visual slice.
2. p98 margin at the end is still only 0.009 over the 0.86 floor (2070-2086).
3. The S21 grade satk is 2.4, the solver grid maximum (post.json). Note only.
4. No regressions found in the payoff. The S21 poster numbers match dc16 within 0.05; the S20 to S21 dissolve is 1974-1980 (7 f); and the mix is -14.0 LUFS integrated, LRA 2.7 LU, with the bed's last 3 s +3.6 dB over its first 10 s.

## Table
| ID | Result | Evidence |
|---|---|---|
| S1 Hook in line 1 from t=0 | PASS | "One woman wrote to five presidents..." 0.10 s, f3 |
| S2 "You see" world rule 3-8 s | PASS | 5.42 s |
| S3 Doubter 8-15 s, one quoted line | PASS | "Oh no, it's the turkey lady again." 14.06 s, f422, clerk S05 |
| S4 One person with a goal | PASS | the editor throughout; "ONE DAY OF THANKS" (S08) |
| S5 Escalations | PASS | 39.9 % / 47.5 % / Nope x4 / 57.2 % war / 17 years |
| S6 Turn | PASS | "Then, that fall" 72.5 % |
| S7 Reveal 70-90 % | PASS | "yes" 80.6 %, "You see, a land at war" 83.0 % |
| S8 Payoff on last word, on the poster | PASS | "writing." f2054 = camera landing frame (0.16 % W/f) |
| P1 Poster inside payoff scene, never "on your wall" | PASS | framed on the S21 room wall; no CTA or end card |
| P2 Whole poster incl. border + bottom text | PASS | in frame 2031-2086 (56 f); title, border, "U S A" visible; block max 12.8 |
| P3 No crop or zoom | PASS | full file; 831 px = 58 % W |
| P4 Colour fidelity vs shop file | PASS | bias (-1.72,-2.15,-1.62) at 2086; dE 3.44-4.50; SSIM 0.912-0.930; corr 0.990-0.993; 0 % clip |
| P5 Sharp | PASS | ratio 0.49 at 2086 vs ceiling 0.50-0.51 |
| P6 Held long enough | PASS | settled 2054-2086 = 33 f (1.10 s) |
| P7 Ends ≤ 1.2 s after last word onset | PASS | 1.107 s |
| P9 Ending p98 ≥ 0.86 | PASS | 0.869-0.909, 0/57 under |
| P10 No flash / black | PASS | max step 0.0075; near-black ≤ 0.48 % |
| P11 Poster brightest (320 [G]) | FAIL (minor) | 0.451 vs 0.559; not fixed |
| P12 Frame unobstructed / lamp look | FAIL (minor) | lamp over the frame's bottom-left corner 2031-2086; globe unoutlined; not fixed |
| L1 Last frames clean | PASS (with V1) | 2077-2086: poster centred, no caption, no artefact; the only defect is the indigo rail ink (V1) |
| V1 Last-frame violet ink cut 0.81→0.39 % | **FAIL (CRITICAL)** | Exact figures not reproduced. Mine: S>0.46 0.485→0.321 %, S>0.5 0.468→0.159 %, all-sat 0.507→0.456 %. Hue unchanged (about 280 deg); one rail core at S 0.52; reads indigo (rail_cmp.png); post key on the graded frame, not render-time (rule 341 [C]) |
| OM3 Ink not violet | **FAIL (CRITICAL)** | same as V1 |
| OM1/OM2 (slice) | PASS (partial) | dissolve 7 f; end still 5 f; -14.0 LUFS; bed +3.6 dB into the payoff |

Count: 23 rows, 19 PASS, 4 FAIL (2 CRITICAL: V1 and OM3, the same defect; 2 minor: P11 and P12).
dc16 FAILs: P11 not fixed, P12 not fixed, V1 and OM3 improved but not fixed.

VERDICT: FAIL
Criticals: V1/OM3. The S21 wainscot and rail ink is still violet in hue (about 280 deg) and reads indigo. Saturation was capped in post only, the residual at S > 0.5 is 0.16 % of the last frame, and rule 341 asks for a render-time plum line material.
Minors: P11 (poster darker than the room, 0.451 vs 0.559); P12 (lamp overlaps the frame corner, globe unoutlined); rule-308 saturation in S21 maroon ink (visual slice); thin p98 margin (0.009).
