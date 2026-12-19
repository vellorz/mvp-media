# SCRIPT GATE: Amsterdam, the teacher who put a saint on a steamboat (sat-amsterdam)
Written 2026-11-29T18:40Z, BEFORE any VO generation (rule 323). Timeline at 3.75 words/s (rule 325). Turn aimed at ~73 % because Drew on eleven_v4 slows in the last third (Barcelona F/gate v2, Strasbourg lesson).
Documents read from disk first (rule 330c), all hashes match RESUME.md's last line (2026-11-29 3:31 AM CT):
- guide v1.42 rick-master-guide.md sha256 815331a65180931685b437f48634a59fad0a1182c0454c19126216e4afd08478
- gap report (entry AD.2) 05_gap-report.md sha256 71841d1d1ea3f56900351fbb5a9aa0ad72f75e22f8f6b0e0ccae50ef162c672a
- RULES_CONSOLIDATED.md (through 431) sha256 248873add0822b4709d246d6dfea65505fb3573e79dc458f4b1ef01a74ed30f7 (mvp-media claude/project-thread-t8s9uf)
- RENDER_SPEC_v1.8 + CHANGE_REPORT_next-render_extension.md (new-analysis-9), sunday-task-prompt.txt sections through AM.2, lessons-log/PC_RENDER_NOTES.md

## Line timeline (v4)
```
   0.0-   4.5s   0.0% [17w] In 1850, a teacher in Amsterdam put a saint on a steamboat, and he never got off.
   4.5-   8.8s   7.7% [16w] You see, back then, steamboats were the hot new gadget. All smoke, paddles and clanking noise.
   8.8-  12.5s  14.9% [14w] And his friends laughed, "A saint on a smoky machine? He'll sink by Tuesday!"
  12.5-  18.1s  21.2% [21w] But he wasn't writing for grown-ups. He was making a picture book for kids, all about the saint's winter visit.
  18.1-  22.9s  30.7% [18w] So in his story, the saint sails all the way from Spain and puffs right into the harbor.
  22.9-  25.9s  38.9% [11w] Makes sense, really. The saint was already the patron of sailors.
  25.9-  30.4s  43.8% [17w] Then, it's said, he gave the saint a grey horse that trots over the rooftops at night.
  30.4-  33.1s  51.5% [10w] And presents that come down the chimney. Soot and all.
  33.1-  35.5s  56.0% [9w] That winter, his little book finally hit the shops.
  35.5-  39.5s  60.1% [15w] He even wrote a song about the steamboat coming in. People still sing it today.
  39.5-  42.9s  66.9% [13w] And his friends? Still waiting for that boat to sink. Any day now.
  42.9-  46.1s  72.8% [12w] Now, most hot new gadgets get old fast. But this steamboat stuck.
  46.1-  50.1s  78.2% [15w] You see, every November, Sinterklaas still arrives by steamboat from Spain, riding a white horse.
  50.1-  54.7s  85.0% [17w] He visits for weeks, and then on December fifth, families all over the Netherlands open their presents.
  54.7-  58.4s  92.7% [14w] All because, they say, one teacher in Amsterdam put a saint on a steamboat.
total 219 words 58.4 s; runtime est 59.0
```
Drafts v1 (turn 68.9 %) and v2 (turn 70.1 %, too close to the floor for Drew's slow last third) were rewritten; neither was recorded.

## Gate rows
| # | Check (rule) | Window | Estimate | Result |
|---|---|---|---|---|
| 1 | Hook: strange concrete act in sentence 1, 9-21 words (173, 174, 325, 416) | 0-3 s, 9-21 w | 0.0 s, 17 w "a teacher in Amsterdam put a saint on a steamboat" | PASS |
| 2 | "You see," world rule (173, 325) | 3-8 s | 4.5 s "steamboats were the hot new gadget" | PASS |
| 3 | Doubter, one quoted mocking line (173, 323, 325) | 8-15 s | quote "A saint on a smoky machine? He'll sink by Tuesday!" ~9.9 s | PASS |
| 4 | 2-3 escalations with time markers (173, 325) | 15-35 s | E1 picture book for kids 12.5 s; E2 "So in his story ... from Spain" 18.1 s; E3 "Then, it's said ... grey horse ... rooftops at night" 25.9 s; "That winter" 33.1 s | PASS (3+) |
| 5 | Turn (325) | 70-75 % | "Now, most hot new gadgets get old fast. But this steamboat stuck." ~72.9 % | PASS (re-check on real audio) |
| 6 | Reveal (325) | 70-90 % | "You see, every November, Sinterklaas still arrives by steamboat from Spain" ~78 % | PASS |
| 7 | Payoff on the last word, no CTA, no "on your wall" (173, 177) | last word | "...one teacher in Amsterdam put a saint on a steamboat." Poster whole in a canal-side bookshop window on pakjesavond (178) | PASS |
| 8 | ONE protagonist (a role) with a goal + a doubter (175, 325; brief) | 1 role | "a teacher in Amsterdam"; goal: a picture book that makes the saint's visit exciting for kids; doubters: his friends mock the steamboat | PASS |
| 9 | Real names at most once (175, 337) | <=1 | "Sinterklaas" once; teacher not named; places as places | PASS |
| 10 | 1-4 numbers, each sourced, none disputed (176, 337) | 1-4 | 1850, December fifth = 2 | PASS |
| 11 | Hedge kept (brief) | | "it's said" (grey horse, rooftops, chimney), "they say" on the payoff claim that he started it | PASS |
| 12 | Pace (179, 324, 338) | 3.4-4.1 w/s | real check in VO_PACE.txt | PENDING VO |
| 13 | Length 55-70 s | 55-70 s | 58.8 s at 3.75 (about 63 s at 3.45) | PASS |
| 14 | Joke every 10-15 s (guide g) | | "clanking noise" 7 s, "sink by Tuesday" 11 s, "Makes sense, really" 23 s, "Soot and all" 32 s, "Any day now" 42 s, "this steamboat stuck" 45 s | PASS |

Dramatized: the friends' line "A saint on a smoky machine? He'll sink by Tuesday!" and "still waiting for that boat to sink" (comic, no historical quote). "he never got off" and "this steamboat stuck" are figurative narrator lines about the tradition lasting.
Representation (brief + project rules): the saint's servant figure from the 1850 book is NOT shown, named or alluded to anywhere. No real person's likeness (the teacher is a generic Rick-style 1850 schoolteacher). No church logos.
All rows PASS: recording allowed.

---
# GATE v2 (appended 2026-11-29T18:30Z), BEFORE the third recording
Why: v4 takes A-D (flow OnyxSv1kJMt7fOGjkGst) read 2.96-3.03 w/s raw and only 3.21-3.26 after the rule-339 trim (both under 338/324). Cause [INFERRED]: v4 had 23 sentence breaks (many 2-4 word joke sentences: "Soot and all.", "Makes sense, really.", "Any day now."); Drew holds every sentence end. Fix (rule 338: script side): the same words merged into 12 longer sentences; no beat moved more than 0.4 s on the estimate. v4 takes A-D withdrawn.
```
   0.0-   4.5s   0.0% [17w] In 1850, a teacher in Amsterdam put a saint on a steamboat, and he never got off.
   4.5-   9.1s   7.6% [17w] You see, back then steamboats were the hot new gadget, all smoke and paddles and clanking noise,
   9.1-  12.8s  15.2% [14w] and his friends laughed, "A saint on a smoky machine? He'll sink by Tuesday!"
  12.8-  18.1s  21.5% [20w] But he wasn't writing for grown-ups, he was making a picture book for kids about the saint's winter visit,
  18.1-  26.1s  30.5% [30w] so in his story the saint sails all the way from Spain and puffs right into the harbor, which makes sense, since the saint was already the patron of sailors.
  26.1-  33.3s  43.9% [27w] Then, it's said, he gave the saint a grey horse that trots over the rooftops at night, and presents that come down the chimney, soot and all.
  33.3-  40.0s  56.0% [25w] That winter his little book finally hit the shops, and he even wrote a song about the steamboat coming in that people still sing today.
  40.0-  43.5s  67.2% [13w] And his friends? Still waiting for that boat to sink, any day now.
  43.5-  46.7s  73.0% [12w] Now, most hot new gadgets get old fast, but this steamboat stuck.
  46.7-  50.7s  78.4% [15w] You see, every November Sinterklaas still arrives by steamboat from Spain, riding a white horse,
  50.7-  55.2s  85.1% [17w] and he visits for weeks until December fifth, when families all over the Netherlands open their presents.
  55.2-  58.9s  92.7% [14w] All because, they say, one teacher in Amsterdam put a saint on a steamboat.
total 221 words 58.93 s; runtime est 59.53
```
All rows of the v4 table hold for v5 (same claims, same beats). Recording allowed.
