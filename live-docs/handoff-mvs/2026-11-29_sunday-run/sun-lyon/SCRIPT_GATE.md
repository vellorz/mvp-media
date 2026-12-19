# SCRIPT GATE: Lyon, the party the storm cancelled (sun-lyon)
Written 2026-11-30 ~02:05Z, BEFORE any VO generation (rule 323). Timeline at 3.75 words/s (rule 325). Draft v1 failed (hook 24 w; said "that evening", which the STORY brief forbids) and was never recorded.
Docs read from disk (330c): RESUME.md last line 2026-11-30 1:50 AM CT (rule 437); guide v1.48 sha256 58e28a44...; gap report sha256 2b7fab57...; RULES_CONSOLIDATED.md (t8s9uf, through 435) sha256 2dbf7ce7...; rules 436 (style matrix) and 437 (one 20-26 dB dip before the twist on dramatic endings) from RESUME/guide.

## Line timeline (v2)
```
   0.0-   5.1s   0.0% [19w] In 1852, Lyon planned a giant party for a new statue of Mary, and then a river ruined it.
   5.1-   8.0s   9.0% [11w] You see, the Saône flooded, and the statue just wasn't ready.
   8.0-  13.9s  14.3% [22w] So the archbishop moved the party to December eighth, and a guy in the market laughed, "December? Have you seen the sky?"
  13.9-  19.7s  24.8% [22w] But the master of ceremonies got everything ready anyway: flares on the statue, fireworks on the hill, marching bands in the streets.
  19.7-  22.9s  35.2% [12w] Then, on the morning of the big day, a storm hit Lyon.
  22.9-  25.1s  41.0% [8w] Rain everywhere. Fireworks soaked. Trumpets full of water.
  25.1-  29.3s  44.8% [16w] So the master of ceremonies did the only thing he could, and cancelled the whole thing.
  29.3-  31.2s  52.4% [7w] But that December night, the sky cleared.
  31.2-  33.9s  55.7% [10w] And without anyone asking, people started lighting up their windows.
  33.9-  36.5s  60.5% [10w] One window, then a street, then the whole hill, glowing.
  36.5-  40.3s  65.2% [14w] They poured into the streets and sang, "Vive Marie!" until late into the night.
  40.3-  42.1s  71.9% [7w] Most cancelled parties are forgotten by Monday.
  42.1-  46.4s  75.2% [16w] Not this one. Lyon did it again the next year, and the next, and the next.
  46.4-  52.3s  82.9% [22w] Today it's the Festival of Lights, four days around December eighth, and families still burn candles in little glasses on their windowsills.
  52.3-  56.0s  93.3% [14w] All because a storm cancelled the party, and the whole city threw it anyway.
total 210 words 56.0 s at 3.75; 60.0 s at 3.5
```

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook: strange concrete act in sentence 1, 9-21 words (173,174,325) | 0-3 s, 9-21 w | 0.0 s, 19 w (a whole city plans a party for a statue, a river ruins it) | PASS |
| 2 | "You see," (173,325) | 3-8 s | 5.1 s | PASS |
| 3 | Doubter, one quoted mocking line (173,323,325) | 8-15 s | sentence 8.0 s, quote "December? Have you seen the sky?" ~12 s | PASS |
| 4 | 2-3 escalations with time markers (173,325) | 15-35 s | E1 "But the master of ceremonies got everything ready" 13.9 s (est 14.9 s at 3.5 w/s), E2 "Then, on the morning of the big day" 19.7 s, E3 "But that December night" 29.3 s | PASS (re-check E1 on audio) |
| 5 | Turn (325) | 70-75 % | "Most cancelled parties are forgotten by Monday. / Not this one." 71.9 % | PASS |
| 6 | Reveal (325) | 70-90 % | "Today it's the Festival of Lights ..." 82.9 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173,177) | last word | "...and the whole city threw it anyway." Payoff scene: Fourvière hill lit by every window at night, poster whole on a candle-lit shop window / easel in the street (178) | PASS |
| 8 | ONE protagonist (role) with a goal + a doubter (175,325) | 1 role | the master of ceremonies; goal: open the party on time; doubter: market man mocking the December sky | PASS |
| 9 | Real names at most once (175,337) | <=1 | Lyon (place), Mary (statue), Saône, Festival of Lights, "Vive Marie!" (crowd cry) once each; Fourvière not named in VO (on a world sign); master of ceremonies and archbishop as roles only | PASS |
| 10 | 1-4 concrete numbers, sourced, none disputed (176,337) | 1-4 | 1852, December eighth (x2, same date), four days = 3 | PASS |
| 11 | Pace (179,324,338) | 3.4-4.1 w/s | real check in VO_PACE.txt | PENDING VO |
| 12 | Length 55-70 s | 55-70 s | 56.0 s at 3.75; ~60 s at 3.5 | PASS |
| 13 | A joke line every 10-15 s (guide g) | | "a river ruined it" 0 s, "Have you seen the sky?" 12 s, "Trumpets full of water" 23 s, "the only thing he could" 25 s, "forgotten by Monday" 40 s, "threw it anyway" 52 s | PASS |
| 14 | Dramatic ending -> rule 437: one 20-26 dB bed dip before the twist, recovering in 1-2 s | turn 40.3 s | dip under "Most cancelled parties ... Not this one." | PLANNED (mix) |
