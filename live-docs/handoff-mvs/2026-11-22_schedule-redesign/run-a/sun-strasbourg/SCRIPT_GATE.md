# SCRIPT GATE: Strasbourg, the preacher who fired Saint Nicholas (sun-strasbourg)
Written 2026-11-24T05:05Z, BEFORE any VO generation (rule 323). Rulebook read: RULES_CONSOLIDATED.md sha256 2ca823ba (rules through 379, idjjf0 b18e384). Timeline at 3.75 words/s (rule 325) and checked again at Drew's measured 3.45 words/s (DC take D after pause trim).
Short words on purpose (1.22 syllables/word by heuristic; DC learned Drew v4 needs about 1.27 or fewer to reach 3.4+ words/s).

## Line timeline (start-end s, % of words, word count)
```
   0.0-   4.3s    0% [16w] One preacher got so mad at Saint Nicholas that he tried to take his job away.
   4.3-   8.5s    7% [16w] You see, back then kids got their toys on Saint Nicholas Day, at a big fair.
   8.5-  13.6s   14% [19w] So when he said the saint had to go, the kids just stared: "Then who brings the toys? You?"
  13.6-  18.1s   22% [17w] And he was no small voice. He preached in the big cathedral, so the whole town heard.
  18.1-  22.9s   29% [18w] So in one sermon he said it flat out: gifts come from the Christ Child, not a saint.
  22.9-  27.5s   37% [17w] Then the town council heard him. They did not laugh. They said, fine, the saint is out.
  27.5-  31.7s   44% [16w] Two days before Saint Nicholas Day, they called it off. No saint. No saint's day. Done.
  31.7-  36.0s   51% [16w] But the toy sellers still had stalls of dolls and gingerbread, and kids still wanted toys.
  36.0-  40.5s   58% [17w] So the council moved the fair to just before Christmas, and the gifts moved to Christmas Eve.
  40.5-  44.5s   65% [15w] Now the gifts came from a new helper: the Christ Child. The preacher had won.
  44.5-  46.9s   72% [9w] But then the town did something nobody saw coming.
  46.9-  50.7s   76% [14w] They dragged fir trees indoors, and hung paper roses, apples and sugar on them.
  50.7-  54.4s   82% [14w] You see, it's one of the first written records of a decorated Christmas tree.
  54.4-  58.1s   88% [14w] And that fair? Still here. France's oldest Christmas market, four hundred fifty years on.
  58.1-  62.1s   94% [15w] Millions of people come each year, all because one preacher tried to fire Saint Nicholas.
total 233 words 62.1s runtime 62.7s syl/word 1.22
At 3.45 w/s: runtime 68.1 s, turn 71.0 %, reveal 80.8 %, quote ~12.8 s, escalations 19.7 / 24.9 / 29.9 s
```

## Gate rows
| # | Check (rule) | Window | Estimate (3.75 w/s; at 3.45 w/s) | Result |
|---|---|---|---|---|
| 1 | Hook = strange act in sentence 1, from t=0, 9-21 words; no date/place-first, no "did you know" (173, 174) | 0-3 s start | 0.0 s, 16 words: "One preacher got so mad at Saint Nicholas that he tried to take his job away." | PASS |
| 2 | "You see," world rule (173, 325) | 3-8 s | 4.3 s (4.6 s) | PASS |
| 3 | Doubter, one quoted mocking line (173, 323, 325) | 8-15 s | sentence 8.5 s; quote "Then who brings the toys? You?" ~11.7 s (12.8 s) | PASS |
| 4 | 2-3 escalations with time markers (173, 325) | 15-35 s | E1 "So in one sermon" 18.1 s (19.7); E2 "Then the town council" 22.9 s (24.9); E3 "Two days before Saint Nicholas Day" 27.5 s (29.9) | PASS (3) |
| 5 | Turn (325) | 70-75 % of runtime | "But then the town did something nobody saw coming." 71.0 % at both rates | PASS |
| 6 | Reveal (325: 70-90 %) | 70-90 % | trees 74.8 %; mechanism "You see, it's one of the first written records" 80.8 %; market "still here" 86.7 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173, 177) | last word | "...one preacher tried to fire Saint Nicholas." Poster inside the payoff scene (a market chalet at the cathedral, rule 178) | PASS |
| 8 | ONE protagonist (a role) with a goal + a doubter (175, 323, 325) | 1 role | "one preacher"; goal: gifts from the Christ Child, not Saint Nicholas; doubter: the town's kids ("Then who brings the toys? You?") | PASS |
| 9 | Roles not names; real name at most once (175) | <=1 | 0 personal names (Saint Nicholas / the Christ Child are the figures in the story, not people's names) | PASS |
| 10 | 1-4 concrete numbers (176) | 1-4 | two (days), four hundred fifty (years) = 2 | PASS |
| 11 | Pace target (179) | 3.4-4.1 w/s | 233 words; real check in VO_PACE.txt | PENDING VO |
| 12 | Length 55-70 s (brief) | 55-70 s | 62.7 s at 3.75; 68.1 s at 3.45 | PASS |
| 13 | One joke line every 10-15 s (guide g) | | "You?" 12 s, "They did not laugh" 24 s, "No saint's day. Done." 30 s, "kids still wanted toys" 34 s, "The preacher had won" 43 s, "Still here." 55 s, "fire Saint Nicholas" end | PASS |
| 14 | Contested "first" said plainly (brief) | | "ONE OF the first written records of a decorated Christmas tree" (Sélestat 1521 is an older tree mention, not a decorated-tree description; see script.md) | PASS |

Dramatized line: the kids' "Then who brings the toys? You?" is a comic dramatization (no historical quote). "They did not laugh. They said, fine, the saint is out." paraphrases the council's decision of 4 Dec 1570, not a quote. Every claim is sourced in script.md.
All rows PASS: recording allowed (one take at a time).

---
# GATE v2 (appended 2026-11-24T05:45Z), BEFORE take C
Why: take B passed pace (3.418 w/s) but the turn landed at 68.2 % of runtime (window 70-75 %): with [talking fast] re-stated, the last third read faster than the 3.75 w/s plan, so the uniform-rate estimate ran about 2.8 points high. Fix per rule 325 (move or cut lines, never widen): 9 words cut after the turn ("on them", "dragged...hung" -> "brought...with", "Millions of people come each year,"), 5 flowing words added before it ("him", "just", "whole", "brand", "little"). The uniform estimate now targets 74.4 % so the real take should land near 71-72 %.
```
   0.0-   4.3s    0% [16w] One preacher got so mad at Saint Nicholas that he tried to take his job away.
   4.3-   8.5s    7% [16w] You see, back then kids got their toys on Saint Nicholas Day, at a big fair.
   8.5-  13.6s   14% [19w] So when he said the saint had to go, the kids just stared: "Then who brings the toys? You?"
  13.6-  18.4s   22% [18w] And he was no small voice. He preached in the big cathedral, so the whole town heard him.
  18.4-  23.2s   30% [18w] So in one sermon he said it flat out: gifts come from the Christ Child, not a saint.
  23.2-  27.7s   38% [17w] Then the town council heard him. They did not laugh. They said, fine, the saint is out.
  27.7-  32.3s   45% [17w] Two days before Saint Nicholas Day, they just called it off. No saint. No saint's day. Done.
  32.3-  36.5s   53% [16w] But the toy sellers still had stalls of dolls and gingerbread, and kids still wanted toys.
  36.5-  41.3s   60% [18w] So the council moved the whole fair to just before Christmas, and the gifts moved to Christmas Eve.
  41.3-  45.9s   68% [17w] Now the gifts came from a brand new helper: the little Christ Child. The preacher had won.
  45.9-  48.3s   75% [9w] But then the town did something nobody saw coming.
  48.3-  51.2s   79% [11w] They brought fir trees indoors, with paper roses, apples and sugar.
  51.2-  54.9s   84% [14w] You see, it's one of the first written records of a decorated Christmas tree.
  54.9-  58.7s   90% [14w] And that fair? Still here. France's oldest Christmas market, four hundred fifty years on.
  58.7-  61.1s   96% [9w] All because one preacher tried to fire Saint Nicholas.
total 229 words 61.1s runtime 61.7s syl/word 1.23
```
| # | Check | Window | Estimate (3.75; real-take correction -2.8 pts) | Result |
|---|---|---|---|---|
| 1 | Hook, 9-21 words | 0-3 s | unchanged, 16 words | PASS |
| 2 | "You see," | 3-8 s | 4.3 s | PASS |
| 3 | Quoted doubter | 8-15 s | ~11.7 s | PASS |
| 4 | 2-3 escalations | 15-35 s | 18.4 / 23.2 / 27.7 s | PASS |
| 5 | Turn | 70-75 % | 74.4 % uniform, ~71.6 % expected | PASS |
| 6 | Reveal | 70-90 % | trees ~77 %, "You see, it's one of the first" 83 % | PASS |
| 7 | Payoff on last word | | "All because one preacher tried to fire Saint Nicholas." | PASS |
| 8-9 | One protagonist + doubter; no names | | unchanged | PASS |
| 10 | 1-4 numbers | | two (days), four hundred fifty (years) = 2 ("Millions" cut) | PASS |
| 12 | Length 55-70 s | | 61.7 s at 3.75, 67.6 s at 3.42 | PASS |
New wording checked against the same sources: "brought fir trees indoors, with paper roses, apples and sugar" = Perry p. 32 / Christianity Today (fir trees set up in rooms, hung with paper roses, apples, wafers, sweets).
All rows PASS: one new take (C) allowed.

---
# GATE v3 (appended 2026-11-24T05:58Z), BEFORE take D
Why: take C put the turn at 71.4 % (PASS) but read 3.383 w/s (FAIL); see VO_PACE_takeB_takeC_FAIL.txt. Changes: "big cathedral" -> "big church" (Strasbourg cathedral was the town's main church, Protestant in 1570: fr.wikipedia), "the little Christ Child" -> "the Christ Child", and the last two sentences merged ("And that fair is still here, France's oldest Christmas market, four hundred fifty years on, all because one preacher tried to fire Saint Nicholas.") so two sentence pauses after the turn go.
```
   0.0-   4.3s    0% [16w] One preacher got so mad at Saint Nicholas that he tried to take his job away.
   4.3-   8.5s    7% [16w] You see, back then kids got their toys on Saint Nicholas Day, at a big fair.
   8.5-  13.6s   14% [19w] So when he said the saint had to go, the kids just stared: "Then who brings the toys? You?"
  13.6-  18.4s   22% [18w] And he was no small voice. He preached in the big church, so the whole town heard him.
  18.4-  23.2s   30% [18w] So in one sermon he said it flat out: gifts come from the Christ Child, not a saint.
  23.2-  27.7s   38% [17w] Then the town council heard him. They did not laugh. They said, fine, the saint is out.
  27.7-  32.3s   45% [17w] Two days before Saint Nicholas Day, they just called it off. No saint. No saint's day. Done.
  32.3-  36.5s   53% [16w] But the toy sellers still had stalls of dolls and gingerbread, and kids still wanted toys.
  36.5-  41.3s   60% [18w] So the council moved the whole fair to just before Christmas, and the gifts moved to Christmas Eve.
  41.3-  45.6s   68% [16w] Now the gifts came from a brand new helper: the Christ Child. The preacher had won.
  45.6-  48.0s   75% [9w] But then the town did something nobody saw coming.
  48.0-  50.9s   79% [11w] They brought fir trees indoors, with paper roses, apples and sugar.
  50.9-  54.7s   83% [14w] You see, it's one of the first written records of a decorated Christmas tree.
  54.7-  61.1s   90% [24w] And that fair is still here, France's oldest Christmas market, four hundred fifty years on, all because one preacher tried to fire Saint Nicholas.
total 229 words 61.1s runtime 61.7s syl/word 1.21
```
Rows 1-4, 8-10, 12 unchanged from GATE v2 (PASS). Turn expected ~71.9 % (take C 48.76 s minus ~0.25 s over ~67.45 s runtime); reveal "You see, it's one of the first" ~82 %; payoff still on "...fire Saint Nicholas." (row 7 PASS). Numbers: two, four hundred fifty = 2 (PASS).
All rows PASS: one new take (D) allowed.

---
# GATE v4 (appended 2026-11-24T06:08Z), BEFORE take E
Why: take D read 3.397 w/s (FAIL by 0.003); turn 71.4 % PASS. Two small changes before the turn: "dolls and gingerbread" -> "dolls and sweets" (fr.wikipedia: pain d'épices et sucreries = gingerbread and sweets, still true), and "heard him. They did not laugh." -> "heard him, and they did not laugh." (one sentence pause fewer).
```
   0.0-   4.3s    0% [16w] One preacher got so mad at Saint Nicholas that he tried to take his job away.
   4.3-   8.5s    7% [16w] You see, back then kids got their toys on Saint Nicholas Day, at a big fair.
   8.5-  13.6s   14% [19w] So when he said the saint had to go, the kids just stared: "Then who brings the toys? You?"
  13.6-  18.4s   22% [18w] And he was no small voice. He preached in the big church, so the whole town heard him.
  18.4-  23.2s   30% [18w] So in one sermon he said it flat out: gifts come from the Christ Child, not a saint.
  23.2-  28.0s   38% [18w] Then the town council heard him, and they did not laugh. They said, fine, the saint is out.
  28.0-  32.5s   46% [17w] Two days before Saint Nicholas Day, they just called it off. No saint. No saint's day. Done.
  32.5-  36.8s   53% [16w] But the toy sellers still had stalls of dolls and sweets, and kids still wanted toys.
  36.8-  41.6s   60% [18w] So the council moved the whole fair to just before Christmas, and the gifts moved to Christmas Eve.
  41.6-  45.9s   68% [16w] Now the gifts came from a brand new helper: the Christ Child. The preacher had won.
  45.9-  48.3s   75% [9w] But then the town did something nobody saw coming.
  48.3-  51.2s   79% [11w] They brought fir trees indoors, with paper roses, apples and sugar.
  51.2-  54.9s   83% [14w] You see, it's one of the first written records of a decorated Christmas tree.
  54.9-  61.3s   90% [24w] And that fair is still here, France's oldest Christmas market, four hundred fifty years on, all because one preacher tried to fire Saint Nicholas.
total 230 words 61.3s runtime 61.9s syl/word 1.20
```
All other rows unchanged from GATE v3 (PASS). Expected: about 0.4 s shorter before the turn, turn ~71 %, pace ~3.42.
All rows PASS: one new take (E) allowed.
