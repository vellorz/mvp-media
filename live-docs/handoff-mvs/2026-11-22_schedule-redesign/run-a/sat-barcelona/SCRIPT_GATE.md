# SCRIPT GATE: Barcelona, the club that started as a newspaper ad (sat-barcelona)
Written 2026-11-24T04:37Z, BEFORE any VO generation (rule 323). Timeline at 3.75 words/s (rule 325); runtime estimate = VO 57.3 s + 0.6 s tail = 57.9 s.
Documents read from disk first (rule 330c): RESUME.md last line 2026-11-23 10:50 PM CT; guide v1.34 sha256 a399538a155cc2e7...; gap report (entry Z.2) sha256 682e53ae5a8e9ad8...; RULES_CONSOLIDATED.md (through 379 + 367c, 336b) sha256 2ca823ba7586132b... (mvp-media idjjf0 b18e384). All match RESUME.

## Line timeline
```
  0.0-  5.6s   0.0% of runtime [21w] A young Swiss guy wanted a football game so bad, he put an ad in the paper asking strangers to play.
  5.6-  9.9s   9.7% of runtime [16w] You see, he'd just moved to Barcelona, with no team and no one to play with.
  9.9- 13.6s  17.0% of runtime [14w] And the guys at the gym laughed, "Who joins a team from an ad?"
 13.6- 16.5s  23.5% of runtime [11w] The paper even spelled his name wrong. Kans Kamper. Close enough.
 16.5- 21.1s  28.5% of runtime [17w] But he asked anyone who loved the game to come by the paper's office late at night.
 21.1- 25.9s  36.4% of runtime [18w] And they came. A Swiss pal, two English brothers, a German, and a whole pack of local guys.
 25.9- 32.0s  44.6% of runtime [23w] Then one night that fall, twelve of them met in a gym in the same building as the paper, and made a club.
 32.0- 36.8s  55.2% of runtime [18w] They had no field, so nine days later they played their first game on an old bike track.
 36.8- 40.8s  63.5% of runtime [15w] Against a team of Englishmen who lived in town. And they lost, one to nothing.
 40.8- 42.7s  70.4% of runtime [7w] Most folks would have quit right there.
 42.7- 45.9s  73.6% of runtime [12w] Not them. They kept on playing, week after week, year after year.
 45.9- 49.3s  79.2% of runtime [13w] Then the crowds came, and they had to build bigger and bigger stadiums.
 49.3- 53.3s  85.2% of runtime [15w] You see, that little club from a newspaper ad is FC Barcelona. Yes, that one.
 53.3- 57.3s  92.1% of runtime [15w] And it all kicked off because one lonely guy put an ad in the paper.
total 215 words 57.33 s; runtime est 57.93
quote starts 11.73 s
```
Drafts v1 (hook 22 words, quote at 14.9 s) and v2 (turn at 69.4 %) failed this gate and were rewritten; neither was recorded.

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook: strange concrete act in sentence 1 from t=0, 9-21 words (173, 174, 325) | 0-3 s start, 9-21 w | 0.0 s, 21 words ("...put an ad in the paper asking strangers to play") | PASS |
| 2 | "You see," world rule (173, 325) | 3-8 s | 5.6 s | PASS |
| 3 | Doubter, one quoted mocking line (173, 323, 325) | 8-15 s | sentence 9.9 s, quote "Who joins a team from an ad?" 11.7 s | PASS |
| 4 | 2-3 escalations with time markers (173, 325) | 15-35 s | E1 "late at night" / "And they came" 16.5-21.1 s; E2 "Then one night that fall, twelve..." 25.9 s; E3 "nine days later ... first game" 32.0 s | PASS (3) |
| 5 | Turn (325) | 70-75 % | "Most folks would have quit right there. / Not them." 40.8 s = 70.4 % | PASS |
| 6 | Reveal (325) | 70-90 % | "that little club from a newspaper ad is FC Barcelona" 49.3 s = 85.2 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173, 177) | last word | "...one lonely guy put an ad in the paper." Payoff scene: a Rambla newsstand where the poster hangs whole (178) | PASS |
| 8 | ONE protagonist (a role) with a goal + a doubter (175, 325) | 1 role | "a young Swiss guy"; goal: a football game / a team; doubter: the gym guys | PASS |
| 9 | Real names at most once (175, 337) | <=1 each | "Kans Kamper" (the misprint, once); club name "FC Barcelona" once; city named as a place | PASS |
| 10 | 1-4 concrete numbers, each with 2 sources, none disputed (176, 337) | 1-4 | two (English brothers), twelve (founders), nine (days to first game), one to nothing = 4 | PASS |
| 11 | Pace (179, 324, 338) | 3.4-4.1 w/s | 215 words; real check in VO_PACE.txt | PENDING VO |
| 12 | Length 55-70 s (brief) | 55-70 s | 57.9 s at 3.75 (about 61 s at 3.55) | PASS |
| 13 | A joke line every 10-15 s (guide g) | | gym laugh 12 s, "Close enough." 16 s, "a whole pack of local guys" 24 s, "old bike track" 35 s, "lost, one to nothing" 40 s, "Not them." 43 s, "Yes, that one." 52 s | PASS |

Dramatized line: "Who joins a team from an ad?" is a comic dramatization (no historical quote). "Close enough." and "lonely" are narrator voice [INFERRED tone]. Every factual claim is sourced in script.md.
All rows PASS: recording allowed.

---
# GATE v2 (appended 2026-11-24T04:43Z), BEFORE the second recording
Why: take B of v3 (flow Aj3oTC3DZVVvxxCPxHVG, generation sbqEwAl1nnQ0cybH8GSz) passed pace (raw 3.30, trimmed 3.50 w/s, no gap over 0.8 s) but its REAL turn landed at 42.28 s = 67.9 % of runtime (rule 325 re-check on recorded audio: FAIL). Cause: Drew slows down in the last third (19.1 s for the 62 words after the turn, 3.24 w/s, against 3.6 w/s before it), so the 3.75 w/s estimate puts the turn too late. Fix: cut 10 words after the turn, add one joke word before it; no window widened. v3 takes A and B are withdrawn (not used).
```
  0.0-  5.6s   0.0% of runtime [21w] A young Swiss guy wanted a football game so bad, he put an ad in the paper asking strangers to play.
  5.6-  9.9s  10.1% of runtime [16w] You see, he'd just moved to Barcelona, with no team and no one to play with.
  9.9- 13.6s  17.8% of runtime [14w] And the guys at the gym laughed, "Who joins a team from an ad?"
 13.6- 16.5s  24.5% of runtime [11w] The paper even spelled his name wrong. Kans Kamper. Close enough.
 16.5- 21.1s  29.8% of runtime [17w] But he asked anyone who loved the game to come by the paper's office late at night.
 21.1- 25.9s  37.9% of runtime [18w] And they came. A Swiss pal, two English brothers, a German, and a whole pack of local guys.
 25.9- 32.0s  46.6% of runtime [23w] Then one night that fall, twelve of them met in a gym in the same building as the paper, and made a club.
 32.0- 36.8s  57.6% of runtime [18w] They had no field, so nine days later they played their first game on an old bike track.
 36.8- 41.1s  66.3% of runtime [16w] Against a team of Englishmen who lived in town. And they lost, one to nothing. Ouch.
 41.1- 42.9s  73.9% of runtime [7w] Most folks would have quit right there.
 42.9- 45.3s  77.3% of runtime [9w] Not them. They kept on playing, week after week.
 45.3- 47.7s  81.6% of runtime [9w] Then the crowds came, so they built bigger stadiums.
 47.7- 51.5s  86.0% of runtime [14w] You see, that little club from the ad is FC Barcelona. Yes, that one.
 51.5- 54.9s  92.7% of runtime [13w] And it all kicked off with one lonely guy's ad in the paper.
total 206 words 54.93 s; runtime est 55.53
```
Projection on take B's measured pace: turn 42.6 s of 59.4 s = 71.8 %.
| # | Row | Estimate | Result |
|---|---|---|---|
| 1 | Hook 0-3 s, 9-21 w | 0.0 s, 21 w | PASS |
| 2 | "You see," 3-8 s | 5.6 s | PASS |
| 3 | Doubter quote 8-15 s | 11.7 s | PASS |
| 4 | Escalations 15-35 s | 16.5, 25.9, 32.0 s | PASS |
| 5 | Turn 70-75 % | 41.1 s = 73.9 % (projected real 71.8 %) | PASS |
| 6 | Reveal 70-90 % | 47.7 s = 86.0 % | PASS |
| 7 | Payoff on last word | "...one lonely guy's ad in the paper." | PASS |
| 8-10 | One protagonist + doubter; names once; numbers two, twelve, nine, one-to-nothing (4) | unchanged | PASS |
| 12 | Length 55-70 s | 55.5 s estimate; about 59 s on Drew's measured pace | PASS |
All rows PASS: second recording allowed.
