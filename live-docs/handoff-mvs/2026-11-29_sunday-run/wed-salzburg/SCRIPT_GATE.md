# SCRIPT GATE: Salzburg, the song nobody signed (wed-salzburg, posts Wed Dec 9 2026)
Written 2026-12-03 ~18:40Z BEFORE any VO (rules 323, 449-458). Template A (historical hero gamble, rule 451). Narrator: third-person past, role nouns (456).
Docs read from disk: RESUME.md last entry 2026-12-03 5:45 AM CT (PC job chain, AZ); guide v1.54 sha256 d8ed4441...; gap report entry AF sha256 35c3fc43...; rules 449-471 (README_FIRST + RULES_449-471_APPENDED.md); RENDER_SPEC_v1.9; PC_JOB_CHAIN.md.

## Line timeline (v3 final, estimate at 3.65 w/s)
```
   0.0-   5.8s   0.0% [21w] On Christmas Eve, a young priest near Salzburg needed a brand-new song by midnight, and all he had was a poem.
   5.8-   7.7s  10.0% [ 7w] You see, the poem had no tune.
   7.7-  12.9s  13.3% [19w] So he walked two miles to the village schoolteacher and asked for a tune he could play on guitar.
  12.9-  17.0s  22.4% [15w] At church, a choir man laughed, "A guitar? At midnight Mass? Is this a tavern?"
  17.0-  19.5s  29.5% [ 9w] But the schoolteacher wrote the tune that same day.
  19.5-  25.5s  33.8% [22w] Then, at midnight Mass, the priest played the guitar, the two men sang, and the choir repeated the end of every verse.
  25.5-  26.0s  44.3% [ 2w] It worked.
  26.0-  27.7s  45.2% [ 6w] Even the choir man sang along.
  27.7-  31.0s  48.1% [12w] So an organ builder took a copy home to his mountain valley.
  31.0-  36.2s  53.8% [19w] Then two singing families picked it up, and one of them sang it for an emperor and a tsar.
  36.2-  38.4s  62.9% [ 8w] Years later, it crossed the ocean to America.
  38.4-  41.9s  66.7% [13w] Somewhere along the way, the song got famous, and the two men didn't.
  41.9-  44.1s  72.9% [ 8w] But by then, nobody remembered who wrote it.
  44.1-  47.1s  76.7% [11w] People said some famous old master wrote it, maybe even Mozart.
  47.1-  48.5s  81.9% [ 5w] He'd been dead for decades.
  48.5-  51.8s  84.3% [12w] Then, in 1995, someone found a copy in the priest's own handwriting.
  51.8-  54.5s  90.0% [10w] Today, Silent Night is sung in about three hundred languages.
  54.5-  57.5s  94.8% [11w] And it all started with a guitar the choir laughed at.
total 210 w, 18 sentences, 57.5s @3.65; 60.0s@3.5; syl/w 1.34; FK 4.81; micro<=6w 3; max 22
hinge share 0.4444444444444444
```

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Template named (451) | | A: a priest with a poem and no tune, a teacher with a same-day deadline | PASS |
| 2 | Hook: strange concrete act in S1, 9-21 w, no date-first opener (173, 457) | 0-4 s | 21 w: a song needed by midnight, only a poem | PASS |
| 3 | "You see," slot (452) | Slot A 3.7-14.3 % | 9.9 % (5.8 s) | PASS |
| 4 | Doubter, one quoted line 6-12 w (450) | 8-15 s (4-19 accepted) | sentence 12.9 s, quote "A guitar? At midnight Mass? Is this a tavern?" 9 w ~13.6-17.0 s | PASS (re-check on audio; yellow flag if quote start > 15 s) |
| 5 | 2-3 escalations with hinges (173) | 15-44 s | "But the schoolteacher" 17 s, "Then, at midnight Mass" 19.5 s, "So an organ builder" 28 s, "Then two singing families" 31 s | PASS |
| 6 | Turn (325, Template A 64-87 %) | | "Somewhere along the way, the song got famous, and the two men didn't." 67 % / "But by then, nobody remembered who wrote it." 73 % | PASS |
| 7 | Reveal (325) | 70-90 % | 1995 handwriting 84 %, "Today, Silent Night ... three hundred languages" 90 % | PASS (edge; check on audio) |
| 8 | Ending: payoff on last word, no CTA, <= 1.2 s tail (177, 458) | | deadpan twist "...a guitar the choir laughed at." Poster = MVP BRAND INSERTION inside payoff scene (178/471 Q4), never "on your wall" | PASS |
| 9 | One protagonist role with a goal (175) | | the young priest; goal: a new song for midnight Mass tonight | PASS |
| 10 | Proper names (175/455) | each once | Salzburg, Mozart, Silent Night, America (no Mohr/Gruber/Oberndorf in VO; names on in-world signs only) | PASS as in Lyon precedent (each name once) |
| 11 | Spoken numbers 1-4 (176, 455) | | two miles, 1995, three hundred (+ "two men" a count) | PASS |
| 12 | Sentence shape (455) | 13-18 sent, median 11-16 w, 2+ micro <= 6 w, none > 32, never 3x 20+ in a row | 18 sentences, 3 micro, max 22, no 3-run | PASS |
| 13 | Diction (455) | syl/w <= 1.32, FK 3.5-6.0, hinges >= 25 % | FK 4.81, hinges 44 %, syl/w 1.34 (rough counter, names inflate) | YELLOW: within counter error; no jargon |
| 14 | Pace (453) | 3.35-4.08 raw, target 3.55-3.75, no gap > 600 ms | VO_PACE.txt | PENDING VO |
| 15 | Length 55-70 s | | 57.5 s @3.65, 60.0 s @3.5 | PASS |
| 16 | Joke every 10-15 s | | "all he had was a poem" 0 s, tavern 13 s, "Even the choir man sang along" 27 s, "the two men didn't" 39 s, "dead for decades" 48 s, button 55 s | PASS |
| 17 | Dramatic ending -> 437 dip 20-26 dB before the twist | turn ~39 s | dip under "...and the two men didn't. / But by then" | PLANNED (mix) |
