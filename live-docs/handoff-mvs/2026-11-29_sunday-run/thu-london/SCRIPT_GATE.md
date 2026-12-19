# SCRIPT GATE: London, the thank-you tree (thu-london)
Written 2026-11-29T18:45Z, BEFORE any VO generation (rule 323). Timeline at 3.75 words/s (rule 325). Drafts v1-v4 failed (turn 65.9-71.8 %, hook 22 w) and were never recorded.
Docs read from disk (rule 330c): RESUME.md last line 2026-11-29 3:31 AM CT (rule 431); guide v1.42 sha256 815331a6...; gap report AD.2 sha256 71841d1d...; RULES_CONSOLIDATED.md sha256 248873ad... (mvp-media t8s9uf); sunday prompt AM.2 sha256 60852aaa... (hashes re-verified on disk in FINDINGS.md F1).

## Line timeline (v5)
```
   0.0-   4.8s   0.0% [18w] During World War Two, a Norwegian commando showed up in London with two spruce trees from a raid.
   4.8-   9.6s   8.4% [18w] You see, Norway's king was stuck in exile in Britain, and one tree was a gift for him.
   9.6-  13.9s  16.7% [16w] And the guys at the docks laughed, "A Christmas tree? In the middle of a war?"
  13.9-  20.5s  24.2% [25w] But one night, after a fancy dinner at the Savoy, some navy spy officers dragged the other tree into Trafalgar Square and stood it up.
  20.5-  23.7s  35.8% [12w] One of them later wrote spy novels. You might know a few.
  23.7-  28.8s  41.3% [19w] Then the war ended, and Oslo didn't forget. Since 1947, they've sent London a giant spruce every single year.
  28.8-  33.1s  50.2% [16w] Every November, Oslo's mayor and London's officials hike into the woods and saw one down together.
  33.1-  35.7s  57.6% [10w] This year, local kids even sang carols while they sawed.
  35.7-  41.6s  62.3% [22w] Then it sails across the sea, and London stands it up right under Nelson, who still gets to look down on it.
  41.6-  44.0s  72.5% [9w] Most thank-you gifts end up forgotten in a drawer.
  44.0-  46.1s  76.7% [8w] Not this one. Its plaque still says thanks.
  46.1-  51.2s  80.4% [19w] This year's tree is twenty-one metres tall, picked by a vote in Oslo, and named Jolly Cheery. Yes, really.
  51.2-  53.3s  89.2% [8w] Its lights go on December third, at six.
  53.3-  56.8s  92.9% [13w] And it all started with one commando carrying a tree through a war.
total 213 words 56.8 s; runtime est 57.4
```

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook: strange concrete act in sentence 1, 9-21 words (173,174,325) | 0-3 s, 9-21 w | 0.0 s, 18 w (commando turns up in wartime London with two spruces from a raid) | PASS |
| 2 | "You see," (173,325) | 3-8 s | 4.8 s | PASS |
| 3 | Doubter, one quoted mocking line (173,323,325) | 8-15 s | sentence 9.6 s, quote "A Christmas tree? In the middle of a war?" ~11.2 s | PASS |
| 4 | 2-3 escalations with time markers (173,325) | 15-35 s | E1 "But one night ... Savoy" 13.9 s (est; ~14.9 s at Drew's 3.5 w/s; re-check on audio), E2 "Then the war ended ... Since 1947" 23.7 s, E3 "Every November" 28.8 s | PASS (re-check E1 on audio) |
| 5 | Turn (325) | 70-75 % | "Most thank-you gifts end up forgotten in a drawer. / Not this one." 72.5 % | PASS |
| 6 | Reveal (325) | 70-90 % | "This year's tree is twenty-one metres tall ... Jolly Cheery" 80.4 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173,177) | last word | "...one commando carrying a tree through a war." Payoff scene: the lit tree in Trafalgar Square, poster whole on a kiosk/market stall board in the square (178) | PASS |
| 8 | ONE protagonist (role) with a goal + a doubter (175,325) | 1 role | the Norwegian commando; goal: bring the trees to London as gifts; doubters: dock workers | PASS |
| 9 | Real names at most once (175,337) | <=1 | Savoy, Trafalgar Square, Oslo (place), Nelson (statue), Jolly Cheery (tree) once each; Ian Fleming as a role only ("later wrote spy novels"), no name, no likeness | PASS |
| 10 | 1-4 concrete numbers, sourced, none disputed (176,337) | 1-4 | two (spruces), 1947, twenty-one metres, December third at six = 4; tree age skipped (sources conflict) | PASS |
| 11 | Pace (179,324,338) | 3.4-4.1 w/s | real check in VO_PACE.txt | PENDING VO |
| 12 | Length 55-70 s | 55-70 s | 57.4 s at 3.75; ~61.5 s at 3.5 | PASS |
| 13 | A joke line every 10-15 s (guide g) | | dock laugh 10 s, "fancy dinner at the Savoy" 15 s, "spy novels. You might know a few." 21 s, "kids even sang carols while they sawed" 33 s, "Nelson ... look down on it" 39 s, "forgotten in a drawer" 42 s, "Jolly Cheery. Yes, really." 50 s | PASS |

Dramatized: the dock workers' laugh and quote (no historical quote); "dragged" (how the tree was moved is not recorded) [INFERRED wording]. All rows PASS: recording allowed.

---
# GATE v2 (appended 2026-11-29T19:15Z), before the third recording
Why: takes A-D of v5 (flow M4fSiuvpKkDZqqhp8CIG) read 3.11-3.19 w/s raw, under rule 338's 3.25 floor. Beats on their real audio all passed (turn 70.9-71.5 %, quote 12.7-12.9 s). Fix: v6 removes 11 mid-sentence commas / full stops (Drew pauses ~0.45 s at each), same words except "You might know a few." -> "spy novels you might know" and "Then the war ended" -> "When the war ended". Every beat row unchanged in window; estimate turn 72.2 %, reveal 80.2 %. All rows PASS: recording allowed.
