# SCRIPT GATE: Washington DC Thanksgiving (thu-washington-dc)
Written 2026-11-22T18:20Z, BEFORE any VO generation (rule 323). Timeline estimate at 3.75 words/s (rule 325); runtime estimate = VO 58.7 s + 0.6 s tail = 59.3 s.

## Line timeline (start-end s, % of words, word count)
```
  0.0-  4.5s    0% [17w] A magazine editor wrote to five presidents about one dinner, and four of them did absolutely nothing.
  4.5-  8.8s    8% [16w] You see, back then every state picked its own Thanksgiving day, and some just skipped it.
  8.8- 13.9s   15% [19w] So her letters kept piling up in Washington, until an aide would groan, "Oh no, the turkey lady again."
 13.9- 19.7s   24% [22w] And she wasn't some nobody. She ran the most popular women's magazine in America, and she wrote Mary Had a Little Lamb.
 19.7- 24.5s   34% [18w] Every single letter asked for the same thing: one Thanksgiving, on the same day, for the whole country.
 24.5- 28.5s   42% [15w] So year after year, her magazine printed editorial after editorial after editorial, begging for it.
 28.5- 32.5s   49% [15w] Then a new president moved in. Nothing. Then another. Nothing. Another. Nothing. Another. Still nothing.
 32.5- 37.6s   55% [19w] Then the country split in half and went to war, and nobody in Washington had any time for turkey.
 37.6- 42.4s   64% [18w] Most people would have quit right there. Not her. She just kept on writing. Seventeen years of letters.
 42.4- 46.7s   72% [16w] Then, that fall, after the bloodiest battle of the war, she wrote to a fifth president.
 46.7- 49.6s   80% [11w] And this time, he said yes in less than a week.
 49.6- 53.9s   85% [16w] You see, a country tearing itself apart needed one day when everybody sat at one table.
 53.9- 58.7s   92% [18w] So every November, the whole country eats on the same Thursday, because one editor refused to stop writing.
total 220 words 58.666666666666664 s
```

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook = strange act in sentence 1, from t=0 (173, 174); 9-21 words; no date/place-first, no "did you know" | 0-3 s start, 9-21 w | starts 0.0 s, 17 words ("A magazine editor wrote to five presidents about one dinner...") | PASS |
| 2 | "You see," world rule (173, 325) | 3-8 s | 4.5 s | PASS |
| 3 | Doubter, one quoted mocking line (173, 323, 325) | 8-15 s | sentence 8.8 s, quote "Oh no, the turkey lady again." at ~12.4 s | PASS |
| 4 | 2-3 escalations with time markers (173, 325) | 15-35 s | E1 "So year after year" 24.5 s; E2 "Then a new president moved in" 28.5 s; E3 "Then the country ... went to war" 32.5 s | PASS (3) |
| 5 | Turn (325) | 70-75 % | "Then, that fall" 42.4 s = 71.5 % of 59.3 s | PASS |
| 6 | Reveal (325; 70-90 % wins over 173's 50-85 %) | 70-90 % | "he said yes" 46.7 s = 78.8 %; mechanism "You see, a country tearing itself apart" 49.6 s = 83.6 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173, 177) | last word | "...because one editor refused to stop writing." Poster inside the payoff scene (178) | PASS |
| 8 | ONE protagonist (a role) with a goal + a doubter (175, 323, 325) | 1 role | "a magazine editor"; goal: one national Thanksgiving day; doubter: a Washington aide | PASS |
| 9 | Roles not names; real name at most once (175) | <=1 | 0 personal names in VO (song title "Mary Had a Little Lamb" is a title) | PASS |
| 10 | 1-4 concrete numbers (176) | 1-4 | five (presidents; "fifth" is the same count), four, seventeen = 3 | PASS |
| 11 | Pace target (179) | 3.4-4.1 w/s | 220 words; designed at 3.75; real check in VO_PACE.txt | PENDING VO |
| 12 | Length 55-70 s (brief) | 55-70 s | 58.7 s at 3.75 w/s (about 62 s at 3.55) | PASS |
| 13 | One joke line every 10-15 s (guide g) | | turkey lady 12 s, Mary's Lamb 19 s, editorial x3 27 s, "Another. Nothing." 30 s, "time for turkey" 37 s, "Not her." 40 s | PASS |

Dramatized line: the aide's "Oh no, the turkey lady again." is a comic dramatization (no historical quote), framed as habitual ("would groan"); every other claim is sourced in script.md.
All rows PASS: recording allowed.

---
# GATE v2 (appended 2026-11-22T18:31Z), BEFORE the next VO take
Why: v1 VO takes A, B, C read at 2.73-2.86 words/s (tags made no difference). Coordinator (18:30Z): no uniform speed-up (owner rejected atempo Nov 13); rewrite with short words, re-gate, record one take. The v1 stretched file is withdrawn and NOT used.
Method: Drew's measured rate on take B after pause tightening was 351 syllables / 73.16 s = 4.80 syllables/s. Words/s = syllables/s / syllables per word, so the rewrite cuts syllables per word from 1.60 to 1.27 (expected about 3.8 words/s).
```
script_final.txt 220 words 351 syl 1.595 syl/word
script_v8.txt 237 words 300 syl 1.266 syl/word
  0.0-  4.8s    0% [18w] One woman wrote to five presidents about one meal, and four of them did not do a thing.
  4.8-  9.3s    8% [17w] You see, back then each state set its own day for Thanksgiving, and some just had none.
  9.3- 14.7s   15% [20w] So her mail kept piling up in Washington, till a clerk would groan, "Oh no, it's the turkey lady again."
 14.7- 20.5s   23% [22w] And she was no nobody. She ran the top women's magazine in the land, and she wrote Mary Had a Little Lamb.
 20.5- 25.1s   32% [17w] Each time she asked for one thing: the same day, for the whole land to give thanks.
 25.1- 30.4s   40% [20w] So year after year, she put it in print, and she wrote it, and wrote it, and wrote it again.
 30.4- 35.7s   48% [20w] Then a new president moved in. Nope. Then the next. Nope. And the next. Nope. And the next. Still nope.
 35.7- 41.1s   57% [20w] Then the whole land split in two and went to war, and no one in Washington had time for pie.
 41.1- 45.6s   65% [17w] Most folks would have quit right there. Not her. She just kept on writing, for seventeen years.
 45.6- 50.1s   72% [17w] Then, that fall, right after the bloodiest battle of the war, she wrote to a fifth president.
 50.1- 53.1s   79% [11w] And this time, he said yes in less than a week.
 53.1- 58.4s   84% [20w] You see, a land at war with itself needed one day when it all sat down at one big table.
 58.4- 63.2s   92% [18w] So now the whole country eats on the same Thursday, all because one woman would not stop writing.
total 237 words 63.2 s
```
| # | Check (rule) | Window | Estimate (3.75 w/s; runtime 63.2 + 0.6 = 63.8 s) | Result |
|---|---|---|---|---|
| 1 | Hook, sentence 1, 9-21 words (173, 174) | 0-3 s | 0.0 s, 18 words ("One woman wrote to five presidents about one meal...") | PASS |
| 2 | "You see," world rule | 3-8 s | 4.8 s | PASS |
| 3 | Quoted doubter | 8-15 s | sentence 9.3 s; quote "Oh no, it's the turkey lady again." about 12.8 s | PASS |
| 4 | 2-3 escalations with time markers | 15-35 s | "So year after year" 25.1 s; "Then a new president moved in" 30.4 s (2 inside). War beat "Then the whole land split" 35.7 s is the stakes beat (coordinator 18:30Z: two inside the window is fine) | PASS |
| 5 | Turn | 70-75 % | "Then, that fall" 45.6 s = 71.5 % | PASS |
| 6 | Reveal | 70-90 % | "he said yes" 50.1 s = 78.5 %; "You see, a land at war" 53.1 s = 83.2 % | PASS |
| 7 | Payoff on last word, no CTA | last word | "...one woman would not stop writing." | PASS |
| 8 | One protagonist with a goal + doubter | | the woman (magazine editor); goal one national day; doubter a Washington clerk | PASS |
| 9 | Real names at most once (175) | <=1 | 0 | PASS |
| 10 | 1-4 numbers (176) | 1-4 | five/fifth, four, seventeen = 3 | PASS |
| 11 | Length 55-70 s | | 63.2 s at 3.75 | PASS |
Dramatized line: the clerk's "Oh no, it's the turkey lady again." (comic, habitual "would groan"). New wording checked against the same sources: "the top women's magazine in the land" = most widely circulated (Britannica, Wikipedia); "put it in print" = her editorials (womenshistory.org, NPS); "Nope" x4 = Taylor, Fillmore, Pierce, Buchanan did not act (Wikipedia, Samford); "the bloodiest battle of the war" = Gettysburg (NPS); "less than a week" = Sept 28 letter to Oct 3 proclamation (NPS).
All rows PASS: one new take allowed.
