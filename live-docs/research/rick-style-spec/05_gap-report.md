<!-- TOP BLOCK added 2026-11-19 (verification run). The previous version follows byte for byte (sha256 cdb24545..., 13,773 bytes); the new ledger entry is at the end of the file. -->
> **THE THREE CORE FINDINGS (owner: must be stated in every document; re-confirmed against the source tables on 2026-11-19).** BF = our Black Friday test video, round 3. Rick = his 5 newest videos, #21 to #25.
> 1. **SCENE TIME.** Our average shot length is fine (3.65 s; Rick 2.65 to 4.54 s). The shape is wrong: 6 % of our shots are under 2 s (Rick 20 to 53 %) and 50 % are over 4 s (Rick 20 to 26 %). Our ending is slow on both measures: a shot is visible for 3.00 s on average during the last sentence (Rick 0.93 to 2.98 s), and shots that start in the payoff average 6.37 s (Rick 1.57 to 5.37 s; 4 of 5 videos at 1.6 to 2.4 s). [Corrected 2026-11-19: an earlier summary line paired our 6.4 s with Rick's 0.9 to 3.0 s, which are two different measures.]
> 2. **MUSIC.** Rick's bed sits 14 to 18 dB under the voice (mean gap 14.4 to 18.5 dB) and swings 8 to 15 dB with the story (level range 7.8 to 15.0 dB). Ours is 19.1 dB under and flat (5.65 dB). The old rule "constant, about 20 dB under" was our measuring error and is superseded. Key: two independent tools that pass known-answer tests confirm a minor key for 4 of 7 Rick videos (#21 E minor, #22 D minor, #23 D minor, #10 D minor); the other 3 are not confirmed either way and none is confirmed major; ours is F major. [Corrected 2026-11-19: "minor key" was first stated for all of them from one tool.]
> 3. **SETS AND BODIES.** Rick's newest sets carry little edge ink (thin lines, median 2 px, in the surface's own dark colour, on some edges in about 8 of 20 frames; ours measured 7 px). The drawn feel is painted surface detail, where ours has 5 to 13 times less (Laplacian variance: ours 11; Rick 75 to 142 depending on the measurer). His torsos are short and round on long legs (torso 0.72 to 1.05 head widths, legs 0.93 to 1.31); ours are long coats on stubs (torso 1.19 to 1.69, legs 0.11 to 0.17).
>
> Everything else from the research (cutting, captions, mix, poses, FX, script) is in the sections below and in `research/rick-style-spec/new-analysis/`. Verification status of every field: `new-analysis/VERIFICATION_v2_2026-11-19.md`.

---

# Gap report — Dresden and Salzburg scored against the Rick rubric (learning only, no redo)
Files scored: handoff/2026-11-17_salzburg-dresden/dresden_giant-stollen_small.mp4 (51.0 s) and salzburg_silent-night_small.mp4 (52.4 s), plus their VO mp3s. Same scripts and thresholds as the Rick test (phase4/04_rubric-and-test.md). "Rule" numbers point to rick-master-guide.md section a (quick card) unless a section letter is given.

## Scores
| dimension | Rick pass line | Dresden | Salzburg | guide rule that would have prevented it |
|---|---|---|---|---|
| 1 Transitions | dissolves 4-14 f, varied, ≥ 50 % bridged, on phrase onsets | 10 joins, **every one exactly 5 f** with an identical linear ramp (fit err 0.02) — technically inside the window but mechanical; bridge objects rare (sheet check) → **50 %** | 12 joins, 11 at 5 f, 1 at 7 f → **50 %** | a4 (length follows mood: 6-12 f default, 10-12 for quiet/night), a6 (bridge object), b (bridging recipe) |
| 2 Pacing | 2-4.5 joins/10 s, still frames ≤ 12 %, longest static ≤ 1.5 s | 2.0 joins/10 s ✓; still **15.2 %** ✗; longest still run 36 f (Rick 7 f) → **67 %** | 2.3 ✓; still 10.4 % ✓; still run 35 f → **83 %** | a5, a7 |
| 3 Character look | flat drawn head + monoline outline 6-10 px, head 30-39 % W in MS | shaded 3D figurine heads, no outline, small faces (gridOurs frames 2, 4, 6) → **0 %** | same, plus large CU of a 3D doll head (frame 1) → **0 %** | a9, a10, section c (owner: "character look not Rick's") |
| 4 Lettering | box bottom 71.7 %, cap 54 px @1920, ≤ 3 words, width ≤ 50 % W, digits | bottom 72.5 %, box 61 px (11 % too big), median width **54.8 %**, numbers spelled out ("three thousand six hundred eggs,") → **40 %** | bottom 72.7 %, box 66 px, width **52.0 %** → **40 %** | a12, a13, section d (case/numerals, 1-3 words) |
| 5 Colour + grade | luma 0.33-0.56, sat 0.37-0.66, p2 ≥ 0.05, p98 ≥ 0.84 | 0.399 ✓, 0.561 ✓, 0.051 ✓, **0.773** ✗ → **75 %** | **0.282** ✗, 0.579 ✓, **0.004** ✗, **0.667** ✗ → **25 %** | a14 (lifted blacks, bright highlights), a15 |
| 6 Composition | one focal subject, FG/MG/BG, caption never on a face, dynamic angles | captions clear of faces ✓; frontal eye-level stage shots, characters lined up in a row (frames 2, 4, 6) ✗ → **50 %** | caption clear ✓; mostly frontal, a row of figures (frame 7) ✗ → **50 %** | section e (composition, camera angles) |
| 7 Lighting + depth | edge 0.20-0.35, motivated key, contact shadows, bloom, DOF, haze | edge 0.252 ✓; flat even light, little DOF → **50 %** | edge **0.197** ✗; dark, crushed → **25 %** | section e (lighting, depth) |
| 8 Camera | motion median ≥ 4.5, eased hits on nouns | **2.45** ✗ → **0 %** | **3.34** ✗ → **0 %** | a7, a8 |
| 9 Motion design | pose-to-pose snaps, anticipation 3 f, reaction cascades | characters mostly stand still in medium shots (grid) → **[not measured frame by frame; visual: weak]** | same | section c (pose language) |
| 10 Expression | face change every 0.3-2 s, ≥ 10 expressions | static faces across held shots (grid frames show the same neutral faces) → **[visual: fail]** | same | a11 |
| 11 VO delivery | 3.4-4.1 w/s, ≤ 3 gaps > 0.8 s, none > 1.2 s, −14 LUFS, LRA ≤ 3.2 | **2.54 w/s**, **15 gaps**, max **1.66 s**, −14.6 LUFS ✓, LRA 2.5 ✓ → **40 %** | **2.66 w/s**, **16 gaps**, max **1.50 s**, −14.7 ✓, LRA **4.7** ✗ → **20 %** | a2, section f (trim pauses, tags; Salzburg's soft tags) |
| 12 Music | constant bed ~20 dB under VO, light plucked loop | owner: wrong music → **fail (owner review)** | owner: OK-ish → [not measured] | a17, a18 |
| 13 Script + hook | oddity in sentence 1, doubter, escalation, reveal 50-85 %, payoff last | hook is a date ("In 1730…") ✗, no doubter ✗, no escalation ✗, no reveal ✗, payoff = tag line ✗ → **0 %** | paradox hook ✓, no doubter ✗, chronological list ✗, no reveal ✗, tag line ✗ → **20 %** | a1, a3, section g template |
| 14 Ending | ≤ 1.2 s after last word, no CTA/end card | ends on a poster-on-wall card with "Dresden, on your wall." ✗ → **0 %** | same ✗ → **0 %** | a19, a20 [derived] |
| **Overall (mean of scored rows; rows 9-10 visual only, Salzburg music unmeasured)** | ≥ 95 % | **31 %** (12 rows) | **28 %** (11 rows) | |
Salzburg "felt unique" to the owner, and it is the one with a paradox hook, which is the only Rick script element either video had.

## The six owner complaints mapped to guide rules
1. **Drew's voicing** → 2.5-2.7 words/s with 15-16 long pauses (Rick 3.75 w/s, ≤ 3) and soft tags on Salzburg. Rules a2 and f.
2. **Music** → rules a17, a18: one light plucked loop with a soft pulse, constant ≈ 20 dB under the VO from frame 0 to the end.
3. **Character look** → 3D figurines with no outline instead of flat drawn heads with a 6-10 px monoline outline. Rules a9, a10, c.
4. **Scene pacing** → the camera is too slow (motion 2.5-3.3 vs ≥ 4.5) and holds still for up to 36 f (Rick 7 f). Join count is fine. Rules a5, a7, a8.
5. **Transitions** → every join was the same 5 f linear dissolve, without bridge objects or phrase-onset placement. Rule a4: 6-12 f, longer for quiet stories. Rule a6: bridge objects. Section b: the bridging recipe.
6. **Lettering** → captions are 11-22 % too large and too wide (2-4 words) and spell numbers out. Rules a12, a13, d.

---
# LEDGER ENTRY 2026-11-19 — Black Friday round 3 and originals #10/#14, re-measured against Rick's 5 newest videos

Appended entry; nothing above this line was changed. Scope set by the owner: compare our Black Friday (BF) test video, and the two originally dissected Rick videos (#10, #14), with Rick's 5 newest (#21 to #25). All 8 videos measured with the same code. Evidence: `new-analysis/COMPARISON_scene-time-and-audio.md`, `new-analysis/MUSIC_findings-and-spec.md`, `new-analysis/PRIORITY-AB_sets-and-bodies_rick-vs-bf.md` and `PRIORITY-AB_verification.md`. Guide sections cited are in the v1.1 addendum of rick-master-guide.md (sections l to q). BF file measured: `experiments/2026-11-18_rick-99-test/final/round3/BlackFriday_Philadelphia_round3_small.mp4` (58.4 s, 16 shots, true shot ranges from the build).

## Ledger summary (one row per video scored in this ledger)

| date | video | scored against | result | biggest gaps | entry |
|---|---|---|---|---|---|
| 2026-11-17 | Dresden (giant stollen) | guide v1.0 rubric | 31 % | script, camera, character look, ending | top of this file |
| 2026-11-17 | Salzburg (silent night) | guide v1.0 rubric | 28 % | same, plus grade | top of this file |
| 2026-11-19 | Black Friday round 3 | Rick's 5 newest, measured ranges (guide v1.1 l to n) | 15 of 41 measures inside Rick's range (table B below); five-verifier rubric score from the BF thread: 90/100, closeness about 70 % | shot-length shape, payoff speed, events inside shots, flat distant major-key music, flat set surfaces, long-coat bodies with rigid limbs | this entry |

## A. The two owner hunches

1. "Our scenes stay on screen too long versus Rick's." CONFIRMED in shape, not in average. BF's average shot (3.65 s) is inside Rick's range (2.65 to 4.54). The median is too long (3.64 s against 1.95 to 3.33), only 6 % of shots are under 2 s (Rick 20 to 53 %), 50 % are over 4 s (Rick 20 to 26 %), the first join comes at 5.55 s (3 of 5 Rick videos cut inside 3 s), and the payoff shot runs 6.37 s (Rick shows a payoff shot for 0.93 to 2.98 s on average).
2. "Our music lacks Rick's engaging quality." CONFIRMED. BF's bed is flat (5.65 dB range against 7.8 to 15.0), far from the voice (19.1 dB mean gap against 14.4 to 18.5; never closer than 14.2 dB where Rick reaches 5.4 to 9.8 in 4 of 5), in a major key (all 7 Rick beds are minor), at 120 BPM on a rigid grid (Rick 92 to 100 in 5 of 7), mid-register (42 % of energy under 250 Hz against 56 to 69 %), with 11 sound events (Rick: 29 word-pops in #21 and #23 plus action clusters).

## B. BF round 3 against Rick's newest five, measure by measure

"In" = inside the min-to-max range of #21 to #25.

| # | measure | Rick newest 5 | #10, #14 | BF round 3 | in? |
|---|---|---|---|---|---|
| 1 | average shot length s | 2.65 to 4.54 | 3.13, 3.09 | 3.65 | in |
| 2 | median shot length s | 1.95 to 3.33 | 2.37, 2.80 | 3.64 | OUT |
| 3 | shortest shot s | 0.07 to 1.20 | 0.87, 1.32 | 1.45 | OUT |
| 4 | longest shot s | 7.50 to 15.17 | 8.15, 7.00 | 6.37 | OUT (no packed long take) |
| 5 | P10 s | 0.87 to 1.52 | 1.09, 2.07 | 2.23 | OUT |
| 6 | shots per minute | 13.2 to 22.6 | 19.2, 19.4 | 16.4 | in |
| 7 | share under 2 s | 0.20 to 0.53 | 0.42, 0.10 | 0.06 | OUT |
| 8 | share over 4 s | 0.20 to 0.26 | 0.21, 0.19 | 0.50 | OUT |
| 9 | joins per 10 s | 2.03 to 3.60 | 3.03, 3.08 | 2.57 | in |
| 10 | first join inside 3 s | 3 of 5 | 0 of 2 | no | in (allowed), but see 11 |
| 11 | payoff: mean visible shot time s | 0.93 to 2.98 | 5.49, 2.28 | 3.00 | OUT |
| 12 | payoff: cuts per min | 9.9 to 39.6 | 0, 12.7 | 10.0 | in (lowest edge) |
| 13 | hard or fast joins | 0 to 19 | 1, 2 | 1 | in |
| 14 | dissolve median f | 6 to 8 | 11, 6 | 8 | in |
| 15 | character / prop / FX events per s | 1.49 to 1.78 | 1.13, 1.20 | 1.25 | OUT |
| 16 | camera events per min | 64 to 87 | 63, 79 | 68 | in |
| 17 | visual changes per min, no captions | 169 to 213 | 148, 169 | 158 | OUT |
| 18 | camera moving share | 0.43 to 0.85 | 0.76, 0.74 | 0.75 | in |
| 19 | caption cards per word | 0.77 to 0.85 | 0.77, 0.74 | 0.68 | OUT |
| 20 | caption dwell mean s | 0.32 to 0.35 | 0.35, 0.37 | 0.43 | OUT |
| 21 | caption dwell P90 s | 0.53 to 0.57 | 0.58, 0.53 | 0.70 | OUT |
| 22 | words per s | 3.59 to 3.83 | 3.71, 3.65 | 3.42 | OUT (locked take; inside guide a2's 3.4 to 4.1) |
| 23 | cuts per sentence | 0.75 to 1.36 | 1.12, 0.95 | 1.00 | in |
| 24 | joins within 3 f of a phrase start | 0.22 to 0.47 | 0.22, 0.30 | 0.93 | OUT (mechanical) |
| 25 | end after last word starts s | 0.37 to 0.87 | 0.58, 0.27 | 0.92 | OUT (by 0.05 s) |
| 26 | mix LUFS | -14.1 to -14.0 | -14.0, -14.1 | -14.3 | OUT (by 0.2) |
| 27 | LRA LU | 2.2 to 2.9 | 2.3, 2.1 | 2.3 | in |
| 28 | true peak dBTP | -2.1 to -1.7 | -1.9, -2.2 | -3.4 | OUT |
| 29 | VO stem LUFS | -14.4 to -14.2 | -14.3, -14.3 | -14.4 | in |
| 30 | VO minus music, mean dB | 14.4 to 18.5 | 15.9, 16.3 | 19.1 | OUT |
| 31 | closest approach dB | 5.4 to 14.3 | 5.7, 6.1 | 14.2 | in (edge; 4 of 5 are under 10) |
| 32 | bed level range dB | 7.8 to 15.0 | 16.7, 15.5 | 5.65 | OUT |
| 33 | ducking depth dB | -0.3 to 0.9 | 0.7, 1.1 | 1.4 | OUT (slightly) |
| 34 | key mode | minor, 5 of 5 | minor, 2 of 2 | major | OUT |
| 35 | tempo BPM | 92 to 100 (3 of 5); 2 uncertain | 99.4, 97.3 | 120.0 | OUT |
| 36 | energy under 250 Hz | 56 to 69 % | 28 %, 67 % | 42 % | OUT |
| 37 | percussive : harmonic | 0.51 to 1.42 | 0.18, 0.76 | 0.32 | OUT |
| 38 | caption cap height px / baseline % H | 53 to 56 / 71.67 | 53 to 54 / 71.7 | about 56 / 71.7 | in |
| 39 | fine surface detail on sets (Laplacian variance) | 75 to 142 | | 11 | OUT |
| 40 | set-edge line width px | median 2 (1 to 9) | 2 to 6 | 4 to 8 | in range, but on every edge and near black |
| 41 | torso height in head widths / visible legs | 0.72 to 1.05 / 0.93 to 1.31 | | 1.19 to 1.69 / 0.11 to 0.17 | OUT |

Count: 15 of 41 measures inside Rick's range (rows 1, 6, 9, 10, 12, 13, 14, 16, 18, 23, 27, 29, 31, 38, 40), 26 outside. Rows 31 and 40 are inside only at the edge. Four of the "outside" rows miss by a hair (25, 26, 33) or are fixed by the locked voice take (22). The clusters that matter: shot-length shape (2, 3, 5, 7, 8, 11), events inside shots (15, 17), captions (19 to 21, 24), music (30, 32, 34 to 37), sets (39) and bodies (41).

## C. What the originals (#10, #14) tell us about how Rick has changed

The v1.0 guide was built on #10 and #14. Re-measured with the same tools as the newest five:
- Hard cuts: 1 and 2 then; 0 to 19 now (4 of 5 use 8 or more).
- Payoff: slow then (0 to 1 join in the last sentence, 5.5 and 2.3 s per shot); fast now (1 to 3 joins, 0.9 to 3.0 s).
- Events inside shots: 1.13 and 1.20 per s then; 1.49 to 1.78 now. Camera activity did not rise.
- Captions: slightly slower then (dwell 0.35 to 0.37 s; now 0.32 to 0.35).
- Music: the same kind of mix then and now (mean gap 15.9 and 16.3 dB; rides of 15.5 and 16.7 dB; minor keys; no ducking). The v1.0 statement "constant bed, about 20 dB under" was a measuring error of ours, not a change by Rick.
- Sets: more edge ink then (5 of 8 crops) than now.
So BF round 3, which was built to v1.0, is closest to the OLD Rick on cutting (few hard cuts, calm payoff) and matches neither old nor new Rick on music.

## D. Lessons recorded (what would have prevented each gap)

| gap in BF round 3 | cause | guide v1.1 section / proposed rule |
|---|---|---|
| no short shots, half the shots over 4 s | storyboard gave one shot per sentence; v1.0 only said "1.5 to 8.5 s" | l.1; rule 230 |
| slow hook and slow payoff | no rule on section pacing | l.2; rules 232, 233 |
| calm long shots | no events-per-second target | l.3; rules 231, 237 |
| joins locked to commas | v1.0 said "on phrase onsets" | l.5; rule 236 |
| captions hold 2 to 3 words | v1.0 allowed 1 to 3 words with no dwell limit | l.4; rule 241 |
| flat, distant, cheerful bed | built to v1.0 a17/a18, which were wrong | n; rules 243 to 248 |
| sets read as clean CG | effort went into edge ink; surfaces left flat | m.1; rules 249, 250 |
| stiff long-coat bodies | proportions copied from costume silhouettes, limbs as single cards | m.2, m.3; rules 252 to 255 |
| two verification rounds lost | loose measuring definitions | p; rules 257 to 259 |

Next ledger entry: BF round 5 (first round built from these files), measured with the same tools, same table.


---
# LEDGER ENTRY 2026-11-19 (second entry of the day) — 99 % verification run: what stands, what was corrected, what is still open

Appended entry; nothing between the top block and this line was changed. No new video was scored. This entry re-tests the 2026-11-19 entry above against the owner's stricter standard (two blind measurements at 99 % or more, known-answer test for every tool, definitions written first). Full record: `new-analysis/VERIFICATION_v2_2026-11-19.md`. Guide: v1.2 addendum, sections r to v.

## Ledger summary row

| date | video | scored against | result | biggest gaps | entry |
|---|---|---|---|---|---|
| 2026-11-19 | Black Friday round 3 (re-check, no new score) | same table B, with rows 34 and 35 re-classed | 15 of 41 inside, 26 outside; rows 34 (key) and 35 (tempo) now compare against [uncertain] Rick ranges | unchanged: shot-length shape, payoff, flat distant bed, flat set surfaces, long-coat bodies | this entry |

## E. Corrections to the entry above (old value, new value, date 2026-11-19)

| where | old | new | why |
|---|---|---|---|
| A.1 "the payoff shot runs 6.37 s (Rick shows a payoff shot for 0.93 to 2.98 s on average)" | one mixed pair | two pairs: mean visible shot time in the last sentence 3.00 s against 0.93 to 2.98 s; average length of shots that start in the payoff 6.37 s against 1.57 to 5.37 s (4 of 5 at 1.57 to 2.40 s) | the sentence paired two rows of the comparison table. Table B row 11 was right |
| A.2 "all 7 Rick beds are minor"; B row 34 "minor, 5 of 5 / 2 of 2" | minor in all | minor confirmed by two validated tools for 4 of 7 (#21 E minor, #22 D minor, #23 D minor, #10 D minor); #24, #25, #14 unconfirmed; none confirmed major; ours F major (confirmed) | the first key tool confuses a minor key with its related major |
| A.2 "Rick 92 to 100 in 5 of 7"; B row 35 | a finding | [uncertain]: method 1 (7 of 8 agreement) gives 92 to 100 BPM for 5 of 7; two-tool values only for #23 (100.0), #14 (96.8), #10 (66.7), ours (120.0) | three methods, none at 99 % |
| B row 39 | 75 to 142 | unchanged; ours (11) exact in both measurements, Rick's value depends on the measurer (75 and 142); the lower value is the floor | source re-check |

## F. Fields under 99 % after three methods (owner decision, Nov 19: mark uncertain, no rule; include method 1 values)

Method 1 values, kept at the owner's request (highest agreement of the three methods, still under 99 %, so [uncertain] and not rules):
- Head outline width (ring scans, 17 of 18 heads = 94.4 %): medium shots 7 to 12 px, wide shots 4 to 5 px, close-ups 12 to 18 px (n = 2) at 1080 px frame width; 2 to 3.5 % of head width. Later methods (two tools, 48 heads): about 2.5 % of the head's skin-fill width (3 px small, 6 to 7 px medium, 10 to 11 px close). Working guidance: 2.5 to 3.5 % of head width, never under 2 %.
- Tempo (beat tracking on the music stem, 7 of 8 videos = 87.5 %): #21 98.0 BPM, #22 75.6 (or about 113), #23 99.9, #24 86.1 (not corroborated), #25 92.0, #10 99.4, #14 97.3; ours 120.1. Later two-tool values: #23 100.0, #14 96.8, #10 66.7 (the same 7.2 s loop counted as 8 beats instead of 12), ours 120.0. Working guidance: 92 to 100 BPM, not 120.

Status of every field after this run:
- Verified: pacing statistics 141 of 141; loudness, voice-to-music gap, level range, duck depth, mix LUFS, true peak 66 of 66; shot boundaries 99.1 % raw with the dissolve tool at 17 of 17; caption cap height, baseline, text, head fill width, luma, camera counts 100 % (round 2); sets and bodies re-measured by a second agent with corrections applied.
- [uncertain], not rules: bed loop length as a field (6 of 8; two-tool values #21 9.82 s, #22 6.35 s, #23 9.60 s, #10 7.20 s, #14 4.96 s, ours 8.00 s); tempo (three methods: 7 of 8, 5 of 8, 4 of 8); key beyond the four confirmed minor beds (signature 6 of 8, tonic 5 of 8); head outline width (three methods: 94.4 %, void, 77.5 %); instruments, genre, mood, SFX types (no listening tool passes its known answers).

Listening: the owner proposed github.com/Leonxlnx/earshot. It was reviewed before install (safe: local, pinned weights, nothing uploaded) and tested on known answers. Route 1 (earshot): 0 of 8 instrument questions pass in a full mix; SFX type 58.7 % clean, 23.8 % under music; its tempo and key also fail. Route 2 (Demucs 6 stems plus measurements plus earshot on stems): 1 of 14 questions passes (choir, weak); SFX 60.5 % clean, 14.1 % under music. Route 3 (music taggers on real labelled music under a narrator): still running when this text was written; its result is in `research/rick-style-spec/new-analysis/VERIFICATION_v2_2026-11-19.md`, Addendum B. Nothing from it is used unless it passes its known answers.

## G. What round 5 still has to close

BF measures still outside Rick's range. Last version measured with these tools: round 3 (rounds 4 and 5 are not yet measured with them; this is the list round 5 must close). 26 of 41 outside:
- Shot-length shape: median 3.64 s (Rick 1.95 to 3.33), shortest 1.45 s (0.07 to 1.20), longest 6.37 s with no packed long take (7.50 to 15.17), P10 2.23 s (0.87 to 1.52), share under 2 s 6 % (20 to 53 %), share over 4 s 50 % (20 to 26 %), payoff mean visible shot time 3.00 s (0.93 to 2.98), payoff shots 6.37 s (1.57 to 5.37).
- Events and captions: character/prop/FX events 1.25 per s (1.49 to 1.78), visual changes 158 per min (169 to 213), caption cards per word 0.68 (0.77 to 0.85), caption dwell mean 0.43 s (0.32 to 0.35) and P90 0.70 s (0.53 to 0.57), joins within 3 f of a phrase start 93 % (22 to 47 %).
- Narration and tail: 3.42 words per s (3.59 to 3.83; locked take), end 0.92 s after the last word starts (0.37 to 0.87).
- Mix and music: mix -14.3 LUFS (-14.1 to -14.0), true peak -3.4 dBTP (-2.1 to -1.7), voice minus music 19.1 dB (14.4 to 18.5), bed level range 5.65 dB (7.8 to 15.0), ducking 1.4 dB (-0.3 to 0.9), energy under 250 Hz 42 % (56 to 69 %), percussive to harmonic 0.32 (0.51 to 1.42). Key (F major against 4 confirmed minor beds) and tempo (120 against method-1 92 to 100) stay listed as outside, but both Rick ranges are [uncertain].
- Look: set surface detail 11 (75 to 142), torso 1.19 to 1.69 head widths (0.72 to 1.05), visible legs 0.11 to 0.17 (0.93 to 1.31).
The Black Friday thread reports its round-5 plan already targets these (21 shots, a D minor bed about 16 dB under with a 13 dB swing); that is its plan, not a measurement.

## H. Lessons recorded

| what went wrong | what would have prevented it | proposed rule |
|---|---|---|
| "minor key in all" and "92 to 100 BPM" stated from one tool | known-answer test with a narrator on top before the first measurement | 261, 262 |
| outline width read as 2 px by two tools | known answers with the videos' sharpening halo | 261, 262 |
| payoff sentence mixed two rows | check each summary sentence against its row | 265 |
| genre and instruments could not be heard | specify beds by measured quantities | 266 |

Next ledger entry: BF round 5, same table B, measured with the same tools.


---
# LEDGER ENTRY 2026-11-19 (third entry of the day) — Black Friday round 5 against Rick's 5 newest videos

Appended entry; nothing above this line was changed. File measured: `experiments/2026-11-18_rick-99-test/final/round5/BlackFriday_Philadelphia_round5_small.mp4` (pacing, audio) and `..._round5_2k.mp4` (look), 58.4 s, 1752 frames. Same tools and same table as entry B above (`pacing.py`, `audio.py`, rea-video stems). Evidence: `new-analysis/black-friday-round5/` (pacing.json, audio.json, joins, verification.md, DEFS.md, look/). This is the first round built from guide v1.1/v1.2 and rules 230+.

How it was measured and checked: joins = the 14 dissolve ranges of the build (unchanged since round 3) plus 6 new in-shot hard cuts at frames 88, 1282, 1319, 1404, 1646, 1688, each confirmed by frame difference, by eye, and by a second measurer (7 of 7 hard cuts confirmed; 10 of 14 dissolve ranges confirmed within 2 frames, the other 4 differ in length by 3 to 5 frames under camera motion, which moves a shot boundary by at most 2.5 frames). A second measurer with its own code and no sight of the first results reproduced every pacing value (22 of 22 within 0.02) and the audio levels (mix, LRA, peak, voice stem, gap mean and minimum, level range, energy under 250 Hz, tempo: 10 of 10 within tolerance). Not reproduced: percussive-to-harmonic ratio (0.19 against 0.09) and ducking depth (the second measurer found no voice gaps to measure it in). Look fields were measured by two blind measurers on different frames under definitions written first (`DEFS.md`).

## Ledger summary row

| date | video | scored against | result | biggest gaps | entry |
|---|---|---|---|---|---|
| 2026-11-19 | Black Friday round 5 | Rick's 5 newest, same 41 measures | 22 inside, 15 outside, 4 not scored (round 3: 15 inside, 26 outside). Rubric score from the BF thread's verifiers: pending | flat set surfaces, straight arms and upright torsos, legs still short, events inside shots, caption dwell, joins on phrase starts | this entry |

## I. Round 5 measure by measure

| # | measure | Rick newest 5 | BF round 3 | BF round 5 | in? |
|---|---|---|---|---|---|
| 1 | average shot length s | 2.65 to 4.54 | 3.65 | 2.65 | in (low edge) |
| 2 | median shot length s | 1.95 to 3.33 | 3.64 | 2.59 | in |
| 3 | shortest shot s | 0.07 to 1.20 | 1.45 | 1.23 | OUT (by 0.03) |
| 4 | longest shot s | 7.50 to 15.17 | 6.37 | 4.48 | OUT (no packed long take) |
| 5 | P10 s | 0.87 to 1.52 | 2.23 | 1.41 | in |
| 6 | shots per minute | 13.2 to 22.6 | 16.4 | 22.6 | in (top edge) |
| 7 | share under 2 s | 0.20 to 0.53 | 0.06 | 0.23 | in |
| 8 | share over 4 s | 0.20 to 0.26 | 0.50 | 0.18 | OUT (now slightly too few) |
| 9 | joins per 10 s | 2.03 to 3.60 | 2.57 | 3.60 | in (top edge) |
| 10 | first join inside 3 s | 3 of 5 | no | yes (2.93 s) | in |
| 11 | payoff: mean visible shot time s; shots starting in the payoff s | 0.93 to 2.98; 1.57 to 5.37 | 3.00; 6.37 | 1.50; 2.12 | in |
| 12 | payoff: cuts per min | 9.9 to 39.6 | 10.0 | 30.0 | in |
| 13 | hard or fast joins | 0 to 19 | 1 | 7 | in |
| 14 | dissolve median f | 6 to 8 | 8 | 8 | in |
| 15 | character / prop / FX events per s | 1.49 to 1.78 | 1.25 | 1.27 | OUT |
| 16 | camera events per min | 64 to 87 | 68 | 70 | in |
| 17 | visual changes per min, no captions | 169 to 213 | 158 | 167.5 | OUT (by 1.5) |
| 18 | camera moving share | 0.43 to 0.85 | 0.75 | 0.74 | in |
| 19 | caption cards per word | 0.77 to 0.85 | 0.68 | 0.79 | in |
| 20 | caption dwell mean s | 0.32 to 0.35 | 0.43 | 0.37 | OUT |
| 21 | caption dwell P90 s | 0.53 to 0.57 | 0.70 | 0.60 | OUT |
| 22 | words per s | 3.59 to 3.83 | 3.42 | 3.42 | OUT (locked take) |
| 23 | cuts per sentence | 0.75 to 1.36 | 1.00 | 1.40 | OUT (by 0.04) |
| 24 | joins within 3 f of a phrase start | 0.22 to 0.47 | 0.93 | 0.71 | OUT |
| 25 | end after last word starts s | 0.37 to 0.87 | 0.92 | 0.92 | OUT (by 0.05) |
| 26 | mix LUFS | -14.1 to -14.0 | -14.3 | -14.1 | in |
| 27 | LRA LU | 2.2 to 2.9 | 2.3 | 2.6 | in |
| 28 | true peak dBTP | -2.1 to -1.7 | -3.4 | -1.8 | in |
| 29 | VO stem LUFS | -14.4 to -14.2 | -14.4 | -14.25 | in |
| 30 | VO minus music, mean dB | 14.4 to 18.5 | 19.1 | 18.3 | in (far edge) |
| 31 | closest approach dB | 5.4 to 14.3 | 14.2 | 11.5 | in |
| 32 | bed level range dB | 7.8 to 15.0 | 5.65 | 13.8 | in |
| 33 | ducking depth dB | -0.3 to 0.9 | 1.4 | 0.1 [second measurer: not measurable] | in |
| 34 | key mode | [uncertain]: minor confirmed for 4 of 7 | major | both measurers' key tool reads F major (D minor second on one). That tool family confuses a minor key with its related major, and the build is written in D minor [uncertain] | not scored |
| 35 | tempo BPM | [uncertain]: method 1 gives 92 to 100 | 120.0 | 95.7 (two tools) | not scored (inside the guidance band) |
| 36 | energy under 250 Hz | 56 to 69 % | 42 % | 55.9 % (second measurer 55.7 %) | OUT (by 0.1 to 0.3 points) |
| 37 | percussive : harmonic | 0.51 to 1.42 | 0.32 | 0.19 (second measurer 0.09) | OUT |
| 38 | caption cap height / baseline | 53 to 56 px / 71.67 % | about 56 / 71.7 | not re-measured this round | not scored |
| 39 | fine surface detail on sets (Laplacian variance, verifier method: Rick 74.6, round 3 11.05) | 75 to 142 | 11 | 17.9 and 17.85 (two measurers, 19 and 20 patches) | OUT |
| 40 | set-edge line | median 2 px, on some edges in 8 of 20 frames | 7 px | a line in 6 of 10 and 4 of 10 frames; width 7.9 px and 3.6 px: the two measurers disagree on width [uncertain] | not scored |
| 41 | torso height / visible legs, in head widths | 0.72 to 1.05 / 0.93 to 1.31 | 1.19 to 1.69 / 0.11 to 0.17 | torso 0.82 and 0.78 (ranges 0.63 to 0.89, 0.73 to 0.87): in. Legs 0.74 and 0.74 (ranges 0.54 to 1.01, 0.59 to 0.94): OUT | OUT (legs) |

Count: 22 inside (rows 1, 2, 5, 6, 7, 9 to 14, 16, 18, 19, 26 to 33), 15 outside (3, 4, 8, 15, 17, 20 to 25, 36, 37, 39, 41), 4 not scored (34, 35, 38, 40). Six of the 15 miss by a hair (3, 8, 17, 23, 25, 36) and one is fixed by the locked voice take (22).

## J. The three core findings on round 5

1. SCENE TIME: closed. 23 % of shots under 2 s (Rick 20 to 53 %), 18 % over 4 s (Rick 20 to 26 %), payoff 1.50 s mean visible and 2.12 s per payoff shot. Remaining: the cut rate now sits at the very top of Rick's range (22.6 shots per minute, 3.6 joins per 10 s) and there is no long packed take; events inside shots did not rise (1.27 per s against 1.49 to 1.78).
2. MUSIC: level findings closed. Bed 18.3 dB under the voice (edge of 14.4 to 18.5), swing 13.8 dB (7.8 to 15.0), no ducking, mix -14.1 LUFS, peak -1.8 dBTP. Remaining: the bed could sit 1 to 3 dB closer (rule 243 asks for 14.5 to 17), bass weight is at the threshold, and the low pulse is weak (percussive to harmonic 0.09 to 0.19 against 0.51 to 1.42).
3. SETS AND BODIES: half closed. Torsos are now inside Rick's range and legs grew from 0.11 to 0.17 to about 0.74 head widths (Rick 0.93 to 1.31). Still open: set surface detail 17.9 against 75 or more (it was 11); every arm is one straight segment (minimum elbow 180 degrees in all 18 characters read by the two measurers; Rick 50 to 95) and torsos stay upright (lean 0 to 1 degree); the torso is widest at the hem in 15 of 18 (Rick: widest at the middle).

## K. Lessons recorded

| gap in round 5 | cause | rule |
|---|---|---|
| surfaces still flat (17.9) | texture detail added in round 5 is too faint after denoise and depth of field to register | 249, 250: target 100 or more on the patch measure; check with the patch tool before the full render |
| straight arms, upright torsos | limbs are still single cards | 253 to 255 |
| events inside shots unchanged | new cuts were added, but not new actions inside shots | 231, 237 |
| captions still dwell a little long | cards per word fixed, dwell tail not | 241 |

Next ledger entry: the next BF round, same table.


---

# LEDGER ENTRY 2026-11-20 — 7-video clone run (guide v1.3) and Black Friday round 6 against it

> **THE THREE CORE FINDINGS, as of guide v1.3.** 1. SCENE TIME: Rick has 10 to 53 % of shots under 2 s, 20 to 47 % over 4 s, median 1.93 to 3.97 s; long shots are packed one-takes; camera moving on 84 to 96 % of frames. 2. MUSIC: bed mean 14.4 to 18.6 dB under the voice, -14 LUFS, no ducking, bed level std 2.3 to 4.0 dB. 3. SETS AND BODIES: torso 1.00 head widths, legs 1.25 to 1.28, total 3.2 to 3.35, noodle arms, mitten hands, no fingers; outline thin toward the light, about twice as thick away from it; hero props heavily outlined [single].

Owner direction since Nov 20: clone Rick's style, characters included. Evidence: `new-analysis-2/` (VERIFICATION_v3_2026-11-20.md, BF_CHANGE_REPORT_2026-11-20.md, black-friday-round6/).

## L. Round 6 against the v1.3 ranges (same trackers and cut scan as on Rick's videos)
| # | measure | Rick, 7 videos | round 6 | in or out |
|---|---|---|---|---|
| 1 | median shot length | 1.93 to 3.97 s | 2.53 s | in |
| 2 | shots under 2 s | 10 to 53 % | 26 % (6 of 23) | in |
| 3 | shots over 4 s | 20 to 47 % | 13 % (3 of 23) | OUT (too few long takes) |
| 4 | longest shot | one-takes 9.5 to 14.7 s | 4.55 s | OUT |
| 5 | first join | none in the first 3 s (6 of 7) | hard cut at 2.97 s | OUT (by a frame) |
| 6 | camera moving share | 84 to 96 % | 86 and 84 % | in (bottom edge) |
| 7 | camera moves per minute | 21 to 34 | 25.7 and 26.7 | in |
| 8 | fast zooms per minute | 10 to 24 | 8.2 | OUT |
| 9 | fully still camera run | 0 to 8 f (pacing tool) | whole shot f1057-1123 still (57 f) | OUT |
| 10 | mix loudness | -14.0 to -14.1 LUFS | -14.1 | in |
| 11 | true peak | -1.9 to -2.2 dBTP | -1.8 | OUT (0.1 dB) |
| 12 | torso / legs, head widths | 1.00 / 1.25 to 1.28 | 0.63 to 1.07 / 0.73 to 1.23 (round 6 visual report, ±10 %) | OUT (legs and most torsos short) |
| 13 | arms | curved noodle, no fixed elbow | straight card | OUT |
| 14 | head outline | 3.1 to 3.7 % lit side, about 6 % shaded side | even 2.3 % | OUT |
Count: 6 in, 8 out. Motion timing was not measured on round 6.

## M. Earlier ledger statements this run corrects
| earlier statement | correction | why |
|---|---|---|
| "at most 26 % of shots over 4 s" (rule 230, entry J.1) | Rick's range is 20 to 47 %; round 5's cut to 18 % went past the low end | 7 videos instead of 5 |
| "every arm is one straight segment; Rick 50 to 95 degree elbows" (entry J.3, rule 253) | Rick's arms are curved noodles with no fixed elbow (85 of 113); straight cards are still wrong, jointed elbows are not the fix | two measurers, 149 character sheets |
| torso range 0.72 to 1.05, legs 0.93 to 1.31 | medians 1.00 and 1.25 to 1.28; total height 3.2 to 3.35 | larger sample (78 and 76 torsos) |

## N. Lessons recorded
| gap | cause | rule |
|---|---|---|
| characters built to a band that was too short | band came from 2 videos and one measurer | 252 revised, 280 new |
| elbows added where Rick has none | "bent arm" was read as a joint | 253 reversed |
| long takes cut away in round 5 | over-4-s band was too narrow | 230, 233 revised |
| few big camera beats | no rate was written down | guidance G2 |

Next ledger entry: Black Friday round 8 (clone cast), same table.

---
## O. Ledger entry 2026-11-20 (next loop): the uncertain fields measured again (guide v1.4)
THE THREE CORE FINDINGS (see guide v1.4 top block): (1) scene time: 10 to 53 % shots under 2 s, 20 to 47 % over 4 s, median 2.83 s, camera moving 80 to 98 % of frames, dissolves median 8 f smoothstep; (2) music: bed 14.4 to 18.6 dB under voice, -14.0 to -14.1 LUFS, no ducking, bed std 2.3 to 4.0 dB, full swing 7 to 12 dB +-4 [uncertain]; (3) sets and bodies: torso about 1.0 H, legs 1.1 to 1.3, total 2.9 to 3.35, noodle arms, mitten hands, no fingers.
Owner rule added Nov 20: 99 % stays the rule bar; 75 % or more becomes guidance with the rate printed; under 75 % after three methods stays uncertain.
### O.1 Gaps closed or narrowed by this loop
| gap | state before | state after |
|---|---|---|
| camera pan and tilt sizes | 41.7 and 35.4 % tracker agreement | 77.6 and 75.5 % (guidance) |
| dissolve length | two fits 88.6 % within 2 f | three fits: all agree 76.5 %, at least two 98.0 % (guidance) |
| head fill width | 62.7 % | 77.8 % (A vs A2), 78.9 % (A vs B) (guidance) |
| human motion timing | 54 to 62 % within 2 f | 75 % reached at +-3 f start and +-4 f end (guidance, post-hoc window) |
| bed swing tool disagreement | 4 of 7 videos disagreed | cause found (gating inside the 3 s window), tools agree within 0.32 dB; true swing still +-4 dB |
### O.2 Gaps that stay open (uncertain after three methods; results in new-analysis-3/*/REPORT.md)
Camera scale 70.3 % and roll 62.0 %, foreground layer and parallax; per-item character build fields; motion point-tracking tools (18 to 48 %); asset easing and tool timing; key, tempo, loop, SFX onsets. Camera total 74.1 %, just under 75.
### O.3 Corrections to earlier ledger statements
Legs 1.28 and total 3.35 become legs 1.1 to 1.3 and total 2.9 to 3.35; "longest still run 0 to 8 f" becomes tracker-dependent, use "under 1 s"; "key D minor 5 of 7" becomes uncertain; tempo range 75.6 to 104 BPM; camera moving share 80 to 98 %.
### O.4 Black Friday
Paused by the owner; nothing rebuilt. The round 8 change list is in the final reply of this loop and in RULES_CLONE_v2.md.
Next ledger entry: blind-check score and Black Friday round 8 against v1.4.

---
## P. Ledger entry 2026-11-21 (loop 3): 3D camera solve and two-person hand-labelled actions (guide v1.5)
THE THREE CORE FINDINGS (guide v1.5 top block): scene time (shots, one-takes, camera moving 80 to 98 %, dissolves median 8 f), music (bed 14.4 to 18.6 dB under voice, -14 LUFS, std 2.3 to 4.0 dB, swing uncertain), sets and bodies (torso 1.0 H, legs 1.1 to 1.3, total 2.9 to 3.35, noodle arms, mitten hands, no fingers).
| item | result | status |
|---|---|---|
| 3D camera solve, two solvers on 192 real moves | scale 47.4, roll 46.4, pan 27.6, tilt 27.6, layer ranking 12.5, parallax 15.6 | UNCERTAIN; synthetic known answers pass for S1 on scale/roll/pan/tilt, fail on layers and parallax |
| hand-labelled actions (3 blind labellers, 100 windows) | start within 2 f 80.3 to 81.7 %, end 75.5 to 78.6 % (items both found); type 68 to 71 %; same set found 68.8 % | GUIDANCE (timing), UNCERTAIN (type, completeness) |
| face change / gesture / mouth change travel (consensus) | 3 f / 4 f / 4.5 f | GUIDANCE |
Gaps still open: true camera scale, roll and parallax for long moves; locked-camera action timing (only 5 of 20 planned still windows were truly still); a stable action vocabulary (labellers hardly used "snap").
Corrections: motion window ±3/±4 f of v1.4 becomes ±2 f for items both people found; push-in scale median 1.38 becomes about 1.28.
Black Friday: paused; nothing rebuilt.
Next ledger entry: Black Friday round 8 against v1.5.

---
## Q. Ledger entry 2026-11-21 (loop 4): named actions, body mechanics, asset physics, camera layers retry, music (guide v1.6)
THE THREE CORE FINDINGS (guide v1.6 top block): scene time (shots, camera moving 80 to 98 %, dissolves 8 f, quick named actions), music (bed under voice, -14 LUFS, louder at the payoff in 6 of 7; tempo/key/mood inferred), sets and bodies (torso 1.0 H, legs 1.1 to 1.3, noodle arms, mitten hands, no fingers, cutout bodies).
| item | result | status |
|---|---|---|
| named actions evident in the 7 videos | sneak absent; run, stumble, carry, catch, wave thin; 16 evident | inventory, 91.7 % spot check |
| action timing, two blind labellers (176 items) | start within 2 f 94.3 %, end 84.7 %, both 80.7 % | GUIDANCE |
| action word / easing | 58.0 / 68.2 % | UNCERTAIN |
| body mechanics yes/no fields (squash, anticipation, overshoot, feet) | 92.6 to 97.2 % | GUIDANCE |
| joint angles, stride, cadence, loop length | too few readable pairs | UNCERTAIN |
| assets: start and end within 2 f (124 items) | 65.3 % (77.4 % at +-4 f) | UNCERTAIN / GUIDANCE (post-hoc) |
| inference test (10 hidden actions) | duration 7/10, limbs 7/10, easing 3/10 | [INFERRED] |
| camera two solvers, 192 real moves (second attempt) | scale 53.1, roll 43.2, pan 27.1, tilt 27.6, layer ranking 12.0 | UNCERTAIN |
| music tempo / loop / beat-energy two tools | 4/7, 5/7, 5/7; key, mood, genre fail known answers | UNCERTAIN, [INFERRED] build values |
Gaps still open: camera scale, roll, layers and parallax; joint angles and strides; asset gravity/rotation numbers; mood, genre and key by ear.
Corrections: none to earlier ledger rows beyond the v1.6 addendum table ba.
Black Friday: paused; nothing rebuilt. Next ledger entry: Black Friday round 8 against v1.6.

---
## R. Ledger entry 2026-11-21: Black Friday round 9 (bf13, first Rick-clone build) against guide v1.6
THE THREE CORE FINDINGS (guide v1.6 top block): scene time (shots, camera moving 80 to 98 %, dissolves 8 f, quick named actions), music (bed 14.4 to 18.6 dB under voice, -14 LUFS, std 2.3 to 4.0 dB, louder at the payoff), sets and bodies (torso 1.0 H, legs 1.1 to 1.3, noodle arms, mitten hands, no fingers, cutout bodies).
Video: final/round9/bf_r9_2k.mp4 (sha256 ebb5d072d345ce44eb67731233c513da0583d28ac3e763956671bcf1bb096ddb), render package mvp-media 18bece2 (bf.blend sha256 4512abde...), clips a62d910. Measured by an independent measurer with the round-5 tools (pacing.py, audio.py) plus cam4_track, camstats, transitions.py, dissolve_curve.py, captions.py, au_bed.py, au_keytempo.py and camstill.py. Full method notes: final/round9/verify/ledger_report.md. Narration timed on word times +0.1 s (the mix delays the VO 100 ms); rows 11, 12, 24, 25 also give the unshifted values there.
| ledger entry | build | Rick range | result | still open | evidence |
|---|---|---|---|---|---|
| 2026-11-21 | Black Friday round 9 | 7 videos, latest guide ranges (v1.3-v1.6) where one exists, else section I | 24 inside, 12 outside, 5 not scored (round 5: 22 / 15 / 4). Five-verifier rubric: 105 PASS, 11 FAIL, 1 not scored of 117 rows; visual closeness about 72 % | long packed take, events inside shots, flat plain set surfaces, caption dwell, weak low pulse | this entry |

| # | measure | Rick range [source] | R5 | R9 | in? |
|---|---|---|---|---|---|
| 1 | average shot s | 2.65-4.54 [I] | 2.65 | 2.92 | in |
| 2 | median shot s | 1.93-3.97 [v1.3] | 2.59 | 2.62 | in |
| 3 | shortest s | 0.07-1.20 [I] | 1.23 | 1.40 | OUT |
| 4 | longest s | one-takes 9.5-14.7 [v1.3] | 4.48 | 5.57 | OUT |
| 5 | P10 s | 0.87-1.52 [I] | 1.41 | 1.585 | OUT (hair) |
| 6 | shots/min | 13.2-22.6 [I] | 22.6 | 20.55 | in |
| 7 | share <2 s | 0.10-0.53 [v1.3] | 0.23 | 0.20 | in |
| 8 | share >4 s | 0.20-0.47 [v1.3] | 0.18 | 0.25 | in |
| 9 | joins/10 s | 2.03-3.60 [I] | 3.60 | 3.25 | in |
| 10 | first join in 3 s | none (6 of 7) [v1.3] | yes | no (5.57 s) | in |
| 11 | payoff visible / starting s | 0.93-2.98 / 1.57-5.37 [I] | 1.50 / 2.12 | 2.00 / 1.77 | in |
| 12 | payoff cuts/min | 9.9-39.6 [I] | 30.0 | 20.0 | in |
| 13 | hard/fast joins | 0-19 [I] | 7 | 5 | in |
| 14 | dissolve median f | 8 (5-12) [v1.4] | 8 | 8 / 8.5 visible | in |
| 15 | events/s | 1.49-1.78 [I] | 1.27 | 1.16 | OUT |
| 16 | camera events/min | 64-87 [I] | 70 | 58.6 (v1.4 tracker moves/min 24.7 / 26.7: inside 18.6-28.3) | OUT |
| 17 | visual changes/min | 169-213 [I] | 167.5 | 147.9 | OUT |
| 18 | camera moving share | 0.80-0.98 [v1.4] | 0.74 | 0.897 / 0.882 | in |
| 19 | cards/word | 0.77-0.85 [I] | 0.79 | 0.773 (build 0.81) | in (edge) |
| 20 | dwell mean s | 0.32-0.35 [I] | 0.37 | 0.376 | OUT |
| 21 | dwell P90 s | 0.53-0.57 [I] | 0.60 | 0.63 | OUT |
| 22 | words/s | 3.37-3.85 [v1.3] | 3.42 | 3.42 | in |
| 23 | cuts/sentence | 0.78-1.36 [v1.3] | 1.40 | 1.27 | in |
| 24 | joins within 3 f of phrase | 0.22-0.47 [I] | 0.71 | 0.42 (unshifted 0.74) | in |
| 25 | end after last word s | 0.27-0.89 [v1.3] | 0.92 | 0.82 | in |
| 26 | mix LUFS | -14.0 to -14.1 [v1.3] | -14.1 | -14.0 | in |
| 27 | LRA | 2.2-2.9 [I] | 2.6 | 2.5 | in |
| 28 | true peak | -1.9 to -2.2 [v1.3] | -1.8 | -2.0 | in |
| 29 | VO stem LUFS | -14.2 to -14.4 [v1.3] | -14.25 | -13.99 [method differs] | OUT (hair) |
| 30 | VO-music mean dB | 14.4-18.6 [v1.3] | 18.3 | 17.27 | in |
| 31 | closest approach | [uncertain] | 11.5 | 9.29 / p5 11.8 | not scored |
| 32 | bed range | [uncertain] | 13.8 | 12.31 | not scored |
| 33 | ducking dB | -0.3 to +1.3 [v1.3] | 0.1 | -0.09 | in |
| 34 | key | [uncertain] | F maj | F maj (tool), D minor build | not scored |
| 35 | tempo | [uncertain] | 95.7 | 95.7 / 96 | not scored |
| 36 | energy <250 Hz | 56-69 % [I] | 55.9 % | 61.9 % | in |
| 37 | perc:harm | 0.51-1.42 [I] | 0.19 | 0.222 | OUT |
| 38 | caption cap / baseline | 53-56 px / 71.67 % [I] | not measured | 56 px / 71.7 % | in |
| 39 | surface detail | 75-142 [I] | 17.9 | 14.2 [method differs] (visual verifier, other patches: median 104 overall, plain walls/floors 31) | OUT |
| 40 | set-edge line | [uncertain] | [uncertain] | not re-measured | not scored |
| 41 | torso / legs H | 1.0 / 1.1-1.3 [v1.6] | 0.80 / 0.74 | 1.02 / 1.32 [one measurer] | OUT (legs, hair) |
Count: 24 inside, 12 outside (3, 4, 5, 15, 16, 17, 20, 21, 29, 37, 39, 41), 5 not scored (31, 32, 34, 35, 40). Misses by a hair: 5, 29, 41. Rows 31-32 were "in" in round 5 and are now unscored because v1.3+ classes bed extremes and swing as [uncertain]; the rule-grade replacement (bed std 2.79 dB) is inside 2.3-4.0.

Render-spec scorecard (RENDER_SPEC_v1.4 G + v1.5 G): 13 PASS, 1 FAIL, 1 [uncertain], 2 N/A. FAIL: still run over 1 s: Rick's trackers read 54 f near-still in S11 1055-1120 (drift about 0.04 % W/f vs 0.05 threshold) while the Blender probe says the camera never holds over 30 f (longest 10 f): the two methods disagree. [uncertain]: key (tools read F major, build D minor).

Three core findings on round 9:
1. SCENE TIME: mostly closed (shares, median, dissolves, moving share inside). Open: no packed long take (5.57 s vs 9.5-14.7), events inside shots 1.16/s, S11 slow drift reads as still to Rick's trackers, caption dwell long.
2. MUSIC: closed on every rule and guidance number (17.3 dB under VO, std 2.79 dB, no ducking, +7.7 dB at payoff, 10 s loop, 96 BPM). Open: weak low pulse (perc:harm 0.22); key [uncertain].
3. SETS AND BODIES: bodies nearly closed (torso 1.02, legs 1.32, no fingers, plum ink; on screen low cameras stretch legs to 1.35-1.70 per the visual verifier; ink drifts to magenta/crimson in S03/S05/S09-S14; most arms near-straight). Sets open: plain walls and floors flat (detail 14-31 vs 75+).
Lessons: (a) bedcheck.py/sfxcheck.py downmix stereo stems with -ac 1 and read 3.01 dB hot; measure channel 0 or average channels (audio verifier). (b) softcuts of 7-8 f are not seen as joins by either cut scan. (c) slow drifts under 0.05 % W/f count as still on Rick's trackers; use the tracker threshold, not Blender motion, for the still-run rule.
Corrections: none to earlier ledger rows.
Next ledger entry: Black Friday round 10 against v1.6 (or later).

## S. Ledger entry 2026-11-22: owner review of the Detroit and Cape Cod extra videos (script outline, cast heads, time-jump prop, music)
Written by the coordinator thread "Redesign weekly video schedule". This entry records OWNER REVIEW notes and script checks, not verifier measurements; the verifier comparison for these two videos is appended as a later entry when their reports are signed off.
Three core findings (unchanged from guide v1.7): 1. SCENE TIME. 2. MUSIC. 3. SETS AND BODIES.
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Script beats off the outline | Cape Cod doubter line at about 23 s (window 8-15 s); a group in place of one protagonist; owner: "follow the reference guide outline more strictly next time" | 323, 325 | open until the next script passes the gate |
| VO pace | Detroit VO outside 3.4-4.1 words/s, re-recorded | 324 | closed for Detroit by re-record [builder report, not re-measured by me] |
| Cast heads | Detroit opening: big beard (middle left), dark long-hair slab on the woman (middle right); owner rejects both for all future characters | 326 | open; owner to pick from the options sheet |
| Time-jump prop | Detroit about 44 s: year poster shows once, then a bare wall while the years run on | 327 | open; fix in the Detroit re-edit |
| Music taste | Owner dislikes the Detroit bed (rule numbers for level were not the complaint) | 328 | open; two or more options to be offered |
Reading against the core findings: the script and prop gaps sit under SCENE TIME (what is on screen when a word lands); the cast gap sits under SETS AND BODIES, and it is an owner preference, not a difference measured against Rick; the music gap is taste inside the MUSIC rules, where tempo, key, mood and genre were already [INFERRED].
Corrections: rule 173 and guide a3 give "reveal at 50-85 %"; the later five-video section of the guide gives the turn at 70-73 % and the reveal up to 90 %. The script gate (rule 325) uses turn 70-75 % and reveal 70-90 %.
Next ledger entry: Detroit and Cape Cod verifier results against guide v1.8.
S.1 (2026-11-22, 2:06 PM CT) Cast heads row updated: the owner approved all six looks on the options sheet (men D1 clean-shaven, D2 slim mustache, D3 light stubble; women M1 side-part bob, M2 ponytail, M3 top bun) and banned the big beard and the long-hair slab. Rule 326a. Status: rule settled; open until the Detroit re-edit shows the new heads.
S.2 (2026-11-22, 3:56 PM CT) New gap, SETS AND BODIES: the Washington, D.C. cast sheet showed characters with NO ARMS (owner's note; I have not opened that sheet myself). Owner: Rick's cast and style are mandatory, not an attempt. Contributing cause: rule 326's "all heads side by side" allowed a heads-only reading. Rule 329: whole characters on every cast sheet beside Rick reference frames, missing-limb check blocks render, pack and owner preview, coordinator checks the sheet first. Status: open until the D.C. sheet is redone and passes.
S.3 (2026-11-22, 4:01 PM CT) Process gap behind S.2 and the SETS AND BODIES finding: cast, props and sets were built without being compared with Rick's frames first, so differences were found only after rendering (flat walls in round 9, the armless D.C. sheet). Owner asks for mock-ups beside Rick references for cast AND assets, strict reliance on every document, and the feedback loop after every render. Rule 330. Status: open until the first build with a complete REFERENCE_SHEETS/ folder.
S.4 (2026-11-22, 4:06 PM CT) SETS AND BODIES, limb and torso build (Detroit builder vs Rick video 10 frames 606 and 771; one measurer, two frames, H = head width): legs ours 3.8 % H single stroke vs Rick about 6.5 % H filled outlined tubes; arms ours about 1.4x too thin (Rick about 5.5-6 % H) with smaller mittens; torso ours an egg 0.90 by 1.0 H vs Rick a rounded capsule about 1.05 H tall by 0.85 H wide with clothing detail; head and totals match. Rule 331 [G, provisional]. Status: open; needs a second measurer and the rebuilt cast.py on Detroit, Cape Cod and D.C. Earlier ledger rows calling bodies "nearly closed" (entry R) measured lengths only, not limb width or torso shape.
S.5 (2026-11-22, 4:53 PM CT) SETS AND BODIES, faces: our casts used 3 or 4 expressions; Rick uses 14 or more per video (guide line 87; 868 labelled face changes in 7 videos). A 51-face library now exists (expression-library/, code commit 91d1fe0 on claude/project-thread-v7vnb2). Rule 332. Known gaps: old brows sat on the hairline and vanished (library brows 40 px lower); Rick's eyes read slightly larger than Detroit's; 5 faces INFERRED (under 3 labels). Status: open until a rendered video passes the face-use counter.
S.6 (2026-11-22, 5:11 PM CT) SETS AND BODIES, face and headwear detail (owner's observation of Rick; not yet measured by us): Rick's mouths sit off-centre and asymmetric, his hairstyles and facial hair are varied and distinctive, and hats, shades and worn props sit at a three-quarter tilt that gives depth. Ours: centred symmetric mouths, few hair looks, flat front-on hats. Rule 333 (interim; numbers pending the expression-library thread's analysis). Correction to S.1: 326a's "only these six looks" clause is revised by 333; the two rejected designs stay banned. Status: open; all three videos in progress (Detroit, Cape Cod, D.C.) are to adopt it.
S.7 (2026-11-22, 5:20 PM CT) Follow-up to S.6 with evidence (394 head crops from all 24 Rick videos, expression-library/round2/; one thread, not cross-checked): Rick's characters are mostly turned with the mouth off-centre toward the turn; hats are tilted perspective props; hair and facial hair come in many distinct shapes. Ours: front-on faces, flat hats, six plain looks. Rule 333a (turn 0.3-0.8 on at least half the characters in multi-character shots; hat tilt 4-12 degrees; a 12-item facial hair set and 9-item hair set pending the owner's approval item by item; unique combinations). Remaining gaps: Rick's hats are taller, his hair fuller and lower; sideburns INFERRED; fullbeard the weakest match. Status: open.
S.8 (2026-11-22, 5:28 PM CT) Owner's review of the round-2 benchmark: 11 items approved as drawn (6 mustaches, whitebeard, stubbledots, sidepart, topknot, beanie3d) plus turned faces and off-centre mouths; 14 items to redraw closer to Rick (goatee, king, fullbeard, spiky, curly, cowlick, messy, bowl, bangs, trucker, bowler3d, tophat3d, cowboy3d, flatcap3d: weak shapes, hair poking out of hats, and two items benchmarked on the wrong reference); sideburns and afro banned. Lesson: a reference frame must show the same item (fullbeard and afro were matched to masked robbers). Rule 333b. Status: open until the round-3 sheet is approved.
S.9 (2026-11-22, 5:52 PM CT) Owner approved the round-3 redraw of the 14 held items (expression-library/round3/; code 5d8d84e): S.8's redraw list is closed on the sheet, open until a rendered video shows them. New standing rule 334: the library is used by every build and extended, from Rick references, whenever a video needs something it lacks; new items are listed on the owner's review page. Target restated by the owner: a complete copy of Rick's style.
S.10 (2026-11-22, 6:20 PM CT) SETS AND BODIES, head tone and feature size (360 Rick heads, 24 videos, expression-library/round4-proposal/; one thread): Rick's skin is near-white tinted by the scene light (peach in warm videos, about 250,230,208; near-white in daylight; bluish in cool videos), ours was plain white with cool shading; Rick's lidded eyes are about 1.45x ours and his brows about 1.6x ours. Owner chose both changes. Rule 335 (revises the pure-white-heads rule). Correction to earlier guide text that fixed heads as pure white. Status: open until measured on rendered frames; mouth scale x1.3 is INFERRED.
S.11 (2026-11-22, 6:52 PM CT) Follow-up to S.10, Cape Cod finding F25: the AgX Punchy view transform turned raw rick_warm skin grey on screen (about 226,222,217). A pre-compensated texture 255,214,178 renders at G/R 0.91, B/R 0.84 against Rick 0.92, 0.83. Rule 335a: skin is tuned and measured on a rendered frame per set, never taken from the preset. Status: closed for Cape Cod's S16 test frame [builder's measurement]; open for the other sets and videos.
S.12 (2026-11-22, 9:39 PM CT) SETS AND BODIES, body lengths. A conflict was reported between the verifier's ranges (torso 1.00, legs 1.25-1.28, total 3.2-3.35 head widths) and rule 331 (torso 1.05). There is none: both are in head widths and agree; the guide's numbers are two-measurer medians on about 77 characters each, 331 adds widths and shape. Correction: the core-findings block's "head height" should read head width. Detroit on screen: torso 0.79-0.85, legs 0.96-1.06, total 2.75-3.08, inside Rick's per-character range (0.72-1.05; 0.93-1.31) but below a video median floor of 0.90 and 1.15, so the cast is short. Rule 336 sets a sheet build target and an on-screen acceptance band. Status: open until Detroit's rebuilt cast is measured on its sheet.
S.13 (2026-11-22, 9:46 PM CT) Definitions for S.12 (rule 336a): limb width includes the outline (target 6.0-7.5 % of head width, accepted 5.0-8.0 %); torso width is the widest row and must be in the middle third (0.6-0.85, heavy 0.9-1.2). Gaps on the shared rig: legs 7.9 % (over target, inside the accepted band); pear torso with the hem as widest row at 0.95 (fails shape). Cape Cod cc4 ships its Tuesday slot with both logged. Limb width still rests on one measurer plus the guide's 5-7 % line.

## T. Ledger entry 2026-11-23: Detroit Thanksgiving video, round 10b (det10b + post pass), against guide v1.19; coordinator sign-off
File: extra-videos/mon-detroit/det_r10b_2k.mp4, 1440x2560, 1,652 frames, 55.07 s; video stream sha256 3f1fbab3...ee58, audio a8dc688f...9a96 (the shared folder rewrites the mp4 container, so file hashes differ; stream hashes checked by me). Owner approved at Gate 2 and approved scheduling for Mon Nov 23 (his message Nov 22, 11:55 PM CT). Numbers below are the builder's and its verifiers' (reports in verifier-reports/r10 and r10b); I checked the file, the reports and the stream hashes, not the measurements. The independent recheck audited the first r10b pass; the delivered second pass changed only the ink key and was probed by the builder alone.
Three core findings on this video:
1. SCENE TIME: must-have met (38 % of shots under 2 s, 24 % over 4 s, camera moving on 88-94 % of frames, 3.43 words/s after pause cuts, marginal: 3.38 by script count). Open: longest shot 6.92 s (Rick one-takes 9.5-14.7 s), one whip pan, frontal eye-level sofa row in S01/S20 (rule 345).
2. MUSIC: -14.0 LUFS, -1.9 dBTP, VO-to-bed gap 15.2 dB (3 s mean) / 14.57 integrated, no ducking (the +4.69 dB reading is the end hold, rule 343). Open: payoff hit only +2.7 to +3.2 dB over the bed (rule 319 shortfall; 342 forbids a bed dip). Owner disliked the first bed; replaced after his pick.
3. SETS AND BODIES: all eight body parts present on all 19 characters (castcheck PASS); 32 distinct faces on 89 heads (rule 332 floor 14); hair, facial hair and hats from the approved library. Open: bodies short (sheet 0.88-0.89 / 1.12 / 3.00 head widths against 0.95-1.05 / 1.20-1.30 / 3.2-3.35; on screen 0.79-0.85 / 0.96-1.06); arms read as straight sticks; pear torso and 7.9 % legs (336a); ink line cores still dark red in about 9 warm-lit shots (rule 308 probe FAIL, 36-49 % of rays; rule 341 moves the fix to render time); hands do not touch brush, pen, cash or plug (346).
Other: 21 of 41 Rick ledger measures inside range. Script: "Richards" spoken twice and five numbers; "$8,000" is disputed and must not be repeated as fact in post text (337).
Rules written from this video: 337-352; owner's new asks 353 (face angle changes within a scene) and 354 (arm motion variety), numbers pending research on Rick's videos.
Sign-off: accepted for posting on the owner's Gate 2 approval with the exceptions above listed; none is fixed without a re-render or a new VO.
Next ledger entry: Cape Cod (cc4) and Washington, D.C.

### Entry T.1 (2026-11-23, 2:10 AM CT): Detroit r10b, skin colour after the grade (F29)
Found after sign-off by the Cape Cod builder. The post grade solver chose saturation gain 2.4 on four pale shots (S01, S06, S20, S21); face medians moved from raw G/R 0.91, B/R 0.85 to graded 0.81 / 0.68, so faces read peach-orange against Rick's near-white skin (rule 335a target 0.92 / 0.86). The verifier missed it because skin was probed on raw frames only. Owner decision: r10b stays as approved and scheduled (no r10c); the fault must never recur.
Rule written: 355 (skin-hued pixels keep saturation gain at most 1.0; graded-frame face medians within 0.04 of the 335a ratios and within 0.04 of the raw clip, per shot, blocking). Fix in Detroit post.py (v5jm25 3e6c918; S01 f30 test reads 0.91 / 0.85 at gain 2.4) and Cape Cod post_cc.py; D.C. builder told. Added to Entry T's exception list for r10b.

## U. Ledger entry 2026-11-23: face turns and arm motion, Rick research (thread "Add Rick-style face turns and arm motion"); owner approved 2:06 AM CT
Not a video measurement: a Rick study that closes the "numbers pending" parts of 353 and 354. Evidence: face-turns-arms/README.md, rick-strips/, side-by-side/; page https://claude.ai/artifact/BPoRZ6XZqY4Zjfuju193Ai.
Three core findings: this sits under SETS AND BODIES (how characters move), and under SCENE TIME (a turn or gesture lands on a narration beat).
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Faces hold one angle for a whole shot | Rick changes a head angle about every 13 s (34 labelled re-angles in 441 s, a floor); 22 turns checked: 11 snaps, 5 with one in-between, 6 graded over 3-8 f; faces slide 6-16 % of head width | 353a | open until a rendered video shows it; rig code mvp-media claude/project-thread-ymnxtb 0c63df2 (opt-in "turns", lib.turn) |
| Arms repeat one bent rotation-raise | Rick: 144 arm actions in 7 videos (1 per ~3 s, 7-15 kinds per video), snaps median 2 f, tweens median 7 f, anticipation 8 %, settle 15 %, elbows 45-180 deg | 354a | open until rendered; 14 pose drawings (opt-in "poses", lib.gesture) |
| Turn, arms and body as one movement | Owner Nov 23: "these actions happen simultaneously ... one whole movement"; seen in Rick #14 f114-125 (arm dip and face steps together), #22 f379-385 (head leans while it turns) but not yet measured | 353a(d) interim | open: next research loop (prompt being written) |
Caveats: one labeller for in-between counts (guidance, not 99 % rules); pictures on the page are 2D composites, a Blender test render is pending.
Next ledger entry: Cape Cod (cc4) and Washington, D.C.; the Blender test of 353a/354a.

### Entry U.1 (Nov 23 2026, 2:35 AM CT): Blender test of 353a/354a
- Cloud Blender 4.2.23, Cycles CPU 8 spp, 101 frames 720x1280 in 22 min (PC GPU not used). Script mvp-media claude/project-thread-ymnxtb a34e98e `r5test.py`; demo cast r5demo.json. Video: face-turns-arms/blender-test/r5test.mp4.
- PASS: stepped turn smug R3 -> F with every level 1 frame and the last held 2 frames; left<->right crossing through front; pose cards join at the shoulder (raise, point_out, shrug on both arms, akimbo); 1-frame in-between, settle and 2-frame anticipation show on the planned frames; blinks keep the current angle.
- Not fixed (test scene only): the test's own shadow card shows a faint rectangle edge; no props on pose cards; no back-of-head drawings. Rows "Faces hold one angle" and "Arms repeat one raise" stay open until a real video uses them (coordinated-motion work continues in thread "Build coordinated Rick motion library").

## V. Ledger entry 2026-11-23: coordinated face, arm, torso and leg motion, Rick research (thread "Build coordinated Rick motion library"; owner's go-ahead Nov 23)
Not a video measurement: a Rick study on five videos not used before (#05 #08 #13 #21 #23), 70 strips, two measurers (63 usable by both). Evidence: motion-library/README.md, labels/agreement.json, labels/events.json, REFERENCE_SHEETS/ (23 PASS sheets). Rules 356-364 (RULES_CONSOLIDATED.md sha256 ca49f5f3..., mvp-media claude/project-thread-idjjf0 eb6207d). Rig code mvp-media claude/project-thread-d5lr4u b90b066 (motion.py, motion_combos.json, lib.combo, opt-in). Page https://claude.ai/artifact/BPoRZ6XZqY4Zjfuju193Ai#nov23-coordinated.
Three core findings: SETS AND BODIES (how the cast move) and SCENE TIME (one movement lands on one beat).
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Turn, arms and body as one movement (open from entry U) | Moves-or-not agreement head 84 %, arms 89 %, torso 87 %, legs 95 %; start within 2 f head 80 %, arms 90 %, torso 80 %; head->torso offset median 0 f; arm->head median 0 f (range -6..+5); 47/126 events move 2 or more parts | 356, 357, 359, 362 | open until a real video uses lib.combo; Blender test entry V.1 |
| Legs frozen or walking for no reason | Legs moved in only 5/63 strips; when they do it is a step or weight shift with the lean | 358 | closed by rule; combos keep legs planted unless they say otherwise |
| Head tilt missing from our turns | Tilt is the most common head change (28 of 51 head-change calls); leans 10-30 deg, median about 12 | 360 | open until rendered |
| Arm timing | Median 3 f; anticipation 9/81; settle 0/81; one arm in 49/65 | 361 (updates 354a(b)) | open until rendered |
| Back of head | Rick: plain head disc with the hat, no hair mass, 1-frame snap (#04 f349-350, #05 f577-580) | face key 'back' ([INFERRED], needs owner OK) | owner approval pending |
| Which part leads, turn-kind naming, arm->torso offset | leader 65 %, turn kind 9/20, arm->torso 73 % | 364 [uncertain] | next loop |
Combos: 23 (14 MEASURED, on when a scene calls lib.combo; 9 INFERRED, refused by lib.combo until listed in cast.json "combos_approved" after the owner's OK). Regression: r5test old vs new lib, max pixel diff 0.
Caveats: two measurers on one strip set, so guidance not 99 % rules; offsets come from strips with both measurers marking a move (n 5-29 per pair); pictures are 2D previews until V.1.

### Entry U.2 (Nov 23 2026, 3:25 AM CT): owner's four notes on the r5 test clip -> rule 354b
| Gap | Cause (measured in Blender) | Rule | Status |
|---|---|---|---|
| Arms partly see-through | both arm cards at y -6 mm (coplanar); one arm's transparent canvas dropped the other's ink on some samples | 354b(a) | FIXED on ymnxtb e57354a; build branch v5jm25 still has it |
| Hand sliced by a straight "wall graphic" edge | 14 of 45 pose drawings ran past the 1200 px canvas | 354b(b) | FIXED (canvas 1600, POSE_CLIP stop) |
| Box shadow under each character | ground-blob card cast a sun shadow over its whole rectangle | 354b(c) | FIXED on ymnxtb; v5jm25 still has it |
| Feet clip through the floor | drawn foot bottom at z -16 mm (foot 29 mm tall) | 354b(d) | FIXED (lift 17.3 mm); v5jm25 still has it |
Probe lib.rigcheck: old rig 16 faults, fixed rig 0. Re-render face-turns-arms/blender-test/r5test_fixed.mp4 (101 frames, cloud), before/after sheet before_after_f30_f64.jpg.

### Entry V.2 (Nov 23 2026, 4:55 AM CT): owner review of the inferred moves -> round 7
Owner 3:45 AM CT: loved the measured moves and everything he did not flag; asked for seven reworks (look back must really turn; startle not a fixed face; double take too quick; clap with elbows out under the chin plus sound dashes; a real huff; slow chin taps; a side angle on turn-away), the back of the head fixed, and a jog/sprint with all four limbs.
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Look back did not read as looking back | Rick steps front, 3/4, back with the torso following (#22 f466-473; #03 f80) | 362 combo, new 3/4 back faces back@L/R | redrawn, owner OK pending |
| Startle held one face | Rick: wide-eyed change over 2 f (#23 f1346-1352); impact ticks #14 f570-576; sweat #04 f394 | 362 | redrawn: 4 faces, jump, ticks, sweat |
| Double take too quick (0.8 s) | snap with one in-between (#24 f1034-1036) | 362 | slowed to ~1.5 s with a held blank beat and blink |
| Clap, huff, chin tap had no readable action | owner notes; Rick blow arcs #04 f1464-1497, burst lines #12 f37-38 | 362 | new poses + effect cards (fx channel) |
| Back of head showed a dark cap in the move previews | previews were made before the plain-disc fix; current drawings match the approved expression-page views | none (stale file) | fixed by redrawing the previews |
| No run | Rick run-off leans ~30 deg, arms and legs swing (#23 f1352-1358); speed lines #14 f143-156; dust #12 f1071-1079 | 358 (legs move for runs) | new jog and sprint, INFERRED |
Approved: wave_hello, akimbo_scold (status APPROVED, on by default with the 14 MEASURED). Code mvp-media claude/project-thread-d5lr4u 8f6a0c4. rigcheck now skips planned airborne frames (lib.AIR) so jumps and run air drawings are not floating-foot faults. Rule 330 sheets: motion-library/REFERENCE_SHEETS/round7/ (9 PASS, 2 Rick refs each; body-height check made with jumps, raised arms and run strides taken out, 0.1-2.6 %). Cloud Blender test m7test.py: 0 faults, all nine moves render; the first pass framed three characters too tight, re-rendered with a wider camera (motion-library/blender-test/m7test.mp4).
Task prompts got section Y (schedule thread): combos on by default, owner OK for inferred, at least one library addition per run, rigcheck at 0 faults.

### Entry V.3 (Nov 23 2026, 10:05 AM CT): owner review 2 -> round 8 (+ walk)
Owner 8:46 AM CT: approved startle, huff, jog, sprint, back of head (on by default); asked for five more changes; 9:02 AM CT asked for a walking animation.
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Look back + shrug and turn away: only the head turned | Rick back views show the whole body and feet from behind (#04 f349-350, #05 f577-580); torso follows the head (#22 f466-473) | 362 combo + new 'top' channel (3/4, 3/4 back, back torso cards) and turned/back feet | redrawn, owner OK pending |
| Double take part not apparent | owner; snap with one in-between (#24 f1034-1036) | 362 | glance held 13 f at strong 3/4, longer blank beat, torso + feet swing on the snap, ~2 s |
| Clap hands too low, not touching; dashes touched the body | owner; burst lines #12 f37-38 | 362 + rule 268 exception (FRONT_POSES) | hands meet on the chin line in front of the face; dashes start outside the outline, up and out only (fx clap2) |
| Chin tap too low | owner; #24 f1112-1116 | 268 exception | hand on chin/lower face in front of the face (chin_hi / chin_hi_tap) |
| No walk | #12 f145-205 walk cycle, #23 f1352-1358 | 358 (legs move) | new walk combo: 4 leg drawings x 3 f, one foot always down, legs never cross, arms opposite, 3/4 head + torso; INFERRED timing |
Depths (rule 354b): front-of-face pose cards left -13.25 mm, right -14.75 mm (face -12, head fx -16). Code mvp-media claude/project-thread-d5lr4u 6f394ac. Rule 330 sheets motion-library/REFERENCE_SHEETS/round8/ (6 of 6 PASS, 2 Rick refs each, height 0.1-0.9 %). Cloud Blender test m8test.py: rigcheck 0 faults, 161 frames, motion-library/blender-test/m8test.mp4. Owner page section #nov23-round8.

### Entry V.4 (Nov 23 2026, 12:15 PM CT): owner review 3 -> round-8 moves approved, walk redone (round 9)
Owner 10:49 AM CT: look_back_shrug, turn_away_back, double_take, clap, think_chin APPROVED (on by default, d5lr4u 714b4e0); the round-8 walk "feels unnatural and inhumane": vary stride by situation, better arms (and legs).
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Walk legs: 4 held drawings x 3 f, stiff straight legs | Rick #12 f145-205 redraws legs every 2 f, knees bend as the foot swings | 358 (legs move for walks) | walk v2: continuous cycle on 2s, thigh + shin with a rounded knee, stance foot slides flat then toe-off, swing foot lifts on a sine |
| Squash dip on every step | guide: no squash and stretch on walks | 358 | removed; a 3-5 mm head bob only |
| Arms snapped between 3 pose drawings | guide: the rest arm rotates about the shoulder for walking swing | 354a/356 | channel "swing": rest arms rotate opposite the legs, 6/10/16 deg |
| One stride for every situation | owner; Rick cadences 3.3-27 f/step, median 7.5 | none (owner) | stroll 10 f/step, walk 8, brisk 6 (+6 deg lean), plus walk toward camera |
| Feet skate when the scene slides the body | (test) | 318 (real moves) | slide speed = stride / step frames (m9test walk_move) |
Rule 330 sheets REFERENCE_SHEETS/round9/ (4 of 4 PASS). Blender test m9test.py: rigcheck first found 4 FOOT faults (front-view feet pushed under the floor row by a depth offset), fixed, then 0; 151 frames, blender-test/m9test.mp4. Code d5lr4u b02ede6 (+ front-foot fix). All four walks INFERRED until the owner OKs them on #nov23-round9.

### Entry W (2026-11-23, 2:40 PM CT): process fault, two full D.C. renders queued back to back (rule 365)
Not a picture fault. dc15 (verifier fixes from dc14c) was on the PC GPU when the owner approved five new motion moves (10:49 AM CT). The D.C. builder built dc16 with them and queued it directly behind dc15, before dc15 had been verified; Cape Cod's cc6 waited about 2 h (D.C. FINDINGS F16). Owner, 2:32 PM CT: re-rendering should happen only for critical issues that span the video.
Rule written: 365 (full re-render only on verifier-found render-level criticals; approvals are batched into that round or the next video; no second full render of one video ahead of another video; decide after verifying; smallest fix unit first). Added to both scheduled-task prompt files as section Z.

### Entry V.5 (Nov 23 2026, 3:45 PM CT): owner review 4 -> walk arms (round 10)
Owner 2:31 PM CT: walks okay but the arms swung forward and back at the same time and stayed bent inward; humans swing arms opposite each other, switching with each step; check Rick.
| Gap | Evidence | Rule now | Status |
|---|---|---|---|
| Both rest arms rotated in their own frames by the same angle = mirror flap (both out, both in) | Rick #24 f733-771: trailing-side arm swings across the FRONT of the torso (forward, elbow soft, hand to the belly) and back past the hip; leading-side arm opposite, mostly hidden BEHIND the torso | 354a/356 | walk arms are pose drawings on 2s: trailing arm in front (wa<st>n<k>), leading arm behind the body card (wa<st>f<k>, BACK_Y +2.75 mm), half a cycle apart, forward arm opposite the forward leg |
| Arms kept the curved inward rest drawing | owner | none | the rest arm is not used while walking; back arm nearly straight, forward arm softly bent |
| Walking toward camera | Rick #04 f941-952 sailor: arms hang a little away from the body | none | both arms in front, opposite phase, forward arm bends (wa<st>t<k>) |
Rick walk refs saved: motion-library/rick-walk-refs/ (#24 f733-756 every frame, #04, #10, #12, #03). Rule 330 sheets REFERENCE_SHEETS/round10/ (4 PASS). Blender test blender-test/m10test.mp4, rigcheck 0, 151 frames. Code d5lr4u 1f0bf3c. Walks stay INFERRED until the owner OKs them on #nov23-round10.

### Entry X (2026-11-23, 3:50 PM CT): owner approval of walks v3; two standing rules (366, 367)
Owner, 3:40 PM CT, on the round-10 walk clips: approved ("I like this a lot"); all four walks (walk_stroll, walk, walk_brisk, walk_toward) are on by default from now on. Two gaps he named:
1. Library as a limit. Builds had been told to use only catalogued moves. Rule 366: the library is a floor; a move a scene needs is made from Rick references (inference allowed, labelled), added to the library in the same run, usable in that video and judged at Gate 2; builders and verifiers must catch their own faults.
2. Overlapping shadows. When characters walk close together their ground shadows cancel or flicker where they overlap (seen on the walk review clips). Rule 367 (blocking check); rig fix owned by the motion-library thread. No probe existed for this; one is specified in 367 with an [INFERRED] threshold.

### Entry X.1 (2026-11-23, 4:20 PM CT): new moves are previewed before the render (rule 366a)
Owner, 4:11 PM CT, on the coordinator's reading in 366(c): he wants to see a new move before rendering starts, so render time is not spent on a move he does not prefer. 366(c) is replaced by 366a: 2D sheet plus a quick Blender clip beside the Rick frames, approved by name before the full render; if no answer by the render start needed for the post slot, the closest approved move is used and the new one waits for a later video.

### Entry X.2 (2026-11-23, 4:25 PM CT): the preview never holds the render (rule 366b)
Owner, 4:12 PM CT, one minute after 366a: start the render when it is ready; his answer on a new move counts only if it comes before the render actually starts; with no answer, render with the new move. 366b replaces 366a (2) and (3): preview posted early, render never held, rejected-in-time moves swapped for the closest approved one, unanswered moves rendered and named NEW at Gate 2.

### Entry V.6 (2026-11-23, 4:25 PM CT): ground-shadow fix and the rule-367 probe tested (round 11)
Cause of the owner's "overlapping shadows disappear or glitch": every character's ground blob was a transparent card at the same height (z 0.004 m), so where two blobs overlapped Cycles fought between two coplanar cards and the overlap tore or went light. Fix (mvp-media claude/project-thread-d5lr4u 5b08bf3, lib.py _shadow_z): each character's blob gets its own height, 1.3 mm apart (2.5-6.4 mm above the floor, under every card); rigcheck SHADOW_OVERLAP fails any two overlapping blobs less than 1 mm apart in height (old setup: 3 faults on the round-11 walk test; new: 0).
Rule 367 probe, tested (d5lr4u 94946ea; lib.shadow_pairs, lib.shadow_only_pass, shadowcheck.py). The first probe (5b08bf3) sampled the floor midway between any two characters within 0.9 m and failed the fixed render as often as the broken one (77 pair-frames: old 45 FAILs, new 30), because that midpoint is open floor, and because legs, ink and furniture cross the sample windows (DC thread, dc16: 100 false FAILs on blobs behind tables and crates, plus an out-of-memory kill from caching 346 2K frames). Probe now: (1) only pairs whose blobs really overlap; (2) sample M = centre of the overlap, and references A / B = M mirrored through each blob's centre (each blob alone at the same falloff); (3) read a shadows-only probe pass (character cards and ink hidden from camera and sun, 50 %, 8 samples, close-pair frames only), never the delivery frames; (4) a reference inside a third character's blob or behind a set mesh (ray cast, character cards stepped through) is dropped; (5) one frame cached at a time. FAIL when the overlap is lighter than the darker single blob by more than 10 % of that blob's darkness, or its darkness jumps more than 10 points frame to frame.
Calibration, round-11 walk test frames 27-60, 69 overlapping pair-frames: before the fix 5 FAILs (holes 15.0-23.1 %, flicker jumps 12.3-17.2 points); after the fix 0 FAILs (overlap always at least as dark as either blob; worst jump 5.9 points). The 10 % limit sits between the two, so it stays; it is tested on one clip with three characters, so it is guidance-level until a second video's probe agrees. On the delivery frames (characters visible) the probe cannot tell the two apart (legs cover the holes), which is why rule 367 must read the shadows-only pass. Before/after still: Rick Turns and Gestures page, section "Round 11".

### Entry Y (2026-11-23, 7:45 PM CT): process fault, "PC asleep/offline" was wrong (rule 368)
Not a picture fault. On Nov 23 two PC dispatches returned parked / served:false and both jobs started within minutes (dc15 at once, dc16b at 5:16 PM CT). The tool's "may be asleep" wording was passed between threads and reached the owner as the PC being offline. It never was: sleep is disabled on his PC. The only real gap (about 5:13 PM to 7:16 PM CT before Cape Cod's cc6c) was a package announced before it was pushed. Source: Detroit FINDINGS F30.
Rule written: 368 (parked = idle; dispatch with start_remote_control; five-minute status check, one re-dispatch, then alert with the exact state; never say asleep or offline unless the server marks the device offline; builders report their real queue state; a package is "ready" only once pushed). Section AE in both scheduled-task prompt files.

### Entry Y.1 (2026-11-23, 7:50 PM CT): render-start faults are fixed by the sender (rule 368a)
Owner, 7:37 PM CT: full permission to troubleshoot and make renders start. Rule 368a: after a failed five-minute check the builder or run fixes the start itself (re-dispatch, status and job log, package pushed and pulled, paths, Blender, GPU, RAM, stuck earlier job) and alerts him only if it cannot, with what was tried. Limits kept: nothing deleted, no other program on the PC touched, PC writes only to D:.

### Entry Z (2026-11-23, 10:05 PM CT): Cape Cod round 6d, coordinator sign-off for Gate 2
File: handoff/2026-11-22_schedule-redesign/extra-videos/tue-cape-cod/cc_r6d_2k.mp4, 1440x2560, 1,817 frames, 60.57 s (ffprobe by the coordinator; file sha256 on the shared folder starts ee0ca0f4, the builder's 32d5407f is the pre-copy container, see the Detroit note on container rewrites). Reports read: verify/round6/ (six slices) and verify/round6c/targeted_report.md; coordinator viewed frames 60, 760, 1050, 1110, 1800 of r6d.
Verifier totals (round 6): payoff 34/40, 0 critical; audio 23/24, 0 critical; text 20/24, 0 critical; ledger 25 in / 11 out; shots 29/41, 2 critical; visual 32/44, 7 critical. Closeness about 67 % (Detroit r10b was about 72 % visual at round 9 scale; not the same scorer, do not compare closely).
Fixed between round 6 and 6d, smallest unit each time (rule 365; two partial renders of 248 and 112 frames, no full re-render): S10 mantles and face rims turned orange by the grade (post only, F42; coordinator check: 0.00 % hot-orange pixels at f1110); S08 sailor's lips (F43); S10 near man cut by the frame edge, removed (F44); S08 Pilgrim head at the left edge 758-765 (F49; inside the frame at f760).
Still open, accepted as exceptions for this video (engine-level, need a rebuild rather than a fix round): R07 head size (36 of 44 medium heads under 30 % of frame width, median 23 %); hats drawn one-off, not from the library (333a/334); rule 336 legs long on the low camera (5 of 11 characters outside the band; medians pass on one reading, 0.88 / 1.10 on the other); rule 308 ink still crimson in S06 and maroon in S03; rule 355 skin too warm on Pilgrims in 16 of 18 shots (B/R median about 0.75 against 0.86); sparse wide sets and no foreground in S02, S04, S10, S13 (L9, 311); S11 set paint thin (307); S05 Pilgrim glides 0.3 m without a leg swap and leaves frame during the swing (explained, F45); heads grazing the edge in S01 92-95 and S05; rule 306 borderline at S12 to S13; camera stops rarely land on a noun (K8); SFX 4 of 19 under level (A6); captions 93.7 % on screen, "five" spelled as a word; on-screen combos 7 of the inferred target 8. Script: hook oddity 0.8 s late, doubter at 23.4 s, group protagonist (owner-accepted script, rule 325 exemption).
Rules written from this video: 369 (grade protects all warm saturated colour), 370 (every probe line fixed or explained; figures out of a push path), 371 (edits never silently drop a feature), 367b (shadow probe skips hidden pairs). Timing lesson F48 is rule 368.
Sign-off: passed to the owner for Gate 2 with the exceptions above. Nothing is scheduled.

### Entry Z.1 (2026-11-23, 10:50 PM CT): owner's Gate 2 review of Cape Cod r6d (approved for posting Tue Nov 24); faults nobody caught first
Owner approved the video and listed faults that neither the six verifiers nor the coordinator's sign-off (entry Z) named. Coordinator re-check on cc_r6d_2k.mp4 frames at 7, 15, 18, 35, 43, 44, 45.2, 46.5, 50.5, 52.2, 54.3, 55 and 56 s: the sign (right post short of the ground, posts over the banner face), the pen held off the paper at 18 s, the men standing with stick-like objects at 51-55 s and the man at the deck edge at 44-46 s are all visible as he describes. No re-render: he approved it as is, and rule 365 applies.
| Time | Owner's note | Rule now | Check that would have caught it |
|---|---|---|---|
| 7 s | pole through the chart table; left man glitches through the table | 372 | contactcheck (mesh overlap, on the rig) |
| 15 s | man slides across the ship instead of walking | 373 | rigcheck SLIDE |
| 18 s, 49 s | not really writing; pen poorly designed, not on the paper | 374(b), 375 | tool-use sheet; tip-to-paper distance |
| 35 s | bows held awkwardly, one hand; "a bow and arrow should be held with both hands" | 374(c) | tool-use sheet with a real-world grip reference |
| 43 s | sign beams go into the banner; right beam not planted | 376 | contactcheck floating supports |
| 44 s | ship camera with waves glitchy; nearest man clips into planks, right foot over water; unidentifiable objects in hands | 377, 372, 375 | camera second-difference check; foot ray; prop sheet named blind |
| 51 s | two men swing mallets incoherently; shadows glitchy | 374(d), 367c | strike-arc and sound sync; shadows-only pass on every character shot |
| 55 s | shadows glitching again; weird object like a hand extension | 367c, 375 | same |
Rule 367 re-verified on this render: the 367/367a blob probe had no visible pair to test (the only close pair is S03, hidden behind the table, entry Z and F41), so it passed while the owner still saw glitching shadows. What the frames show at 50.5-56 s is a second shadow source: lamp-cast shadows from the flat character cards and from objects outside the frame, on top of the ground blobs, changing shape as the cards turn [cause INFERRED from frames; not yet confirmed in the blend file]. Rule 367c closes that hole (one shadow system; shadows-only pass on every shot with characters).
Why the process missed all of this: the verifiers score against Rick's measured fields (sizes, timing, faces, grade) and none of them asks whether the picture is physically coherent. Rule 378 adds an owner's-eye pass with eight fixed questions on contact sheets at 2 frames per second (tool: mvp-media engine/cartoon-3d/render/eyepass.py, run on Cape Cod: 21 sheets). contactcheck, SLIDE and the camera check are written as rules but NOT yet coded or tested; the next build (D.C. fix round or the next new video) codes them and reports false-alarm counts here.
Positive benchmark (rule 379): the owner praised the water animation ("really superbly done") and wants that creative freedom for environmental detail and terrain. The Cape Cod water setup goes into the asset library as the moving-water reference.
Distance to Rick: unchanged from entry Z; these are coherence faults, not style-distance fields.

### Entry Z.2 (2026-11-23, 10:50 PM CT): rule 336 measurers disagreed (D.C. FINDINGS F17), rule 336b
dc16 and dc16f split torso and legs differently on the same frames (f312 torso 0.98 against 0.73 H), and high-angle shots S19/S20 (pitch 26-27 degrees) read legs 0.76-0.89 H on a rig that passes at eye level and on the sheet (castcheck 18/18). Rule 336b: numbers come from the rig projected through the shot camera (one script, BODY336_frames.txt), one landmark split (head-torso join, hem row, sole), medians count only upright characters under cameras pitched 12 degrees or less, steeper shots are judged on the neutral sheet, and rule 345 group shots keep a pitch ceiling of 18 degrees. The 12 and 18 degree limits are the coordinator's ruling from F17's readings (17 degrees read acceptably in dc16b), not a Rick measurement.

### Entry AA (2026-11-26, 12:40 AM CT): owner's Gate 2 review of Strasbourg, Barcelona, Washington D.C. and Nuremberg (all four approved for posting)
| Video | Owner's note | Rule now |
|---|---|---|
| Strasbourg | triangular market banners in a couple of scenes hang on no string | 380 |
| Barcelona, 20 s | the man's suit glitches | 381 |
| Washington D.C., 15 s | envelopes fall from the sky and land nowhere | 382 |
| Washington D.C., opening and similar scenes | the woman writing the letter glitches through the desk | 383 (and 372) |
| Nuremberg, 10 s | the man holds a magnifying glass the wrong way | 374f |
No other critical issue found by him. No re-render (approved as is; rule 365). The owner waived verifiers for any of these four that had not been through them, to save budget: for these four videos only; every later video keeps the full verifier round. Not re-checked on frames by the coordinator, by the same instruction to stay lean, so causes are not diagnosed here; the next build that reuses a desk set-up, a card swap or falling props runs the new checks and reports. Three of these videos had an owner's-eye pass (378) and the faults were still missed: the question list grows to 13 and pose changes and falling objects are stepped frame by frame.

### Entry AB (2026-11-26, thread "Fold Gemini transition findings into render docs"): why our renders feel dull, kinetic gap against Rick (rules 384-396, guide v1.36)
Owner ran Gemini (Antigravity) on Rick #01-#19; Claude spot-checked with its own subpixel phase-correlation measurer (new-analysis-7-gemini/spotcheck/kin.py; px/f at 1080 wide; top-half ROI). Same measurer on both sides:
| Video | Frames moving >=0.54 px/f | Frames >=20 px/f | p90 speed | Median speed | Longest still | Isolated frame jumps |
|---|---|---|---|---|---|---|
| Barcelona r3t (ours) | 44 % | 1.8 % | 4.2 | 0.41 | 5.3 s | 12 |
| Strasbourg r4 (ours) | 45 % | 2.0 % | 6.6 | 0.46 | 6.3 s | 3 |
| Nuremberg r4c (ours) | 52 % | 2.3 % | 6.8 | 0.67 | 3.8 s | 19 |
| Cape Cod r6d (ours) | 92 % | 10.0 % | 20.1 | 4.64 | 0.4 s | 4 |
| Rick #01/#03/#09/#11/#18/#19 | 83/89/71/63/97/84 % | 18/29/16/14/27/0 % | 26/50/30/31/30/7 | 6.6/7.3/2.2/1.7/12.0/2.0 | 2.2/0.7/6.0/6.6/0.4/1.3 s | 0/0/0/0/1/0 |
| Rick #21-#25 | 59/79/77/80/82 % | 7/14/16/22/12 % | 17/24/32/41/22 | 1.9/5.0/3.7/4.3/4.5 | 4.5/1.6/1.8/1.2/0.8 s | 7/0/11/8/8 |
Gemini's 01-19 medians: moving 85.0 %, fast 17.0 %, p90 28.5, median 4.90, longest still 1.43 s; agrees with Claude where both measured (#18, #19, #09), Claude lower on #11.
Diagnosis: three of our four latest videos move on about half their frames (rule 302 asks 85 %) and have almost no fast moves; this is the "dull" the owner feels. Causes in our docs: whip ban (guide v1.0), slow-only far-band speed table (guide ag), "p90 at most 3 px/f at 180 w, big moves become soft dissolves" (rule 52), "at most 2 whooshes" (music H6), SFX "never before the picture" (H3), and verifiers waived on these four. Cape Cod (boat and water shots) is the closest. Isolated frame jumps in Barcelona (12) and Nuremberg (19) may be planned hard cuts or pops; not diagnosed (lean week); the next builder checks with kineticcheck.py and rule 77.
Fixes for the next render (change report): rules 384-396 and RENDER_SPEC_v1.6: a whip, crane dive or object-follow at least every 15 s, 12-25 % fast frames, hook flip by 2.5 s, 40-55 % of beats as uncut 3D bridges, dissolves 10 f with the camera moving, 2+ portals or prop wipes per 60 s, a state change every 1.6-3.5 s, a whoosh on every fast move leading the move by 20-180 ms. kineticcheck.py line printed at Gate 2. Owner decisions pending: bed swing / pre-twist dips and setting-matched instruments (not adopted).

### Entry AB.1 (2026-11-26, 2:15 AM CT): owner decisions on AB
Both pending items approved: story bed swing and pre-twist dips (396a) and setting-matched instruments (396b). The next build writes its dips, swells and instrument choice into the shot list and change report.

### Entry AC (2026-11-27, thread "Fold Antigravity visual findings into render docs"): visual look gap against Rick, 18-row audit (rules 397-409, guide v1.38)
Owner ran Antigravity on all 24 openable Rick shorts (#01-#19, #21-#25) against guide v1.37, gap report through AB.1, rulebook through 396b and RENDER_SPEC v1.6. Claude checked with its own measurers (new-analysis-8-antigravity-visual/spotcheck/): tone.py on all 24, kin2.py (Antigravity's tile-median method) on #03, #18, #21-#25, six frames viewed.
| # | Antigravity verdict | Claude check | Where it landed |
|---|---|---|---|
| 1 grade window | WRONG / STALE (dark acts below luma 0.25 in 21 videos) | CONFIRMED two measurers: luma 0.433 vs 0.433, min 0.298 vs 0.298, p98 0.914 vs 0.909; #08 / #19 / #21 / #25 low | rule 397 |
| 2 set ink | LOOSE: three tiers | not re-measured (single measurer) | rule 399, guidance |
| 3 cast shadows banned | WRONG | frames show directional shadows in #01, #21, #23 | HELD for owner (H1): conflicts 367a / 367c |
| 4 flat character fills | WRONG | shading and fabric pattern visible in frames; not measured | HELD for owner (H2): conflicts 184, no partial redesigns |
| 5 body proportions | LOOSE: #21-#25 taller legs | not re-measured | HELD for owner (H3): conflicts 331 / 336, approved cast sheets |
| 6 outline px / colour | UNCLEAR | stays below 75 % | no change, [UNCERTAIN] |
| 7 vignette | MISSING | CONFIRMED median 0.706 vs 0.715; range 0.13-0.88 | rule 398 |
| 8 relights | MISSING | frame numbers not re-checked | rule 400, guidance |
| 9 foreground bokeh | MISSING | not re-measured | rule 401, optional |
| 10 texture (Sobel >= 12 %) | LOOSE | its own median is 9.8 %; a 12 % floor fails most Rick | rejected, rule 407 |
| 11 2D FX library | LOOSE | not re-measured | rule 402 |
| 12 diegetic charts | COVERED | consistent with 189 | rule 403 |
| 13 world typefaces | MISSING | not re-measured | rule 403 (classes only) |
| 14 captions | COVERED, rule-grade | matches 186 | no change (407) |
| 15 speculars / bloom | LOOSE | not re-measured | rule 404 |
| 16 easter eggs | EXPANDABLE | not re-measured | rule 405 |
| 17 head size 30-39 % | STALE in a10 | m.4 (two measurers) already 15-30 %, median 21-24; rule 309 28-36 % sits above Rick | rule 406 (Rick wins), 309 becomes soft |
| 18 grain / chromatic aberration | COVERED | 0 of 24 | no change |
Timings addendum (#21-#25, 94 beats, 67 joins): Antigravity says our kinetic floors 385, 388, 392 contradict #21-#25. Claude re-ran its method: moving share agrees (62-90 %), fast share and p90 depend on the measurer (0.6-2.4 % Antigravity; 3-10 % Claude tile-median; 7-22 % Claude full-frame) so [UNCERTAIN] there; 385 floors stand, 388 hook relaxed to >= 25 px/f (40 for whips), 392 counts portals + POV dives + relights, hard-cut mode vs dissolve mode named (rule 408). Music #21-#25 agrees with 396a / 396b (rule 409).
Vocabulary: 25 new terms appended to VOCABULARY.md (research folder and handoff/visual-pack copy); one stays INFERRED (inverted-hull comic shell).
Distance to Rick: tone and vignette now measured in the rulebook; our latest four renders were not re-scored on the new bands (lean-week waiver), the next build prints the tone line at Gate 2.
OWNER QUESTIONS (not applied): H1 directional cast shadows on sunny exteriors (one system replacing the blob, 367c intent kept); H2 shaded character torsos, thin rim light, costume pattern; H3 taller #21-#25 proportions (3.2-4.0 H total, legs 1.3-2.1 H). Disclosures: Antigravity's 126 / 126 frame-metric check re-used its own extraction; Claude's tone.py is the independent one. Claude did not re-measure ink px, tiers, relight frames, FX frames or proportions.

### Entry AC.1 (2026-11-27, 11:25 PM CT): owner decisions on H1-H3
Owner: "I approve all 3 findings." Rule 410 (directional cast shadow replaces the blob on sunny exteriors; test clip and preview first), rule 411 (shaded characters, rim, costume texture, shaded cast sheet gate), rule 412 (taller upright build 3.2-4.0 H, legs 1.3-2.1 H). Rules 367a / 367c narrowed to indoors, night and soft interiors. Nothing is in a build yet: each waits for its sheet or test clip (330). The next build thread codes the proxy-body shadow, the shaded cast sheet and the tall-build rig, and reports false-alarm counts here.

### Entry AD (2026-11-29, thread "Fold Antigravity extension findings into render docs"): extension run on 33 Rick shorts, 37-row audit against rules 397-412 (rules 413-428, guide v1.40)
Input: Antigravity extension run (laptop rick-reference/_extension-output/claude-handoff/, 9 files, copied to new-analysis-9-antigravity-extension/evidence/). Part A = the first visual prompt on the 9 new shorts (#20, #26-#33). Part B = taxonomy S-AL on all 33 shorts, 706 raw terms -> 66, 25 gap rows (EG-01..EG-25), 12 Part A rows (PA-01..PA-12), 25 Blender recipes. FIRST FINDING: Antigravity audited a stale laptop copy of _visual-pack (guide v1.37, rules to 396b; it says so itself: "397-412 absent on disk"), so many rows re-propose what rules 397-412 already settle. The laptop copy is refreshed in this same piece of work.
Claude's own checks (new-analysis-9-antigravity-extension/spotcheck/): (1) tone.py on the 9 new videos agrees with Antigravity within 0.01 luma on every one (two-measurer, usable as measured); (2) kin2 tile-median measurer (low-memory rewrite, identical maths, reproduces #22 exactly) on the 9: fast share 2.9-16.1 % median 7.2 %, p90 12.7-23.7 median 19.3, moving share 70.9-96.7 % median 88.9, hook peaks 5.5-40.9, against Antigravity's 1.3 % / 10.1 / 88.3 % / (hooks 16-51): so camera speed is again measurer-dependent, and Antigravity's call to lower our floors is not adopted; (3) lap.py whole-frame detail (540x960, above captions): Rick 279-1913, ours Barcelona 977 and Nuremberg 1085; (4) tone.py on our own 2K masters: day-mode only, darkest second 0.32-0.36 against Rick's dark acts 0.07-0.24; (5) six hand-viewed frames confirming cylinder shading and slotted-light gobos (#26), blind light across the face (#29), stretched noodle legs in a fall (#28), flush and tear gag colour (#31), porthole portal (#27), pale rim on busy room (#32).
| Row | Antigravity says | Check | Disposition |
| EG-01 | real character cast shadows, not blob only | 410 already replaces the blob outdoors; indoor evidence (#26, #29, #22) seen in frames | H4 held for owner (indoor extension) |
| EG-02 / PA-07 | caption raw WCAG under 3.0 on 8 of 33; add scrim | stroke + shadow carry it in Rick; scrim is Antigravity's own idea | stroke rule 186 confirmed again; scrim NOT adopted (427c); 360 px line printed (426e) |
| EG-03 | rule 307 floor 75 far too low; genre gates 600 / 700 / 300 | different region, resolution and compression than 307's wall patches; own re-measure puts our 2K renders inside Rick's range, about 40 % under his PBR medians | NOT adopted as gates; reference line 426a |
| EG-04 / PA-12 | VP9 all-intra vs H.264 doubles red bleed | codec is the yt-dlp download format, not Rick's master | NOT adopted (427b); our crf 16 master stays |
| EG-05 | four set-ink tiers | 399 has three | rule 413 (fourth tier 2.5D explainer; membership UNCERTAIN) |
| EG-06 | asymmetric contour 4-20 px, pale sticker rim | shaded side 1.5-2.8x already recorded [UNCERTAIN]; rim one short in 33 | contour unchanged; rim = H6 held |
| EG-07 / PA-03 | fast-move gate should drop to p90 9-10 | measurer-dependent (1.3 % vs 7.2 % vs 15 %) | NOT adopted (427a); floors stand |
| EG-08 / PA-01 | cut bifurcation | 408(d) had the idea; dated split is new | rule 417 |
| EG-09 / PA-09 | whole-video luma outside 0.33-0.56 | CONFIRMED by tone.py (#27 0.242, #30 0.251, #29 0.591, #32 0.614) | rule 414 revises 397(c) |
| EG-10 / PA-10 | scripted chroma floods and gag colours exempt from 369 | touches owner rules 355 / 369 | H5 held |
| EG-11 | blue / red channel clipping, AgX | 335a already uses AgX Punchy | print line 426d |
| EG-12 / PA-06 | f/1.4-2.0 macro DOF racks | 401 covers only foreground bokeh | rule 419 |
| EG-13 | one reflective hero surface | 404 covers speculars | rule 420 |
| EG-14 / PA-02 | nine portal archetypes, 250-360 px/f | one video (#27) supplies the peak | rule 418 |
| EG-15 | colour-blind audit under 8 % | Rick exceeds 8 % in 9 of 33 | print only (426c) |
| EG-16 | vignette 0.052-1.041 | 398 range too narrow | rule 415 |
| EG-17 | inked 2D explosions | 402 had puffs | rule 422 |
| EG-18 / PA-05 | long holds on split screens and reading | 386 allowed cards | rule 421 |
| EG-19 | squash and stretch override | body stretch and colour swaps touch owner limits | FX-card gags adopted (422); body / colour = H5 held |
| EG-20 | prop state continuity | new process | rule 423 |
| EG-21 / EG-22 | scale-breaking charts, micro-signage | 189 / 403 cover data as props | rule 424 |
| EG-23 | 120 px thumbnail | new probe | print line 426b |
| EG-24 / PA-11 | relative pause detector; 22.6 dB duck | quantity differs from Gemini 7.6 and Claude 9.6; sidechain ducking banned | tooling note accepted, ducking NOT adopted (427d) |
| EG-25 | opener transient | new | rule 425 |
| PA-04 | hook relax | 4 of 9 hooks under 25 px/f by Claude's measure | rule 416 |
| PA-08 | shader templates (lens, CAD, FLIR, light-wrap, pixelate) | recipes only | RENDER_SPEC_v1.8 recipe appendix, INFERRED |
Corpus facts recorded in the guide (v1.40): four pillars hold in 33 of 33 (in-medias-res three-beat hook, caption box 71.67-73.49 % H, asymmetric dark outlines on round-head stick actors, zero film grain); three looks (storybook inked, 2.5D concept explainer, PBR diorama + kinetic cuts); loudness -14.0..-16.1 LUFS, LRA 1.6-3.5 LU; List A running time 31-68 s, median 54 s; richness drivers list (volumetric cones and gobos, asymmetric contours, wet and glass speculars, macro DOF, physical portals, scale-breaking charts, emissive shaders, world signage, background gags, 20-50 dE00 act shifts, inked FX, 150-400 ms VO pauses). Vocabulary: 66 canonical terms (706 raw) appended to VOCABULARY.md, all at guidance grade (one measurer) except tone and vignette.
Distance to Rick: our three latest finished renders are day-mode only (darkest second 0.32-0.36), inside Rick's detail range but under his PBR tier, with whole-video tone 0.47-0.54; none was re-scored on bands beyond tone because of the lean-week waiver.
Disclosures: Antigravity's 60 of 60 raw-file check re-used its own extraction; Claude's tone.py is independent, kin2 is Claude's re-implementation of the described tile-median method (not Antigravity's code), and lap.py is Claude's own. Claude did not re-measure ink px, set tiers, relight frames, FX frames, CVD, red bleed or caption WCAG. Six frames hand-viewed, not a frame-by-frame audit. OWNER QUESTIONS HELD (not applied): H4 indoor directional shadows and window light on characters; H5 scripted comic colour floods, face hue swaps and noodle-limb stretch as named FX cards; H6 pale sticker rim variant in the shaded cast sheet gate.

### Entry AD.1 (2026-11-29, 3:21 AM CT): owner decisions on H4-H6
Owner: "everything besides H6 is approved." Rule 429 (indoor directional shadow and window / bar / blind light on characters, gated by an indoor test clip and shadows-only probe, flicker over 3 f is the failure), rule 430 (comic colour floods, face hue swaps, noodle-limb stretch as named 2-4 s FX cards, max 2 per video, never from the grade, never in speaking shots). H6 pale rim NOT approved: nothing built. Rules 367a / 367c now apply only to soft ambient interiors and night without a visible source. The next build thread codes the indoor proxy shadow and a gag-card template and reports false-alarm counts here.

### Entry AD.2 (2026-11-29, 3:31 AM CT): owner order that new looks are never replaced by the old look
Owner: "I WANT EVERYTHING TO BE BASED ON THE NEW CONSENSUS FROM THE RESEARCH." Rule 431: approved changes are the default in every build; gates (test clip, shadow probe, shaded and tall cast sheets, gag preview) are finished before render, failures are fixed and re-run; the builder escalates through the run lead with evidence only if a gate still fails after real fixes; never a silent fall-back to blob shadows, flat characters or compact bodies. Supersedes the fallback sentence in AL.1 and AM.1.

### Entry AD.3 (2026-11-30, 1:17 AM CT): owner order that the Antigravity findings are mandated
Owner: "the findings from Antigravity seems to be lacking adoption. I don't want the findings to be references, I want them to be mandated." Rule 432 converts every adopted finding (397-406, 408, 410-425, 429-431) to blocking, with checks at shot list, pre-render and Gate 2 (MANDATED_LOOK_CHECKS.md), added to the build sheet (RENDER_SPEC_v1.8 H), task prompts (AN), verifier addendum. Out, with reasons: kinetic floor cut, bed ducking, caption scrim, codec recipe, genre Laplacian gates, H6, optional bokeh, single-measurer numbers as hard fails (process check instead). Cause of the adoption gap: the findings were written as [G] guidance and several as "gated" or "held", so builders could treat them as optional; Stockholm, London, Amsterdam, Lyon were built before 413-432 existed.

### Entry AD.4 (2026-11-30, 1:24 AM CT): H6 approved
Owner tapped "Yes, test it" on the H6 card. Rule 433: pale 2-4 px sticker rim, variant in the 411 shaded cast sheet gate beside Rick #32 frames, used in busy or dark rooms, "not needed" in calm plain rooms; mandated under 432. Supersedes the H6 "not approved" lines of AD.1 and 432 section D.

### Entry AD.5 (2026-11-30, 1:28 AM CT): everything Antigravity found is required
Owner: "I want everything that Antigravity found to not be a guidance, but required." Rule 434 makes the former stays-out items required (detail gates by tier, both kinetic gates with the stricter winning, codec GOP and chroma limits, caption scrim and 360 px plate, mandatory foreground bokeh, measured numbers as hard fails, 426 lines as gates). Only bed dips of 20-26 dB stay out, because they contradict his own no-pumping brief (card). New measurement: lap1080.py (calibrated: Rick #22 749 vs Antigravity 914, #26 633 vs 486, #29 931 vs 970, #30 388 vs 389) reads our Barcelona at 431 and Nuremberg at 379, so both would fail the PBR / inked detail gates; this corrects my earlier 540 px comparison ("inside Rick's range"), which understated the gap. Next builds must add surface detail to pass.

### Entry AD.6 (2026-11-30, 1:30 AM CT): pacing ranges always take the higher-activity end
Owner standing rule: for every Antigravity range on scene timing, transitions and pacing, target the busy end (shorter scenes, faster transitions). Rule 435 lists the targets (state change 1.6 s, holds 1.0 s, dissolves 5-8 f, whips 10-12 f, portals 6-10 f, 8 hard cuts in escalation mode, moving 90 %, fast 20-25 %, p90 30, hook 40 px/f, 3+ portals/dives/relights per 60 s) and keeps legibility floors (VO 3.4-4.1 w/s, captions 6 f, reaction face 8 f, rule 54, poster visible). Floors from 385 and 434 stay as floors. Risk noted: the full-frame fast-share target (20-25 %) is above what Rick's newest uploads read on Claude's tile-median measurer (median 7.2 %), so it is a target, not a fail line.

### Entry AD.7 (2026-11-30 1:35 AM CT): style elements mandated and enforced (rule 436)
Owner order 1:31 AM CT: texture, colour gradients and every graphical element Antigravity found must be mandated and enforced. Built STYLE_ENFORCEMENT_MATRIX.md (27 rows, each blocking, each with a check and a style-frame line). Known gap: rows for gradients, palette and grain use inferred bands pending Claude's own Rick-frame measurement; our renders fail the detail row today (431/379 vs 600); render/lookcheck.py and a style-sheet generator are still to be coded by the next build thread.

### Entry AD.8 (2026-11-30 1:50 AM CT): bed dips 20-26 dB approved (rule 437)
Owner chose "Yes, allow 20-26 dB dips". Rule 437 adds them as required for dramatic endings; no pumping or sidechain. Last "stays out" item closed. bedcheck.py prints dip depth on the twist beat.

### Entry AD.9 (2026-11-30 3:15 AM CT): loose limbs required (rule 438)
Owner order 3:03 AM CT. Rule 438 and matrix row 28 added. Gap: everyday limb freedom, follow-through and secondary motion are not measured anywhere in the Antigravity data; owner research pending. Smear frame counts are inferred.

### Entry AD.10 (2026-11-30 3:30 AM CT): rule 331 revised by 438a, limb widths +20 % (Lyon measurement; one build, so guidance-grade evidence for the exact 20 %).

### Entry AD.11 (2026-11-30 3:55 AM CT): delivery sharpness step (rule 439). Detail row 8 depends on delivery sharpness as well as texture; evidence one Rick frame plus two of our stills.

### Entry AD.12 (2026-11-30 4:45 PM CT): rules 440-442 from the owner notes of 22:32-22:34Z (clipping blocking with carry clearance, physically real new actions, text margins). Evidence: owner stills plus London and Amsterdam fixes; numeric values 8 % and 2-3 cm are builder choices, INFERRED.

### Entry AE (2026-12-02, 7:10 AM CT): owner's review of London v22; motion faults no still-frame check saw (rules 443-448)
| Time | Owner's note | Cause (London builder) | Rule |
|---|---|---|---|
| 26-32 s | year numbers and gold lettering glitch and spaz | helper re-placed numerals from the current camera every frame | 443 |
| 15 s | spy novel levitates | placed at a fixed screen point each frame | 443, 445 |
| ~50 s | "21" lettering too quick to read | numerals left frame as the crane rose | 443, 444 |
| 53-54 s | weird golden flash | 8-frame sunburst flood | 446 |
| 33 s | two people saw the tree down incorrectly | saw still, arms hanging | 447 |
| 41 s | tree on the ship not attached; weird beam | cones through the deck, mast through the tree | 445, 448 |
Why nothing caught it: every existing probe and the eye pass at 2 frames per second read stills; these faults exist only between frames. New checks from the London builder, copied to mvp-media engine/cartoon-3d/render/videochecks/: propcheck.py (MOVER, CAMJUMP, DWELL, FLOAT) and flashcheck.py. Tested on London only; false-alarm rate on other builds unknown. The owner allowed re-rendering only the affected shots (rule 365 kept). Housekeeping: the rulebook branch t8s9uf (rules 397-442) is merged into idjjf0, so idjjf0 again holds the whole rulebook.

### Entry AF (2026-12-03): Antigravity scripts and free-limb study, 33 of 33 shorts (rules 449-469)
Source: laptop rick-reference/_scripts-limbs-output/_claude-pack (83 files, 2,281,885 bytes; the 19 cross-video files are copied to research/rick-style-spec/new-analysis-10-antigravity-scripts-limbs/ and to mvp-media engine/cartoon-3d/rick-spec/scripts-limbs-fold/; the 66 per-video reports and the two vocabulary files stay on the laptop). Three-pass spot check (SPOTCHECK_LOG.md): 132 of 132 duration / word / sentence fields exact (RULE); F0 152 of 165 strict at 1 Hz (92.12 %), 94 % within 2 Hz (GUIDANCE); optical flow 11 of 12 ROIs within +-5 % (8 of 8 exact on static-camera active ROIs); one FAIL, #24 planter (70.8 % versus 100 %, fast-pan border flow). Gaps closed, with the rule that now carries each:
- SG-01 doubter 8-15 s gate: 15 of 33 have one, 8 of 33 in window -> rule 450 (Template A only; owner card open). SG-02 "You see," 3-8 s: bimodal 11 / 11 / 1 / 10 -> 452. SG-03 wall poster: 0 of 33 -> 458 (kept, retagged MVP brand insertion). SG-04 pace and gaps: 31 of 33 in band, max gap 560 ms -> 453. SG-05 pause count: 24-70 per video, relative detector -> 453. SG-06 prosody: median F0 190 Hz, 19.91 st span -> 454. SG-07 sentence rhythm and SG-12 openers / connectives -> 455. SG-08 second-person mode -> 456. SG-09 json3 padding trap -> 459. SG-10 opener transient 20-60 ms -> 457. SG-11 bed pocket 9.77 dB -> 460.
- LG-01 stillness assumption: 73.0 % of ROIs never freeze -> 461. LG-02 canned combos -> 462. LG-03 zero overshoot claim contradicted -> 464. LG-04 twos versus ones -> 463. LG-05 smear frames 2-4 (INFERRED -> MEASURED) -> 465. LG-06 legs -> 466. LG-07 handoffs -> 468. LG-08 lead-lag -> 467. LG-09 noodle limbs confirmed 33 of 33 (438a stands). LG-10 temporal tests absent -> limbcheck_v2.py, 468, matrix row 29.
- Entry AD.9's open item ("everyday limb freedom, follow-through and secondary motion not measured") and rule 438(e) NOT COVERED are CLOSED by 461-467.
### Entry AF.1: remaining uncertainty carried forward (not closed by this study)
Music key / mode under non-stop VO; exact Blender easing weights; fast-pan ROI separation (#24); per-video Praat F0 for #32 (141 versus 119 Hz octave split); views correlations are n = 20, observational, not causal; era drift is small (wps flat at 3.70 / 3.65 / 3.65).
### Entry AF.2: pack defects found while implementing
(1) README_FOR_CLAUDE.md promises five script templates; SCRIPT_WRITING_RECIPES.md holds four (A-D) and cites "Templates B-E". (2) The pack's LG-03 and LG-07 cite "Rule 317" for zero-overshoot; in RULES_CONSOLIDATED.md rule 317 is the near-black band rule, so the squash and overshoot limits meant are 256 (as rule 438(c) cites) and 361; rule 464 uses 361. (3) Pack links point to a path outside the repo (_work\\SPOTCHECK_LOG.md); the copy now lives at new-analysis-10-antigravity-scripts-limbs/SPOTCHECK_LOG.md. (4) The pack's first listing count was 82 in one earlier report; the true count is 83.

### Entry AF.3 (2026-12-03 04:45Z): owner answers and the ones MUST (rules 470-471)
Owner approved all five Round-1 questions (Dec 3 2026 04:40Z) and made "every limb moves every frame, 2s only for flagged pop gags" a must requirement for all future renders. Closes the open cards of AE: doubter demotion, Template E, ones cost, poster. DONE Dec 3 2026: rules 449-471 appended to the active mvp-media RULES_CONSOLIDATED.md (claude/project-thread-idjjf0 commit 9af780f) after renumbering from the laptop's 443-465, because 443-448 were already taken by the London rules (entry AE). The laptop's gap entries AE-AE.3 / guide v1.53-v1.54 are renamed AF-AF.3 / v1.54 here.

### Entry AG (2026-12-03 22:05Z): OWNER REVIEW OF THE LYON CUT, OWNER TASTE OVERRIDES RICK (rules 472-477)
Owner rejected Lyon lyn3: high-quality city scenes too large, limbs wonky with legs bowed outward, "free and expressive limbs" misread, a couple of scenes too long and too still, wants tracking and a drone-like camera that flies from scene into scene, quicker scenes and pivots, more people and props, same three people repeated. Root causes: (1) the outward leg bow (cast.py 75 -> 140 px under rule 438 / verifier r16, r20) was added to satisfy a verifier "legs read as rigid sticks" while Rick's standing legs are straight (LIMB_REPORT LM11/LM14: 1-3 px knee dip only; BL-09's "+18 deg outward bow" was a misreading); (2) the kinetic rules measured joins as dissolves/cuts; the owner wants flights; (3) scene lengths and cast counts were never numeric gates. Owner principle (22:02Z): Rick is the base, the owner's own taste overrides it (rule 472). Fix: rules 472-477, shared cast.py LEG_BOW 6 / MOVE 30 (the shared copy was 30; Lyon, Reykjavik, Salzburg copies were 140), probes specified. No renders run. Uncertainty: owner's sentence on "size of the high quality scenes... city areas" is ambiguous; rule 477 reads it as human-scale streets and compact sets; builders say which reading they used.

### Entry AH (2026-12-03 23:20Z): ANTIGRAVITY T001, HOW RICK MIXES 2D AND 3D (rules 481-487)
Finding: owner hypothesis H0 holds for set (3D) and characters (2D cards in the 3D Z-buffer); partly for backdrop (hybrid) and props (~75-80 % 3D). We had not stated the card-in-depth-buffer, billboard limit, prop split, per-scene shadow tier or optical DOF as explicit rules. Fix: rules 481-487 (guidance grade, not blocking). Not yet used by any render. Uncertainty: one analyst, 16 of 33 videos, frames not re-measured; UNKNOWN items (billboard axis, shadow mechanism, torso shading, plate-vs-3D rule, render engine) stay open; T002 (Antigravity, queued) checks conflicts with existing rules and covers the 17 unseen videos. Owner interest: 3D props.

### Entry AI (2026-12-04 00:25Z): ANTIGRAVITY T002, RULE CONFLICTS WITH THE 2D/3D FINDINGS (rules 488-491)
Finding: 20 existing rules (wall yaw-lock 53/90, no-lights-on-cards 54, painted-backdrop 126/141B, blob-only shadows 122/367a/367c/410/429, fixed-px ink 55/184/434f/399, and others) contradict or are outdated by T001; nobody had checked the rulebook against the new findings. Fix: amendment rules 488-491 supersede the named clauses (old text kept). Uncertainty: single analyst, text comparison only; Rick frames not re-measured; amendments are guidance and owner rules 472-477 win; the 17-video coverage check was 0.5 fps contact sheets (backdrop-plate calls inferred); candidate frames for the 3 UNKNOWN items still need a 30 fps check.

### Entry AJ (2026-12-04 01:20Z): ANTIGRAVITY T003, 30 FPS CHECK OF THE THREE UNKNOWNS (rules 493-495)
Finding: T001/T002 treated the character as one flat card that dissolves on steep cranes and casts a proxy shadow. At 30 fps Rick (#02) keeps the head billboarded while torso/legs foreshorten and uses no dissolve; shadows are consistent with the flat card sheared by each light; cards are lit live (no sprite swap). Fix: rules 493-495 refine 482/486/489. Uncertainty: one analyst, a few shots, pixel boxes by hand; proxy-vs-card still indistinguishable; #02 rig 3D-vs-planes UNKNOWN.

### Entry AK (2026-12-04 04:20Z): ANTIGRAVITY T005, LIMBS / GRIP / AUDIO / PROP DENSITY (rules 504-509)
Finding: our arms stretched to 2.3x in the Stockholm animatic and tugs showed hovering hands; we had no measured arm-length, grip, SFX-layer or prop-count numbers. Rick: arm 0.20-0.36 x body height, never stretched; one fingerless mitten over the object edge; ~20 distinct 3D props per video; SFX ~24 hits/60 s with 3-4 layer explosions and a -38 dB bed. Fix: rules 504-509. Uncertainty: no Rick tug exists (recipe inferred), SFX counts inferred from spectrograms, Claude has not re-measured; owner-taste rules 496-503 win.

Entry AL (Dec 4 2026 04:55Z): ANTIGRAVITY T006, PROPS RESEARCH (rules 510-515)
Finding: no catalog of which props Rick builds in 3D vs 2D, no free-source list or Blender recipes. Rick: 30 props/19 videos, ~75-80% 3D meshes, paper/bills/leaves 2D; mitten hand-over-object grips; PBR props 0 px ink. Fix: rules 510-515, 10 free CC0/CC-BY sources, 8 Blender 4.2 recipes. Uncertainty: Rick's toolchain UNKNOWN (only imitator sources), recipes INFERRED, Claude has not re-measured. Owner approved Dec 4 04:56Z: build props from free sources when quality matches (D: >= 200 GB).

Entry AM (Dec 4 2026 10:25Z): ANTIGRAVITY T007, JOINS + POSE VARIETY (rules 527-531)
Finding: no catalogue of Rick's join types or talker/listener arm variety for owner rules 519/524. Rick (7 videos, 79 joins): cuts 49%, dissolve 20%, match 10%, push-through 9%, carried element 5%, thrown 4%, whip 2%; talkers 2-4 arm poses/5 s, listeners 1-2, rest pose returned to 1-3x per scene. Fix: rules 527-531. Uncertainty: 7 videos only; asymmetry INFERRED; result's 10th hand position cut off; Claude has not re-measured.

## AN. Ledger entry 2026-12-05: Reykjavik rvk3 animatic, owner review (08:07Z)
Owner's notes produced rules 533-546 (new-analysis-11-lyon-owner-review/RULES_533-546_OWNER_RVK_ANIMATIC_DEC5.md). Gaps the verifiers and stills missed:
1. Pacing over-applied: 27 scenes where the narration earned ~20; kitchen (S13) and cabin (S18) cuts added no new action (533).
2. Time-setter too short (1.7 s), with a floating calendar (534).
3. Named actions not shown: held-up books, the family reading seated (535).
4. Clipping: fisherman vs sail, press platen vs books, printer vs table, paper vs pen and frame (536). Floating desk props (537).
5. Unreadable props: paper rolls read as barrels, a single-sheet page flip (538). Six mailboxes (539). A backwards walk (540).
6. Cheap transitions: blue and orange slabs (541). Glitched wallpaper (542).
7. Cast: circle heads (Rick uses egg heads), same-looking cast, bowed-out arms again (543-545).
8. Payoff too short; music too loud; SFX cheap (546).
Process lesson: the stills check looked at one mid frame per scene. Owner faults sat at other frames and in motion. Before any animatic, check 3 frames per scene plus every join, plus a moving-object propcheck.

## AO. Ledger entry 2026-12-05 (23:45Z): Rick's characters become the standard style (rules 547-558; PC addendum "AG.1" filed here)
Owner (21:09Z and 23:29Z) approved the Reykjavik round-7 Rick-clone package (artifact KfviUMcYjHrKLKANrVbEzs v7) as the look of every future video: Rick's own characters copied "as exactly as humanly possible".
Gaps this closes:
1. Our casts were our own designs picked from look menus (326/326a/333b/333c/335). Rick's casts are recurring templates told apart only by hair, hat, glasses, facial hair, outfit colour/pattern and build (CHARACTERS.md, 119 designs over 33 videos). Fix: 547-548, 554-555 (19 traced Rick ids, reuse first, trace new ones with handtrace.py, source frame logged).
2. Heads and faces were drawn by eye (circle, then a guessed 1.18:1 egg). Fix: traced v4 head (H/W 0.965) and 60 traced faces, both brows on every face (22 fixed), audit.py zero MISSING (549).
3. Moustaches sat off-angle or covered mouths. Fix: 550 (follows eye-line tilt, locked to the mouth, T010 8/8).
4. Arms: ARM2 read "way too robotic"; inward elbows on hip/belly; flips and jumps. Fix: ARM3 + ARM3_ARC fixed-length rubber hose, 3.7 % HW stroke, outward working elbows, armcheck 0 faults and fuzz 0/5 blocking (551-552).
5. Bodies froze between keyed beats. Fix: lib.alive on every character (553).
6. Stale wording: S9 "our own characters (no Rick characters)". Fix: S9 amended by 558; story, script and names stay ours.
Open: (a) no animatic with the new cast exists yet (Reykjavik rebuild running, rule 557 bans the old rvk3b blend for it); (b) RICK_LIMB_LIMITS table pending on the PC; (c) women and kids are rare in Rick's corpus, so several traces come from partly hidden figures; (d) the S9 scope is read as look and characters only, not Rick's stories or titles (owner may correct); (e) publicly posting near-exact copies of another creator's characters carries a copyright and impersonation risk; the owner chose this direction and Gate 2 still applies before posting.
Uncertainty: tracing is single-measurer (Claude), hex colours +-10 %, arm timing still unconfirmed against Rick.

## AP. Ledger entry 2026-12-06 (11:40Z): full gap audit vs Rick, 24 Rick videos vs sth8/ldn30/ams2v2/lyn3/rvk3v3 (thread "Close every gap to Rick's style"; owner asked 10:27Z for 10 h on every gap)
Evidence: research/rick-style-spec/new-analysis-14-gap-audit/ (FINDINGS.md G1-G19, PROPOSED_RULES.md P1-P11, kit/, scripts/, data/, sheets/); review page https://claude.ai/artifact/PcEtfBmEruBhHFZqhp51DC.
Measured gaps (one tool, every frame at 540x960): whites never reach 1.0 (p98 0.96, rvk3v3 0.71; Rick 0.98-1.0); rvk3v3/lyn3 too dark and grey; surfaces busier than Rick (texture 6.3-10.3 vs 3.6-5.7); 15 % near-blank frames (Rick 3 %); hard cuts 1.9-6.2 per 10 s (Rick 0.5-2.6); camera moving 62 %/fast 27 % on sth8 (Rick 16-41 %/1-12 %); captions mis-placed (0.630-0.671 vs 0.703) and too wide a font; heads too small (biggest head p50 0.16 vs 0.22 W) and too low; head colour grey/beige vs Rick near-white; voice only 8.7-18.7 dB over the bed (Rick 17.4-21.4), beds thin in bass and air, slower tempo.
Fixes built and tested in the cloud (kit, mvp-media claude/project-thread-tkrtgf gap-audit/): CC0 PBR + HDRI environment kit, calm slab ground, retrofit script for built blends (PC before/after gapkit1 queued after rvk4), Standard + Medium High Contrast grade, Poppins Bold caption module, diegetic sign kit, head-size/colour probe, stem audio probe. Kit street/room tests land inside Rick's band on every look measure.
STATUS: rules P1-P11 PROPOSED, awaiting owner approval; nothing added to RULES_CONSOLIDATED.md. Antigravity T011-T013 queued, poller silent since Dec 5 14:01Z (Reykjavik PC session asked to check).

### AP.1 (2026-12-06 13:50Z): owner APPROVED P1-P12 (13:38Z) and chose "aim at Rick's newest five, gate on all 24" (13:35Z)
Rules 559-572 written (new-analysis-14-gap-audit/RULES_559-572.md; rulebook copy mvp-media claude/project-thread-tkrtgf 543ea86, backup rules-backups/RULES_CONSOLIDATED_before-559_2026-12-06_sha-f078be1b.md). Rule 572 retires/amends the older rules that conflicted (owner asked for the old-rule check); owner-taste 435/474/475 put to him on a card. Task prompts section BI. PC 2K check: kit v2 street at 2K = edge 0.070, texture 4.15, luma 0.68, p98 1.0 (matches the cloud test). rickify failed on rvk3d.blend ("no camera": per-shot cam_<shot> layout); fixed, gapkit3 queued on rvk4.blend after rvk4b.

### AP.2 (2026-12-06 15:30Z): round 2 of the gap audit, plus two owner decisions
- G24 faces timing: owner APPROVED PF1-PF6 (15:25Z), now rules 573-578. 502's sibling flicks and its 1 s hold cap are retired; lib.finish's 34 f blink metronome and the 3 f lipsync cycle are to be replaced by gap-audit/kit/faces_rick.py.
- Owner retired 474, 475 and 435 (15:24Z), now rule 572a. Joins and scenes follow 564/565 and the narration.
- G25: sound stems machine-tagged. Instruments ranked; Reykjavik v4 has 0.8 distinct sound events per 10 s vs Rick's 3.3. SFX types stay [uncertain].
- G26: shot-to-shot colour bands added to rickcheck. Reykjavik v4's brightness jumps between shots more than any Rick video.
- G27: the gapkit3 retrofit on rvk4.blend harmed texture and a costume; fixed in rickify v4.
- Old-rule leftovers: 4 kept; 182 / 190 / 398-400-415 amend proposals go in the next approval batch.
- Repository: mvp-media tkrtgf d0e1675, rulebook sha 3d428aad. Antigravity T014 (faces, second measurer) and T015 (FX layer) are queued.

### AP.3 (2026-12-06 16:30Z): Antigravity T012 folded; face rules tested on the real rig
- G28 (T012, Antigravity measurement): character height median 0.34 of frame H; 23 % of shots under 0.15 as brief scale beats; talking hands at the hip or higher 40/40. Reykjavik v4 already matches the size median (0.35) and the hip-height hand (0.39 of crown vs the hip at ~0.37). It never goes tiny (0 shots < 0.15). PT1-PT3 held for the owner; probe4 HAND_LOW added (tkrtgf 5c094b1).
- G29 (cloud Blender, src_v4 rig): two faults that exist in every build so far. (1) talkA-D are old whole faces, so talking swapped the speaker's eyes and brows; (2) kinds without talk drawings flashed their first face (teacher: angry_teeth) on every mouth key. Fixed in the kit: talkfaces.py per-expression talk mouths from Rick's traces, lipsync by held expression per word group, 4-level talk tuned to 70 % change, swap_all for rule 574 (tkrtgf fd23d1c, e5685d5). Before/after clip: new-analysis-14-gap-audit/faces/face_rig_test.mp4.
- Antigravity restarted 15:34Z (stale agy + git processes from Dec 5, not quota). T016 (expression frequency per video, 8 videos) queued on the bridge (5eaab55).

### AP.4 (2026-12-06 18:40Z): round 4 of the gap audit
- Owner APPROVED PT1-PT3 (17:39Z) = rules 579-581 (size band, hands at hip+, gesture on the meaning word); tkrtgf bddb19c; probe kit/gestureword.py. Owner 17:40Z: the PC GPU goes to this research first.
- G30 head drift: Rick heads still vs the scene 58 % of frames, ours 21 % in the alive builds; the rig alone is 67-74 % still, so the gap is camera parallax (our camera moves on ~half the frames). No new rule; 566 covers it.
- G31 retrofit rounds on rvk4c (gapkit4-6): luma .36 -> .51 (in band); texture 8.1 -> 7.9 (v4) -> 7.0 (v5 calm planks/roads) -> 6.65 (v6 facades/wallpapers, but lit windows greyed) -> v7 edge-preserving facade blur running as gapkit7.
- G32 open views: Rick shows sky in 76 % of frames (sky ~13 % of frame); ours 40-67 % (upper bounds). PO1 proposed.
- G33 light warmth: ours inside Rick's band; no rule.
- G34 Antigravity T011: narration match 97.6 %, scene median 2.6 s, 36 % mid-clause cuts onto the reveal word, long scenes carry 2-4 word-timed beats; cards billboard on yaw AND pitch; arm proportions match ours (root .64, hand .39) but our reach peaks at 0.78 of arm length vs Rick 0.85-1.09. PA1, PC1, PN1 proposed (card in the thread). pitch_billboard.py ready (head H/W at a 50 deg crane 0.63 -> 0.97).

## AP.5 (2026-12-06 19:10Z) Round 5: rules 582-585 approved; reach built; T013 surfaces/graphics/sound
- Rules 582-585 in force (tkrtgf f36f6b0, rulebook sha 408b39f2, prompts BI.4).
- 583 reach: kit/reach583.py; cloud rig test visible reach 0.72-0.78 -> 0.97-0.98 L0, armcheck 0 (results/reach583). probe4 fix: measure the hand-rotation empty, not the hand card.
- G35 (T013): sound is the widest open gap: SFX 13.5 vs 5.0 per 10 s, no ambience bed, no music swaps. Surfaces support the calm painted retrofit; rickify v8 replaces the visible photo HDRI sky with a painted one (gapkit8 queued). Proposed PS1-PS3, PM1 (held for the owner).

### AP.6 (2026-12-06 21:20Z) gap audit round 6: rules 586-593 approved; props round 2
- Rules 592 (characters-only ink; gapkit10 hid 657 set/prop hulls, character outlines kept) and 593 (3D impact FX on ones) in force (tkrtgf 8de8103, rulebook sha c599cb06, prompts BI.7).
- G42 props round 2: biggest props gaps are hero-prop inserts (Rick ~17 % of frames vs ours 0) and lit practical sources (~57 % vs ~13 %); decals ~21 % vs ~4 %. Kit practicals/inserts/decals built and tested on toy scenes (results/practicals/). PP1-PP3 held for the owner. T018 (12 videos) is the second measurer.
- Correction: the v1.67 / AP.6 entries above stamped 21:20Z were written at 20:45Z (clock slip; content unchanged).

### AP.7 (2026-12-06 21:08Z) gap audit round 7: narration, characters, colour
- Rules 594-598 in force (tkrtgf d4693ce, c826bc9; prompts BI.8-BI.10).
- G43-G46 measured (same tool both sides): narration deep pauses 0-4 (Rick) vs 7-29 (ours); VO level std 2.7-3.5 vs 5.2-7.0; character outline 0.057 vs 0.098 head width and neutral-dark vs violet; hair ink-violet on every character; floor chroma 17-27 vs 9-14; frame-top falloff -9/-14 vs flat; shadows neutral vs orange. Retrofit tests gapkit11 (characters) and gapkit12 (colour) on the PC.

## AP.8 (2026-12-06 21:35Z) Rules 599-601 approved; G48 expression mix; G49 surface finish and head shading
Rules 599-601 (colour) approved 21:21Z, rulebook tkrtgf e013764 sha a620d1f3, prompts BI.11. G48: cadence matches Rick; face family mix off (PE1 carded). G49: finish mix matches; grain 1.5x; heads flat clipped white vs Rick's shaded cream (PC2 e). PC tests queued: gapkit13 (ink colour), gapkit14 (stronger colour), gapkit15 (head ramp). Details new-analysis-14-gap-audit/FINDINGS.md G48-G49.

## AP.9 (2026-12-07 01:35Z) Rules 602-605 in force; faces fixed; outline calibrated
Rules 602 (expression mix), 603 (characters), 604 (Rick overrides owner taste) and 605 (body angles) are in the rulebook (tkrtgf 4fd187f, 39c5baa, bb14941, babdcf1; prompts BI.12-BI.15). Closed: 3-eye face (G51 facefix), police recolour (rickify DESAT 0/0.02), violet ink/hair (CHARINK). Open: outline set to shrink 26 for the next build (G55), 7 outfits traced from angled Rick frames need front re-traces and 3/4 cards (G52, waiting on Antigravity T022 Part B), police hand at shin height, glasses off the eye-line, top-third chroma 28-30 vs Rick 18-28, topgrad -20 vs -9/-14 with SKYPAL day. Details new-analysis-14-gap-audit/FINDINGS.md G51-G55.

### AP.10 (2026-12-07 06:05Z, gap thread) Movement and bodies
Closed by rule: faceless heads (606), thin limbs and claw hands (607), constant drift and no verb acting (608-610, owner approved 05:48Z). The rvk4c measures were: charmotion still 11 % / slow 61 % / big 4 % against Rick's ~22 / ~40 / ~13, and verbs clearly acted about 6 of 22 (VERB_TABLE_RVK.md). The pose library v1 prototype works on the split rig (kit/poses_g61.py, sheets characters/g61_pose_library_v1.jpg and g61_pickup_vs_rick.mp4). The Reykjavik thread applied 608 in rbr/arm3_port (RULE608=1). Open:
- key the verb poses into rvk shots (rvk6b);
- carry-stack and the overhead lift need arm3 hands;
- script verb density: Rick ~15-16 physical verbs/min vs ours ~9 (guidance, G61b).

---
## AQ.1 (sets thread, 2026-12-07 08:50Z): sets gap vs Rick's newest tier
Measured against Rick #21-#27 (two readers, FINDINGS S10) and our tests A13/B3/C6/D9 plus recent renders:
- Our sets: flat/painted or primitive, grass ~0 % of frame (Rick ~18 % where present), detail 1.5-3.7x short (textured share 16-43 % vs Rick 36-73 %, one tool).
- We use f/4-5.6 depth of field and rule 570 asks for a soft background; Rick has none in ~90 % of shots (proposed SET2 / rule 651).
- Rule 589 pushes painted skies and line-drawn ground; Rick's newest tier uses stylised PBR 3D sets and soft or stylised 3D skies (proposed SET1 / rule 650).
- Closed in tests (look within ~5-15 % of Rick on luma, saturation, colourfulness): grass recipe, softened HDRI sky, storm stratus, bright-day exposure, night fire pool, sculpted rock plates.
- Open: detail density (kitbash at the right scale), wet-road horizon glow band, Rick's lifted blacks in fog (p2 .16 vs our .065), engine choice (UE5 vs Blender A/B running on the PC).

## AP.11 (2026-12-07 ~11:00Z, gap thread): motion and outfits after G64-G72
- CLOSED in probes (still to wire into lib / the Reykjavik build):
  - walk head/hat/arm physics (clip g70_walk_arms_hat_v6)
  - far arm behind the torso
  - hat placement/tilt
  - 25 hat cards
  - 13 uniform fronts
  - accessories
  - sphere head-turn in-betweens (g71_headturn_v2)
  - couch flop from traced keys (g71_flop_v2)
  - back-of-head hair patch
- OPEN:
  - lib integration of hat cards + drag (handed to the Reykjavik thread 09:40Z)
  - per-frame head textures for turns in lib
  - front hair cap vs back hair band mismatch (square notch at 90 deg)
  - accessories not yet anchored in cast.py
  - our preview torso is wider than Rick's bean torsos
  - stand-up not built
  - smash blind test: wind-up hold too short (2 f vs Rick 6-26 f)
- Rules 611-615 folded here (guide v1.73). Rules 650-654 were folded by the sets thread (v1.72 / AQ.1).

## AQ.2 (sets thread, 2026-12-07 10:10Z): sets gap update
- Closed: hub tree + grass detail/colour (FINDINGS S13 E8), darks neutral via grade step (dark chroma .101 -> .020; Rick .005).
- Open: lawn between grass clumps lighter than Rick's dark gaps; trunk lighter/conical vs Rick's; hub-set light rigs for day/dusk/night/rain not built; second reader for S14 place-arc before SET6.
- Engine A/B closed: Blender (S8b). UE5 not adopted.

## AP.12 (2026-12-07 ~10:25Z, gap thread): holds, gestures, captions, fabric
- Closed / no gap: camera during holds (ours 65 % push share vs Rick 74-77 %), caption swap timing and no-pop (G76a), held body stillness (608).
- Open gap 1: gesture timing. Ours 2 f rise + fixed auto-return at 15-21 f; Rick 3-6 f rise, held to the next phrase or cut. Fix = rule 623 (card) + lib.gesture n in-betweens + combos' 'hang' moved to the next phrase.
- Open gap 2: fabric finish on newest-style outfits (prints, folds, hem shading). Fix kit fabric76 handed to the Reykjavik build (cast.py support for "pattern"/"fold"/"vgrad").
- Watch: ambient movers in held shots (Rick ~half) and strain tremble (inferred).

## AQ.3 (sets thread, 2026-12-07 10:30Z): sets gap update
- Closed (recipes exist, guidance): 3D puffy clouds, day/dusk/night hub relight, hub composite with marquee arrow, wide aerial patchwork, tent interior shell.
- Open: interior prop density along walls (Rick ~2x our edges), warm lamplight patches on canvas, aerial field strips in varied orientations + tree rows + tracks, rocky mountain faces, Rick's magenta cast over the whole dusk frame, SET6 (relight hub in back half + establishing exterior) waits for T027.

## AQ.4 (sets thread, 2026-12-07 10:46Z): vehicles + houses
- Vehicles: OPEN, biggest remaining set gap in #21/#24 (store-detail cars vs our lofted kit); owner route decision pending.
- Suburban house + lawn: recipe exists (K5), Rick still has more texture (10.7 vs 6.5) from yard props, shadows and denser lawn.

## AQ.5 (sets thread, 2026-12-07 10:57Z): fort hub
- Stone-wall hub (#22): mostly CLOSED at guidance level (L6 looks the same at thumbnail size: dark blocks, deep glowing vault, banners, grass at the lens). Open: crest decal, chipped stone detail, foreground wooden props, a wider far opening.

## AP.13 (2026-12-07 ~10:50Z, gap thread): startles, cheers, reaches, turns, proportions
- GAP: startle_recoil (approved Nov 23) pops face and body on one frame with no in-between, then keeps changing face/arms; Rick leads with the face 1-2 f, pops with one in-between onto the word and freezes, while a flying hat and a sweat drop carry the motion. Fix = proposed rule 624 (card) + combo retune; hat flight needs a small lib helper (world-space hat card leaves the head on the pose frame).
- GAP: victory_up returns to hang at f22; Rick holds the cheer for seconds with a small bounce. Proposed rule 625.
- NO GAP: reach/press timing (inside 612-615), 3/4 <-> front body turns (ours 4 f vs Rick 2-3 f), standing proportions (1:1.13:1.19 vs 1:1.14:1.21).
- Evidence: motion/G78_STARTLE_CELEBRATE.md, G75 (G79), G71 section 7 (G80); clip characters/g78_startle_v1_vs_rick.mp4.

## AQ.6 (sets thread, 2026-12-07 11:15Z): interiors
- Tent interior: mostly CLOSED (H9 texture 7.2 vs 7.5). Open: warm light on the back canvas reads too weak.
- Driver's-seat cockpit: CLOSED at layout level (M9). Open: rain as long streaks rather than dots, centre lines visible through the glass, gauges clipped by the binnacle, dash detail (vents, centre screen).

## AP.14 (2026-12-07 ~11:23Z, gap thread): hats, falls, drink, run-off, knocked flying
- GAP: hats are painted into head textures; Rick's hats leave the head on startles, hits and falls. Kit hatfx.py + hatkit cards + hatless heads (Reykjavik build wiring it).
- GAP: lie/dive pose = rigid plank. Rick falls bend at the hip first, legs late, plumb arms. Kit hat82/t82b.py (Reykjavik uses it for S24 "lands").
- GAP: no drink/sip combo; no run-past-the-lens exit; no knocked-flying tumble. Specs and tests in G83/G84 (kit air84).
- T026 folded; one disagreement logged (#07 hat landing time).

## AQ.7 (sets thread, 2026-12-07 11:27Z): aerial + mine
- Aerial establishing: CLOSED for a 1-2 s shot (G9/G10). Open: tree rows along hedges, rocky mountain colour.
- Mine interior (#23): OPEN. Colour fixed (C11). Still missing: contrast and falloff, plank wall panels, beams, a rail tunnel; the rock reads as clay.

## AQ.8 (sets thread, 2026-12-07 11:34Z): dusk
- Dusk relight: CLOSED (E26/E27). The "magenta cast" in AQ.3 was a misread; it comes from violet light on neutral surfaces plus cool foliage.

## AQ.9 (sets thread, 2026-12-07 11:38Z): HUD + camp
- Dashcam HUD: CLOSED (kit). The dashcam-facing-driver set type is open (cockpit kit plus a reversed camera).
- Night camp: mostly CLOSED for light and colour (B9). Open: midground silhouette clutter (tents, flags, spears), bottom-edge falloff.

## AP.15 (2026-12-07 11:41Z, gap thread): effort verbs, riding, carrying, pointing
- Push/pull/climb: GAP. There is no strain_hold combo, so builders walk into the object. A test clip exists (g85_strain_hold_v1_vs_rick.mp4). Open: Rick frames this as a medium shot with the object at chest height.
- Vehicle jolt only on sound words: SMALL GAP. No jolt helper exists yet; the sets thread has been told.
- Carry: matches (parametric pick-up, rigid hold). Check that prop labels face the lens.
- Point: GAP. point_out_tilt returns at a fixed 19 f (covered by the rule 623 patch) and is keyed at word onset, while Rick lands 3-4 f before the word.

## AQ.10 (sets thread, 2026-12-07 11:43Z): corrections
- AQ.9's "dashcam facing the driver" was a misread. The forward dashcam is CLOSED at layout level (N3); open: teal sky, longer hood, sparser drops.
- Night camp midground: CLOSED (B10).

## AQ.11 (sets thread, 2026-12-07 11:47Z): office
- #21 office: MOSTLY CLOSED for exposure and layout (O7). Open: soft key (no hot spot), side light on the tower, readable plaque text, staging.

## AQ.12 (sets thread, 2026-12-07 12:07Z): place and time transitions
- Our joins follow 564 ("dissolves for time/place shifts"). Rick changes place by hard cut as often as by dissolve, keeps one style per video, always dissolves on a narrated time word, and uses one 3D FX wipe per video. Ours has no FX-wipe join and no per-video style choice. OPEN until SET7 is decided; kit/transitions.py plans joins from the beat table.

## AP.16 (2026-12-07 12:02Z, gap thread): tool cycles, throws, timing planner
- Tool cycle: GAP. Ours loops a sine arm cycle; Rick does 2 strokes with body rock, then holds.
- Throw: GAP. We have no prop-flight helper with hang time or content split, and release timing is unspecified. hatfx.launch can be reused.
- Word timing: GAP. Our combos are keyed at the word onset. Rick lands points and sends 2-4 f before the word and takes on the object noun, and pre-poses at the cut. The plan92 planner encodes this, but it needs the owner's rule approval before builds use it.

## AQ.13 (sets thread, 2026-12-07 12:21Z): mine hub
- #23 mine hub layout and light: CLOSED (C19 plank bay: luma .42 vs .34-.40, sat .49 vs .50-.58). Open: fine grit on rock/floor (texture 6.2 vs 10.5-11.7), hot highlights.

## AQ.14 (sets thread, 2026-12-07 12:33Z): mine rock/floor
- #23 mine rock and floor: CLOSED (C23). Remaining texture gap (7.6 vs 10.5) is mostly fine grain plus YouTube compression; not chased.

## AQ.15 (sets thread, 2026-12-07 12:51Z): #21 night backyard pool
- New set, MOSTLY CLOSED for palette and materials (P6). Open: string-light placement and glow, house corner/eave, foreground coping, loungers.

## AP.17 (2026-12-07 12:25Z, gap thread): listeners, groups, walk in/out, sound
- Listener body motion: CLOSED for rvk (RULE608 skips the alive listen branch). Listener face plan (gaze, word-keyed reactions, mirroring): GAP. Planner code exists.
- Groups: GAP (no group helper in builds). Planner code exists.
- Walk in/out beat structure: GAP. walk_toward starts the cycle on the verb.
- Bed hat grid and kick grid under the VO: GAP (rvk3 0.19 / 0.47 vs Rick <= 0.05 / <= 0.10). Fix in music_rvk3 at the next mix; rule 628 is on a card.

## AQ.16 (sets thread, 2026-12-07 12:36Z): #24 town main street
- New set, layout CLOSED (T2). Open: hero vehicle detail (owner card pending), saturation of brick/awnings, readable shop signs.

## AQ.17 (sets thread, 2026-12-07 12:46Z): Reykjavik street in the Rick tier
- Reference still R3 for the Reykjavik rebuild (rule 650 sets). Open: detail density, foreground props.

## AP.18 (gap thread, 2026-12-07 12:45Z): prop-contact staging and verb timing classes
- Prop contact staging: GAP. Ours: 11/11 hand moves in the main shot. Rick: insert or pre-pose, then camera + face accent, in about 11/18 cases. PS14 candidate (G102/G103).
- One verb offset for all classes (verbs609 +5..8 f): GAP. Rick's offset varies by class (G90/G102). Pending rule 627 card.
- Planner timing given the right class and anchor: CLOSED (within +-3 f). Class choice from guessed facts: open (classpick needs the shot plan).

## AQ.18 (sets thread, 2026-12-07 12:51Z): Reykjavik bookshop in the Rick tier
- Reference still B3 for the Reykjavik rebuild. Open: deeper rug red, hotter bulbs, shelf-foot props.

## AQ.19 (sets thread, 2026-12-07 12:57Z): in-frame graphics second read
- Our rules ask for ~25 % in-world text and allow diagrams/maps; Rick's newest five show 11-20 % (0 % in period settings) and no diagrams/maps. OPEN until SET8 is decided.

## AQ.20 (sets thread, 2026-12-07 13:09Z): hero sign states + crests
- Hero sign state change: CLOSED as a kit (stills A2/C3). Banner crest was a noise blob; now drawn decals, CLOSED for wall banners (rampant layout). Open: dark inner linework on the crest, thinner gold border than ours.

## AQ.21 (sets thread, 2026-12-07 13:29Z): night relights
- Our night hub (E15) was a grey night with no lit focal point (p98 .39, colourfulness 17 vs Rick night frames .5-.9 / 20-52). CLOSED as stills: storm hub N9 and navy house KN4 sit within Rick's numbers. Open: open lit garage interior, dark blue-green night grass.

## AQ.22 (sets thread, 2026-12-07 13:38Z): office, bookshop, open garage
- Office hot spot CLOSED (key on window side, hidden from glossy); tower window grid CLOSED (brick vector fix). Open: hazy towers, pale felt green.
- Bookshop rug red CLOSED. Night garage interior CLOSED as a still (KN5); open: night driveway albedo ~.35.

## AQ.23 (sets thread, 2026-12-07 13:51Z): Reykjavik street density
- Street texture 3.5 -> 4.7 (Rick day p10 6.3): partly closed. Open: two narrow tyre tracks per lane instead of one wide stripe; closer shots to read the shop signs; vehicles wait on the owner's card.

## AP.19 (gap thread, 2026-12-07 13:58Z): inserts, sound sync, mouth, joins, eyelines
- Insert grammar (tight-then-travel-out, own-limb hand): GAP. Ours have no travel-out and a stand-in hand. Card 629.
- Contact SFX timing: CLOSED (it matches 394). Mouth flaps: CLOSED (they match 575).
- Join timing: SMALL GAP on rvk6 (S04 -5, S15 -4, S25 mid-sentence); rvk4c was worse. Card 630.
- Eyelines in two-shots: GAP (ours ~90 % lens vs Rick ~55 %; Rick ~30 % at the partner). PS9 addendum.
- Verb class picker needs a 'tool in use' fact (S12 pen): open.

## AQ.24 (sets thread, 2026-12-07 14:06Z): hub built for one camera
- Ours: hub sets dressed toward one camera; other angles hit void. Rick: 6-7 stations around every hub. Kit fix WORLD360=1 CLOSED for the tree hub stills; OPEN as a build rule until SET9 is decided. Open: aerial grass-patch edges, paler far fields, oak-like hub tree.

## AQ.25 (sets thread, 2026-12-07 14:14Z): fort 360 + oak tree
- Fort hub void from aerial/reverse: CLOSED as stills (FORT360=1). Open: ridged karst hills, busy yard (tents, crowd).
- Hub tree silhouette: CLOSED (OAK=1 matches Rick's wide oak). Open: lighter sunlit canopy tops, sky gaps.

## AQ.26 (sets thread, 2026-12-07 14:23Z): canopy colour + sky coverage
- Dark canopy CLOSED (OAKLIGHT). Empty sky from reverse angles CLOSED (cloud ring). Open: puff clouds rounder and whiter than Rick's flat grey-shaded cumulus.

## AQ.27 (sets thread, 2026-12-07 14:56Z): Reykjavik street 360
- Street void from reverse/aerial: CLOSED as stills (STREET360=1). Open: string lights and lamps on the new half; detail on far blocks.


## AP.20 (gap thread, 2026-12-07 15:00Z): sleep, head FX, tint, face smear, self-touch
- Sleep Zs: SMALL GAP (static painted zzz; helper fx114 built, not wired). Staged wake: grammar known, no combo.
- Startle head FX: GAP (detached ticks vs rooted spikes; dark vs pale-blue sweat). Card 631.
- Head tint: GAP (rage_red static and ~1/4 strength, no ramp; no blush overlay). Card 631.
- Smeared face frames (motion blur on character cards): BUILD BUG vs 574, fix in progress in the Reykjavik build.
- Self-touch: SMALL GAP (4 pose cards missing; built in touch120, elbow bend reads ~0.1 m high).
- Catalog labels ~79 % right: confirm on bursts before tests (G113).

## AP.21 (2026-12-07 15:47Z, gap thread): G121-G129 comparison against rvk4c/rvk6
- Head tilt (G121): small gap. We have no roll keys for the cry, sleep and pressed-hand classes.
- Captions (G122): fixed in post_rvk (CAP567=1). Audit pending.
- Enter/exit (G123): rvk6 has none, which matches Rick. No gap.
- Falling props (G124/G125): our lib had no drop helper. prop_drop kit built (drop125). Small gap until it is wired in.
- Two-character contact (G126): no pair helper in lib. Small gap.
- Pre-pose (G127/G128): rvk builds animate in-shot more often than Rick, who holds about 59 % at the cut. Covered by card 626.
- Grade continuity (G129): ours is too uniform (clipped neutral whites in every shot). Small gap for the grade pass and the sets thread's lighting.

## AP.22 (2026-12-07 16:25Z, gap thread): G130-G135 against rvk4c/rvk6t
- Hats (G130): rvk4c porkpie was a 0.34 x 0.11 D slab sunk behind the outline (the owner's "too low" note). FIXED in rvk6t: fitted hats raised 0.07 D, porkpie dropped.
- Talk leans (G132): rvk6t keys ~10 talk-combo leans of 12-18 deg, held 11-14 f, plus 3 snap-and-hold reaction leans. Rick keeps these bodies upright. GAP, card 632 (fix = verbs609 switch).
- Lying (G133): the lib could not lay a card flat (LOCKED_TRACK billboard). Kit lie133 built. Small gap until wired in.
- Crouch (G134): no gap.
- Planner (G135): 2/3/1 on fresh clips; remaining errors are in the device chosen (cut vs pan vs wide), not the timing.


## AQ.28 (sets thread, 2026-12-07 16:25Z): day sky and clouds
- Saturated sky + small white puffs: CLOSED as stills (S49 recipe, colourfulness 44, sky inside Rick's day band). Open: Rick's hot horizon glow (try bloom/haze in the grade, not a sky term).


## AQ.29 (sets thread, 2026-12-07 16:30Z): #22 night rampart
- Night rampart set missing: CLOSED as stills (test_rampart.py W7, luma/sat/colourfulness inside Rick's band). Open: near clutter (edges/texture ~half of Rick's), warm floor under the eave, karst too big in frame.


## AQ.30 (sets thread, 2026-12-07 16:34Z): mine portal exterior
- #23 portal exterior missing: CLOSED as stills (test_mineportal.py P3). Open: gravel ground, chunky cliff ledges, sign wood grain. Night rampart near clutter: CLOSED by eye (W9).


## AQ.31 (sets thread, 2026-12-07 16:39Z): cliffs and rubble
- Flat or plaster-like cliffs: CLOSED as stills (strata_cliff, P9). Rubble as smooth pebbles: CLOSED (faceted chips). Open: saturation (Rick more orange), full yard dressing, ledge thickness.


## AQ.32 (sets thread, 2026-12-07 16:40Z): mine yard
- No ore cart / yard dressing: CLOSED as stills (ore_cart, YARD=1). Open: raised timber track bed, warmer ore.

## AP.23 (2026-12-07 16:53Z, gap thread): G136-G140
- Turn-word devices (G136/G137): ours change the shot as often as Rick's, but early. Covered by card 630.
- Clothing secondary motion (G138): no gap. Keep garments painted on.
- Head roll (G139) and two-character contact (G140): kits built (roll139, pair140). Not yet wired into the Reykjavik lib; offered to that thread.


## AQ.33 (sets thread, 2026-12-07 16:58Z): forest backdrop
- No conifer forest / aspen hill backdrop: CLOSED as stills (stylised_pine, FOREST=1 F5). Open: pine hue (less cyan), warm yard ground.


## AQ.34 (sets thread, 2026-12-07 17:00Z): moon
- No full-moon device: CLOSED as stills (MOOND=1, M3). Open: moonlit land below the wall.


## AQ.35 (sets thread, 2026-12-07 17:05Z): moonlit aerial
- No night aerial: CLOSED as stills (AERNIGHT=1 N5). Open: sparse road-side trees, soft hills, a road.


## AQ.36 (sets thread, 2026-12-07 17:09Z): fort light shaft
- Gate shaft: PARTIAL (fake beam works as a soft glow; too faint). Fort sky too saturated: CLOSED (pale sky). Grass too bright: OPEN.


## AQ.37 (sets thread, 2026-12-07 17:10Z): fort hub tone
- Fort hub too bright and saturated: CLOSED as stills (G8: HDRIS .35, pale sky, darker grass). Open: edge density (props, chipped blocks), shaft reaching the grass.


## AQ.38 (sets thread, 2026-12-07 17:12Z): garage interior
- No garage/workshop interior: CLOSED as stills (test_garage.py A4). Open: tube-frame ramps, softer second bay, signage.

### AP.24 (2026-12-07 17:17Z, gap thread): G143-G145 out-of-sample planner checks
- Gap closed in planner: join after turn word (cut -3..-6 f, dissolve full +13 f), strike on verb +7 f, count gesture rare / number word -2 f. Our rvk builds: verbs609 has no strike/count classes in rvk6 (no change needed); joins covered by card 630.
- Open: playbook blind tests plateau at 1-2 hits of 6; remaining misses are device choice (cut vs pan vs insert vs camera-to-object), not timing.

## AQ.39 (sets thread, 2026-12-07 18:06Z): scene detail gap measured (S62)
- Gap: our sets are procedural surfaces + blob trees; Rick's are scanned PBR surfaces + game-quality assets. Fine detail 0.73 vs 1.12 (non-sky median), rich tiles 14 % vs 30 %.
- Fix: SCENE_RECIPE.md v1; scanned surfaces now (CC0 in cloud), Megascans via Fab on the PC (owner signed in 18:05Z); Blender vs UE5 still test pending.
- Also: FX present in 45 % of Rick frames vs ~0 in ours; 3 depth layers in 85 %.

### AP.25 (2026-12-07 18:18Z, gap thread): G147-G149
- OPEN -> kit built: whole-body reaction (react147), 3D hats (hat3d), startle hat path, fall v5 (curve legs, following shadow). Reykjavik thread wiring into rvk6u. Still off vs Rick: fall framing/dust, hat a little high at +2 f.
- OPEN: camera easing shape choice per move (G148), SFX bus +3-4 dB and more clicks/pops (G149), both sent to the Reykjavik thread. Inferred, no card yet.
- CLOSED as process fault: test clips lacked lib_faces_patch (blinks/swaps).

## AQ.40 (2026-12-07 19:14Z, sets thread): S63-S66 dressing + assay interior
- CLOSED (stills): assay office composition, brightness and detail density now in Rick's band (S66 recipe J, FINDINGS S66).
- OPEN: dressing rules R1-R8 (DRESSING_S65.md) need applying to every set kit (garage, office, bookshop, Reykjavik street); counter wood saturation; plank seams; window cool light.
- OPEN (PC): Megascans road stills Blender vs UE beside Rick #21 18 s, running on the PC since 19:01Z.


## AR.1 (2026-12-07 ~20:30Z, costume thread): costumes vs Rick, first round
- CLOSED (kits, stills): torso shading direction/contrast (shade16), capsule shape (capsule_r), 6 period garment classes (sil16), 25 hats as 3D meshes, 3/4 outfit cards without warp (view16). Not yet in a build.
- OPEN: tricorn shape; navy cap brightness in scene light; kidS/headband outfit trace mismatch; near arm root onto the torso on 3/4 and feet pointing the facing way; torso width/aspect in the built rig vs Rick (T008 0.65 HW vs T019 0.71 vs C16 0.63-0.94: measurers disagree); plain torsos (teen, girl, archivist, womanS) vs their Rick sources.
- Rules 670-673 proposed (new-analysis-16-costumes/PROPOSED_RULES_C16.md).

## AQ.41 (2026-12-07 20:02Z, sets thread): S67-S72 cars + road
- CLOSED (stills): car forms (Fab Standard cars), road brightness/saturation in Rick's band, police cruiser renders.
- OPEN: tree species mix + roundness, colourfulness 54-57 vs Rick 89, police far door + low-poly look, dressing rules R1-R8 on remaining kits.

## AR.2 (2026-12-07 ~21:20Z, costume thread): round 2
- CLOSED (stills): bicorne flat at 3/4 (owner note, v2 two flaps), kettle plume flat, hat ink OOM in full scenes (hatink_layer), 10 missing period hats, 41 more traced roles, coat colours, navy cap brightness, 8 front re-traces.
- OPEN: goggles lens reads too flat; whitecone forward lean; spikehelm dome too high; horns inferred from a small source; garment chroma (F1 41 vs ours 28-33, unconfirmed); legs short (LEGX test pending with Reykjavik); torso width measurers disagree; near-arm root on 3/4; hat motion not keyed.

## AQ.42 (2026-12-07 20:40Z, sets thread): S73-S79
- CLOSED (stills): garage #24 with Fab cruiser; storm road #24; day road tree mix.
- OPEN: police model low-poly + garbled door text; Fab cars not yet in the Reykjavik street build; dressing rules R1-R8 on office/bookshop kits.

## AR.3 (2026-12-07 ~21:40Z, costume thread): round 3
- CLOSED (stills): goggles and balaclava at 3/4 (head-locked), coif removed, hatink override bug, garment hue per role (matches), teal L, 3/4 arm root (kit, not yet in an rvk still), torso width method + SIL16W, dress_long shape, pinstripe/floral.
- OPEN: casting lacks Rick reds/browns; torso height disagreement (0.86 HW vs 1.04 HH); slim shoulders (n=3); idle 3/4 arms; round-body pivots 0.05 HW outside; dress 3/4 bodice line; plaid on 3/4; lapel stitching; legs short (LEGX).

## AQ.43 (2026-12-07 21:1xZ, sets thread): S80-S81
- CLOSED: repeatable scene kit with Rick-target checks (scenekit.py); our own Reykjavik street passes the Rick night band.
- OPEN: Reykjavik street by eye still flatter than Rick's colourful nights (warm pools, facade saturation, near hero object); Fab classic + taxi FBX parts splayed.

## AR.4 (2026-12-07 ~21:45Z, costume thread): round 4
- CLOSED (measured, kits ready): torso height method + fix, shoulder shape (SIL16W=shoulder), idle 3/4 arms, round-body pivots. RULE 674 approved.
- OPEN: one rvk still per kind with 674 applied (Reykjavik batch after its current regen); violet/thick outline on rvk6v; casting lacks Rick reds/browns; dress 3/4 bodice line; plaid on 3/4; lapel stitching.

## AQ.44 (2026-12-07 21:46Z, sets thread): S83-S84
- CLOSED: our bookshop interior in Rick's #23 band (scanned floor/wall/ceiling, real props, edge-cut near chair, larger cast). Harbour quay in the night band without boats.
- OPEN: harbour boats (Fab Standard boats requested on PC), harbour texture at the low edge (4.8 vs 6.7), character placement behind poles; Reykjavik street v4 (tyre tracks, planter hero) on PC.

## AR.5 (2026-12-07 ~22:00Z, costume thread): round 5
- CLOSED (stills): glasses v2 (owner pins), hair cap on skull at 3/4, plain-torso details, tie/bowtie, 3/4 dress line, plaid 3/4, lapel stitch, sheriff aviators.
- OPEN (Reykjavik/rig): ring hands, violet halo outline, grey trouser legs, 674 still gate. OPEN (costume): kids' necklines inferred and faint, casting lacks reds/browns, angry brows near frames, tie stripe angle on 3/4.


## AP.26 (2026-12-07 21:55Z, gap-audit thread, G150-G159)
- CLOSED in test clips: cheer (one-arm pump), startle hat speed, fall camera + dust, sit/stand, chair fall, airborne, prop show, rotary tool, face life (G158 clip), face drawings (G154/G157 sheets).
- OPEN: rule 633 (faces + face life) awaiting the owner; rvk builds hold faces152 until then. Fall buckle should bend forward at the hips toward the lens; sneak should creep toward the lens; drill push lands 2 f late; G158 blink rate 1.0/s (Rick 0.5-0.85); half-lid frames only for deadpan/smile eyes; mouth/blush/tear ramps not built; teacher brows 0.03 W close (hairline).
- Docs: A/motion/G150, G153 (+G155/G156 tests), G159; A/faces/G151 (+G158), G152, G154 (+G157). Kits tkrtgf react147, faces154, sit155, air156, face158, act159.

## AQ.45 (2026-12-07 22:01Z, sets thread): S85
- CLOSED: plain blocks in the bookshop and harbour (block census + detail pass + detailed sheds + real lamps).
- OPEN: street houses still blocks (PC v5 running); harbour boats, nets/rope; empty upper sky on harbour; counter book stack and lamp shades in the bookshop.

## AR.6 (2026-12-07 ~22:30Z, costume thread): round 6
- CLOSED (stills): glasses v4/v5 (exact traces, eyes fill the lens), archivist roll, teen pupils, kids' necklines, ink legs, police belt, straps.
- OPEN: archivist nervous-face grin reaches the lens (face trace); rig items with Reykjavik (ring hands, violet halo ink, 674 stills).

## AQ.46 (2026-12-07 22:43Z, sets thread): S86-S88
- CLOSED: harbour boats (own-built), tight night framing, street houses no longer blocks (v5), colour_pbr darkness bug.
- OPEN: Fab boats/props pull on PC (running); overhead string bulbs on the street read as large blobs; bookshop books still a little pastel.

## AR.7 (2026-12-08 ~00:00Z, costume thread): round 7
- CLOSED: violet character ink on rvk (raw INK_RGB, no rickify); rvk6x sets 50,40,45; to be re-measured on the rvk6x stills.
- CLOSED: teen auto-trace hair (ragged edge, black spike, specks), now hand-built from Rick #13.
- CLOSED: glasses faces: nervous grin touching the lens, glasses on the back of the head, one-sided/empty lenses, eyes poking out on drawn faces.
- REGRESSION FOUND AND FIXED: the hair16 speck filter dropped grandma's hair, the guestM top-hat crown and the boyF cap panel (936983e; all 22 kinds pixel-diffed).
- OPEN: sigh-face squiggle brow; back-of-head hair coverage; choirman bowler / gent bicorne cast entries (Reykjavik's call); rvk6x stills not judged yet; Antigravity T028 pending.

## AR.8 (2026-12-08 ~01:55Z, costume thread): round 8
- CLOSED: broken eyes behind glasses (owner 23:58Z): glasses16 v7 draws clean per-type eye pairs (eb75481).
- RESOLVED CONFLICT: T028 torso 1.05 HW vs C16 0.90. A pixel re-read of T028's frames gives ~0.92 pooled, so 674 stands. 3/4 arm roots: ARM16 stands. Glasses fill confirmed.
- OPEN: rvk6x stills not yet judged (674 body, ink 50,40,45, 633 heads, glasses v7); sigh squiggle brow; reds/browns in casting.

## AQ.47 (2026-12-08 01:44Z, sets thread): S90-S92
- CLOSED: open sides of the bookshop, empty reverse of the harbour, no FX layer, no hand-off to builders, grime default (Rick is clean).
- OPEN: street still with linear colours on PC; only three Reykjavik hubs built (story may need more); wall bevel may over-round (Rick walls sharp); FX checked on stills only, not in motion.

## AQ.48 (2026-12-08 02:35Z, sets thread): S94-S96
- CLOSED: missing Reykjavik hubs: Christmas living room, print shop, bookshop exterior with bare toy window, snowy day street with red postboxes (presets livingroom, printshop, street_day_snow; mvp-media 0ff64cd).
- OPEN: day sky without Rick's big 3D cumulus; shop window reads dark from outside at day; five-station check not yet run on the three new presets; FX in motion unchecked.

## AR.9 (2026-12-08 03:35Z, costume thread): glasses v8/v8.1, facial hair library, rvk6x outline
- CLOSED: broken brows/eyes/extra mouths on the 4 glasses kinds (v8 8be590c: drawn brow pair per eye type + T7 eyes, one mouth group); cry_laugh "hideous" (944faba: was mapped to squeeze eyes + twisted 3/4 trace mouth; now happy arcs + drawn toothy grin per Rick #14).
- CLOSED: Rick facial hair options. Census of all 24 videos = 30 styles in 13 videos (new-analysis-16-costumes/fhair/rick_fhair_census*). Library costumes16/fhair (mvp-media 3xxwx9 f232f43): 25 traced from Rick's frame as layered polygons, 5 hand-built on the grid; cast.json "fh16"; moustache sits Rick's own gap above the face's mouth, beards start at the resting mouth line, mouth redrawn on top (horseshoe keeps Rick's own mouth). Owner notes 03:05Z (horseshoe rectangle, walrus straw, pencil on shout, beards higher) fixed in v2, sheet fhair/c16_fhair_v2_all30.jpg.
- CLOSED: rvk6x character outline was violet (39,21,47): compositor ring had its own plum; Reykjavik CINK_RGB 45,28,37 -> (40,28,32), 0.049 HW (tegld4 5409ca9). Lumpy hull = still-tool scale artefact only.
- MEASURED: rvk6x chin-hem 0.88 HW (Rick 0.90), rule 674 working.
- OPEN: beards foreshorten only by sliding on 3/4; possible over-split handlebar/brush variants; non-glasses face audit sits with the faces thread.

## AP.27 (2026-12-08 04:35Z, gap-audit thread, G160-G171 + readiness)
- CLOSED in kits/tests: fall buckle toward lens (G160), sneak toward lens (G164), catch, face accent ramps (G161), action camera table (G162, rule 634), kit integration (rickpack G165/G169), sound planner (G167).
- OPEN: production build not wired to rickpack/camplan/sound167 (Reykjavik thread told, commit cd85313); shot structure planner unvalidated (G168/G170); sitting/hunched/kneeling bodies and per-kind action cards (teacher only); narration lip-flap (card 635); eyelines ~90 % lens vs Rick ~55 %.
- Readiness: ~40 % today, ~60-65 % wired (A/READINESS_ESTIMATE_2026-12-08.md). Recommendation: 20-30 s pilot before full 2K.

## AQ.49 (2026-12-08 04:39Z, sets thread): S97-S102
- FOUND: blind readers identify our sets 18/18; closeness ~45 % (interiors ~60-65, day exteriors ~25-35).
- CLOSED: camera-side walls bare (living room), shop window showed tin facade, glow-plane rectangle, flat interior fill (key spot + cast-only fill), flat night sky (moon/fog/bloom), small round day clouds, plain tin walls and lamp posts on the day street.
- OPEN: snow/water planes uniform; wide framing with empty lower third; generic cloned dressing; style consistency interiors vs exteriors; motion untested.

## AQ.50 (2026-12-08 04:58Z, sets thread): S103-S104
- CLOSED: flat water plane (WRIPPLE), uniform snow sidewalk (SNOWLIFE), oversized moon.
- MEASURED: matched blind check 35 % -> 53 %; ours still identified 6/6.
- OPEN: coherent stylised material look (photoreal Poly Haven furniture vs clean exteriors), painterly clouds, medium framing (builder), regular footprints, pure primary facades.

## AS.1 (2026-12-08 05:50Z, faces thread): face2 rebuild, final-card face QA, FM1
- FOUND: owner's face faults (worried/nervous/smug/sigh/look-up/blink brows, cheesy grin double brows, queasy no face, sad tilt extra mouth) all trace to whole-frame traces; 39/76 raw traces fail a part count.
- CLOSED: every non-glasses face rebuilt from labelled parts (face2); final-card checker qa.py; checker-found faults fixed (brows under hat brims and fringes, grin into an eye, mouth on a moustache, open mouths on the chin, tears touching the laugh mouth, eye lines above cool shades, glossy and grey hair hiding brows). Front faces of all 18 non-glasses characters: 0 faults except 3 borderline (cry-laugh tear tip on a squeezed eye, which matches Rick, and one wide grin 5 px from a moustache).
- CLOSED: face motion planner (facemotion.plan) to FM1/G151 numbers; one lid source in rickpack (tkrtgf ab9f9dd); narration keeps mouths shut (635). Rule 636 owner-approved 05:20Z.
- OPEN: head sway/bob channel not keyed in rickpack (hp carries react/roll); listener clips slightly too still (11 % drawing-change vs Rick 15-45 %); glasses kinds (costume thread); tsar uses banned 'sideburns' (333b).

## AP.28 (2026-12-08 06:20Z, gap-audit thread, G172-G174 + wind-down state)
- CLOSED: per-kind action cards (G172), sit/stand direction bug, face2 wired with facemotion as the single face source (G174), listener eyelines (front head + pupils to the speaker), rules 635/636 approved.
- OPEN for the next session: the pilot (Reykjavik thread, owner-approved 04:54Z) is the judge, so fold its findings first. Also open: facemotion head channel unkeyed; turned face2 cards still fault (faces thread); shot planner unvalidated (use the 3-framings default); sitting with no seat reads small; hunched/kneeling work bodies not re-checked on non-teacher kinds.

## AT.1 (2026-12-09 19:10Z, thread "Resume Rick-style video work": doc audit on resume)
- Checked: rulebook (tkrtgf 0799c1f, rules to 674 + 633-636), guide v2.50 c9a7d745, gap report AP.28/AS.1 ab04fd5c, both task prompts, project memory. Hashes matched RESUME's last lines, so no thread wrote after the Dec 8 pause.
- Rulebook is coherent: old text stays for history, retirements live in 572, 572a, 604 and 651. Rule numbers 658-669 (sets) and 675-689 (costumes) are reserved, not approved.
- CONFLICT FIXED: both task prompts still carried older owner-taste sections (326a look menu, six-look limit, AK.1 no-ducking + melodic house/punchy bass, BB 472/474/475/435, BE.5/BF 532 scene count) above the later sections that retire them. Builders reading top-down could follow them. A PRECEDENCE INDEX now sits near the top of both files (backups *_backup_2026-12-09_pre-precedence-index.txt) and lists every retired or amended section with its replacement.
- CONFLICT FIXED: project memory index lines that still stated retired rules (music defaults, 326a looks, higher-activity pacing 435, drone joins/2 s beats, edge density 28 %) are marked retired.
- No other contradictions found; open work unchanged from AP.28 (pilot fixes, face2 3/4 faults, facemotion head channel, sitting/kneeling, flat hats, sets lighting).

## AU.1
2026-12-09 19:35Z faces+costumes thread (code mvp-media claude/project-thread-ygfz4h 6fa71c7 = face2 r31vd4 + costumes 3xxwx9).
- FACE 3/4 FAULTS (open since AS.1): cause = placement checked on the FRONT card only; at L/R the feature group slides by the turn (measured ~-95 px at L2 on teacher) while hair/outline slide less. FIX face2.angle_fit: per-angle empty card -> hairline + distance-to-outline in face coords; slide toward centre (<=60 px) then narrow (mouth >=0.6). kidS L2+R2 qa faults 103 -> 18; the rest seen by eye = qa false positives on the shaded lower cheek / red flush (open: make qa compare against the blank card's own pixels).
- side_eye: traced mouth was a broken stub -> drawn off-centre tick. Rick side-eye frames 03_00352, 04_00389.
- HEAD CHANNEL (open since AP.28 "facemotion head channel not keyed"): headbob.py keys facemotion sway/bob ADDITIVELY on hp (react keys kept); writes hp['f2ang'] (face angle runs) for head-worn 3D items. Not yet run in a build.
- FLAT HATS (open): guestM top hat (Rick #23 t48.8, cream crown + cream brim + black band) and boyF trucker (Rick #24) now 3D (hat3d_rick.py strip + post-pass; yaw per face angle). LESSON: on an eye-level camera a flat-ish brim shows only its dark underside: dip the brim front so its cream top faces the lens (Rick draws the brim as a light ellipse).
- ROLE-CORRECT (rule 604 message + owner pilot note "police officer posting mail"): postman = Rick police uniform minus stars + satchel strap + plain navy conductor cap [INFERRED, Rick has no postman].
- FACIAL HAIR AT 3/4 (open): turn16 foreshortens the far half (1-0.45|TD|/127) [INFERRED numbers].
- OWNER SHEET (rule 329/330 style, real rig): https://claude.ai/artifact/9aHXsbY7XC8SR1LZQ4JPxk, 84 faces F + 3/4 beside Rick crops (31 without a Rick frame of that exact face, labelled). Cards for Reykjavik wait for the owner's yes/no.

## AV.1 (2026-12-09 19:26Z, thread "Make sets look like Rick's")
Sky: sphere puffs -> painted streak layer (closed for the presets). Day sky navy -> azure (closed). Interior grade cool -> warm golden (closed). Street framing wide/empty -> medium (closed in the preset; builders must keep it per shot). OPEN: primary-paint facades and plain box buildings, flat snow ground, flat water without reflections, sparse foregrounds. Blind closeness 60-65 % (S107).

## AV.2 (2026-12-09 19:40Z, sets thread)
Owner-found fault: BAKARÍ blade sign half-hidden behind the shop fascia (no probe caught it). Fixed in the kit (fit_text, signs kept clear of the shopfront). Gap: lettering needs a per-still 2x zoom word check (guide v2.53). Open: blobby curb snow banks in the reverse view.

## AV.3 (2026-12-09 19:47Z, sets thread)
Blind round 7: 3/3 pairs fooled (content not matched, see FINDINGS S109). Curb snow blobs closed. Day water calmer/reflective. Open: box buildings (trims/siding/signage variety), fuller near-corner foregrounds, interior foreground occluder kept (reader praised it).

## AT.2 (2026-12-09 ~20:00Z, resume thread: Reykjavik pilot v2 = post-passes on rvk6p)
- Owner pilot notes FIXED on stills (cloud, 25 %): S06 bookseller off the crate (crate + basket moved), S09 lever now pulled DOWN by the printer's hand keyed on the handle (lever no longer moves by itself in S10), S10 printer clear of the press side, S11 postman mirrored so he faces his walk, S12 family on the sofa edge with seated cards made from their CURRENT outfits (old bodysit cards had stale outfits = the "clothes change"), candles moved out of dad's pen line, PRENTSMIDJA sign hidden where the frame edge cut it (lettering rule AV.2).
- OPEN: bald fisherman (S07) waits on the faces/costumes thread's hair16/face2 cards; seated pose is still a straight-leg card at 78 % leg length, not Rick's knees-forward sit (G155 sit legs need the rickpack build); sound167 not wired (no SFX bank on disk).
- LESSON: the full Reykjavik rebuild is not reproducible from git (cast libraries live only in an ephemeral /root/cc; motion.py and kit versions drifted). Builders must push a tar of the cast texture library and the exact src snapshot with every render package, or the next session can only post-pass the last blend.

## AU.2 (Dec 9 2026 21:05Z, faces/costumes thread): owner yes/no round 1 -> 80 YES, 8 NO; all 8 redone
- NO faces (dazed, hypnotized_lids, look_down, look_up, skeptical, sleepy): owner reason "lack of concrete emotion". Fix = draw the cue Rick uses for that emotion, not a generic eye/brow mix: ring eyes under heavy lids + sweat drop (dazed, #03_01618), red spirals under lids (hypnotized_lids, #24_01621), big ring eyes pupils up (look_up, #24_00021), ring eyes under lids looking down (look_down), half lids + one brow up + one-sided smirk (skeptical, #03_01334), heavy lids + small o (sleepy). face2.py eye kinds ringlid/spirallid/ringup, sweat(), mouth 'smirk'.
- NO hats/costumes ("lack direct copying of Rick... bodies, costumes and hair off"): our top hat had a CREAM brim (Rick #23 brim is black); our trucker was tipped sideways with a red mesh back (Rick #24 t20/t21/t34 = white crown, red piping, red peak worn forward). Outfits re-measured on full-res frames: #23 buttons r .068 torso width (ours .033), rose r .16 (ours .045) with leaves; #24 collar, placket with white buttons, chest pocket with pens (ours had a red tag Rick does not have); Rick brown side hair / bob, brown moustache, thin black legs.
- LESSON: a costume auto-trace of one Rick frame is not a copy: re-measure every detail's size and position on the full-res frame (u,v in his torso box) and compare side by side before showing the owner. Round-2 sheet https://claude.ai/artifact/T9FfABLVa3fPE61RsWief9, code mvp-media ygfz4h dc38e9d.

## AW.1 (Dec 9 2026 21:16Z, narrator thread): Rick narrator vs our Drew (measured, demucs vocal stems of #10 #22 #25 vs Reykjavik vo_final)
- Rick: F0 median 173-204 Hz (p95 ~320), 3.55-3.73 w/s, NO pauses >=0.3 s (silence 1-6 %), bass 80-250 Hz +7..+8 dB vs 250-1k, 2-4 kHz -17..-18 dB, crest 14.6-14.9 dB (heavily compressed). Ours (Drew): 163 Hz, 3.57 w/s, 22 pauses/min >=0.3 s (19 % silent), +3.5 dB, -11.5 dB, crest 21 dB. Demucs on our own mix moved our numbers <1 dB / 3 Hz, so gaps are real [rule-grade on 3 videos, one measurer].
- Voice ID: ECAPA voice-print vs 3,467 ElevenLabs male EN library previews; same-voice calibration (Drew preview vs Drew VO) 0.69; Rick self 0.93-0.96; best library = Haseeb - Social Media & App (DfyC3OvvfERKzYGchkdL) 0.557 raw, 0.56 after chain; Drew 0.39. No confirmed library match [Rick voice likely private/custom].
- Chain (handoff/2026-12-09_narrator/rickify.py): cap silences to 0.14 s, match-EQ to Rick LTAS (clamp +-9 dB), comp 4:1 -24 dB + limiter, -14 LUFS. Owner choice pending: A Haseeb+chain (rec), B Drew+chain, C voice design. Page https://claude.ai/artifact/SviXfGjKmFFab7QAuXvayD

## AU.3 (Dec 9 2026 21:25Z, faces/costumes thread): whole pilot cast re-checked against Rick sources
- The owner-facing rig sheet was built WITHOUT the build's costume switches (SIL16CAP/674/SHADE16/LEGINK16...), so it showed old egg torsos the build no longer renders. LESSON: every owner sheet must load the same switches as the build (rigsheet gentex STYLE16=1).
- Body builds were wrong vs Rick for 4 kinds (body16.py): fishwife slim (Rick #06 torso 0.62 HW, chin-hem 0.94 HW), organbuilder/grandma average, postman stocky like Rick's policeman #13.
- 4 kinds used flat hat cards or no hat where Rick's source wears a 3D hat: sailor bandana (#15), organbuilder striped cap + brown side hair (#03), gent captain bicorne (#04), choirman bowler (#03). Now 3D via hat3d_rick.post (rule 672). This also explains the owner's pilot note "man on ship has no hair". Code ygfz4h f1a3517.

## AU.4 (Dec 9 2026 22:05Z, faces/costumes thread): owner round 2 -> 7 YES, 14 NO; round 3 built
- YES: sailor, organbuilder, gent, choirman, teacher, teen costumes, boyF cap+outfit. NO: the 6 faces again, guestM suit+hair, guestM top hat, womanS, singerM, fishwife, grandma, postman, guestW costumes.
- Owner reasons: new faces were NOT in the style of the 80 approved faces and still did not read (sleepy not sleepy, dazed not dazed). LESSON: build new expressions only from the APPROVED part drawings (ring / spiral / lid eyes, brow bank, mouth bank) and exaggerate the cue (pupils apart + wavy mouth = dazed; near-shut lids + yawn + Zs = sleepy [INFERRED cue]); never introduce a new eye drawing style for one face.
- "Costumes lack the details that Rick always has; hairstyles lack details and texture gradient; costumes lack depth." Rick garments: cylinder gradient (both sides darker, under-head band), seams/pockets/collars/lapels/ribs in a DARKER TONE OF THE CLOTH; Rick hair: light-to-dark gradient, darker strand strokes, a sheen stroke. Module costumes16/depth/depth16.py (wraps cast.body + cast.head; DEPTH16=0 off). guestM moustache = Rick's traced spiral_handlebar_tycoon (fh16, #23 t48); fh16 never climbs above eye bottom PT+650. Top hat: matte crown, band 0.16 D with two grey stripes, brim top cream / edge + underside black.
- Round-3 page https://claude.ai/artifact/UinQ3gVFdjdJV8HAY7p2Xy.

## AV.4 (2026-12-09 22:03Z, sets thread)
Blind round 10: both night sets fooled the reader; interiors 65-70 % (caught). Open for interiors: contrast, pressed-tin/patterned ceilings, wall clutter, bold contrasting colour blocks. Rounds 5-10: 9/18 fooled.

## AU.5 (Dec 9 2026 22:50Z): owner round 3 -> 14 YES, 0 NO. Whole pilot cast (faces + costumes) approved; code ygfz4h 0a59887 is the standard (STYLE16 + body16 + hat3d_rick + depth16 + fh16).


### AW.2 (2026-12-09 23:30Z, narrator thread): narrator gap closed to 0.63 voice-print, owner APPROVED
Gap: our narrator (Drew) read lower, paused 22/min, brighter, peakier than Rick. Closed by: Narrator voice (owner Dec 9 2026 23:24Z, "This will be the narrator we use from now on for ALL future videos"): ElevenLabs designed voice "MVP Narrator (Rick-style)" Aq10mIsYczmkxnkgtcvX on eleven_v4, open tag [energetic, playful storytelling] (other tags as before). Every take goes through handoff/2026-12-09_narrator/rickvo.sh = rickify.py (silences capped 0.14 s, match-EQ to Rick LTAS, comp 4:1, -14 LUFS) then asetrate 0.94 resample (pitch+formants down ~1 st, pace kept). Measured on the approved take: voice-print 0.631 vs Rick (Drew 0.39, same-voice ~0.69), F0 median 200 Hz (Rick 173-204), pause share 0.9 %, crest 12.8 dB. eleven_v3 scored worse (0.54). Drew q0IMILNRPxOgtBTS4taI and flow jaEXocN5uGsKgkjJMDwq are RETIRED; every older Drew line (rulebook S3, 8, 338 pace numbers measured on Drew) is superseded; re-measure raw pace on the new voice before the first build. The Rick clone Pq4c50Q2qu1tLhh5sLT5 is locked by ElevenLabs verification: never use or work around it. Page https://claude.ai/artifact/Sy9BzGF1bCzucABXtv74pE. Remaining gap: 0.63 vs ~0.69 same-voice level; crest 12.8 vs Rick ~15 dB (slightly more squashed).

## AX.1 (2026-12-09 23:55Z, motion thread "Make motion and camera match Rick"): pilot motion post-passes (mvp-media 7vfm7p 2b3cfce, render-test/rvk7/)
- Sitting: the owner's 0:20 fault (family not ON the sofa) survived pilot v2 because rvk7patch set root location.y while y was KEYED. LESSON (all post-passes): shift fcurve keys; never set .location on an animated object. sitfix.py puts each seated card's hem on the measured seat top at the seat front; mksit2.py redraws seated legs like Rick #02 49.80-50.27 (knees bowed out, shins back in, own outfit). Stills: reads as seated.
- Eyelines (G110: Rick lens ~55 %, partner ~30 %; ours ~90 % lens): eyeline.py swaps each shown face for a pupil-look variant of the SAME approved face2 card (look +-0.035 W, head unchanged); non-leads look at the lead, the lead at its partner for 60 % of the shot then the lens. Pilot: S06, S11, S12 (31 cards). INFERRED split; numbers from G110 (~35 frames).
- Lever (0:12): hand was on the handle but the handle sat at the head, so the arm hid behind the head card. leverfix.py moves the printer so the arm shows. Check: any keyed hand contact must be visible in camera, not just correct in 3D.
- Inserts (G104): S10 close-up ran 0.43 m at f/1.8 = 1.5 s of blur. insertfix.py: f-stop floor 5.6, camera >= 0.75 m from its DOF target. The insert still frames the platen underside; a Rick insert shows the hand + the printed sheet (open).
- Not done: ~3 framings/sentence needs VO timing (pilot is silent) -> camplan in the full build; kneel/hunch had no pilot case left after rvk7patch.

## AV.5 (2026-12-09 23:56Z, sets thread): blind round 11 = 0/4 fooled; interior grade de-oranged, darker floor/edges; street reframed; default-on set post-pass for built blends (FINDINGS S128, mvp-media yzrarr f71c543 + 448fc0c). Open: snow lower third still plain, harbour water/wood generic, pilot living room is evenly lit (needs rebuild from the livingroom preset, not a post-pass).

## AT.3 (Dec 10 2026 00:20Z, pilot thread "Resume Rick-style video work"): pilot v2 render faults + sound v2 + default build path
- rvk7p v2 rendered with BLANK WHITE characters: Freestyle hatink layer disabled -> its socket feeds white into C16_hatink_over (alpha = char mask). Fix nofs.py bypass (5kt6vs 234b247). Never just disable a comp-fed view layer.
- Owner Dec 9 5:54 PM CT on v2: (a) S12 arms "tweaking": page-turn keys move hand targets 0.15-0.2 m in 3 f -> arm cards sweep across the torso; seated Rick readers hold still -> s12fix holds seated hands at rest. (b) "table glitch" (3rd report): N_journal plane coplanar with the coffee-table top (z 0.37) = z-fight; lifted 12 mm, de-glowed. Lesson: flat props >= 10 mm above their surface; probe coplanar pairs before render.
- Keyed-property trap again (sitfix, motion thread): setting .location on an animated root does nothing; post-passes shift fcurve keys.
- rvk7f chain failed: git archive FETCH_HEAD inside a PC worktree resolved to the wrong ref -> pin shas in chains.
- SOUND v2: narrator 690 take A (0 pauses) rubberband 1.0572 -> 56.50 s, 3.54 w/s; word drift vs the built timeline median +0.05 s, max 0.46 s (drop-in, no re-time). sound167 4 cues + 3 stingers + 34 SFX (CC0 bank handoff/sfxbank_cc0), -14 LUFS, bed -40.6 dBFS, rule 628 PASS; measured SFX 45/min on stems (> Rick 35) -> thin next round.
- DEFAULT_BUILD.md v0.1 (5kt6vs render-test/rvk7): one ON-by-default path, steps 0-9 with owning threads (owner goal: concrete repeatable recipe).

### AX.2 (2026-12-10 00:30Z, motion thread): round 2 (mvp-media 7vfm7p)
- Framing vs Rick measured on the narrator-690 words (pilot S04-S12): ~0.9-1.8 framings/s (cuts + >25 % size changes), i.e. at or above Rick's ~3 per ~3 s sentence. No framing pass needed for the pilot; the S10 macro push was the excess (fixed below).
- pressinsert.py: S10 rebuilt to G104 grammar: tight top-down on the BÓKATÍÐINDI 1944 sheet, own arm (ink line + mitten) enters 587, pull ends ON "out," 636, 12 f crane/pull-back lands on "The" 650 with the journal held up to the lens. LESSONS: a lifted sheet must rise clear of the bed edge before it rotates (it cut through the bed); paper with emission 0.35 blows to pure white in a close-up (emission off, room light only).
- s12calm.py: page-turn hands jumped 0.23 m in one frame (owner "arms tweaking"); Gaussian sigma 4 f + 0.06 m/f cap = still seated hands (Rick seated bodies frozen). '?' FX card was half inside the table (centre 1.6 cm above the top for a 10 cm card): FX cards sit with their bottom >= 6 cm above a surface.
- Kneel/bend tests (handoff/2026-12-09_motion/kneel_bend_vs_rick.jpg, judgement): mkkneel card (thighs near-vertical toward the lens, shins splayed out along the ground, Rick #10) reads as a low kneel only up close, ~50 %; on a mound it hides. Bend = lean empty 40 deg + head -0.6x counter-tilt + hands to ~0.4 m side / 0.28 m up, ~40 % vs Rick #22: above ~40 deg the torso card opens a gap at the hip (legs are fixed noodles), and Rick's deep reach is a 3/4-back crouch with the head down, which our front card can't show. Rick pre-poses deep crouches at a cut (G134 4/6); builders should cut to a pre-posed close/low framing rather than animate a deep bend.

### AX.3 (2026-12-10 00:50Z, motion thread): pre-posed deep poses (decision: cut to a held deep pose, never animate into it; Rick G134 4/6, rule 604)
- mkpose.py (7vfm7p) draws a LEGS card for <ch>_body_blegs that starts at the hip points ROTATED with <ch>_lean (pivot 0.62 m), so the torso and legs stay joined at any lean. LESSON: the card's image x is MIRRORED vs world x on our rig: generate the card with -LEAN for a rig lean of +LEAN.
- Recipes (tests/posetest.py on the pilot rig, sheet handoff/2026-12-09_motion/preposed_kneel_crouch_vs_rick.jpg, judgement): KNEEL (Rick #10) = mkpose kneel, root drop 0.443 m, lean 0, close medium camera ~1.5 m at chest height 35 mm: ~70 %. CROUCH (Rick #13) = mkpose crouch at -70 (rig lean +-70), drop 0.272 m, head counter-tilt 0.6 x lean (net ~28 deg), hands planted ~0.6 m ahead on the floor, LOW camera (0.1 m up, 1.1 m off, 28 mm) framed on the head so the body recedes behind it: ~65-70 %. Earlier animated bend tops out ~40 % (hip gap > 40 deg).
- Builder rule (INFERRED from G134 + these tests): a deep kneel/crouch/duck appears at a cut, already held, framed close or low; an in-shot bend stays <= 40 deg (G134 #22 reach).

## AV.6 (2026-12-10 00:22Z, sets thread): finish vignette bug (tiny sharp centre ellipse + flat darkening since 8460fba) fixed in mvp-media yzrarr f50fbce; pilot blends need the post-pass re-run. FINDINGS S130.

## AX.4 (2026-12-10, motion thread "Make motion and camera match Rick"): walk head bob + gesture timing post-passes
- Measured on the pilot (cloud, rvk7f_day.blend): walking head bob 0.017 head-widths (HW) peak-to-peak on S11 postman vs Rick G67 0.06 (#19 stroll) to 0.22 (#07 strut). Raised-arm gestures (gest.py, 25.7 s, 57 events): rises 7-16 f, end pose held median ~11 f; Rick G75 rises 3 f (energetic) / 5-6 f (calm), holds median 24 f (guide x.875). Camera kinetics and framing rate were already Rick-like (AX.2), gesture count (~2.2/s over all visible characters) and kinds (~24) are not short of Rick.
- walkbob.py (mvp-media 7vfm7p 82a8775): bob once per step, low on contact, nod 4 deg lagging 1.5 f; A = 0.15 HW brisk, 0.08 other gaits (INFERRED between the two measured walks). Postman now 0.164 HW p2p. LESSON: _SHW shadow twins SHARE the action of their source object; a pass that keys both doubles the motion (first run gave 0.31 HW). Dedupe by action name in every post-pass.
- gestsnap.py (f79e9a8): replays each 7-16 f rise in 5 f and holds the end pose for the freed frames (nothing later moves). Skips S09/S10 (contact) and S12 (s12calm). 68 gestures re-timed in the day blend. Sheet handoff/2026-12-09_motion/gestsnap_before_after_S06.jpg.
- Both ON by default; DEFAULT_BUILD step 4 order: sitfix, leverfix, insertfix, pressinsert, eyeline, walkbob, gestsnap.

## AV.7 (2026-12-10 00:56Z, sets thread): blind round 14 at 720 px: street + day harbour fooled the reader; interiors 55-60 %. Blind stills must be >= 720 px (S134).

## AX.5 (2026-12-10, motion thread): hunch pose recipe
- Rick hunches (catalog ALL.tsv: #01 22.0, #03 18.0, #13 23.5, #14 18.0, #25 17.5/18.0; G159 tool work): torso ~15-20 deg forward, knees softly bent, hands at belly/chest or on the carried item, head forward; sneaks glide with no head bob (G159), so walkbob must NOT run on a sneak.
- mkpose.py hunch mode (7vfm7p 4f5d7b1): legs card from the rotated hip points, knees forward under the lean, feet planted, root drop 0.057 m. Recipe in tests/posetest.py header (S11 grandma rig, ~65 % vs #25/#03 by judgement; sheet handoff/2026-12-09_motion/hunch_vs_rick.jpg). Unlike the crouch note in AX.3, the card lean SIGN matched the rig lean here: check that the knees bend under the torso lean on a still and flip if not.
- Not applied to the pilot (no hunch beat in S04-S12); for the next build: tool work (printer at the press) and any sneak beat.

## AX.6 (2026-12-10 01:20Z, motion thread): OWNER CORRECTION, Rick #10 is a GROUND SIT, not a kneel
- Owner 7:12 PM CT: "The kneel pose you're relying on is actually Rick's character just seated. His legs come out naturally fully ... protruded onto the terrain in front of him." AX.3's mkpose 'kneel' (thighs short, knees on the ground) was a misread; SUPERSEDED.
- tests/groundsit.py (7vfm7p 609482e): root drops until the hips touch the floor (S11 grandma 0.699 m); the straight legs card (+_SHW) is hinged flat about the hip line, feet toward the lens, shortened LEGK 0.6; camera low (~0.45 m, 1.25 m out, 35 mm) so the legs foreshorten like #10. Sheet handoff/2026-12-09_motion/groundsit_vs_rick10.jpg. Remaining gap: Rick's arms hold the prop at the belly (arms visible), rounder torso bottom.
- LESSON: classify a Rick pose from where the HIPS are (on the ground = sit) before naming it; check with the owner's eye on the ref, not from the leg shape alone. Crouch (#13) and hunch recipes stand.

## AX.7 (2026-12-10, motion thread): camera whips on stressed words (camkick)
- kineticcheck on pilot v2 (rvk7p_pilot_v2_sound_S04-S12.mp4): move 84.2, burst 12.0 (Rick median 17), p90 21.9, maxgap 5.93 s (S11-S12; Rick state change every 1.6-3.5 s), plus ~7 s of near-still camera over S07 end-S10 (S10 since rebuilt by pressinsert).
- camkick.py (7vfm7p f1b0991): eased arc (24 deg about the target's vertical axis) + 10 % push over 10 f, LANDING on a stressed narration word, new angle kept for the rest of the shot. Safety: target and every head keep line of sight (a floor lamp swung across grandma in S12 on the first try), and every head in frame stays in frame (S11 lost the postman at 24 deg -> 12 deg in 5 f, same whip speed). Cloud clips: 4-7 frames >= 20 px/f per kick. Kicks S07 452, S08 517, S11 746, S12 814; whoosh cues 442/507/741/804. A kick on top of an existing push (S12 868) cut characters out: do not stack.

## AX.8 (2026-12-10, motion thread): 3D hats leak into every shot (HATS70)
- Found while auditing prop contact: hat3d_rick.post links each 3D hat to CHR_<shot> AND a top-level HATS70 collection; per-shot renders exclude only other CHR_/SHC_, so all 80 hat objects render in every shot (S06 f360: S07 fisherman's bowler floating in the sky). Fix hatsleak.py (7vfm7p 9528234) excludes HATS70; sheet handoff/2026-12-09_motion/hatsleak_S06_before_after.jpg. Root fix belongs in hat3d_rick.post (ygfz4h).
- LESSON / probe for every builder: after any post-pass that ADDS objects, list each rendered shot's visible meshes whose name prefix is another shot (w2c in frame) -> must be zero.
- Prop audit: all pilot held props are hand-variant cards (hand_books/songbook/bag/pen/readbook = Rick's mitten-over-object, 2g-1); no hand-prop drift possible. No passes/handovers in the pilot.

## AX.9 (2026-12-10 ~01:45Z, motion thread): OWNER round 2 on the ground sit -> groundsit v2
- Owner 7:26 PM CT on v1 (flat legs card laid on the ground): "The holes for his legs are inside his body, his legs are circular for the most part, and his feet point up. Your legs make the legs seem 2D. The rest of the lower body is also cut off ... trial and error until you get it perfect."
- Rick #10 24.1-25.0 at full res: the full capsule torso sits on the ground (round bottom visible); two leg holes INSIDE the lower torso ~14 cm up; legs are thin round tubes in flat dark ink (no shading) running toward the lens; feet point UP (heel down, short up-stroke); one leg in a V, one straight.
- tests/groundsit.py v2 (7vfm7p 123f4c4, v1 kept as groundsit_v1.py): legs card hidden; root dropped so the TORSO card's bottom row (505) touches the floor; two bevelled curve tubes (r 0.013, emission ink 0.012/0.012/0.024) from holes 0.14 m up, +-0.065 m, out 0.30 m along the ground (splay .12), foot 0.09 m up. 8 test rounds; sheet handoff/2026-12-09_motion/groundsit_v2_vs_rick10.jpg (front + 3/4). Left: Rick's chest-held board and longer capsule (design).
- LESSON: compare at FULL resolution crops of the body part (holes, leg shape, feet), not thumbnails; a flat card on the ground reads 2D, real tubes in flat ink read like Rick.

## AX.10 (2026-12-10, motion thread): Rick #13 "crouch" is a PRONE PEEK (re-read at full res after the owner's #10 correction)
- Rick #13 15.3-16.2 ("The officer looks under the couch"): floor-level camera; the officer's head rests just above the floor, tilted ~30 deg; the body lies flat AWAY from the lens, so it is hidden behind the head; one arm comes down from under the chin to a mitten on the floor. AX.3's crouch card (torso pitched over bent legs) was a misread like #10.
- tests/prone.py (7vfm7p d1a4a0c): bake + drop the root's LOCKED_TRACK billboard (else the pitch is undone), pitch the body 90 deg away about the feet (flat = edge-on to the floor camera = hidden), re-stand ONLY the head card facing the lens with a 30 deg roll and sink it to the floor (HEADSINK .12 HW card margin), move the shoulders (ap) under the head so the arm comes from under the chin, hand on the floor (ray-cast floor height). 12 rounds; sheet handoff/2026-12-09_motion/prone_peek_vs_rick13.jpg.
- LESSONS: (1) character roots carry a LOCKED_TRACK to the camera: bake it before any whole-body rotation; (2) update the view layer after setting .location before reading matrix_world; (3) re-check every Rick pose we named by eye at full res (two of two "deep poses" were misread).

## AX.11 (2026-12-10, motion thread): hunch -> sneak step with 3D tube legs (Rick #25 17.8)
- Rick #25 at full res: torso capsule leans ~18-20 deg into travel; thin legs from the torso bottom; one knee raised to about hip height with the shin hanging back (tiptoe), the support leg long and slightly bent; hands forward carrying the item. The AX.5 hunch card (both knees bent, feet planted) did not match.
- tests/sneak.py (7vfm7p 91e68ec): rig lean, flat legs card (+walk variants, keyed hide_render removed) hidden, two emission-ink curve tubes from hip points read off the ROTATED torso card (card px -> world via its local bbox), support foot on the floor; recipe in the header; sheet handoff/2026-12-09_motion/sneak_vs_rick25.jpg (~75 %, judgement).
- Shared method for posed legs (ground sit, prone, sneak): tube legs in flat ink beat drawn leg cards whenever the pose leaves the standing silhouette. LESSONS: freeze only TRANSFORM fcurves on the rig (hide_render keys decide which card/drawing shows); keyed hide_render overrides a static hide (remove the fcurve first).

## AX.12 Seated legs in 3D (motion thread, Dec 10 01:58Z)
- Recheck of the chair/sofa sit vs Rick #02 48.2 (bench, full res): torso bottom ON the seat, thin legs (~.05 HW) drop from the seat front, knees TOGETHER, shins near-vertical to the floor, feet slightly apart. Our sit2 cards (mksit2.py) drew knees bowed OUT = misread (3rd pose misread after #10 and #13).
- seatlegs.py (7vfm7p ef8f936), post-pass AFTER sitfix (night blend, S12 grandma/mum/dad): clears the legs off each sit card below its hem (per-character material copy) and adds two flat-ink tube legs parented to the sit card, sharing its hide_render keys. Defaults YAW 0, HIPX .04, THIGH .12, KNEEX -.015, FEETIN -.02, LEGR .009; SEATLEGS=0 off. A 35 deg sideways yaw (tried first) read as legs swinging off the sofa. Sheet handoff/2026-12-09_motion/seatlegs_vs_rick02.jpg, ~70 % (judgement): Rick's knee bend and the forward foot do not show yet.

## AX.13 Recipe recheck at full res, prop pass, bean pose test (motion thread, Dec 10 02:16Z)
- Recheck vs full-res Rick: run/sprint OK (Rick #23 f1352-1356 torso lean ~28 deg by PCA vs ours 24; legs are wider-stride noodles in Rick: guidance). Swing (#21 f359-373), throw (#21 f437-443), lean_reach (#13 f717-722), victory (#08 f2027-2034) read the same. The only misreads found: #10 kneel (ground sit), #13 crouch (prone peek), #02 sit knees (together, not out).
- PASS = TOSS (Rick #21 f446-457, frame by frame): the giver holds the open briefcase on one mitten; on the word it leaves the hand, arcs across in 3 f with a ~40 deg tumble and lands FLAT and dead on the receiver; the receiver does not reach. tests/passprop.py (7vfm7p 3ea7502): 3D prop baked per frame, held -> D 3-4 f arc (ARC .18 m) -> lands flat; CATCH=chest = two-hand chest carry (Rick #23 f1346 money stack): receiver h3 targets + noodle mid-handles (b3/b3b) keyed per frame; the giver's hand-with-prop card swaps to the empty hand card on release. Sheet handoff/2026-12-09_motion/pass_toss_vs_rick21.jpg (~75 %, judgement). Held props in the pilot (hand-variant cards) need no change.
- seatlegs noodle legs 93cbe99 (bezier, auto handles; guide l.1426 curved limbs).
- Bean body (faces/costumes ygfz4h d167535): ground sit / prone / sneak re-run with TORSOROW 534, HOLEX .30 W, LEGR .011: all hold; sheet handoff/2026-12-09_motion/bean_poses_vs_rick.jpg. bean16.post double-shifts on _SHW twins (shared actions; dedupe by action name). Seated _bodysit cards are per-pilot (mksit) and still show the old torso: regenerate from the bean btop.

## AX.14 Seated family on the bean body (motion thread, Dec 10 02:26Z)
- seatlegs (7vfm7p, after 93cbe99): Rick #02 legs form an inverted V, knees together at the seat front and feet apart on the floor; defaults THIGH .18, KNEEX -.03, FEETIN -.06, LEGR .011 (bean tube 22 px). SITDIR=<bodycards dir> swaps each _bodysit image to that kind's bean btop before cutting (pilot S12 kinds: grandma, womanS, guestM). Sheet handoff/2026-12-09_motion/bean_seated_vs_rick02.jpg (~75 %, judgement; Rick's hands rest in the lap).

## AX.15 Talking-pair staging (motion thread, Dec 10 02:40Z)
- Rick #22 t10-12 (full res) two-shot: speaker nearer the lens, listener behind and beside (head size ratio ~1.3), head centres ~1.1 speaker head widths apart, bodies touching/overlapping a little, listener 3/4 side-eyeing; group shots (#22 t24) stagger in depth the same way; medium shot, speaker head ~.30 of frame width. Ours (pilot S06 f320): same depth, 3.3 HW apart, head .15 W.
- tests/pairstage.py (7vfm7p a3d57cb, d6e3183): moves the LISTENER root (shifts x/y keys; _SHW shared action once) to RATIO 1.3 / GAP 1.1 for the whole shot; run before eyeline. S06 result reads like #22 (sheet handoff/2026-12-09_motion/pairstage_vs_rick22.jpg). CAMFIT (opt-in) dolly failed: a whole-shot dolly breaks later pushes and loses the speaker -> medium two-shot framing must come from the camera plan. LESSON: portrait cameras with sensor_fit AUTO fit the HEIGHT, so horizontal fov = 2 atan(tan(a/2) * rx/ry).

## AX.16 Shot size vs Rick (motion thread, Dec 10 02:48Z)
- Biggest head per frame (pilot rvk7f blends, every 6th frame, head .43 m projected with the portrait fov fix; /root/headsz.py): ours p25/p50/p75/p90 = .15/.21/.29/.34 W vs Rick (guide 2i-4) .15/.22/.29/.35. Per shot: S04 .15, S06 .20, S07 .29, S08 .35, S09 .15, S11 .11 (walk wide), S12 .22, S10 insert (no heads). Shot sizes already match Rick: NO framing pass. The S06 two-shot sits at the wide end; pair it as a medium shot in the camera plan of the next build if a closer two-shot is wanted.

## AX.17 Sitting ON the seat (motion thread, Dec 10 03:05Z; faces thread review)
- Faces thread review of AX.14: our family still read as STANDING in front of the sofa (the owner's pilot note). Rick #02: torso bottom rests ON the seat top set back from the front edge (front face visible below), short thigh stub over the edge then a knee bend, mittens in the lap.
- seatlegs 931b0c4: SETBACK .16 (root x/y keys moved back from the sit swap, CONSTANT before it) + lift onto the cushion surface (~.55 m vs .47 m front lip); thighs reach over the edge (THIGH + SETBACK), KNEEDROP .05; LAPHANDS (h3 + noodle b3/b3b keyed per frame to the lap). LESSON: the N_sofa mesh is hidden in the viewport, so scene.ray_cast skips it: cast in the mesh's local space (Object.ray_cast). Sheet handoff/2026-12-09_motion/bean_v2_seated_on_cushion_vs_rick02.jpg (judgement ~75 %; our camera looks down ~12 deg, so less lap shows than in Rick).

## AU.6 (Dec 10 2026 02:45Z, faces/costumes thread): Rick BEAN body, owner APPROVED as default ("update all the documents so they use this", 8:39 PM CT)
Gap: our torso was a flat-bottomed capsule (rule 671/674), too narrow on short builds, with legs at the outer hem corners and arms in an A-splay; the owner: "this is ridiculous if we can't get his body shape down".
Rick (full-res #06 fishwife t62.5, #22 choirman, #24 organbuilder, 14 pilot crops): BEAN torso = rounded shoulders, near-straight sides, fully ROUND bottom;
torso/head width short .64, regular .72, round .89; chin-to-bottom .90-.96 HW; legs thin (.05 HW), start INSIDE the round bottom at +-0.30 of the half-width
(+-0.10 HW), 1.09-1.17 HW long; idle arms hug the sides with mittens at the bottom corners; heavy outline; glossy streak inside the lit edge.
Closed by: costumes16/sil/bean16.py (mvp-media ygfz4h f7ae70e2), BEAN16=1 default in bodycards16.py/gentex.py: W kid 116/short 130/tall 139/round 185 px, bottom row 534
(upper body DROP 34 rows), corner ellipse (1.0, .92) W, outline 15 px, leg tube 22 px at +-0.30 W, no hem band, gloss streak. lib_apply(L) before build
(GEO top -0.034, shx .80 W, idle hang -8 -> -2 deg) or bean16.post(body_of) on a built blend (shared _SHW actions touched once). Cards render-test/rvk3/bodycards16b (342).
Verified on the real rig (pixel scan, v1 had been 12 % too wide: LESSON, measure torso/head on the rendered rig, never on card px vs an assumed head size):
ours short .61-.64, regular .70, round ~.86, kid .58; chin-bottom .89-.92; legs 1.16 HW; mittens at the bottom row. Poses (motion thread, AX.13-AX.17): ground sit,
prone peek, sneak hold; sofa sit puts the hips ON the cushion (seatlegs 931b0c4) but the legs still read as a tripod from a front camera (open, motion thread).
Open: kid arms hang ~.2 HW low; seated hands (LAPHANDS) form a wedge. Superseded: rule 674 flat hem 480 + SIL16W shoulder squaring (Rick has rounded shoulders), body16 shoulder x-scale post-pass.

## AX.18 Seated legs for a front camera, clasped hands (motion thread, Dec 10 02:55Z; faces thread review)
- Review of AX.17 zoom: legs read as a TRIPOD (thighs toward a near-front camera foreshorten to nothing, shins splaying), lap hands formed an X wedge, tubes heavier than arms, a 3rd leg line on guestM.
- seatlegs 3f7e6f8 + 4403066: front-camera recipe = hips +-.035, short thigh diagonals down-out to bent knees at +-.085 m, .10 below the seat front, shins straight down (FEETIN 0), LEGR .009; hands CLASPED at the lap centre (LAPX .02, Rick #02 full res), arms down the torso sides. 3rd line = the leg twin on _bodysit_SHW (shadow-only copy 2 m back) was camera-visible at the main spot. LESSON: anything parented to a _SHW twin must use the main card's parent inverse (ride the twin offset) and copy the twin's ray visibility. Owner approved the bean body (8:39 PM CT) -> SITDIR=bodycards16b ON. Sheet handoff/2026-12-09_motion/bean_v2_seated_zoom_vs_rick02.jpg.

## AX.19 Seated legs in the next-round chain (motion thread, Dec 10 03:15Z)
- Reykjavik integration test (bean chain): S12 read as STANDING at 830/860 (closer, lower camera) and mum got no lift. Causes: (1) with the hips set back on the cushion, thighs ran THROUGH the cushion to a knee below the front edge, so only shins showed; (2) mum's sit spot (x 601.20) is past the sofa's end (598.65-600.95), i.e. sitting in the air since the pilot layout.
- seatlegs 37734f4: thighs LIE on the cushion to a knee just past the edge, yawed 30 deg so they read from a near-front camera; seat = highest N_* surface under the body (local Object.ray_cast, hidden meshes); a sitter past the sofa end slides onto the end seat (mum -0.53 m). Sheet handoff/2026-12-09_motion/v5chain_S12_seated_800_830_860_vs_rick02.jpg. LESSON: check seated poses at EVERY camera of the shot (the close/low end frames expose foreshortened thighs).

## AU.7 (Dec 10 2026 03:45Z, faces/costumes thread): bean follow-ups (kid arms, 3/4 torsos, walk, whole cast at 3/4)
- Kid arms hung ~.2 HW below the bean bottom (kid body BSY .82, adult-size arm cards): bean16 scales kid arm pivots x0.80 (lib_apply + post); mittens now at the bottom row.
- 3/4 torsos: VIEW16 (rule 673, approved Dec 7) was never switched on in the card generators (bodycards16/gentex), so btopq cards used cast.turn_top's cylinder warp (choirman bowtie at 0.08 of the width vs Rick's 0.28 centre line). Now default; 16 btopq cards regenerated (ygfz4h 9cda74f9). LESSON: when a rule's kit is "approved", grep every generator for its switch.
- Walk leg cards on the bean: legs leave the round bottom, no gap; pass. Whole cast at 3/4 on the rig (L2 head + qL bean + turned legs): bodies read like Rick's 3/4 domes (new-analysis-16-costumes/views/c16_views_v1_vs_rick.jpg). Open (faces thread): Rick's 3/4 faces shift the features further toward the facing side than our approved L2 cards.
- AU.7 correction (03:55Z): measured on the L2 head cards, features sit at -0.23 of the half-width (choirman/teen/fishwife; F ~0); Rick 3/4 by eye ~0.3. Within reading noise: NOT an open gap.

## AU.8 (Dec 10 2026 04:05Z, faces/costumes thread): idle arms hug the bean
Rick's idle arms lie on the torso sides (#24 organbuilder) or hide behind them (#06 fishwife); at shoulder pivot .80 W ours left a background gap. bean16 SHX .70 W (ygfz4h, post-pass + lib_apply): arm line on the torso edge, mittens just outside the bottom corners.

## AT.4 (Dec 10 2026 03:40Z, pilot thread "Resume Rick-style video work"): pilot v3/v4 renders, listenpass crash, sound v4, v5 queued
- v3 (prev_7g) had a RENDER-LEVEL hat leak (HATS70 renders every 3D hat in every shot) -> not shown to owner; v4 (chain_rvk7h, prev_7h 0bd1daa0) adds hatsleak, camkick, walkbob, gestsnap, pressinsert, listenpass. Stills: each shot only its own hats, S10 insert shows the printed 1944 sheet. Sent to owner: handoff/.../wed-reykjavik/pilot/rvk7h_pilot_v4_sound_S04-S12.mp4.
- LESSON (listenpass crash on PC): bpy keyframe_points.insert(..., options={'REPLACE'}) can return None on hide_render fcurves in 4.2; every post-pass key insert needs a fallback (find/add the point, set co + interpolation). Fixed 5kt6vs 86f4750c. Re-applied after eyeline on the night blend: renders one face (cloud-checked).
- LESSON: never pull new chain .bat files under a running chain (cmd reads .bat line by line); queue the next chain only after CHAIN_DONE. Tracked __pycache__ blocked git pull/rebase on the PC: untracked (79ba9d69).
- Sound v4: camkick whips as synth whooshes (paper-swish whips pushed rule 628 periodicity to .055); 6 swishes dropped -> measured SFX 33.7/min (Rick <=35), SFX over bed 15.8 dB, rule 628 PASS (.048). Periodicity moves +-.005 with 1-frame hit offsets: try a few offset seeds near the .05 gate. hits_v4.json, mix_v4_narrator690.wav.
- Camera thread measured v4: same camera gaps as v2 (pan 28-47 % vs Rick 16-21, tilt/crane 3-5 vs 13-18, pull 6-10 vs 15-17, roll 15-16 vs 3-11, fast frames 14-20 vs 19-34) -> camrick.py post-pass coming (after camkick+seatlegs, before listenpass/eyeline).
- v5 (chain_rvk7i, running): rule 691 bean body (bodycards16b + beanpass = bean16.post, ygfz4h 82e81ce5; rvk7faces skips body16 SH under BEAN16=1), seatlegs 7vfm7p 37734f4 AFTER s12fix+s12calm (s12fix re-holds hand keys and would erase lap hands), sets yzrarr 2eec613f floors (painted planks) + rug with PLANKC1/2 warmer for the Standard view. Cloud S12 stills: all three family members seated on the cushion (mum had been sitting in the air past the sofa end).

## AX.20 Contact probe + feetlock (motion thread, Dec 10 03:50Z)
- Probe (tests/footprobe.py + footprobe2.py, 7vfm7p 1ce3710): per frame, the lowest OPAQUE row of the visible legs card in world z vs the floor. Pilot (22 characters): S04 sailor f244-248 and S06 fishwife f334-337 hop 6 cm with a 1.06/0.94 squash-stretch on _whole (arms-up combo); S10 printer feet sink 4-8 cm while _whole eases into/out of the crouch, and float up to 8 cm on the crouch card during the 4 f ease. Everything else planted (floor +.005).
- feetlock.py (9864102), default ON, after seatlegs and before hatsleak/camkick: _whole scale z -> 1 on standing cards (scale.x sign kept: mirrored postman), hop/sink z -> 0 on standing cards, every P* pose-card run holds its deepest z (pose SNAP, Rick: no in-betweens/anticipation, guide l.874; rule 372). Result: all probed feet at floor +.005. Sheet handoff/2026-12-09_motion/feetlock_before_after.jpg. LESSON: card bbox bottoms lie (transparent margins differ per card); measure the opaque foot row.

## AY.1 Rick camera, two independent measurers (camera thread "Copy Rick's camera movement", Dec 10 03:50Z)
- Doc new-analysis-14-gap-audit/camera/CAM2_TWO_MEASURER.md (+ cam2/ scripts, stats json, example sheet). A = ORB edges, B = Farneback dense + far/near split; 24 Rick videos (10 with verified joins), pilot v2 and v4.
- GUIDANCE (A/B agree 77-94 %): Rick's camera moves on 87-90 % of frames as a CHAIN of short eased moves (p50 17-20 f, ~11 per 10 s) with short holds (p50 14-16 f); 88-94 % of shots enter already moving; no handheld shake; fast frames 19-34 % on this probe.
- Gap (both measurers agree): pilot v4 pans 28-47 % of moving frames (Rick 16-21 %), tilts 3-5 % (Rick 13-18 %), pulls 6-10 % (Rick 15-17 %), rolls 15-16 % (Rick 3-11 %); moves are long single sweeps with full speed for half the move (Rick a third); too few snap starts; p90 peak speed about 35 % low.
- INFERRED (B only): Rick's lateral moves are mostly aim rotations (far = near motion 79-81 % of windows), not dollies. [uncertain]: per-frame family (68-72 %), easing shape per move (69-70 %), word-locked move starts (not above chance).
- Fix in progress: camrick.py (chain + holds + easing rotation, lateral damp, one eased tilt per shot, pull reveal on 2+ head dolly-ins; in-frame + line-of-sight guards vs the base). Before/after on the v4 day blend next.

## AX.21 Gesture rate vs Rick (motion thread, Dec 10 04:05Z)
- Probe /root/gest.py (hand-vs-shoulder speed > 1.2 cm/f = event): pilot S04-S12 raises (walk swings and drops excluded) ~25 in ~28 s, i.e. ~2.5x Rick's labelled rate (guide bj: ~1 arm action per 3 s per VIDEO, usually one character acts while others rest; G75: end pose held while the face acts, drop on the next phrase). Fidget pattern: gesture -> drop to rest after ~10-25 f -> next gesture (S07 fisherman 3 raises in 4.5 s, S10 printer 3 in 3.8 s).
- A post-pass (tests/gesthold.py 7vfm7p, lead = nearest camera keeps + holds, others rest) is NOT usable on the pilot: it flattened story beats (S06 bookseller lifting the books, S07 fisherman) because nearest-camera is not the story lead. RECOMMENDATION for the build planner (combo assignment, not a post-pass): budget ~1 arm action per 3 s per shot across the cast, give it to the character the narration names, hold the end pose until the next phrase, background characters only idle sway (guide l.1444 floor). Guidance grade [INFERRED from bj + G75], not a rule.

## AX.22 gesthold as a pilot pass (motion thread, Dec 10 04:15Z)
- Correction to AX.21: with LEADS = the character the NARRATION names per shot (words.json: S04 "strict money rules" customs, S06 "he held up a stack of books" bookseller, S07 "fisherman laughed", S08 "he didn't budge" bookseller, S11 postman), gesthold.py (7vfm7p bb9d74b) is safe: the lead holds its pose through drops <= 30 f between raises; background characters' short gestures (<= 45 f, not touching the shot edges) rest; walkers (root travels > .2 m) skipped. Pilot: 4 edits (S06 bookseller hold 347-355, fishwife rest 326-366, S07 fisherman hold 392-410, sailor rest 458-477). Batch v4h, after pairstage and before gestsnap. Sheet handoff/2026-12-09_motion/gesthold_before_after.jpg. The planner budget recommendation in AX.21 stays for new builds.

## AX.23 Correction to AX.21/AX.22 (motion thread, Dec 10 04:20Z)
- AX.21's "~2.5x Rick" used the old labelled count (bj, ~1 per 3 s per video). The later, REQUIRED Antigravity limb study (guide l.1444, rule 432) measures gesture phrases at 0.6-1.3/s, co-articulated with NO return to rest between strokes, plus an idle floor that never freezes (73 % of ROIs). Our pilot's ~0.9 raises/s is inside that band, so the rate is NOT a gap; the AX.21 planner-budget recommendation is withdrawn. What both sources agree on: no drop-to-rest between strokes. gesthold 6dd62c6 keeps only the lead hold-through (S06 347-355, S07 392-410); background rest is opt-in (BGREST=1). LESSON: before calling a rate gap, grep the guide for the newest measurement of that field (bj vs l.1444 disagree by ~3x).

## AV.8 (2026-12-10 04:34Z, sets thread): strict blind protocol + Rick's measured interior/night bands; every set has now fooled a reader
- Gap: interior rounds with two pairs of the same room per reader let it cross-match the room and judge content (the baseline scored 80-85 % that way). Our living room had a crushed lower third (luma 26) where Rick's interiors sit at 56-116. Our night exteriors had luma 51-60 and saturation 137-154 where Rick's nights sit at 73-92 and 71-116, with cold white snow where Rick has a warm-lit ground.
- Fix (mvp-media yzrarr ad3f71f, 9a13503, b2c7b02): one pair per fresh reader with neutral filenames. Living room FLOORFILL 300, FINVIG .15, dark tin ceiling and our own banner. Nights: EXPO/SAT into Rick's band, darker snow + rickfinish.warm_ground, big moon. Strict tally 10/13 pairs fooled (FINDINGS S143-S146).

## AY.2 camrick result (camera thread, Dec 10 04:45Z)
- camrick v2 (alpiq3 ee5b899) handed to the Reykjavik chain (after camkick + seatlegs, before listenpass/eyeline); v3 fe4978b adds RAY pull reveals and pushes for pan-led shots.
- Measured on the v4 day preview: tilt 0 -> 8-10 %, moving 100 -> 90-94 %, more snap starts and less constant speed (all now inside or near Rick's band). Pans 53-62 -> 40-50 % (Rick 16-21), pulls about 7 % (Rick 15-17): still open, because the shot design asks for lateral tracks. Fix is in the camera planner (CAM2 build-time recipe), not a post-pass.
- Reel: camera/cam2/camrick_rick_before_after.mp4 (Rick | before | after).

## AX.24 Owner v4 notes, motion faults (motion thread, Dec 10 05:35Z)
- Owner (04:09Z) on pilot v4: S10 page slides through the press and is not in the hand; S11 postman throw arm glitches, and his bob is extreme and hasty while nobody else bobs; S12 legs go through the sofa, mum sits on air, and hands/arms glitch. He wants these mechanics right before scheduled runs.
- Root causes found:
  (a) pressinsert/leverfix keyed the _SHW twin AFTER the main hand on the SHARED action, in twin space, so the S10 arm went ~400 m off at f582-588 and the S09 hand jittered.
  (b) pressinsert solved the hands before re-keying the camera; roots LOCKED_TRACK the camera, so the body turned under the hands (page 22-28 cm off the hand).
  (c) Walk hand tracks were CONSTANT on twos (0.13 m snaps), and the S11 throws were 1-frame spikes on top of them (0.27 m).
  (d) The S12 sit drop left a 5-frame bounce into the cushion; the lap hands started 6 f after the card swap (hands inside the sofa, then a snap); mum popped 0.53 m sideways onto the sofa end.
  (e) walkbob 0.08-0.15 HW.
- Fix (mvp-media 7vfm7p c2b6d43, 8c446b1, b9e2d48): twin dedupe by action; camera before hands; SNAPSIT; lap hands from the swap frame; mum's whole path slid; walkbob 0.03-0.04 HW, tilt 2 deg. NEW walkarms.py (walk hand tracks on ones + throws as wind-up/release/follow-through bumps) and handsmooth.py (world-space one-frame pop removal; pose-card swaps exempt, walk-card flips not).
- Rule 461 idle floor: pilot 12/25 characters PASS (S12 family moved on ~5 % of frames, max freeze 109-114 f). NEW idlefloor.py: lean sway 1-3 deg at 0.35-0.7 Hz plus an idle-hand circle, never on a prop-carrying hand. Day/interior 16/19 PASS. Seated S12 depends on the head pass.
- OWNERSHIP: the faces thread owns all _hp head motion (headpass aa8afac0: drift, bob cap 0.05 HW, gesture cap 0.10); motion owns torso and hands.
- LESSONS: every pass that keys a _SHW twin must dedupe by action. Solve hand targets after the final camera. Run clipgate (Reykjavik 5kt6vs) on every pass output before handing it over. Measure grip to the nearest point on the prop surface, not to its origin or vertices.

## AY.3 camrick v4 planner (camera thread, Dec 10 05:35Z)
- alpiq3 c276577 (sha f070ec2e): per-shot plan: tilt-follow falling props, pans capped to about 18 % of shots, pull reveals on about 1 in 4. All 9 pilot shots; clipgate warn shows no new faults.
- 7 shots before -> after: tilt 3 -> 12-14 %, pull 9-11 -> 12-16 %, roll 13 -> 5-9 % (all now Rick-band); pan 34-49 -> 26-41 % (Rick 16-21, open: walk tracks); push 31-36 % (Rick 39-47, slightly low).

## AU.9 (Dec 10 2026 05:40Z, faces/costumes thread): one head-motion pass for every character (owner v4: "only the postman bobs ... extreme")
Gap: heads moved only on walkers (walkbob 0.164 HW) and on a few keyed gestures; talkers/listeners/sitters were frozen; facemotion's head channel was never wired into the post-pass chain (AP.28 open item).
Closed by: gap-audit/kit/face2/headpass.py (ygfz4h 21aacca1), split agreed with the motion thread (headpass owns <inst>_hp and tags act['headbob']; idlefloor owns _lean/hands; walkers keep walkbob, now 0.03-0.04 HW).
- Drift: additive SIN F-modifiers per still segment (per shot from scene['shots'] + CHR_<shot>, root motion read from fcurves, no frame_set: 1 s per blend; LESSON: never frame_set-loop a 27-shot blend, the first version ran 30+ min), quadrature ellipse x .010 / z .007 m, roll 1.2 deg, 0.45-0.55 Hz seeded per character; seated (visible _bodysit) 2.5 cm circle.
- headcap: keyed cyclic bobs capped at 0.05 HW p-p (S11 boy jog 0.155), one-off gestures at 0.10 HW (S08 bookseller pop 0.244; Rick FM1 nod/slide 0.05-0.10).
- Verified (motion thread, S12 + idlefloor 3826338): rule 461 floor dad 99 / grandma 100 / mum 100 %, clipgate BOB 0.04-0.05 HW, gate clean.

## AT.5 (Dec 10 2026 05:55Z, pilot thread): owner v4 review -> CLIPGATE (rule 692 draft, BLOCKING) + propsettle; wind-down state
- Owner 04:09Z on v4: S10 page slides/not in hand/through the press; S11 postman throw arm glitch + only he bobs (extreme); S12 floating object beside the table (candelabras: our own rvk7patch2 x-0.85 pushed them off the table), legs through the sofa, mum on air, hand glitches. "They shouldn't happen in the first case."
- NEW render-test/rvk7/clipgate.py (5kt6vs 66c738f7+): runs after nofs on every blend, exit 3 = PC chain writes CLIPGATE_BLOCKED and does not render. Checks only what the shot camera sees: CLIP (hand/seated leg/held prop inside a set mesh > 2 cm; nearest-normal AND ray-parity), FLOAT (flat-based standing prop whose centroid hangs > .10 m over nothing with no contact; lean/hang contacts above the base excused), AIR (seated card hem > 4 cm above the seat; hem row read from the card alpha as seatlegs does), GRIP (moving non-mechanism prop > 9 cm from every hand, measured to the prop SURFACE), JUMP (one-frame hand outlier > 3.5 cm; pose-card swap f+-1 exempt), BOB (>= 2-cycle head bob > .10 HW p-p, or > 3x shot median). On v4 it flagged every owner item. Tolerances may not be raised without the owner.
- propsettle.py: flat-based N_* props with no support go to the nearest real surface (never the floor unless they started there); candelabras back on the table.
- Motion thread fixed the rest (7vfm7p 3826338: pressinsert/leverfix twin-action bug, seatlegs SNAPSIT, walkbob .03-.04 HW, walkarms, handsmooth, idlefloor rule 461); faces thread owns the head (headpass 21aacca1). Camera thread camrick v4 (tilt 12-14 %, pull 12-16 %).
- v6 (chain_rvk7j) carries all of it + gate; stopped for the night before render. Resume plan in project memory mvp-resume-dec8.md.

## AY.4 camrick v6 crash entry push (camera thread, Dec 11 00:20Z)
- alpiq3 2b590d7 (sha 32087ec4): the first shot of each blend opens with a crash push (2x distance snapping in over 13 f, about +100 %), closing the big-push gap (Rick push p90 +100-140 %, ours +38-65 %). Day S04 is clean; interior S09 is blocked by a wall and falls back. v5 is in the v7 chain; v6 replaces it once the Reykjavik thread takes it.

## AY.5 camera family mix re-graded to GUIDANCE (camera thread, Dec 11 00:25Z)
- Scored on frames where both measurers see motion: 77.6 % (n 31k), 80.6 % on real moves, 84.0 % on fast moves. Rick move mix (push ~43, pull ~16, pan ~18, tilt ~15, roll <=7 %) is now GUIDANCE, no longer [uncertain]. camrick planner budgets stand.

## AU.10 (Dec 11 2026 00:35Z, faces/costumes thread): side-walk legs were ~3.5x too short; head-bob gate metric
- WALK (full-res Rick #24 f733-757, #03 f1022-1039; n = 2, guidance): feet 1.2-1.4 HW apart at the extreme (normal walk), 1.5-1.7 HW (fast); ours 0.33-0.43 HW (WALK_STYLES strides were INFERRED). Legs go straight with ~9 % stretch at the extreme; the far leg is SEE-THROUGH (leg ink at ~40 %, the floor colour shows: grey on road, beige on boards), ours opaque and darker; feet 0.22 HW ovals (ours 0.15). Torso width does NOT change with the turn (#24 .52 front / .58 side, #03 .73 / .76): turn_top's cylinder is right, no profile card.
- Fix: ygfz4h 469bb553 costumes16/walk/walk16.py (WALK16=1 in bodycards16) -> render-test/rvk3/walkcards16 (120 cards, same names). Strides st 1.0 / nm 1.3 / br 1.6 HW. OPT-IN until the motion thread locks walk cadence to root travel: planted feet need st 1.29 / nm 2.10 / br 3.45 m/s, slower walkers must advance drawings slower, or the feet moonwalk. Sheet handoff/2026-12-11_body/walk16_vs_rick.jpg.
- Legs width re-measured on the rendered rig (teacher, 1080 px): 12 px on a 247 px head = 0.049 HW = Rick 0.05. The earlier 0.046 was a mis-measure; LEGW stays 22.
- Head BOB: the v6 day gate failed S08 bookseller .238 / S11 boy .104 because headcap edited hp's own z keys while the pops rode the parent chain. headpass HP_MODE=fit (ygfz4h 04a79ed8) caps the gate's own metric (hp world z - root z, 9 f detrend) with hp delta_location keys; run it LAST, right before clipgate. Synthetic test .235 -> .080. LESSON: a fix pass must measure the exact metric the gate measures.

## AX.25 Talking-pair turns, foot-locked walk cadence, Rick walk speed (motion thread, Dec 11 00:35Z)
- pairturn.py (mvp-media 7vfm7p f77d2fa, ON, PAIRTURN=0 off): Rick #22 two-shots have listeners in 3/4 toward the speaker. Non-lead listeners (not walkers, still on @F) swap to the approved face2 @L2/@R2 cards toward the lead's screen x; 3D hats yaw +-35. LEADS per shot = narration-named character. Stills S06/S12 read right (faces thread checked turned faces, hat yaw, seated bean torsos).
- walkcad.py (01150f6, ON, WALKCAD=0 off): walk drawing = i0 + floor(root travel / step) mod N, step = Rick stride per half cycle (walkcards16 430/560/690 card px for st/nm/br) x metres per card px / (N/2). Feet stay planted at any speed. Our walkers moved .27-.89 m/s, so drawings changed every 8-10 f (moonwalk-free but sluggish).
- WALKSPEED (ON, WALKSPEED=0 off; coordinator decision Dec 11 00:20Z, rule 604): walkers move at Rick speed (st 1.29 / nm 2.10 / br 3.45 m/s). Enter spans start further back, exit spans leave at speed, mid-shot spans reach their mark early and stand on the blegs card. LESSON: anchor keys at span ends before scaling, and the hold-end key must be LINEAR or later travel freezes.
- idlefloor HANDMAX .07 (S11 grandma idle floor 90 -> 100 %). Open: S04 harbourman 77 % (far, 206 px/m).
- Wired into v7 (Reykjavik 5kt6vs 7ae40e91): walkcad after feetlock (BODYDIR bodycards16b + walkcards16 469bb553), pairturn after listenpass before eyeline. Result to judge on the v7 pilot.

## AX.26 Arm sync, far idle hands, deep-pose pass (motion thread, Dec 11 01:00Z)
- walkcad ARMSYNC (7vfm7p 87905b1, in v7): each hand's old walk swing is least-squares fit on the old drawing phase and replayed on the foot-locked phase; it rests within 4 f when a WALKSPEED walker stands; gestures (postman throws) stay at their frame. Fit share .81-.89 on S04/S08/S11.
- idlefloor 45a6536 (in v7): far characters whose idle-hand circle is at HANDMAX turn it faster (<= 1.1 Hz). S04 harbourman 77 -> 99 % PASS.
- posepass.py 476d4f7 (v8 candidate; acts only on POSES / scene['poses']): hunch/crouch pre-posed from the cut, mkpose legs from the character's own blegs. Hunch ~65 % (handoff/2026-12-09_motion/posepass_hunch_S11_grandma.jpg); crouch ~50 % (torso over stub legs), close framing only.

## AU.11 (Dec 11 2026 01:25Z, faces/costumes thread): Rick's kids are small adults, not big heads on short bodies
- Rick (#13 t52.8 family + SOLD girl, #24 t4 capboy ground-sit, #06 t62.5 lavkid; n = 3, guidance): kid torso .60 W, chin-bottom .94-.95 HW, legs ~1.1 HW = the adult bean in head units; the whole kid is smaller: head .55-.75 of the adult heads in the same shot, height ~.71. Ours (BSY .82 INFERRED Dec 5): adult-size head (.94 of the adult) on a body 24 % shorter.
- Fix ygfz4h 61d7dbc5 bean16 KID16=1 (default): kid body rows = adult (BSY 1.075), whole character x KIDSCALE .72, kid arm pivots back to 1.0. kidpost(insts) for built blends (run after beanpass, before camera/eyeline/headpass/gate); cloud rig: kidpost = fresh build. Pilot kid: S11_boy. Sheet handoff/2026-12-11_body/kid16_vs_rick.jpg.
- Also from #24 t4: Rick GROUND SIT (kid) = torso leaning back ~25 deg, one arm propped behind on the ground, legs out from inside the round bottom with knees up and feet flat: reference for the motion thread's groundsit.

### AY.6 (2026-12-11, camera thread): depth parallax (pan vs dolly/orbit) = UNCERTAIN, no gap provable
Three measurers on 10 verified Rick videos, 15 f windows inside shots, far (top third) vs near (bottom third) motion after removing zoom/roll: A = ORB (cam2/paraA.py), B = Farneback (measure.py), C = DIS dense flow (cam2/paraC.py). Per-window class (pan / truck / far-faster / orbit) agreement: A-B 58.5 %, C-B 59.9 %, C-A 60.2 %, all three 45.7 % -> [uncertain]. Shares: A pan 59 / truck 20 / far-faster 14 / orbit 7; C 61 / 22 / 12 / 6; B 89 % pan (Farneback smoothing pulls toward pan). The earlier "Rick's lateral moves are rotations" (B only, AY.1) is DOWNGRADED to uncertain; all three only agree that most lateral windows are pan-like (>=59 %). Our pilot v4 on the same probes: C pan 59 %, B 91 % = same as Rick within noise. No dolly/orbit pass. LAT damping in camrick stays, justified by the pan SHARE gap (AY.1-AY.3), not by parallax.

## AX.27 Hunch v2, crouch status, listeners in every dialogue shot (motion thread, Dec 11 01:40Z)
- Hunch v2 (7vfm7p 1db924c): knees deeper (HDROP .14 L, HKNEE .18 L), both fists at the chest toward the lens, head upright through the faces thread's headpass posetilt (ygfz4h 01f1bfac, head -0.5 x lean). Sheet handoff/2026-12-09_motion/posepass_hunch_v2_vs_rick25_03.jpg. About 70 % (judgement).
- Crouch: Rick has no crouch reference; #13 is a prone peek (AX.10). The posepass crouch (lean 35) is INFERRED; for "looks under / low" use tests/prone.py.
- listenpass v8 (this commit): listener reactions in S06/S07/S08/S11/S12 on key words (narrator 690, frame = t x 30), LEADS = narration-named speaker (the nearest-camera rule had picked guestW/teen while the fisherman was talking). A reaction intensifies the planned feeling (skeptical -> side_eye/hmm_curly, shock -> surprise), never flips it. When the shot has no same-feeling face, an approved face2card is added (LNEW=0 off). 21 reactions over 5 shots.

### AY.7 (2026-12-11, camera thread): speed gap = big pushes; camrick v7 PUNCH
Rick (verified joins, A/B): fast frames 34/22 %, peak speed p90 21/18 px/f, push zoom p90 +139/+101 %. Pilot v4 (auto shots): fast 20/14 %, peak p90 14/12, push zoom p90 +45/+56 %. The missing part is the big fast push-in. camrick v7 (mvp-media alpiq3 6eca71d, sha 4878e8ea) adds role PUNCH on every 2nd plain shot: from the first move after 30 % of the shot, the camera snaps ~45 % closer to its aim over <=14 f (fallback 35 %, 25 %, then the old tries; same guards). Pilot S07 preview: push zoom in 14 f +8 -> +85 % (A) / +4 -> +37 % (B), fast frames 3 -> 18 % (A). Sheet handoff/2026-12-10_camera/punch_S07_v7.jpg. PUNCH=0 turns it off.

## AX.28 Rick's second ground sit, knees up (motion thread, Dec 11 01:28Z)
- Rick has TWO ground sits: #10, legs straight out with the toes up (groundsit v2), and #24 t4.0 (capboy kid), torso leaning back ~25 deg, one STRAIGHT prop arm with the mitten on the ground, thighs leaving low at the front of the round bottom and rising ~18 deg to rounded knees, flat feet, legs to the screen side.
- tests/groundsit.py KNEES=1 (7vfm7p 8e4b39d): recipe in the header. About 80 % (body-thread review over 3 rounds). LESSON: the bean torso mesh <ch>_body hangs off the ROOT, not _lean; a torso lean must reparent it, or the head leaves the neck.
- Caveat on that LESSON: at S11 f740 in bean_day the visible torso is <ch>_btop (a child of _lean) and <ch>_body is keyed hidden, so which mesh shows depends on the frame. Reparenting _body is harmless and covers the frames where it shows. Check the visible torso on a still after any lean.

## AV.9 (2026-12-11T01:31Z, sets thread): day sets caught on pale hazy skies; fixed by deep sky + warm sun + bloom
- Gap: against Rick's new day frames (r24_012, r21_013, r22_005) the day sets were caught 0/5. Main tells: a pale hazy sky, flat light, plain primitives.
- Fix (mvp-media yzrarr a548bfa..3df58fd): day street 2/3, day harbour 1/3, night harbour 2/3 (snow specks off, moon 10 deg), print shop 2/3 (bold rug, cool fill). Post-pass MODE=day carries the bloom and gain (Reykjavik v7).
- Still open: the day harbour vs dusk and castle refs (texture grit), and the tent interior r25_008 (stylised graphic textiles vs our photoreal assets).

### AY.8 (2026-12-11, camera thread): v7 pilot move mix vs Rick; shake is not a gap
Preview renders of all 7 pilot shots with camrick v7 (A/B). Push 38/48 %, pull 8/17, pan 29/16, tilt 13/14, roll 11/6. Rick: push ~43, pull ~16, pan ~18, tilt ~15, roll <=7. B is inside Rick's band on every family; A still reads pans high and pulls low, mostly from S04 (a walk track where lateral damping blocks the line of sight, so it keeps its pan). In v4 the pilot had pans 26-41 %, tilts 3-5 % and pulls 6-10 %. Moving frames 78-84 % (Rick 87-90; short preview clips are trimmed at the auto cuts). Shake: the earlier "jitter" (pilot 0.54-0.59 vs Rick 0.04-0.13) is a measurer artifact: B outliers come from character motion and one-frame pops, A reads 0.03 on held shots, and the cameras have no noise modifiers, so there is no handheld gap. camrick v7.1 (e383d79, sha 3bb3d6e1) tries crash entry with lateral damping first.

### AT.6 (Dec 11 02:30Z, Reykjavik thread): pilot v6 rendered and sent, gate PASS
- v6 = rvk7j (5kt6vs cb34a33e prev_7j; mp4 handoff/2026-11-29_sunday-run/wed-reykjavik/pilot/rvk7j_pilot_v6_sound_S04-S12.mp4). The 4 day-gate fails from Dec 10 were fixed on the kept blend (fix_rvk7j.bat): S06 hand JUMPs by handsmooth TOL .025 (7vfm7p aa8ccc0), S08/S11 head BOB by headpass HP_MODE=fit (ygfz4h 04a79ed8; .238 -> .074 HW). All three blends CLIPGATE_PASS before render.
- LESSON (DEFAULT_BUILD step 5a): headpass fit is the LAST motion pass before the gate. Head pops ride the parent chain, so capping hp's own keys is not enough; fit measures the gate's own metric.
- LESSON (PC): a Windows Update planned restart (event 1074) during encode killed the chain after RENDER_END, which left a truncated clip and missing clips, and the chain's rmdir of frames_7j was partial. Recovery = re-encode from the surviving frames + manual push. Future chains: delete frames only after the push has succeeded, and check clip frame counts before writing the done marker.
- v7 (chain_rvk7k) is running: camrick v7 (PUNCH + crash entry), walkcad + walkcards16, pairturn, idlefloor far-hand rate, sets day grade 306d30e. Next: v8 list in memory (listenpass on day, posepass, kidpost, bodycards16b 908b0bbd, deeper day sky).

### AY.9 (2026-12-11, camera thread): pilot v6 PC render (camrick v4) measured vs Rick
File handoff/2026-11-29_sunday-run/wed-reykjavik/pilot/rvk7j_pilot_v6_sound_S04-S12.mp4; auto cuts on both sides; A/B, with Rick in brackets.
- CLOSED: moving 91/89 % [89/86]; tilt 14/13 % [15/18] (v4 render: 5/3); fast frames A 25 % [27].
- OPEN: pan 39/25 % [16/18] (v7 previews: 29/16); pull 8/9 % [15/14] (previews 8/17); roll 12/11 % [8/3]; push zoom p90 +50/+29 % [+140/+89] (v7 PUNCH targets this); moves too short and too many: p50 15/14 f, 16.6/15.2 per 10 s [18/19 f, 10.7/9.8]. Cause: eased joins between chained moves split one Rick-length move in two.
- FIX in progress: camrick v8 MOVESCALE 1.6 (longer chain moves).

## AX.29 v6 pilot review vs owner v4 notes (motion thread, Dec 11 02:45Z)
- 0:15 S10 page: in the printer's hand on every frame checked (f642-663). FIXED.
- 0:17 S11 mail throw: smooth arm, the letter reaches the box, no glitch. FIXED.
- 0:21 S12 sit: on the sofa, no air sit, candelabra settled. NEW faults found on the push-in (f839): seatlegs yaw 30 crossed dad's and mum's legs into an X; the lap arms read as suspenders (straight lines inset from the bean edge). Fixed in seatlegs 0295cd3 (v8): YAW 0 (Rick #02, legs straight down, knees together); lap arms on the bean outline (mid 0.98 HW 55 %, elbow 0.85 HW 82 %, forearm in). Sheet handoff/2026-12-09_motion/S12_seated_v6_before_after_f839.jpg. LESSON: check seated legs at EVERY camera of the shot (the push-in changes which way the yaw reads), as AX.19 already said.
- AY.9 add: camrick v8 de96c39 (MOVESCALE 1.6). Preview check on S04+S10 (4 spp, noisy): B move p50 11.5 -> 15 f, 14.9 -> 13.0 per 10 s (toward Rick); A unchanged (8 -> 10 f). Not proven; confirm on the v7 PC render (scale 1.0) before the v8 chain.
- AY.9 add: the extra "roll" (12/11 %) sits almost entirely in S04 (35-54 frames, both measurers), but cam_S04 has 0.0 deg roll on every frame and a mild pitch (-4 to -6 deg). It is image rotation from scene content (sea/ship motion), not the camera, so it is not a camera gap.

## AU.12 (Dec 11 2026 03:40Z, faces/costumes thread): approved moustache missing on eyeline look cards (v6 S12)
- Found by QA of v6 frames: the S12 gent (guestM, owner-approved fh16 spiral_handlebar_tycoon) is clean-shaven f800-f870.
- Cause: fh16.head passed every call with P= straight through (meant for face2 placement probes P={'only':..}); the motion thread's lookcards.py builds pupil-look variants with P={'look':..}, so all guestM look cards lost the moustache. Other wrappers (turn16, depth16) pass kw through correctly.
- Fix ygfz4h 716411dc: only P with 'only' bypasses fh16. look16/ = all 31 look cards regenerated (8 guestM changed, 23 pixel-identical). Reykjavik told: LOOKDIR -> render-test/rvk3/look16 for v8.
- LESSON: any card generator that calls cast.head with extra kwargs must be diffed against the approved face2cards at look 0; a wrapper that "passes probes through" silently drops approved parts.

### AY.10 (2026-12-11, camera thread): noise-free camera bench; camrick v8.1 TAIL
New bench cam2/synthproj.py + synthfit.py: about 33k static set vertices are projected through each shot camera per frame and fed to the same measurer (A format). There is no render noise and no character motion, so it measures the camera alone. Pilot 7 shots (push/pull/pan/tilt/roll %): base 30/6/49/6/9; v7 27/13/44/16/1; v8 MOVESCALE 1.6 28/10/42/19/1; v8.1 TAIL 31/10/39/19/1. Rick ~45/15/17/16/<=8.
- Roll on the bench is 1 %, so the real-render roll (AY.9) is scene content. Confirmed.
- MOVESCALE 1.6: moves p50 16 -> 16-17 f, 13.9 -> 12.9 per 10 s, but holds grow to 20 f (Rick 13-16). Default back to 1.0.
- Pans come from camkick tails (the base path ran on after the whip landed), walk tracks (S04) and kept pans (S11). TAIL damps lateral travel after land+4 f: S07 pan 52 -> 38 %. S12 tail is blocked by guards.
- What remains is SHOT DESIGN (walk tracks, kept pans, 3 whips in 7 shots), so it gets fixed at build time (guide v2.69).
camrick v8.1 = mvp-media alpiq3 2a25085 (sha 7f5c7a02).

## AU.13 (Dec 11 2026 04:00Z, faces/costumes thread): moustache at a turn (turn16 check)
- Rick frames (#17 t38-40.5 blacksmith, #10 t41.5, #23 t46; crops handoff/2026-12-11_body/rick17_moustache_turns.jpg): pixel halves of the moustache about its centre dip = .88-.97 (near-symmetric). Most of these heads are near frontal (features offset < .1 HW); the one mild turn (#17 t38.5, features ~.17 half-width off centre) keeps halves .97: the moustache SLIDES with the face, it is not squeezed.
- Ours: turn16 squeezes the far half by 1-.45*|TD|/127 (INFERRED), about .75 at a similar turn. Evidence for changing it is n=1, and the owner approved the round-3 cards with turn16 on, so it is NOT changed now. Flag for the formal assessment: if more Rick 3/4 moustache frames agree, lower the factor (e.g. .45 -> .15).

## AX.30 Action recipes as one pass: point, push, pull, stumble, run, climb, carry (motion thread, Dec 11 03:45Z)
- Rick inventory (new-analysis-5/inventory): point 9/5 videos; push 3, pull 8, stumble 1 (#12 f179-197), run 1 (#14, toward the lens behind bars: no leg read), carry 1 (#22 f377-389), climb 3 (#04 f1105, #22 f939, f1311). The library's MEASURED legs/run (stride every 4 f, lean 25-30 deg) stands.
- actpass.py (7vfm7p, branch head): ACTS="CH:kind:F1-F2[:arg]" or scene['acts']. point = 1-f snap to ONE straight line from the shoulder (elbow 180), up beside the head or at a target, held (#04 f343). push = 2-f draw-back, straight arm to chest height on the object's near face (#12 f217-222). pull = straight arm with the hand jerking back every 8 f, body rigid (#10 f218-250). stumble = 30 deg tip, stride legs, 3-f recovery. run = 26 deg lean INTO the screen travel, strides from walkcad. climb = rise up the side, 30 deg lean over the edge, mittens on top. carry = object at chest height in front of the torso, mittens on its sides. Every arm eases back to the planned track over 4 f; gate clean after handsmooth.
- LESSON: _lean rot y does NOT have a fixed screen direction (roots LOCKED_TRACK the camera); a fixed sign tipped the run backwards. Measure it per character (lean_screen_sign); posepass and headpass posetilt (ygfz4h 5b20ec68) now follow the measured lean.
- Sheets: handoff/2026-12-09_motion/actions_vs_rick_point_push.jpg, actions_carry_climb_S11_test.jpg. Judgement: point/push ~80 %, pull/run/carry ~70 %, stumble/climb ~60 % (climb needs a tall object and the lie-on-top end pose).

### AY.11 (2026-12-11, camera thread): camera POP before camkick windows; camrick v9 planner rules
BUG (v4-v8.1): camrick reshaped a kick shot only up to kick-16 f and did not return to the base pose, so there was a one-frame jump into the kick window (S07 f436 -> 437: 1.15 m -> 2.18 m from the aim). Reykjavik confirmed it in the v6 render (frame difference 23.3 vs shot median 4.2); v7 carries it. FIX camrick v9 (4c64472, sha 57a0330b): blend onto the base pose over the last 10 f. Max S07 step is now 0.128 m, the kick itself. LESSON: any partial-shot camera pass must end on the next segment's pose; probe the max per-frame camera/aim step vs its local median (Reykjavik adds CAMPOP to clipgate; exempt crash entries and whips).
Planner v9: whips (camkick) spend the pan budget (keep_pan = round(.18 N) - kicks); pan-led = (camera + aim lateral) / along > 1.0; pan-led tilt-follow shots fall back to ray push/pull; tilt-follow tries lateral damping; CAMRICK_WARN when whips > ~N/4.5. Bench pilot (push/pull/pan/tilt): v8.1 31/10/39/19 -> v9 31/9/33/17 (Rick ~45/15/17/16). What's left is whips plus their tails (S07, S11) and the S04 crash walk. Asked the motion thread to cap camkick at ~1 per 4-5 shots (INFERRED from the pan budget).

### AX.31 (Dec 11 ~04:05Z, motion thread, 7vfm7p ce9cb77): hunch v3, point/push v2, climb v2, camkick cap
- HUNCH v3 (mkpose/posepass 0fdaee1, HUNCHV=3 default; Rick #25 17.8 full-res strip): the LEAD leg lifts (thigh near horizontal forward THIGH3 .58 L, shin hangs down SHIN3 .32 L, foot off the floor), the BACK leg is near straight and carries the weight, hips shifted back HIPBACK .07 L, drop .04 L; near arm forward (NEARX .30, NEARZ .80), far fist tucked behind the torso. Card x is MIRRORED vs the rig lean for this mode (CARDMIR -1, checked on a still). ~80 % (was ~70 %). Sheet handoff/2026-12-09_motion/posepass_hunch_v3_vs_rick25.jpg.
- POINT/PUSH v2 (actpass 7a1e1e5, body-thread review): point hand ends above the head top (+ABOVE .12) on the open-hand card; push palm reaches the surface (reach_min) + body lean 10 deg into it (PUSHLEAN). No pointing-finger card exists yet (faces/costumes lane).
- CLIMB v2 (actpass 9134f78): mid-climb key puts the CHEST at the top edge (CLIMBCHEST .55), never the feet (v1 stood the climber on air behind the crate); lean grows to CLIMBTOP 55 over the top (Rick #22 ends lying on the cart). Reads only when the object is BETWEEN climber and lens (Rick hides the legs). ~80 %. Sheet actions_climb_v2_vs_rick22.jpg.
- CARRY (actpass) vs Rick #22 f377-389: box in front of the lower torso, mittens on its sides, body upright = matches (~80 %); Rick's crate is bigger (props are the scene's call).
- CAMKICK KICKMAX (ce9cb77, camera thread pan budget, INFERRED guidance): <= round(rendered shots / 4.5) whips, KICKS listed strongest beat first, KRANGE = rendered span. Pilot: S11:746 + S07:452 kept, S12:814 + S08:517 dropped (whoosh cues 804/507 go too).
- Batch v9 to Reykjavik: camkick ce9cb77, posepass/mkpose 0fdaee1, actpass (new pass, after camrick, before handsmooth; no-op without ACTS).

### AX.32 (Dec 11 ~04:25Z, motion thread, 7vfm7p 6bac47a): stumble stride legs, show/reveal
- STUMBLE v2 (4e3aae9): when the blend has no walk cards, actpass draws a stride legs card (mkpose 'stride': straight trailing leg, bent front leg lifted) from the character's own blegs over the 32 deg tip; Rick #12 f185-195 (pulled worker: torso toward the puller, trailing leg stretched back). ~70 %. Sheet handoff/2026-12-09_motion/actions_stumble_v2_vs_rick12.jpg.
- SHOW / REVEAL (6bac47a, new kind 'show', arg = prop): Rick #12 f385-391 'show phone' = snap/redraw, one straight arm lifts the object to face height toward the partner/lens in ~2 f, held. Ours: SHOWZ .95, SHOWFWD .30, SHOWOUT .22, ramp 2, prop rides the hand. Clipgate clean after handsmooth (the 2-f snap is smoothed, not flagged). ~70 %; test sheet actions_show_reveal_test.jpg.
- Rick point (#04 f343-344, f405) is measured as a 1-f SNAP with a vertical one-line arm: actpass point already keys it with ramp 0 (no change).
- Coverage now: point, push, pull, run, climb, carry, stumble/trip, show/reveal, hunch, ground sit; crouch stays INFERRED (Rick has none). Open: pointing-finger hand card (faces lane).

### AX.33 (Dec 11 ~04:40Z, motion thread, 7vfm7p e0e4dfa): hunch face + pointing finger
- Faces-thread rating of hunch v3 vs Rick #25: ~78 % (legs + forearm right). Fixes applied in posepass 5a18123: the approved 'startle' face (wide eyes + 'o' mouth) keyed on every hunch POSES span (POSEFACE=0 off; same face2card loader as listenpass), default lean 24 (torso read ~12-15 at 20). With the face, ~85 %. Head 0.15 HW toward the leading corner left open (small). Sheet posepass_hunch_v3b_startle_vs_rick25.jpg.
- POINT: faces-thread hand_point cards (ygfz4h ba2121c5, bodycards16b, 28 kinds) now the default (POINTCARD hand_point). The finger is drawn card-DOWN, so actpass turns the card about its normal to run along shoulder->hand, pivoting on the mitten centre (measured from the card's alpha). Sheet actions_point_v3_finger_vs_rick04.jpg. LESSON: a directional hand card must be aimed along the arm; hand cards otherwise stay upright.

### AY.12 (2026-12-11, camera thread): bigger pushes (camrick v10); lens zoom vs dolly is UNCERTAIN
camrick v10 (490f393, sha fecf37de): PUNCH uses K .5 first plus no-chain, tilt and head-anchored variants, so it lands on shots where chain timing breaks the guards (pilot S06 now punches: push 41 %, tilt kept). Ray push tries 1.8x distance before 1.35x. Bench (KICKS capped to S11, S07): push/pull/pan/tilt 30/9/34/17, push zoom p90 60 -> 69 % (Rick 89-140, B-A). Head-anchored punches add pan (aim slides), so they are tried last.
Lens vs dolly (cam2/zoomsplit.py, DIS zoom fitted separately in the top and bottom thirds): on 301 Rick push/pull moves with |zoom| >= 25 %, far/near p25/50/75 = .18/.57/.94 (lens-like 24 %, dolly-like 52 %). Our pure-dolly pilot reads .25/.84/.86 on 3 pushes, so the test cannot separate lens from dolly on these sets -> [uncertain], single measurer. Keep dolly pushes; no focal-zoom pass.

### AX.34 (Dec 11 ~05:00Z, motion thread, 7vfm7p f2fcc96): owner v6 notes, S10 page through the press + S12 family reading
- OWNER v6 0:15: "the paper still glitches through the actual machine". Cause: pressinsert's held pose J2 (401.02, 0.93, 0.80) put the upright sheet INSIDE G_pressbed (x<=401.0, y>=0.8, z .79-.91) for f647-702; the black bed bar crossed the page all through the medium. The old gate missed it (machine meshes were left out of the BVH, and the held prop was checked only at its bbox corners). Fix b215bae: hold the sheet past the bed's x end and in front of its face, toward the lens (401.20, 0.70, 0.88); lift path goes ACROSS above the bed, then down (LIFTZ .07: .20 swept the flat sheet across the printer's face); the sheet rides at z .926 (.918 was coplanar with the bed ink hull top). Verified: tests/sheetclip.py 9x9 grid = 0 frames (old: 647-702); Reykjavik clipgate 0c216cc (surface sampling + moving-machine BVH) = 0 S10 CLIP after handsmooth. RULE: a held prop is checked as a SURFACE against every set mesh, including machines, on every frame; never only its corners.
- OWNER v6: "Rick would have them actually hold up the piece of paper to their face and read it". actpass 'read' (f2fcc96), Rick #03 f938-1009: paper upright toward the lens, top edge on the camera ray to the eyes (eyes read over it, mouth covered), mittens on its side edges, 5 f up and 5 f down (Rick lowers in a 5 f tween). Pilot: ACTS="S12_dad:read:789-834:N_journal" on "sat down, read every page". Sheet handoff/2026-12-09_motion/S12_read_vs_rick03.jpg. LESSON: place a prop "at eye height" through the camera ray, because a prop in front of the face projects LOWER than the eye it should meet.
- Shadows and foot haze (rectangles) = CS_* contact-shadow planes, Reykjavik csoff (not motion).

### AT.7 (Dec 11 05:10Z, Reykjavik thread): owner v6 review -> three faults the gate missed, all now gated
- OWNER (04:29Z): (1) S10 page still glitches through the press at 0:15; (2) rectangular shadows (postman, 0:11 man) + haze under the feet; (3) the S12 family should hold the paper up to their faces to read (Rick).
- (2) CAUSE: every character root carried CS_<inst>_shadow, a 1.43 x 0.47 m linear-gradient "contact shadow" plane -> a dark rectangle trailing the character + dotted haze at the feet (present since pilot v1; the Dec 8 "haze under left foot" note was this). FIX csoff.py (after beanpass). GATE: clipgate SHADOWCARD. Rick: one soft cast shadow from the key only.
- (1) CAUSE: the gate tested held props only at bbox corners; the sheet's middle sat 5.9 cm inside G_pressbed f647-702 (and rode coplanar with the bed ink top). FIX pressinsert b215bae (motion 7vfm7p). GATE: held-prop surface sampling + animated mechanism meshes (platen) in the CLIP BVH.
- (3) actpass 'read' (7vfm7p f2fcc96): S12 dad lifts the journal upright in 5 f, top edge on the eye ray, mittens on the sides (Rick #03 f938-1009).
- Also Dec 11: CAMPOP gate (camrick seam pop v6/v7 S07 f437; camrick v9 fixes it).
- LESSON: every owner-found fault becomes a gate test in the same round; a gate that passes a fault the owner can see is itself a bug.
- PROPOSED RULE (draft, next free number; owner OK pending): no fake contact-shadow/blob planes on characters; only the key light's cast shadow (via shadow twins).

### AV.10 (2026-12-11T05:31Z, sets thread) Day street sun, shop stove, reader side bias (FINDINGS S174-S184)
- Gap: day street plateaued ~1/3 vs matched town refs; print shop caught by matched shop r23_009; living room/night street ~1/3.
- Fixes baked (mvp-media claude/project-thread-yzrarr 27dbe7b/33a66f8): street sun on the seen facades (MOONAZ 150 SUNEL 22 MOONE 10 warm SUNC, EXPO -.35) = 3/6; print shop own stove + wall clock (STOVE=1) = 2/3 incl. first fool vs r23_009; street lettering (LAUGAVEGUR plate, own number plates, CARDETAIL) neutral but kept.
- Not baked (opt-in): HEROCU volumetric cumulus, FACGRIME, cobble night walk, CEILTIN shops, living room stove/amber/muted grade (all ~1/3).
- PROTOCOL: Sonnet blind readers call side B the imitation far more often (ours caught 9/10 on B vs ~50 % on A before balancing). blindpair540.py takes SIDE=A|B; every 3-pair round must mix sides. ~1/3 per balanced round is the reader-noise floor: read the named tells, not one score.
- LESSON: themed story props (lettering, stove, clock) move scores; grade/material tweaks mostly do not. Living room vs Rick plank interiors is a content-class gap (no Rick home interior in r21-r25).

### AX.35 (Dec 11 ~05:50Z, motion thread, 7vfm7p 26ac7d5): read v2 + seated knees vs Rick (OPEN, owner 11:33 PM CT)
- actpass read v2: a seated reader can't reach a table prop ~1 m away, so the paper is PRE-POSED in his hands from the shot cut and lowered to the lap after the read (held to the shot end; READWITH FX follow). OPEN: clipgate GRIP 0.13-0.14 m at f779-789 (during the sit-down) and f835-836 (start of the lowering); the hands lag the paper there.
- OWNER Dec 11 05:33Z: "the weird kneecap" in the seated pose looks off; wants it identical to Rick. Sheet handoff/2026-12-09_motion/seated_knees_v6_v8_vs_rick02_24.jpg. v6 (seatlegs 37734f4, yaw 30): thighs swing sideways into a hard hook = a fake kneecap bump. v8 (0295cd3, yaw 0): straight sticks down from the hem, NO knee at all. Rick #02 48.2 bench: legs leave the torso bottom, a SHORT thigh bows forward/out into a SOFT rounded knee just below the hem, long slightly bowed shins, knees close, feet near together, hands clasped between the knees. Rick #24 19.9 chair: thighs a LONGER forward-down diagonal from the bottom, knees apart (V), soft bends, shins straight down, feet apart. Both are noodle curves (no joint blob, no hook). NEXT: seatlegs v3 = a single bezier per leg (hip -> soft knee 0.15-0.25 HW below and out from the hem -> shin down), knee spacing by seat type (bench = together, chair = apart), with the line weight the same as standing legs; compare at full res against #02/#24 at the matched framing.

### AY.13 (2026-12-11, camera thread): pilot v7 PC render (camrick v7 PUNCH) measured
File handoff/2026-11-29_sunday-run/wed-reykjavik/pilot/rvk7k_pilot_v7_sound_S04-S12_internal.mp4 (has the known S07 f437 pop, fixed in v9+). A/B, v6 -> v7 [Rick]: push 26->26 / 42->46 [46/47]; pull 8/9 [15/14]; pan 39->41 / 25->22 [16/18]; tilt 14->16 / 13->12 [15/18]; fast 25->26 / 15->18 % [27/19]; push zoom p90 +50->+51 / +29->+28 [+140/+89]; moves p50 15 / 17 f, 15.3 per 10 s [18-19 f, 10-11]. Small change because PUNCH lands on one pilot shot (S07). Bigger pushes (v10), the whip cap and the planner fixes (v9) are in the v8 chain, which is queued for the owner's resume.

## AU.14 (Dec 11 2026 21:40Z, faces/costumes thread): doubled character outline with a pale seam (v6/v7)
- v7 f840 row y=1000 (1440 w), grandma lit edge: bg | compositor ink ring 5 px | 1 px pale seam (127) | card outline 11 px | coat. The shadow side merges into one 19 px band. It reads as a double outline with a white line (crop handoff/2026-12-11_body/v7_outline_fringe.png).
- Rick #06 t62.5: head lit edge .021 HW, shadow edge .058 HW, a single line. Ours lit .047 HW (2x, doubled), shadow .056 (OK).
- Cause: scene compositor ink_dil (DISTANCE 5) rings the silhouette on every side, although the bean cards carry their own outline. Proposed fix (Reykjavik testing): ink_dil/ink_dil10 5 -> 0, keep the ink_tr shift (shadow side only); if a seam remains, lower mhard From Min .9 -> .5.

## AU.15 (Dec 11 2026 21:25Z, faces + Reykjavik): outline fix result and the legacy head disk
- Ring: ink_dil 0 alone still left a seam on the shifted side, so the fix is ink_dil 0 AND ink_tr 0 (card outline only; 5kt6vs 5434f8aa nofs INKRING).
- Heads still showed a double ring: a legacy skin disk (<inst>_head, skin_* material) rendered about 10 px off behind every face card. nofs now hides it (5kt6vs e47328b1). Probe 8ac80c0c keeps it only on frames where no <inst>_d_* card renders (pilot: none).
- Lap-arm "bead" chains are not duplicates; they persist at 16 spp. DOF/spp A/B is pending for v9.
- LESSON: measure the outline profile pixel by pixel across the edge on the render, not on the card.

### AX.36 (Dec 11 ~21:45Z, motion thread, 7vfm7p): read GRIP fixed, seated knees v3/v3b
- S12 read GRIP (AX.35 open) FIXED 07eadc7: actpass arm_line kept every arm at its rest length, so the hands sat 13-23 cm off the paper for the WHOLE span; the gate only saw it where the prop moved. Held-prop actions now put the hand exactly on the grip point (exact=True). Reykjavik clipgate after handsmooth: 0 S12 GRIP/JUMP/CLIP. In v8 (5kt6vs 200cd8a4). LESSON: a hand that "reaches" a held prop must be checked when the prop is still, too.
- SEATED KNEES (owner Dec 11 05:33Z "weird kneecap"): seatlegs v3 fb9a630 = legs leave near the bottom centre (HIPX .018), bow into a SOFT knee just below the hem (KNEEX .045, KNEEDROP .035, AUTO bezier), long shins down (Rick #02 48.2). Faces-thread read ~80 % (v6 = sideways hook, v8 = no knee). v3b adds per-character asymmetry (crc32 of the name: each shin +-6-10 deg in/out, one foot LEADF .05 ahead; ASYM=0 off) and floor FOOT OVALS (FOOTL .085, FOOTW .022, FOOTH .016; FOOTOVAL=0 off), the faces thread's items 1 and 3 (target 85-88 %). Chair seats keep the Rick #24 spread knees (KNEEX .08+, armrest arms); the sofa family stays on #02. Sheet handoff/2026-12-09_motion/seated_knees_v3_vs_rick02_24.jpg. Gate v3: no AIR, only the base candleholder FLOAT (propsettle).
- Hunch startle face now uses the travel-side look card when look/ has one (9 kinds; grandma/glasses kinds have no pupil look card).

## AU.16 (Dec 11 2026 21:50Z, faces + Reykjavik): beaded/stippled ink arms = motion blur on the tubes
- The S12 lap arms showed dotted "bead" chains. Root cause: the arm2ink tube curves (276) kept object and deform motion blur (rule 574 turned it off on cards only). A moving 12 mm tube smears into a pale, see-through streak, its IndexOB stipples, and the comp ring inks every speck.
- Fix: nofs TUBENOMB (5kt6vs 521f8ef9, default on). Sample count, DOF and bevel resolution made no difference.
- LESSON: motion blur off on every ink tube, not only on cards. Before a comp fix, A/B the object settings.

### AV.11 (2026-12-12T01Z, sets thread) Near-foreground lettered story props lift every set to 2/3 (FINDINGS S188-S196)
- Gap: readers called our sets "tidy, generic game render" vs Rick's "hand-dressed, specific, lettered" sets; grade and material passes never moved the score above the ~1/3 noise floor.
- Fix (baked, mvp-media yzrarr d4deee8, 97fc8c0, dbcd82d): SILDBAR (day street), PAPCRATE (print shop), SKRAUT (living room): one lettered prop per camera in the near foreground. Each scored strict balanced 2/3.
- Open: these are preset-only (not in rickfinish_post.py); pilot blends need per-shot placement. Remaining reader tells: bloom/soft "Unreal" light, glossy car paint, uniform book spines.

## AU.17 (Dec 11 2026 23:30Z, faces thread): shadow-side outline weight, seam-free
- inkshadow.py (ygfz4h da3ae37b): ring = clamp(Translate(hard matte, sign*PX) - Erode(hard matte, 3)) x (1 - Dilate(index 9, 2)), mixed in as ink before Composite. PX = .029 x head px.
- Rig test (grandma, 240 px head): shadow edge .054-.063 HW (Rick .058), lit side unchanged, no seam. Handed to Reykjavik for v9.

## AX.37 (Dec 14 2026 21:00Z, motion thread): walk head bob locked to the footfalls
- Found: walkbob phased the bob for the OLD 6-drawings-on-twos cycle. With walkcards16 (st 10 / nm 8 / br 6 drawings, contacts at i = 0 and n/2) and walkcad's travel-driven holds, stroll/normal walkers bobbed 3 times per 2 steps, off the feet (probe T_day S04_w0: lows on drawings 0, 3, 6 instead of 0, 4).
- Fix 7vfm7p 748b727: phase per STEP (drawing mod n/2 + position inside the hold), lowest ON the contact drawing, slow ease up over 75 % of the step and a quick drop (Rick #12 f145-205 frame log: 7 f rise, 2 f snap). Amplitude unchanged (0.03/0.04 HW, owner v4). Probe after: S04_w0 lows on 0 and 4, S11_postman (br) on 0 and 3. BOBPHASE=old restores the old phase. For the v9 batch.
- Second measurer: Codex task T092 (mvp-bridge) measures Rick's walk bob timing, nod, arm phase and leg drawings on 6 videos, independent method.

## AU.18 (Dec 14 2026 20:55Z, faces + Reykjavik): inkshadow v4 accepted for v9
- v1: aliased index matte gave stair-steps under DOF. v2: soft matte; but its eroded cut left dashes on the lit edges. v3: ink only near the shifted side; but the lit line vanished under DOF. v4: a thin base ring everywhere (.7 x PX ~ .021 HW, Rick's lit edge) plus the shadow band.
- S12 f840 real build (Reykjavik): continuous thin lit line, clean shadow band, no seam (handoff/2026-12-11_body/inkshadow_v4_S12f840_off_v3_v4.png). ygfz4h fc2fcbdb, plus protect dilate 3 by default. Sign = -inkside; tubes at pass_index 9.
- LESSON: under DOF the card's own drawn outline goes faint, so the comp must draw the whole outline (base + shadow weight), not just add to it.

### AY.14 (2026-12-14, camera thread): whip rate; pan sources in the v7 render; swarm tasks
Whips (A, ORB; >= 3 f of pan/tilt over 20 px/f at 270 px), verified Rick: 0.43 per 10 s overall, but the newest five (#21-25) have 0/1/1/1/0 (about 0.1 per 10 s), the older five 0.5-1.07. Single measurer = guidance pending Codex T100. The pilot camkick cap (2 per ~30 s) is at older-Rick level; told the motion thread to aim at about 1 per video.
v7 render pan sources (A/B): S11 88/86 % (both), S08 98/57, S06 80/31, S07 tail 96/6 (B reads roll, so the measurers disagree). camrick v10 (v8 chain) turns S11's pre-kick part into a ray push and S08 into a tilt-follow; check them on the v8 render.
Swarm (owner order Dec 14): Codex T091 own measurer, T100 whips + push placement, T101 planner review/patch; Antigravity T098 walking shots + whips by eye, T099 biggest push-ins.

### AY.15 (2026-12-14, camera thread): third measurer (ChatGPT Codex T091) + NEWEST-FIVE camera targets
Codex built its own measurer (mvp-bridge outbox/20261214-2100_T091_..._R1.md; motion vectors, dominant-component classes, FFmpeg scene cuts) on Rick 03/04/10/12/14/21-25. Pooled: moving 72 %, push 33 / pull 12 / pan 27.5 / tilt 20 / roll 7 %, 9.7 moves per 10 s, median 14 f, push p50 +21 % and p90 +144 %, fast 16 %.
Split by era (our A/B on the same videos): older five push 42/43, pull 16/16, pan 18/18, tilt 14/16, roll 10/8; NEWEST five (#21-25, the owner's aim) push 35/38, pull 18/16, pan 23/24, tilt 12/17, roll 12/6, moving 86/81 %, push p90 +99/+102 %. Codex newest five: pan 22-47 per video (pooled ~33), push ~29, pull ~11, tilt ~20.
GRADE: aggregate bands from 3 independent measurers (no frame-level agreement yet) = GUIDANCE BANDS, not rules. NEWEST-FIVE TARGETS: moving ~66-86 %; push 29-38 %, pull 11-18, pan 23-33, tilt 12-20, roll 6-12; about 10 moves per 10 s at a median of 14-20 f; push p90 roughly +100-145 %.
CONSEQUENCE: the "pan excess" was measured against an older-five 17 % target. Against the newest five, pilot v7 pans (41/22) sit at the top of the band, and the bench with v10 (33 %) is in band. The biggest camera gaps are now PUSH SIZE (pilot render p90 +28/+51 vs ~+100-145) and PULL-BACKS (8-9 vs 11-18). Whips stay capped (newest five ~0.1 per 10 s, AY.14).

## AU.19 (Dec 14 2026 21:45Z, faces thread): Dec 14 character audit (3 swarm audits) + hat finish/bowler shape
Audit vs Rick full-res frames (handoff/2026-12-14_audit/faces_audit.md, bodies_audit.md, limbs_audit.md), biggest first:
- Skin clips white: 34-81 % of skin px >=253 vs Rick <=4 %. Fix built: gap-audit/kit/face2/skin/skinpass.py (ygfz4h 7525d7d4; E .80, base .06, baked side shade .12); calibration A/B on the real build asked of Reykjavik (rig under AgX does not clip, so rig numbers are not the target).
- Torso: ours H/W 1.43 vs Rick 1.21, w20/w80 .86 vs 1.00 (square shoulders). bean16 v3 (BEAN16V=3, be4d8be1) rounded narrower top; OPT-IN pending owner yes (rule 691 would change).
- Hats were glossy plastic (bowler luma p10/50 20/41 vs Rick #03 t16.6 40/58). HATFLAT (hat3d_rick 873b427e, default on): rough .6, spec .3, dark floor .045 lin, base emission .35 -> median 53. Hats sit at pass_index 7 so inkshadow v4 outlines them (no Freestyle needed). Bowler v4 (14dfd730): brim 1.28 -> 1.11 HW, thick gently curled band (Rick), crown .83 x .31 HW kept. Open: Rick wears the bowler lower (covers ~.13 HW of the head top) and tilted; n=1, not applied.
- Open, not fixed: jaw fuller than a circle at 75/90 % height (.69/.49 vs .63/.40; changes owner-approved cards -> needs yes); 3/4 foreshortening + trailing ear; brows .033 HW vs ours .018-.026; black eye core; hair strands; costume mid-tones +12-15 L; buttons .025-.035 HW; 3/4 torso narrowing ~.65x; mittens .11-.125 HW (ours .137-.14; old .076-.09 spec was wrong); feet .19-.20 HW.
- To motion thread: stride 1.27 HW vs ours .36-.5, seated thigh/knee, pale walk arms, two-segment arms with a soft elbow, contact gestures.

## AX.38 (Dec 14 2026 21:35Z, motion thread): owner "biggest gaps first" swarm, props leave/stay in hands
- Swarm (3 agents, single measurer each; second measurers queued: Antigravity T102/T103, Codex T104/T105). Files handoff/2026-12-09_motion/swarm_dec14/.
  - Rick action census (373 logged): prop handling (reach/grab 23, lift 21, lower 14, hand over, set down...) ~62 = the most frequent class we had no pass for; body turns 32; talk 39; walk 28; react 26.
  - PROP recipe (13 checked on frames, M): reach median 4 f (snap 13/23, no anticipation, no look-at first), prop locks to the hand on the contact frame (no grip drawing, no slide), lift 5 f ease-out then 6-13 f hold, lower/set down 2-3.5 f snap often on a face swap, no bounce, hand stays 4 f; hand over 2 f stagger, 2-4 f shared; hold-while-acting frozen prop+arm; low props torso 6 -> 60 deg in 2 f; only throws wind up (2-7 f); flight spin 45-90 deg/f; camera never cuts on a grab.
  - TURN recipe (24 checked, M): drawing swap, never card rotation; 65 % one-frame snap, 20 % one in-between ON ONES, 10 % redraw; head+body same frame 55 %, head only 23 %, head leads 1-2 f when it leads; pivot in place; hold >= 6 f before, >= 10 f after; lands on a word onset within 1 f (n=5); 0.75 turns per 10 s.
  - v7 audit top gaps: rigid upright bodies (20), pinned arms in talk (16), no look/react (16), props not driven by hands (15, sev 5), stick limbs (9).
- Fixes 7vfm7p: throwfix.py dabe17a (S11 letters spawned above the cap -> ride the throwing hand 4 f, low arc ARCH .18 to the landing, SPIN 60, no motion blur; stills OK), propkeep.py 837476b (prop hand never crosses the midline; S08 songbook, S06 books; stills before/after), camkick 5e5929a (cap = Rick newest-five whip rate ~0.1/10 s -> 1 per video; camera-thread single measurer, Codex T100 checking). All for v9.
- Next: body lean/bend on talk/reach beats, talk gestures for pinned arms, body-turn pass (swap on word onsets), clipgate readability check (Codex T095 #8).

## AU.20 (Dec 14 2026 22:10Z, faces thread): bean v3 approved; feet, mittens, costume render brightness
- OWNER APPROVED bean v3 (21:31Z) -> rule 691a; bean16 BEAN16V=3 default, FOOT16 feet ~14 % longer (.19-.20 HW, Rick); bodycards16b regenerated (ygfz4h 08e5362b, 66 cards). Rulebook copy with 691a: ygfz4h engine/cartoon-3d/RULES_CONSOLIDATED.md (synced from tkrtgf first).
- Mittens: ARM2 hand cards were .128 HW geometric (~.137 rendered) vs Rick .11-.125 -> mitt16 post-pass x.86 about the mitten (25764414).
- Costume brightness: torso cards ALREADY hold Rick's colours and left-key shade16 (teacher card 82/61 L); v7 renders lost 12-25 L and 2/7 shots reversed to the scene lamp. bodypass (0e680d3c): torso materials emission 1.1, diffuse x.12 -> render as drawn; A/B on the real build asked of Reykjavik.
- 3/4 torso width: audit says Rick ~.65x front (n=2), view16/T022 says x1.04; quick look at #12 t28 suggests ~.85x. Unresolved; asked Antigravity-level measurement later. No change.
- Codex T110 (pattern library) and Antigravity T111 (detail sizes: buttons, inner lines, brows, eye core, mitten, foot) pushed.

### AY.16 (2026-12-14, camera thread): framing (composition) probe + clipgate check; camrick v12/v13
Head-blob probe cam2/headx.py (near-white skin blobs, every 10 f): Rick newest five two-shot heads at .32/.64 W (older .30/.65; Codex T095 .29/.61), biggest head x p10/50/90 .24/.48/.76, edge (<10/>90 % W) 6-7 % of frames. Pilot v7 render: big head .20/.51/.73 (matches), pairs .41/.72 (shifted ~.08 right), edge 3 %. In 3D (cam2/framecheck.py, head pivots through the shot camera) the pilot pair midpoints are .49-.54 and principal heads are never at the edge, so the blob shift is probably probe/cards, not camera aim. GUIDANCE, 2 measurers on pairs. framecheck.py (mvp-media alpiq3 c320d1d, sha cb29cc61) goes into clipgate: FRAME_PAIR when the midpoint is outside .42-.54 W, FRAME_EDGE when the principal head is outside 5-95 % W on > 25 % of frames.
camrick v12 e073ee5 (crash 3x first), v13 fd9712a (sha 5930ea4b; ray-pull starts .68 toward the lead head first; CENTER pair-nudge option, off). Bench push p90 69 -> 79 %.

## AX.39 (Dec 14 2026 22:10Z, motion thread): talk gestures, body turns, Rick blur
- gestphrase.py 8f0af35/504c399 (v9): v7 audit gap 2 (arms pinned while talking). Rick limb Layer 2 (guide l.1444 + Antigravity GESTURE_FROM_SCRIPT_RECIPE): strokes on stressed narration words (hinge/number 3, think-word 2.5 -> hand to chin, Capitalised/content 2, sentence end -> palm on chest), RATE .9/s, MINGAP 20 f, apex word+1, one arm at a time alternating, melt < 15 f, soft elbow (12 % sagitta), hand_open on contact strokes; one G132 lean accent per shot (20 deg toward the gesture, 4 in / 3 hold / 5 out) on a score >= 3 anchor. Skips prop arms, arms already moving > .03 m/f, walks, seats, ACTS. Pilot: S04 customs 4 strokes + lean on "1940s", S06 bookseller 1. Gate: no new JUMP/CLIP.
- turnpass.py bcc9eae (v9): torso swaps with the head angle (Rick: head+body same frame 55 %, drawing swap, never rotation): @L2/3 -> btop_qL, @R2/3 -> btop_qR, h_back -> btop_back, MINHOLD 6; faces cards ygfz4h f088cfa0. Pilot turns S06 guestW, S09 printer (~Rick 0.75/10 s).
- RICK BLUR (single measurer, 27 Rick frames / 8 videos vs v7, 10-90 % edge width at 1080 w): Rick extra background blur near .3 / mid .45 / far .15 px (ours 1.9/1.2/1.1 at f/5.6); Rick motion blur NONE (streak/motion 0.00-0.03 on 25-44 px/f pans; ours .26-.36); Rick outlines 1.51 px vs ours 1.98 static. -> insertfix 5f38f2c FMIN 16 + render motion blur OFF (camera thread OK: camrick never keys aperture/shutter). Codex T095 #7 same direction. Data handoff/2026-12-09_motion/swarm_dec14/blur/.
- Bean v3 (owner-approved 691a): seatlegs SITDIR on the new btop/bodysit cards renders clean at S12 f800.

## AU.21 (Dec 14 2026 22:20Z, faces thread): Codex/Reykjavik reviews folded in
- inkshadow v4.1 (ygfz4h aa395a95, Codex T093): v4 set CONSTANT on EVERY compositor fcurve when keyed per shot (any eased exposure/grade key would snap) -> only the ink Translate X; erode/protect scale with resolution %; base ring was scaled twice below 100 %. 100 % output identical. LESSON: a pass that edits keyframes must find its own fcurve by data path.
- skinpass (Reykjavik A/B, cloud 50 %): base heads mostly do NOT clip on the cloud path (lit third 238-243, Rick band); only small far heads (S11 boy 32 %). E .80 dropped the lit third to 207-220 -> default E .93 (b5a7b42c). SIDES sign = key lamp side (+1 = shade screen-right), NOT inkshadow's sign. v7's 34-81 % clip may be PC compositor/encode path: compare PC vs cloud stills.
- bodypass (A/B): E 1.1 lifts coats/navy +13..+40 luma toward Rick; mirrored torso cards (pilot right-facing roots at world scale -1) showed the baked left key on screen-RIGHT -> MIRFIX (f28bc91d).
- headpass cyclic cap .05 -> .08 HW (80ae407a; Rick walk bob .04-.37, Codex T092); walk cadence half cycles st 12 / nm 10 / br 8 f (was 10/8/6).
- Body-turn cards: btopqL/qR/btopback for all 14 pilot kinds (f088cfa0); motion writes the turn timing pass (Rick 0.75 turns/10 s, drawing swaps, head+body same frame 55 %).

## AX.40 (Dec 14 2026 22:30Z, motion thread): walk timing second measurer, readability probe
- Codex T092 (independent, 9 Rick walkers, mvp-bridge outbox ..._T092_..._R1.md): head lowest at contact +-1-2 f (AGREES with walkbob step phase); slow rise / fast drop in #12 + #03 C8, rounder #22 (guidance, not universal); bob p-p 0.04-0.10 HW (#12) to 0.25-0.37 (#24, #03 C8); legs redrawn on ones; step 8-16 f (#24 11-12); nod and arm phase UNKNOWN. -> walkbob 5abf99d .05/.07 HW (faces headpass cap .08, ygfz4h 80ae407a), walkcad ea5a67a HALF st 12 / nm 10 / br 8 (was 10/8/6, faster than every Rick walker).
- tests/limbread.py 9246620 (Codex T095 #8): MERGE arm noodles < 1.5 stroke widths over > 20 %, PROPHID held prop > 25 % ray-occluded. Pilot: S06 books behind the bookseller's own face f311-356 -> propkeep PROPCLEAR d4cc091; S12 grandma readbook behind N_lampstand_ink f797-817 (staging, sent to Reykjavik).

## AZ.1 (Dec 14 2026 ~23Z, asset library thread "Build Rick-matched asset library"): downloaded props measured and adjusted to Rick
- GAP: our props were raw Poly Haven scans (rejected Dec 7 as "too photographic") or primitives. MEASURED on 265 prop/furniture/vehicle/tree surface patches marked on Rick #21-#25 (3 agents, 1 fps, 720x1280; asset-lib/rick-measure/): day lit medians L / chroma C / fine grain: raw wood 56/34/6.5 hue 72 (IQR 67-81 = golden ochre), painted wood 56/40/1.7, car paint 58/32/.9 (67 % glossy), fabric 48/54, leather 47/46, dark metal 34/7, foliage 57/40 hue 125, tree trunk 55/18 hue 72; white surfaces L95-99; shade ~0.5x lit; wear none/light on ~2/3, no scratches.
- Raw scans in a calibrated look-dev (white cube lit = L95, shade L48; JPEG q85 like YouTube) render ~20 L darker and red-brown (hue ~55) vs Rick wood. Boosting texture detail to Rick's grain number only amplified scratches: Rick's wood grain is plank seams and grain lines.
- FIX (asset-lib/ on mvp-media claude/project-thread-ajqd7l): closed-loop Rick adjustment per material (brightness, chroma, hue for tight-hue classes, de-grime, bilateral smoothing, half baked AO, gloss profile, flatter normals), 2-3 rounds until lit L within 8 and C within max(8, 25 %) of the effective Rick target. Whites/greys/blacks and brass keep their own colour. 70 Poly Haven CC0 assets + 5 own-built (hand cart, ridge tent, banner, minecart, rail track). Builders: `alib.place(id, loc, rot)` / `alib.place_class('crate', ...)`; missing files rebuild themselves.
- BLIND TRIAD (2 fresh Sonnet readers, Rick swatch vs raw vs adjusted, sides randomised): 9/10 picked the ADJUSTED swatch as Rick's style (miss: painted-metal hydrant, fixed since).
- Open: cars (PC, 5 Fab Standard cars, Codex T108 car paint), pine_tree_01 too heavy for the cloud (PC), second measurer Codex T106, Antigravity T109 prop design census; props in real set context (sets thread) not yet blind-tested.

### AX.41 (motion thread, Dec 14 ~22:55Z): v7 audit gaps #3, #5, #6 (7vfm7p e275be6, ee1741c)
- Gap #6, big moves on one even arc: gestsnap LOWER (default on). Big lowering or pose-change moves (more than .25 m away from a raised pose, 6-16 f, root not walking) now play in 5 f slow-in slow-out, then the end pose holds (Rick #03 f462-472). The pilot tail found 7 lowering moves, among them S06 books f356 and S07 fisherman f388. Gate: no new JUMP or CLIP.
- Gap #5, stick limbs: elbowpass.py NEW. Arms raised more than 35-60 deg from hanging get a VISIBLE on-screen elbow bend of 12 % of arm length (elbow down, or outward when the arm points up; Rick #04 f300-322). The hand is untouched.
  - LESSON: n3 is a 4-point endpoint NURBS (a cubic Bezier), so the drawn mid sits at .75 of the mids' offset. Bends toward the lens do not read; measure bends in the camera plane only.
  - Most pilot arms already bowed about 10 %, so the change is a floor and is subtle.
- Gap #3, no reaction to events: reactpass.py NEW. When a prop pops in or a thrown prop lands on screen, the other characters swap to approved face2 @L2/@R2 cards toward the event +3 f, hold 18 f, then return. The thrower (hand within .35 m) and walkers do not react.
  - Pilot reactions: S04 customs turns to the red X, S11 grandma follows the letter (f716-734), S11 boy.
  - Order: after pairturn, before eyeline and turnpass.
- Sheets: handoff/2026-12-09_motion/S04_S06_elbowpass_before_after.jpg, S04_S11_reactpass_before_after.jpg.

## AU.22 (Dec 14 2026 23:10Z, faces thread): black eye centres (owner approved) + moustache/grin clash
- Rick eyes: near-black core (p10 luma 0-16, n=5); ours flat plum (31-38). OWNER APPROVED 22:29Z (decision card, colour only). eyek16 (ygfz4h gap-audit/kit/face2/eyek): open the dark mask with a 19 px disc (drops glasses frames), compact blobs in rows 400-700 -> interior eroded 4 px recoloured (12,8,12); plum rim kept. All face2cards + look16 redone (3106f7c0). Brow thickening exists but is OFF (EYEK_BROW=1, needs its own yes). LESSON: when a replace() patch guards a feature, assert the target string exists; a silent miss shipped un-approved brow changes for 20 min (0e8ef47d, reverted).
- v8 S12 f870: guestM wide-mouth keys ran into the handlebar moustache. mstachemap (d44c9533) maps grin->smile, wink_grin->wink, beam_open->laugh, manic_grin->cheesy_grin, talk_D->talk_o, cry_laugh->laugh at the card-file level (Rick keeps the mouth below the moustache, #23 t45). Open: fh16 placement for wide mouths.
- Glasses wearers (fishwife, grandma, teen): pupils inside lenses are not caught by the 19 px opening; unchanged.

## AZ.2 (Dec 14 2026 ~23:30Z, asset library thread): batch 2 + held-out check on Rick #34/#35
- Library now 121 assets (102 in band, 19 near), mvp-media claude/project-thread-ajqd7l 51ee7b43: +45 Poly Haven CC0 (barrels, picnic/coffee/side tables, chairs, armchair, sofas, shelves, cabinets, chalkboard sign, wooden pier, life jacket, sea marker, TV, cash register, wall clock, lantern, tea set, planter, fir sapling, island tree, stump, broom, watering can, chandelier, picture frame, boots, jerrycan, propane tank, utility box, bowl, mossy rocks, rollershutter door, street seating). Pine tree (914 MB) calibrated alone, in band. Dropped shrub_01/02 (scattered sets, dry twigs).
- HELD-OUT CHECK (one Sonnet marker per video, 95 patches on Rick #34 WWI trench + #35 modern city, never used for targets; tools/heldout.py): per-class lit medians move with the SCENE (dusk trench wood L40 vs our 56; city stone L64 C41 vs 55/15), so class targets are defaults, not absolutes [uncertain, n small, single marker]. Clear exception acted on: Rick city CARS are vivid (car paint lit L IQR 46-94, C 32-88, n=11) -> calibrate.target car paint now keeps the car's own colour (C never below 32, L pulled halfway). Applies to the PC Fab car job.
- Fixes: white/cream enamel metal (raw C<=15, L>60) stays light (was pulled to dark metal 34/7: cash register went brown); black/white painted furniture classed painted, not raw wood.
- Open: dark mahogany (vintage_cabinet) and black leather (sofa_02) stay near (gain caps); PC car job waits for RAM behind the render chain (coordinator call).

## AY.17 (Dec 14 2026 ~23:30Z, camera thread "Copy Rick's camera movement"): v8 render push size, crash hidden in the cut trim, lens-block guard, Codex T100 push placement
- Pilot v8 render (camrick v11) vs Rick newest five, our A/B measurers: mix push 28/38, pull 12/16, pan 36/23, tilt 16/18, roll 8/6 (B inside every newest-five band). Moving 90 %, 14.6/11.3 moves per 10 s. MAIN GAP = push size: zoom p90 +44/+34 vs Rick +99-101.
- Cause: the 13 f crash entry push sits inside the cut trim, so the render never shows it. camrick v14 (mvp-media alpiq3 dccf83f, render-test/rvk7/camrick.py sha b2d11b12): crash 30 f (env CRASHL), punch 22 f (env PUNCHL).
- BUG caught on a cloud preview: S04 crash3.0 started with the camera INSIDE warehouse W_ware1_blk (blend f177-182 near-black). The base path is also blocked at shot start (foreground J3b wipe), so the "new fault vs base" rule excused it. FIX: lensblock() returns the blocking object; a try fails when the push's blocker differs from the base's. S04 now picks crash1.6, clean start; preview push zoom p90 +70 % (A) / +42 % (B). v13 (v9 chain) may show the dark frames if the edit does not trim S04's head by >= 6 f; Reykjavik told. v14 goes in the v10 chain.
- Codex T100 (MEASURED, T091 vectors, 10 videos): 198 pushes; 94 % start MID-SHOT (detector-dependent; direction 85 % inferred). Shot-start pushes p90 +67 %, mid-shot p90 +151 %. Newest five (#21-25): 90 pushes, gain p50 +17 / p90 +93 %, length p50 15 f; big pushes (>= +60 %) 15 in 309 s = ~0.5 per 10 s (~3 per video), length 11-51 f (p50 ~22 f). Holds after a push are short (median 4 f, 29 % flow straight into the next move). Whips 0.21 per 10 s pooled, but ZERO tracked whips in #21-25 (1 candidate) -> newest-five whip target ~0-1 per video.
- LESSONS: (1) a fault guard keyed on "new vs base" must compare WHAT blocks, not only whether something blocks; (2) entry crashes should stay moderate (Rick shot-start p90 +67 %); the big +100-150 % pushes belong to mid-shot punches (camrick PUNCH, ~1 per 3 shots).
- Open: measure the v9 render (v13) and v10 (v14); punch rate vs Rick's ~3 big pushes per video.

## AU.23 (Dec 14 2026 23:30Z, faces + Reykjavik): skinpass calibrated on the PC
PC v8 day blend, full res, bodypass 1.1: no skinpass clips 45-72 % (near) / 46 % (far grandma), lit thirds 239-251. E .85: 0 % all four, lit 226-237; E .75: 0 %, grey (209-216). GPU vs CPU compositor identical (mean abs diff .07): the earlier cloud/PC gap came from an older blend at 50 %, not the compositor. v9 runs SK_E .88 (interpolated). Side shade G .12 gave only 1-4 % lit-vs-shadow (Rick 5-12 %) -> default G .22 for v10 (ygfz4h skinpass defaults E .88, G .22). SIDES +1 on every shot (bodies are always left-keyed).

### AX.42 (motion thread, Dec 14 ~23:30Z): v10 batch + Codex T104/T105 reconciliation (7vfm7p bd6c691, 73e9e03)
- Codex T104 (props), MEASURED:
  - reach 4 f, lift 6 f, controlled lowering 5 f (n=3);
  - handover with shared contact 8 f (#03 f596-603);
  - holds are median 27 f with face/body animation still going;
  - 0/9 anticipations: Rick does NOT wind up.
  This confirms gestsnap RISE 5 and LOWER 5. Audit item "no anticipation" is therefore NOT a gap; only the even timing was.
- Codex T105 (turns), MEASURED: 15 facing reversals (0.34 per 10 s), all one-frame swaps with no in-between drawing. Head and torso change on the same frame (6/6). Holds can be as short as 3 f. turnpass MINHOLD 6 -> 3.
- reactpass: the reacting body also leans RLEAN 8 deg toward the event, on the screen side (a world-vector sign test leaned the S04 customs officer the wrong way). The S11 boy's raised hands jump .17 at 4 f in; handsmooth in the chain brings it to .04.
- idlefloor HOLDSWAY: a raised free hand sways at half size (S06 books overhead, S11 grandma fist, S04 fishwife/sailor). Fixes audit #8, dead holds.
- propkeep FACECLEAR: a held prop covering its holder's face (more than 35 % of face rays, or more than half its box on the face and nearer the lens) slides toward the holding shoulder until the face reads. Fixes v8 S10 page over the mouth f652 (Rick presents beside the face). Read spans are exempt.
- v8 (prev_7l) review: S10 page clear of the press; S12 read pose and lap hands OK; S11 throw from the hand.

## AU.24 (Dec 14 2026 23:55Z, faces + Reykjavik): outline is UNIFORM (supersedes AU.17/AU.18 shadow band)
Antigravity T096 (15 frames, 9 Rick videos): shadow/lit outline ratio 1.00 for head and torso in 7 of 8 episodes; only #25 thickens the shadow-side head (3-4x). Head outline .030 HW (ours .021), torso .0225 (ours .021 OK), arms .039 / legs .042 (range .027-.054; ours ~.05 high-in-range), ink ~34,24,40 both sides. The AU.17 shadow band rested on ONE #06 frame. LESSON: never set a style rule from one frame; two measurers / many frames first. inkshadow OFF in v9 (Reykjavik bc7d2219). v10: inkhead.py (ygfz4h 00118cd8) = uniform .030 HW ring inside the head/hair matte (pass 11), per-shot head px keys; rig .026 -> .030. Limbs: held until T115/T116 (held-out #34/#35) agree.

## AY.18 (Dec 15 2026 ~00:05Z, camera thread): Codex T101 review of camrick folded in -> v15
- Codex T101 (INFERRED, code review, no Blender run) found P0 guard defects. FIXED in camrick v15 (alpiq3 9705bcd, sha 048756a1): check() and lensblock now evaluate the scene at each sampled frame (was frozen at the shot's first frame, so animated props/doors were never tested); line-of-sight sampled every 6 f (was 12); the final kick-blended path is re-checked (CAMRICK_WARN).
- Effect on the 8-shot pilot: S04 crash 1.6x -> 2.0x (clean start, preview checked); S11 ray-push+big now passes (the v14 'lens' block was a frozen-frame artifact). No kick-blend warnings. Day pass ~3 min.
- NOT adopted: removing the early-pull exception (a pull reveal starts on the lead head by design, Rick pull reveals; per-head check still applies after 60 %). Deferred (planner): frame-based pan/pull budgets, hold time removed before move count, pull direction from base depth, crash overwriting a tiltfollow role, MOVESCALE validation. Need the bench to grade them.

## AY.19 (Dec 15 2026 ~00:15Z, camera thread): held-out camera check on Rick #34/#35 (Dec 6-7, never used for targets)
- Our A/B measurers on the 270x480 copies (mvp-bridge handoff/2026-12-10_camera/rick_new/; auto-cuts, joins NOT verified), 107 s: moving 90/85 %; mix push 40/44, pull 14/12, pan 19/21, tilt 15/20, roll 12/3 %; push zoom p90 +83/+79 %; 13.3/11.4 moves per 10 s, length p50 17/18 f; holds p50 11/15 f; fast 34/24 %; enters moving 98/89 %. A/B agreement: moving 92 %, family 70 % (uncertain per frame), fast 85 %.
- vs newest-five bands (AY.15): pull, tilt, roll, moves, length INSIDE. Push share a bit ABOVE (40-44 vs 29-38). Pan BELOW (19-21 vs 23-33). Push p90 a bit below (+79-83 vs +100-145).
- UPDATED camera targets (guidance, newest seven = #21-25 + #34/#35): push 30-44, pull 11-18, pan 19-30, tilt 12-20, roll 3-12 %, push zoom p90 +80-145 %, ~11-13 moves per 10 s.
- Pilot v8 render vs these: push 28/38 (low end), pan 36/23 (A high), push p90 +44/+34 (LOW), fast 23/13 vs Rick 34/24 (low). Gap order unchanged: push size first, then pans on walk tracks (S04/S11 build-time shot design), then speed.

## AZ.3 (Dec 15 2026 ~00:30Z, asset library thread): props in context (sets blind test) + clean pass
- Sets thread blind A/B, day street with the real postman card (S208+), ALIB 0 vs 1: 2-2, readers 55-60 %. Swapped props (street_lamp_01 x14, metal_trash_can x3, plastic_crate_01 x3, wooden_bucket_01, wooden_crate_01, fire_hydrant) cover <3 % of the frame. Library props can't move a whole-street score; they only matter in hero/close shots (asked the sets thread for a 1-2 m prop A/B). The earlier S205 neutral result was confounded (the placeholder character was caught 6/6).
- Reader tell: the red plastic crate read "flat salmon-pink". Cause: the INFERRED plastic target L70 lifted the dark red crate. Rule: coloured plastic (raw C>20) keeps its own chroma, and L moves only 30 % toward 70.
- Fresh reader, Rick prop crops vs our look-dev props, ranked tells: (1) photoreal grunge, rust and chipped paint; (2) cool silver edge glints, where Rick's gloss is broad and warm; (3) scan micro-noise; (4) muted, dirty palette; (5) baked AO in crevices; (6) fussy small parts. Fix v2 = stylise "clean" op, on by default per class (painted .8-.85, plastic .85, car 1, leather .6, raw wood .5, foliage 0). It uses an edge-preserving median at 512 px, which removes rust streaks, chips and speckle but keeps the UV-island edges, plus a bilateral flatten of paint mottling. A local blur base FAILED: dark wood islands bled into white paint (cabinet atlas). All 116 downloads re-stylised + refined: 127 assets, 111 ok / 16 near (mvp-media ajqd7l 8a77589a).
- Open: warm broad gloss on varnish and brass (Rick washtub, gold pan) vs our matte wood. The hero-prop A/B is pending in the sets thread. The PC Fab car job still waits for the render chain's RAM.

## AZ.4 (Dec 15 2026 ~00:45Z, asset library): Codex T106 second measurer + T107 status
- T106 (Codex, 284 patches, 24 frames of Rick #21-#27, 24 px patches on 1080x1920 stills): manufactured surfaces are very smooth (lit hf: car paint 0.29, vehicle plastic 0.53, finished desk wood 0.47, cart/sign wood 0.68). Natural surfaces are textured (foliage 6.7, bark 16.0). This agrees with AZ.3: Rick props are clean, with texture on natural surfaces only. It supports the clean pass and capped wood detail.
- Agreement with our 265-patch targets is LOW on absolute L/C. Wood: ours 56/34; T106 desk 49/25, cart/sign 74/26, barrel 76/60. hf is not comparable: patch size and resolution differ, and our markers picked planks with seams. So the class L/C targets stay GUIDANCE-level defaults [uncertain, <75 % two-measurer agreement]. Our measured car paint L58 C32 vs T106 lit 59/68 (#25 n=3) and #35 held-out C 32-88 means cars keep their own vivid colour (already the rule).
- T107 (PC asset inventory) BLOCKED: the Codex poller only authorises reads under D:\AI\mvp-bridge and D:\AI\rick-reference. Needs the poller's read scope widened to D:\AI\fab, megascans, polyhaven (read-only) by the bridge owner thread/owner.

## AZ.5 (Dec 15 2026 ~01:15Z, asset library + sets): HERO-PROP BLIND TEST LOST -> in-set "deep" variant
- Sets thread, day harbour, 15 near props swapped to alib v2 (8a77589a). 3 Opus readers were primed with 8 Rick frames and saw BOTH orders. All 3 picked the RAW scans as Rick, in both orders. Raw read as "darker warm-brown crates, saturated red barrel/jerrycan = the channel's bold colour". Library read as "washed out: pale tan/olive crates, pinkish jerrycan, dull yellow-olive barrel".
- CAUSE: the targets are Rick's on-screen L, and we calibrated in a neutral studio. That lifted dark scans 2-3x (Lgain), and the set grade, already tuned to Rick, lifted them again. LESSON: a target measured on final frames must be matched IN THE FINAL PIPELINE (set lighting + grade), never in an isolated studio. Second fault: Barrel_01 (red oil drum) was seeded as raw wood, so the wood hue pull turned it ochre. Seed classes must be checked on the raw render before calibrating.
- FIX (mvp-media ajqd7l c33e92a4): variant rick_deep is the place() default (ALIB_VARIANT). It never lightens (Lgain<=1), sets chroma = raw x1.15-1.6, pulls hue on wood/trunk/foliage only, and keeps the clean pass. 'rick' (studio) stays available. Re-test of the same shot asked of the sets thread.
- Codex T108 (car paint): Rick red bodies L45-59, C79-101; whites L94-99; glossy, with broad simple reflections. Principled table in asset-lib/cars/rick_car_materials.json (0ff5b0bb), for the PC Fab car job.

### AV.12 (2026-12-15T01:10Z, sets thread) Reader protocol fixed; sets want MORE light, chroma and deep prop colour (FINDINGS S204-S220)
- Gap: set blind tallies since ~S100 used a placeholder test character (char_a.png); primed readers caught it 6/6. Single-frame readers call everything imitation; pair and preference readers have strong side bias (up to 11/12 one side).
- Fix (protocol v3): real cast card in set tests (CHARPNG=sets-kit/char_postman_hi.png, cut from pilot S11), PRIMED Opus readers (realsheet = 8 Rick frames shown first, captions not evidence), and for knob tests ours-vs-ours PREFERENCE readers that see BOTH orders (count consistent answers only).
- Results under v3 (yzrarr 5c847c76..903d9538): day/night street 2/3, print shop 2/2; remaining catches name the rvk7f character card (thin soft outline) - v9 inkshadow card pending. Baked: interiors +0.5 stop (luma 80-86 -> 98-104; Rick interiors 78-137, #34/#35 115-124) 4/4; day street SAT 1.15 (HSV sat 60 -> 83; Rick 68-129) 3/3; living room plain plank ceiling 3-1; FLOATMESS harbours; asset-lib rick_deep props on the day harbour 3/3 (studio-lifted v1/v2 had LOST 0/3: washed out). Living room SAT kept (3/3 MORESAT). setlook QUIETBG/MATTE, 2400 K key, close framing with a 507 px card: no gain.
- Rule (guidance): when a set grade choice is open, err toward Rick's brighter, higher-chroma end; never lift prop lightness above the raw scan.

## AU.25 (Dec 15 2026 01:50Z, faces thread): Codex T110 patterns, T113 (v8 vs new Rick #34/#35) faces/skin/proportions
- T110: costumes16/fabric/pattern16.py (ygfz4h 44ca4431): plaid, quilt, dots, denim, fleck, ribs, stripes_h/v + dashed stitch, costume-colour-only mask, Lab L offsets; runs, tested on bean v3 cards (handoff/2026-12-14_hats/pattern16_on_pilot_cards.png). Not assigned to the approved pilot cast; for new characters per blueprint (Rick ~13/32 bodies patterned).
- T113 sec.4 (58 %): Rick faces take scene light colour (ivory day, lavender/blue-grey shade/night, warm/cool split). skinpass SK_AUTO (d30ed9d9): lit side .30 toward strongest-lamp colour, shadow side .45 toward world colour, channels capped at 1. A/B pending (Reykjavik).
- T113 sec.6 (65 %): v8 overuses half-lidded eyes; Rick #34/#35 mix round eyes, closed lines, grid teeth, tooth grins, sweat, angled brows. Guide to the beat planner: half-lid <= 1 in 3 states per character per shot.
- T113 sec.8 (76 %): construction is a good match; widths per body class already Rick (round .90 vs slim .64); dark-set silhouette separation -> sets thread.

## AZ.6 (Dec 15 2026 ~01:45Z, asset library + sets): rick_deep WINS the hero-prop blind test 3/3
- Same day-harbour hero shot as AZ.5, with alib rick_deep (0ff5b0bb) and the build dir cleared. All 3 two-order Opus readers picked the LIBRARY over the raw scans, in both orders. Library read as "warm golden/olive crates, saturated crimson barrel, cleaner blue barrel, brighter red jerrycan, toy-like game-asset props like the NELLIE cart". Raw read as "weathered mauve-grey crates, scuffed jerrycan, muddier". The sets thread baked ALIB=1 into the harbour_day preset (yzrarr); the day street and night harbour are next.
- So: from 0/3 (studio lift) to 3/3 (deep: clean surfaces + kept/boosted chroma + no lightening). In-set grade knobs that moved readers all went toward MORE: brighter, more saturated, deeper prop colour.
- Class audit on raw renders (both batches) fixed 8 more seeds (TV/clock plastic, watering can bare metal, black sofa leather, white horse statue stone, cement bag paper, scatter sets dropped). Neutral whites keep their lightness (Rick whites L95-99). 126 assets, 116 ok / 10 near, mvp-media ajqd7l 5ce05c64.

### AX.43 (motion thread, Dec 15 ~02:00Z): Codex T113 (v8 vs Rick #34/#35) sec.2 poses 48 % + sec.7 prop contact 68 % (7vfm7p 9fddc55, 7e4bd9b)
- posebeat.py NEW: standing, non-walking characters hold an alternating torso roll per beat: 3-6 deg conversational, 7-13 deg on point/push/pull ACTS, with a 5 f ease.
  - It is additive on top of existing lean keys, so gestphrase and reactpass accents stack on it.
  - Gate rule (T113): no 3 beats in a row with roll < 3 deg.
- reactpass: ACTS read spans are SHARED. The nearest other character turns 3/4 toward the reader (Rick #35 f_005, two people around one paper). Seated characters do not lean.
- S10: Rick's paper is held in both hands by a reader, not presented over the face. Reykjavik was asked to add S10_printer read to ACTS.
- armclear.py NEW (probe + fix, audit #7): arm samples behind or inside a set mesh are brought toward the lens. The day pilot has 0 real hits. LESSON: set props named S##_<prop> are not characters; volumes (fog) must be ignored.
- Owned elsewhere:
  - Legs: knee bend 0.02-0.30 D and foot spacing 0.30-0.75 D need leg-card variants (faces thread).
  - Head roll ±4-8 deg per beat belongs to headpass (faces thread).
  - Paper size 0.72-0.82 head widths and crate variety are props/sets.

## AU.26 (Dec 15 2026 02:20Z, faces thread): head roll per beat, leg stance cards (motion thread asks)
- Gap: Codex T113 sec.2 scored our poses 48 %. Our heads only rode the torso roll plus a 1.2 deg drift, and the legs had one stance.
- Fix 1: headpass headroll() (ygfz4h 6491bab3). Total head roll is 4-8 deg per beat and 8-15 deg on ACTS read spans. It reads the _lean y and keys the rest on hp, 2 f lag, 5 f ease, still segments only. Synthetic test: totals came out 5-9 deg, alternating per beat, with drift kept on top. The drift modifiers are muted while sampling (LESSON: fcurve.evaluate includes modifiers, so sampling before keying would bake the drift in twice).
- Fix 2: legs16.py (e6a51077) writes 56 cards, <kind>_blegsW1/W2/K1/K2, for the motion thread to swap per beat.
- Open: both are INFERRED. Check head roll and stance on v10 stills against Rick #34/#35. Read "down" is modelled as roll only, because a card head cannot pitch.

## AU.27 (Dec 15 2026 03:00Z, faces thread): the outline IS asymmetric (reverses AU.24); T115 held-out results
- Evidence on Rick's newest shorts, held out from all earlier tuning:
  - Codex T115: lit .0217 HW, shadow .0575 HW, n=52.
  - Faces-thread pixel probes (dark run < luma 90 on head rows/columns): #34 f_031 lit/left .031, shadow/right .075 HW (top .036, bottom .07); #35 f_015 man ~.027 vs ~.05; #35 f_023 thick on the LEFT (~.08) under a right-hand window, thin right .021.
  - So the heavy line sits on the shadow side, about 2-2.5x the lit side, and the side changes per shot.
  - AG T096 ("uniform", 15 frames, older videos) is overruled for the newest style (owner rule: newest style is the target).
- Fix: inkshadow v4.1 back ON for v10. Use it INSTEAD of the uniform inkhead, never both.
  - The side per shot comes from lightside.py (ygfz4h 954e2048): the screen side of the strongest lamp. inkshadow now keys it itself (INKSH_AUTO=1 default when scene['shots'] exists).
  - skinpass SIDES should use the same signs, so shade and heavy ink agree.
- T115 other results:
  - Limbs .054 HW: keep .05 (AG .04 rejected).
  - Mitten median .123 HW: mitt16 .86 gives ~.12, OK.
  - Feet .213: OK.
  - Widest row .678: OK.
  - Eye core darkest-decile luma 19 (ours ~9, inside range): keep.
  - Brows .038 median (.030-.059) vs ours .018-.035: thicker brows need an owner yes (sheet next).
  - Torso H/W median 1.21 with real variety: slender 1.5-1.7 at .56-.64 W, regular 1.25-1.45 at .68-.76, round .98-1.15 at .84-.94. Check bean v3 per class against these.
  - Hats: per-type presets, soft gradient + edge highlight, no generic white gloss dot.

## AU.28 (Dec 15 2026, faces thread): brows thickened, OWNER APPROVED (tap 01:49Z)
- Gap: our brows were .018-.035 HW. Rick's newest shorts measure a median .038 (range .030-.059, n=25, Codex T115).
- Fix: eyek16 with brows ON by default (BROWT .040 HW). All face2cards + look16 were rewritten (ygfz4h 009efe75; 11,670 brows; eyes unchanged). The sheet is handoff/2026-12-14_hats/brows_now_vs_thicker_vs_rick.png.
- Open: Rick's angry brows reach .055. The fishwife brows touching her hair is a pre-existing issue that the brows did not cause.
- AU.28 add (torso builds vs T115): our bean v3 card torsos already sit inside Rick's three builds. Slender (fishwife .66/1.51, boyF .59/1.68) vs Rick 1.5-1.7; regular (.70/1.41 card, a bit less on screen because the head covers the top) vs Rick 1.25-1.45; round (.92/1.07) vs Rick .98-1.15. No shape change. Casting gap: Rick's #34/#35 have ~43 % stocky (20/47), ours 3/14 (21 %). Future casts should give round builds to about 2 in 5 characters [INFERRED from two videos].

## AX.44 (Dec 15 2026, motion thread): walk and body motion rebuilt from Rick traces (owner v8 review: walk "horrible", body not Rick; Dec 15 02:40Z: no fixed patterns, natural variation)
- WALK (swarm traces #12, #24, #22, #04/#10, census; WALK_SPEC.md): v8 had straight stick legs in a front-facing V stride, 5.5 f steps, surging speed and a small bob. Rick: thin bowed ink legs about 1.0-1.2 HW at full stride (the hip drops), foot bars, far leg grey, step ~10 f (6-16), stride ~1.15 HW, constant speed with locked feet, bob a fast drop after contact then a slow rise, body 3/4 toward travel.
- Fix: NEW walkrig.py (mvp-media 7vfm7p 51837fb7, 1f430191). Drawn NURBS legs + foot bars, locked stance feet, Rick #07 swing table, cadence from speed (PMAX 16), sawtooth bob, body 3/4 over the whole walk (root['walkspans'] read by turnpass). Clips handoff/2026-12-15_walk/walk_sbs.mp4 and walk_round2_S11.mp4.
- VARIATION (owner rule, Dec 15): no movement replays one cycle. Each walk gets a profile from a per-character+span seed, build (wide body, kids), MOOD env (hurry/tired/sneaky/proud/happy/sad) and per-step jitter (landing, lift, bob). PROFILE env overrides. Ranges are INFERRED until the capture thread's measured Rick distributions arrive.
- BODY (BODY_SPEC.md, 16 Rick passages, MEASURED): Rick changes pose 1.53/s in 2-6 f front-loaded snaps followed by EXACT holds (body held 48-80 % in static shots, no breathing loop), with head, torso and arm on the same frame. Ours was 0.77/s with 9-41 f eased moves and 0-11 % held frames.
- Fix: NEW snaphold.py (last motion pass) re-times all arm targets + torso roll into snap-and-hold (cubic-out, 2-6 f sampled per move); gestphrase SNAP (RATE 1.5, MINGAP 11, holds to the next stroke, no pulse); posebeat rolls on the gesture-stroke frames; idlefloor BODYIDLE=0 (no body sway or hand circles; strips old ones). Rule 461's always-moving floor is RETIRED for bodies by rule 604 (it matched Rick's camera, not his bodies). Probe S04-S08: held 55 % (S04 customs 0 -> 72 %, sailor 11 -> 83 %).
- Open: leg length vs HW definition (faces thread), capture thread distributions, walker-follow camera (camera thread), clipgate on the snap test.

## AZ.7 (Dec 15 2026 ~03:15Z, asset library + sets): near props + coloured seats win in the living room
- Living room (sets yzrarr 260a9892): batch 3 GreenChair_01 + chess_set + antique_ceramic_vase_01 placed 1-3 m from camera beat the room without them 8/8 (two-order reads). Baked as LRNEAR=1. rick_deep vs raw on those small props: 1-3, null. The library variant only matters for LARGE hero props.
- RICK SEATS ARE COLOURED, NEVER GREY: the grey ArmChair_01 recoloured to Rick upholstery colours (teal-green/tan/red-brown seats in #21/#23 patch notes, crimson rugs in #25), plus a golden 'rick' wicker basket, beat grey raw 12/12. Each colour won 4/4; readers ranked crimson > teal > tan. Baked into the living-room preset (yzrarr 0a0c9524; alibhook ALIBONLY / ALIBVAR_<id>).
- Tool: stylise variant rick_recolor_<crimson|teal|tan|green|mustard|royal|burgundy> works on any asset. It does an Otsu tone split, recolours the majority group (upholstery/paint) with a flat L (variation x0.4) and keeps the frame (mvp-media ajqd7l f97ff269). Next: print shop + street furniture recolours (sets thread A/B).

## AY.20 (Dec 15 2026 ~03:05Z, camera thread): Rick's 4-5x push-ins are DIVES; character size floor; pair framing -> camrick v16 + framecheck v2
- Codex T112 (MEASURED, T091 estimator): #34/#35 vs #21-25 = fast transitions 24.6 vs 11.8 %, mix stable, moves 10.0 vs 9.3 per 10 s, push p90 +298 vs +93 % (driven by #34), whips 0.3 per 10 s (vs 0). Looking at the frames: the 4-5x pushes are DIVES from a wide view into ONE thing on the narrated noun ("underground" trench -> bunker, tree -> bullet hole in the "wood", car -> phone on the "wheel"), 20-37 f.
- Codex T113 s5 (INFERRED): head-width presets establishing .05-.15, in environment .16-.28, action .27-.40, dialogue .32-.48, reaction close-up .45-.60, exceptional .60-.72 W. v8 S06 punch hit .82 W. Reykjavik swarm audit: our median head ~.13 W vs Rick ~.22 (gap AE heads .22 confirmed).
- camrick v16 (alpiq3 9217fc2, sha 68fc4eea): DIVE (late mid-shot, onto the lead face, ends .55 W over 28 f; only the dive face must stay in frame), close-up cap HMAX .66 W (bean head HEADW .35 m, calibrated on a preview), SIZE floor (median lead head -> .22 W; re-aim on the 2 most prominent heads; extras may crop; S04 .12 -> .22, S09 .13 -> .22; S06/S11 held at .16-.17 by guards), CENTER on by default using framecheck's pair; when the nearest two heads are > .5 W apart it is a lead + far figure and the lead goes to Rick's pair slot .35/.65.
- framecheck v2 (sha 887b6c63): spread > .5 W = not a two-shot (FRAME_LEAD warn only). All 8 pilot shots pass after camkick -> camrick.
- Wipes in v8 = J* join objects (scene build join step), not a camera pass; Reykjavik told. S12 dad leaves frame f845-875 on the BASE path (shot design).
- Open: keep-the-speaker fix for S12; DIVE onto a hero PROP on its noun (needs word timing); fast share (ours 23/13 vs #34/#35 34/24 A/B).

## AV.14 (Dec 15 ~03:05Z, sets thread S231-S236) audit items: quay, interiors, street, print shop foreground
- Hex quay with thick dark joints (game-asset tell) -> harbourlift HLQUAY=flags stone slabs: 16/16 reads.
- Dim print office -> rickfinish_post MODE=interior EXPOADJ +.3 FINVIG .25 (luma 68-86 -> 83-107): 8/8.
- Grey seats/walls -> recolour: preset ArmChair_01 crimson + 'rick' basket 12/12 (alibhook ALIBONLY/ALIBVAR_<id>); pilot street wall terracotta via HLRECOL + HLSATSETS=WD 4/4. A cream sofa -> teal was 4-4 null: recolour only GREY items.
- Bare print-shop floor S09 -> fgdress slatted crate + paper reams 4/4 (SETS=WG default; v10 vendors 96df6e91).
- Open: galleon/ocean photoreal (T135 pending), S11 empty road (no clear corner: boy + mailboxes), hazy street backdrop.
- Test-hygiene lesson: rvk7f blends still carry the old compositor ink-ring halo (off since v8); readers flag it as the top character tell: use v8+ blends for character-level judgments.
- AU.27 CONFIRMED by Codex T131 (independent second measurer, Dec 15 03:06Z): #34+#35 17 heads, thin .0252 / thick .0625 HW, ratio 2.5x, heavy edge on the shadow side in 13/13 classifiable heads. Older #06/#17/#22/#24 (9 heads): .0196 / .0583, shadow side 8/9. So the asymmetric outline holds for old and new videos; AG T096 "uniform" is retired. v10 inkshadow v4.1 + lightside auto side stands. The AG T141 third read is pending.

## AY.21 (Dec 15 2026 ~03:30Z, camera thread): keep the speaker in frame -> camrick v16.1
- Reykjavik audit: S12 camera loses the characters (render f656-700 = blend f845-875): dad (the reader) drifted to x 1.0 on the BASE path. Reykjavik's call: keep dad + grandma, others may leave.
- camrick v16.1 (alpiq3 93d23fb, sha 71674a53): KEEP (env KEEP='S:a+b', default S12:dad+grandma) eases the aim to the kept heads' midpoint over each exit window (+-10 f) and backs the camera off so their spread fits ~.62 W; others may crop; pull reveals exempt in their first 60 %. Without KEEP, the most prominent head is kept where the base showed it. S12 now dad ~.81 / grandma ~.22 W through f845-875. framecheck passes all 8 pilot shots.
- LESSON: guards keyed on "no new faults vs base" never fix a fault the base already has; story-critical heads need an explicit keep list from the builder.

## AU.29 (Dec 15 2026 03:35Z, faces thread): outline width in head widths per shot; costume details already match
- Outline: three measurers agree. Codex T131: .025/.0625 HW, heavy = shadow side 13/13. Antigravity T141: 10/12 frames heavy on the shadow side, thick ~.04 HW. Faces probes: .03/.075.
- Gap found: nofs passed inkshadow a fixed 10 px at every shot size, and its old -inkside keys could put the heavy line opposite the skin shade.
- Fix (ygfz4h 4de08bc0): inkshadow keys the widths per shot from the median on-screen head width (lightside.head_px): thin .031, thick .070 → rendered .024/.064 HW on a synthetic test (the matte threshold and the 2 px soften eat ~20 %). INKSH_AUTO=1 makes the lightside sides override caller keys.
- Costume detail sizes (Antigravity T142, 12 frames #34/#35): buttons .057 HW (gent card ~24/420 = .057 ✓), seam/pocket line .375 of the outer outline (ours ~.3 ✓), outer body outline .03-.04 HW (ours ~.033 ✓). No change.
- Lesson: when a pass takes px from its caller, check what the caller passes (nofs px=10 and -inkside keys silently overrode the auto defaults).

## BA.1 (Dec 15 2026 ~03:35Z, music/sound thread "Match Rick's music and sound"): owner "music overlay is horrible" -> CC0 library cue bed + action SFX, recipe v1
- MEASURED (demucs htdemucs stems, 26 Rick videos incl. #34/#35; Codex T121 second measurer on 35 videos, T122 SFX table, T127 loudness): loudness already matched (-14.1 LUFS, TP -2.1). The gap was the music itself: Rick minor in 97 % of windows (Codex Krumhansl, 102/105), ours major (G/F synth celesta + sleigh bells, music_rvk3). Rick bed is stereo (side -48.7 dBFS during VO), ours near mono (-59). VO over bed: Rick median 21 dB (demucs) / bed -18.5 dB (Codex), ours 22 / -22 -> bed 2-3 dB up. Rick bed centroid median 553 Hz (#34 387), <250 Hz share .58, >4 kHz .019.
- SFX (T122, INFERRED 80 %): sound on the visible action at median 0 f (19/25 within +-1 f); classes thud/impact 32-42 %, click/pop 38 %, real foley 13-21 %, whoosh 7-9 %, no boing/slide whistle, no stinger found; only ~1 in 20 on a plain cut. 8-21 SFX per minute.
- FIX v1: handoff/2026-12-15_music/ (RECIPE.md, tools/rickmix.py, mixes/mix_A.wav recommended): 5 minor CC0 FreePD cues (instant swaps on narration time cuts, rule 622), M/S width .45, VO over bed ~20 dB, 13 action SFX at 0 f, 8 dB under VO peak, none on plain cuts, -14 LUFS. Probes on mix A: VO over bed 20.0, side -44.9, peak -2.5. Sent to Reykjavik for v9/v10.
- LESSON: synthesized beds read as cheap next to Rick's produced library music; use real-instrument CC0 library cues in minor keys. CLAP similarity (larger_clap_music in current transformers) returned ~0.998 for everything incl. noise: weights broken, don't trust it.
- OPEN: Antigravity by-ear T123/T124 queued; licence caveats in LICENCES_used.json (Cartoon Pizzicato also CC-BY on incompetech; B's Townsville/Urban Confused weaker evidence).
- AU.29 add (hats): Rick's bowler/peaked-cap highlight is a thin crescent along the lit upper crown edge (#03 t16.6; T115 sec.5 "narrow highlight along an edge, not a circular gloss dot"). A sharp coat layer gives exactly the round dot, so it is rejected (rig A/B). HATSTREAK (ygfz4h d3561d2f) is a shader band on the camera-space normal, outer half of the ring, side per shot from lightside, bowler + postcap only (owner-approved top hat stays matte). Built blends: hat3d_rick.py -- X.blend STREAK. Sheet handoff/2026-12-14_hats/hatstreak_F_L2_vs_rick03.png. LESSON: Blender camera-space normals face the camera at z = -1.

### AT.8 (Dec 15 03:35Z, Reykjavik thread): owner v8 review ("walk horrible, music horrible, body not Rick") -> v9 interim, v10 chain
- v9 (chain_rvk7m, rendering): gate PASS after FACERELINK repack fix (nofs 3d8154c4: packed cards must be repacked even if the path is unchanged) and proprevert (sets propclear had moved N_candles -> FLOAT S12 f831; sets fixed faed9935). v9 changes skin (.88/.22), eyes/brows, print shop +0.5 stop, story props; it does NOT change walk/body/music.
- LESSON (sidecars): a running chain's .bat must not change, but its .py passes can read sidecar files next to the blends (sk_e.txt, sk_g.txt, facerelink.txt, inkshadow_off.txt, expoadd.txt, framecheck_warn.txt). v10 renames the v9 sidecars to .v9 so it runs on defaults.
- Swarm measures (handoff/2026-12-15_swarm): Rick step ~10 f vs ours 5.5, swing knee 60-100 deg, foot spread 1.15-1.2 HW (ours 1.7), head bob ~.25 HW (ours .05-.08); pose changes 1.53/s (ours .77), holds ~11 f, head+torso same frame 57-87 % (ours 0-33 %); no captions (top audit fault), saturation .24-.30 vs .51-.63, heads 13 % vs 22 % of width, J* wipe transitions, major-key bed.
- v10 = chain_rvk7n.bat (5kt6vs 3125457b, waits 'rvk7m done'): motion 7vfm7p 137ae1ae+f1f112fc (walkrig after camrick v16.1, turnpass, gestphrase, posebeat, seatbeat, snaphold), camera alpiq3 93d23fb (v16.1 KEEP, framecheck blocking), sets yzrarr (rickfinish, harbourlift, storyprop, fgdress 96df6e91 day+interior, propclear), faces ygfz4h 4de08bc0 (lightside/skinpass skip char-excluded lamps; inkshadow ON with INKSH_AUTO=1 + head-sized px), nojoins (J* wipes hidden), skinside, clipgate_t097 (warn).
- LESSON (4.2): keyframe_points.insert can return None in many passes (walkrig, posebeat, gestphrase, turnpass, reactpass, propkeep); every key insert goes through a _kins helper that adds the key by hand. Smoke-test every new pass on a real pilot blend before a PC launch.
- LESSON (seatbeat): test seated passes on a blend that has had sitfix + seatlegs (nf_ea had neither: family stood in front of the sofa); on the v6 full-pass night blend beats stay on the cushion.
- Captions (rule 567) now burned in at assembly: render-test/rvk7/captions567.py (Poppins Bold, <=3 words/14 chars per card, 1 f early). Music: mix_A (music thread recipe v1, minor CC0 cues) replaces mix_v8 for v9 assembly.

## AZ.8 (Dec 15 2026 ~04:10Z, asset library): gloss probe + print-shop/street hero props
- Gloss: Rick lit prop patches have almost no specular pixels (share of patches > 1 %: painted wood 0/29, leather 0/7, plastic 1/6, car paint 4/38). Our library's higher "spec" share is texture contrast, not gloss: a NOSPEC look-dev re-render (Specular/Coat/Metallic 0) of 20 assets left it unchanged. RESULT: no warm-gloss pass; open item closed. Probe flags in tools/lookdev.py (NOSPEC=1, ROUGH=x).
- New own-built heroes (INFERRED designs, Rick shows no print shop): type_case, paper_reams, ink_tins (print shop S09/S10), post_box, newspaper_stand, city_bicycle (street/postman S11). All in Rick band; mvp-media ajqd7l d6794ab9, 165 assets (144 ok). Sets thread asked for a preference A/B.
- Fixes: own-built status now uses the effective target (stale near_note bug); place_class defaults to rick_deep (studio tone variants opt-in, harbour blind lesson). Cars patch 2 (fab_coupe done; fab_aligned body only, wheels lost in export, do not place) 985c0709.

## AY.22 (Dec 15 2026 ~06:35Z, camera thread): Codex T146 confirms framing targets; PAUSED checkpoint
- Codex T146 (MEASURED, 7 videos #21-25 + #34/#35, 440 samples, manual face annotation): lead head width p10/p50/p90 .100/.222/.378 W (confirms SIZE target .22); two biggest heads p50 x .267/.656, midpoint .483, spacing p50 .333 W; spacing > .50 W in 16 % of two-head frames (the lead + far figure case). Codex suggests an ordinary two-shot at midpoint .48, spacing .34 (~.31/.65). camrick v16 CENTER (.48) and lead slots (.35/.65) are consistent.
- Codex T145 dive census landed (not yet folded in). Antigravity T143/T144 BLOCKED by the PC poller (agy wrote no result file in 3 attempts).
- PAUSED on owner word Dec 15 06:31Z. v10 chain_rvk7n carries camrick v16.1 (alpiq3 93d23fb).

## AU.30 (Dec 15 2026 ~21:30Z, faces thread): face/costume drift check for AI-generated clips (video-generator pivot)
- Pivot (owner Dec 15): Blender keyframe stills -> start/end-frame AI clips (Wan 2.2 / LTX on the PC). Faces, costumes and bodies now live in the KEYFRAMES; the risk moves to the generator drifting them between keys (colour shift, smeared outline, eyes/brows lost, faces morphing, characters merging).
- facedrift.py (ygfz4h b0c92b9a, gap-audit/kit/face2/drift/): per character, head tracked by multi-scale template match of the nearer keyframe head; metrics PAL (6-colour Lab palette distance, FAIL > 10 dE), EYES (dark feature blobs in the eye band, FAIL if count changes by >= 2 or drops to 0), INK (rim gradient / contrast vs keyframe, FAIL < .35x, WARN < .7x median), SSIM head (FAIL < .45), MERGE; a metric failing on > 15 % of frames (EYES > 20 %) fails the clip. Exit 0/2, facedrift.json + worst-frame sheet.
- kf_export.py: blender -b X.blend -P kf_export.py -- SHOT F0 F1 chars.json [W H] writes the head/body pixel boxes at both keys (chars = <SHOT>_<name> with _hp).
- Calibration (v8 S04 guard, camera push 1.5 s, full size and 544x960): clean PASS, sigma 2.5 soften PASS, hue +80 deg FAIL PAL (15.5), sigma 9 blur FAIL INK/EYES, eyes+brows erased FAIL EYES. LESSON: a dark-ring ink metric is meaningless on dark backgrounds (v8 heads over the dark ship hull); measure rim crispness instead. LESSON: linear box lerp loses characters under camera moves; track from the previous frame.
- Not yet tuned on REAL generator drift: limits to be re-set on the first Wan/LTX clips (Reykjavik pipeline thread).

## BA.2 (Dec 15 2026 ~20:55Z, music/sound thread, after owner resume + generator pivot): mix v2 + SFX sync for generated clips
- Antigravity T123 BY EAR (10 Rick videos): produced library score in two modes (quirky pizzicato/upright-bass/marimba dramedy ~110-125 BPM; cello-drone/staccato-string doc suspense ~90-120); 2-3 cue shifts on narrative turns, 0.3-1 s crossfades into "You see..." explanations, 0.5-1.5 s drop-out right before a punchline, vocal pocket (no 1-4 kHz lead), gentle ducking under speech. Our v8 judged a "bright corporate app-ad loop".
- MEASURED (same demucs pipeline as Rick): BA.1 mix A read VO over bed 23.8 (too quiet, swing 20) -> mix v2 (handoff/2026-12-15_music RECIPE v2, tools/rickmix2.py: per-cue level on speech frames, 3 dB ducking, -3 dB @2.5 kHz pocket, -4 dB @110 Hz, width .6, punchline drop-out 13.9-15.74 s) reads VO over bed 20.4 (Rick median 20.95), bass .65 (Rick .58, p90 .76), >4k .013 (.019), swing 7.7 (8.35).
- Generator hook: tools/sfxsync.py (EDL of clips: t0, speed-up, in-clip action times/kinds -> SFX on the action frame, 0 f; optional auto pops). Cue times follow the script, so clip rerolls don't move them.
- Bridge: T178 codex re-measure (T121 method on v2), T179 codex code review + motion-based contact detector for generated video, T180 antigravity by-ear judge of v2. T124 reruns first on resume.

## AX.45 (Dec 15 2026, motion thread): keyframe POSES for the AI-clip pipeline (owner pivot, Dec 15 2:34 PM CT)
- Gap: in the new pipeline (Blender keyframes ~1/s -> AI start/end-frame clips), the generator invents the in-betweens. A keyframe caught mid-move (smeared arm, half turn, passing-pose legs), one with a character hidden, or a clip pair that differs by several actions gives it a muddled target. The 1/s grid on our pilot hit snap transitions and S11 f690, where the camera sees only a wood plank.
- Fix: NEW keypose.py (mvp-media 7vfm7p b1210ea5). It picks keyframes within +-8 f of the 1/s grid on the quietest frame: no snaphold transition, no drawing swap +-2 f, walkers on wide stride, every character the shot shows in view and not blocked. It inserts a keyframe when a character snaps twice inside one clip, giving one beat per clip (Wan FLF takes first+last only). It writes kf_frames.json (for sets-kit keyframes.py KFFRAMES) and kf_pose.json (per character state, facing, arm pose names, props, lean, plus a plain-words motion line per pair as the prompt base).
- Test: S04 -> [185, 199, 219, 231, 243, 265, 277, 289, 310], S11 -> [697, 714, 732, 746, 776]. Files are in handoff/2026-12-15_gen/keypose/.
- Open: Rick key-pose vocabulary from capture data (Codex T173), and our keyframe poses vs Rick (Antigravity T174, bridge f2711a9).

## AZ.9 (Dec 15 2026 ~21:10Z, asset library): generator pivot = props for KEYFRAMES
- genfit (tools/genfit.py, catalog field `genfit`, INFERRED until calibrated on real LTX/Wan clips): solidity, thin parts (opening 4 % of height), part count, fine texture, colour separation -> 0-100. 178 assets: keyframe-safe >= 70 for most boxy/solid props; chairs, bikes, ladders, trees, candleholders, lamp posts "avoid near camera". Codex T163 reviews it + adds a min on-screen height rule; Antigravity T162 counts Rick held props and whether they morph.
- Own-built rick_galleon (AG T135: banded charcoal/terracotta/gold hull, cream matte sails, 5 thick stays per mast, no ratlines) + rick_rowboat for the sets thread; galleon genfit 63 (thin masts) -> mid/far ground or cropped.
- 8 bold held props with grip_* hand empties for the pilot test shots: letter_bundle (S11), catalogue_booklet / catalogue_open (S08/S12), printed_sheet (S10), held_book_open + book rows/stack (S06), folded_newspaper, hand_lantern, candelabra_bold. All in Rick band. mvp-media ajqd7l 19a71624.

## AY.23 (Dec 15 2026 ~21:20Z, camera thread): camera for the generator pivot (spec v1, kfplan, camclip, test sets)
- Owner resumed Dec 15 20:34Z with the video-generator pivot (Blender keyframes -> image-to-video clips -> speed-up). Camera role: keyframe framing + camera wording per clip; test whether the models hold the moves.
- Principle: with first/last (+LTX mid) frame guides the KEYFRAMES decide the move; camrick v16.1 plans the path, so every keyframe is Rick-framed (head .22 W, pair slots, dives, keep-speaker, no lens block). Spec: new-analysis-14-gap-audit/camera/GEN_CAMERA_SPEC_v1.md.
- Tools (alpiq3 a8787c9, render-test/rvk7/cam2/): kfplan.py (camrick segs -> one clip per move with start/end/mid keyframes + prompt phrase; pushes that add to >= 2.5x merged into one DIVE clip), camclip.py (generated clip vs cheap Blender reference: zoom +-25 %, pan/tilt +-.08 and same sign, timing corr >= .8, invented motion <= 15 %; tested PASS on a match, FAIL on the wrong move), keyframes.py.
- Test sets for the Reykjavik generator test (Wan 2.2 FLF, LTX-2.3, LTX-Video 0.9.8 at 544x960): handoff/2026-12-15_gen/camera/ (dive S06 333-350-366, crash S04, push S04, pull S07, pan S07, tilt S08 + MANIFEST.json + reference mp4s).
- Bridge: T170 codex (LTX multi-keyframe camera control, LoRAs, prompt wording), T171 codex (Rick clip seams / speed-up from T091/T112 vectors), T172 AG judge reserved until clips exist.
- PROVISIONAL: generate each move as ~25-33 frames if Rick speeds ~1.25-1.5x (awaits T171/T158). kfplan classifies tilt-follow as pan/push (pitch small); refine on the first results.

## AU.31 (Dec 15 2026 ~21:20Z, faces thread): hair = Rick flat, OWNER APPROVED (card tap 20:56Z)
- Rick #35 (AG T154, 7 heads): 0/7 shine/highlight band; uncapped hair flat colour with 2-5 thin darker strands (~1.0 % HW); capped heads show short temple patches with dot texture. Ours (depth16, round 3) had a light sheen stroke, 9 strands at 2.6 %, strong top-left gradient.
- depth16 HAIR16R=1 now DEFAULT (ygfz4h bbd03a69): no sheen stroke, 4 strands at 1.2 % of hair width, gradient 1.06 -> .94. All 8,680 face2cards + 31 look16 restaged by per-(kind, angle) hair diff, copied only where the approved card equals the regenerated old card (keeps approved brows .040 / black eye cores). Sheet handoff/2026-12-15_hair/hair_rick_vs_ours_now_vs_proposed.jpg.
- Left as is: teen's light orange streak is in the hair16 base trace (not depth16); capped-head dot texture not added (our hats are 3D, hair under them barely shows). Angry faces checked vs Rick #35 f_015: brows already steep (+30 deg class) and thick; Rick adds paired under-eye lines (n=1, no change).
- LESSON: card post-edits (brows, eye cores) live only in the card files; any regeneration must composite onto the approved files, never overwrite them.

## AX.46 (2026-12-15 ~21:25Z, motion thread, AI-clip pivot): posekey = Rick held poses at keyframes
- posekey.py (mvp-media 7vfm7p 035c9831, render-test/rvk7/): keys a held pose on every keyframe (+-2 f, constant): down, hand on hip, out at hip palm open, palm up, point, both arms up, forearm across the chest (Rick #23), clasped, chin. One arm changes per keyframe, seeded per character; walkers/sitters skipped; prop hands only to waist/chest. Front poses pushed .35 HW toward the lens so forearms cross IN FRONT of the torso like Rick.
- GAP FOUND: first pass (small offsets) was barely visible in stills; Rick's poses are big (hands to head height, elbows sharply bent, forearms over the body). Bolder table fixed it (S04 before/after: handoff/2026-12-15_gen/keypose/S04_posekey_before_after.jpg).
- Arm ink in stills reads thinner than Rick #23 -> ARMW 1.5 bevel at keyframes only [INFERRED by eye; to be measured].
- Run order: tail -> keypose -> posekey -> keypose KFFRAMES (pose names + motion lines) -> sets keyframes.py.
- Antigravity T147-T150 (props/turns/walks) feed motion prompt lines: one hand handles props (7/11), props lock to the hand, turns are 1 f swaps or 1-3 in-betweens with head+body same frame, head lowest +2 f after contact, no arm swing when holding something.

## BA.3 (Dec 15 2026 ~22:00Z, thread "Match Rick's music and sound"): SFX character + density
- MEASURED (same burst detector on demucs "other"+"drums" stems, 26 Rick videos vs our v2b mix): Rick SFX burst centroid median 642 Hz, >4 kHz share .010, attack .052 s. Our CC0 kit alone is brighter, but inside the v2b mix bursts read 611 Hz / .017, close to Rick. A -6 dB SFX hishelf overshoots (387 Hz). RULE (guidance): sfx_hishelf_db 0 to -2, no stronger.
- GAP (MEASURED): density. Rick 32.6 bursts/min median (p25 20.4, p75 46.5; #34 47.7, #35 14.0). Ours v2b ~12.6/min. Fix: generated-clip EDLs must list every on-screen contact, not only hero actions: face/prop pop-ins, hand-on-object, put-downs, footsteps on visible feet, paper handling, door/latch. Target 20-30 SFX/min, 0 f on the action, ~1 in 20 on plain cuts (T122). sfxsync.py --auto-pops fills pops it detects.
- Next check: rickmix2 to print SFX/min and WARN below 18/min.

## BA.4 (Dec 15 2026 ~22:00Z, thread "Match Rick's music and sound"): how often Rick's music changes
- MEASURED (single measurer, detector tools in handoff/2026-12-15_music/tools/cues.py + cuekey.py): checkerboard novelty on chroma+MFCC of the demucs music stem (6 s kernel, peaks >= 6 s apart), then a tonal-centre test (chroma 6 s before vs after, corr < .8 = different cue/key). Calibrated on our own v2 bed with known swaps: 4/4 found within ~0.5 s on the clean bed, 3/4 (+1 false) on the demucs stem.
- Rick (26 videos): 5.9 music changes/min median (IQR 4.7-6.9); 4.6 tonal swaps/min (IQR 2.7-6.2); newest #34/#35 ~7/min, i.e. the bed changes every ~8-10 s. Ours v2/v2b: 4.2/min. Antigravity T123 by-ear count of "2-3 shifts" is LOW against this (ears count big mode changes only); rule 622's 4-5 cues per video is also at the low end.
- GUIDANCE: 5-7 cue changes per minute, each on a narration beat (new sentence/idea: "You see...", year/time cuts, "But here's the thing", "Today"), 0.5 s crossfade into explanations, instant swap elsewhere; all within the video's genre mode (RECIPE GENRE STEP). Built as mix v3 (6 swaps in 57 s). Second measurer needed before this becomes a rule.

## AU.32 (Dec 15 2026 ~22:10Z, faces thread): first real AI clip (Wan 2.2 FLF, S06 dive) = face morph between keys
- facedrift on handoff/2026-12-15_gen/out/smoke_wan_dive.mp4 (544x960, 49 f @16): palette, outline and tracking through a 2.5x dive all PASS; FAIL = face matches neither key on 24 % of frames (f9-18): the keys had different expressions (closed -> round eyes) and Wan interpolated, flickering round/closed/open-mouth/half-lid.
- Rick swaps a face drawing ONCE, on one frame. RULE PROPOSAL: never let the generator interpolate an expression; both keys of a clip carry the same face card; a swap goes at a clip boundary or as an LTX guide frame at the swap frame (Wan FLF: split the clip). Sent to the pipeline thread.
- facedrift b8acd5c5: faces scored vs BOTH keys (a planned swap is not drift), new FLIP metric (>= 2 start/end swaps = flicker).

### AY.24 (Dec 15 2026 ~22:30Z, camera thread): first generated clip graded; keyframe end-frame framing fix
- Wan 2.2 FLF smoke clip (S06 dive 333->366, no mid frame, 544x960 49 f): end frame lands on keyframe 366 (face size and slot match, ~2 % left). Camera timing corr .96, no invented camera motion, measurer A PASS. Measurer B under-read total zoom (1.37x vs 1.92x): integrated dense flow drifts on morphing generated bodies. camclip v2 (alpiq3 b93ba9a) adds E = direct first->last ORB similarity fit (gen 1.24x / pan .31 vs ref 1.25x / .34); verdict PASS* when B fails only on magnitude and E + A pass. Reversed clip FAILs (negative control). Grade: PASS* (guidance, one clip).
- Not camera: at mid-clip Wan invents its own acting (arm out, mouth open vs keyframe 350 arm up + smile). Dives with an acting beat need the LTX mid guide or a Wan mid frame (INFERRED from 1 clip).
- framecheck skips shot ends (SKIPEND 6), but generator END frames sit there: the sets thread's S11 f777 still cut the walking postman at the right edge. kfframe.py + keyframes.py v2 (alpiq3 dcb3ca4, sha a6bc6ae1; KFFIX=1 default): per still, lead head outside .12-.88 W or touching an edge -> swing the TRACK_TO target (or key a free camera) so the lead lands in the .35/.65 slot, never pushing another visible head out; keys restored after each render. Synthetic test: postman .89 -> .65, grandma kept .75. day_cr20 keyframes need no fix (S11_v2 stills came from another camera path).

## AV.15 (Dec 15 ~22:20Z, sets thread S238-S244) generator keyframes: set-side faults found and fixed
- Found: keyframe stills rendered without the per-shot collection setup came out dark (S11 street: other shots' cast + shadow twins block the sun). Fixed in sets-kit/keyframes.py (yzrarr 311fa261+). Rule: every keyframe/still renderer does the stills7 CHR_/SHC_/LL_ setup.
- Found: scale-reveal set boards (1943 year board) are edge-on strips at clip start -> smear in AI clips. Fixed: KFPIN pins them open.
- Found: falling snow dots and long thin wires shimmer in generated clips. Fixed: genclean GCSNOW + thin-wire hide (snow added in post if Rick shows it).
- Open: own-built rick_galleon lost 8/8 to the scanned galleon (flat, untextured); needs surface detail (asset library told). Open: the S04 fx dust puff dots at f185 (motion/fx), the rvk7-era character ink ring (pipeline: leave for now).

### AY.25 (Dec 15 2026 ~22:45Z, camera thread): keyframe re-slot baked into the camera PATH
- Background plates are now rendered along each clip's camera path (owner zero-anomaly rule), so a still-only re-slot (keyframes.py KFFIX) breaks plate registration. cam2/kfpath.py (alpiq3 16108ef, sha 19515e83) bakes it into the path instead: it computes the kfframe yaw per keyframe on the untouched path, smoothsteps between keyframes (holding before the first and after the last), keys the TRACK_TO target (or a free camera) on every frame of the shot, and saves the blend. Order: camera passes -> kfpath -> keyframes.py + plates. Tested on day_cr20 with a forced band (777 postman .47 -> .35, others unchanged, reload OK).

### AY.26 (Dec 15 2026 ~23:15Z, camera thread): camera move applied in 2D on locked-camera composites (post2d.py)
- The pipeline decided on zero anomalies: the generator runs on a locked camera, characters are composited over a static Blender plate, and the camera move is applied afterwards. cam2/post2d.py (alpiq3 5bf0e03, sha ec194489) fits a per-frame similarity (start camera vs real path; ~300 ray-cast scene points + head centre/rim + roots) and reports need_overscan, need_res and parallax loss. Mode A warps the whole composite (it cannot mis-register characters vs plate). Mode B moves an RGBA character layer by the projected head over a plate sequence rendered along the real path.
- Tests on day_cr20 vs the Blender ref (camclip v3, which uses only real move components for timing and treats tiny-move extra motion as B noise when E+A agree): S07 pan A_OK PASS*; S04 push SOFT x1.33 + lens look, PASS (timing .996); S06 dive: A FAILS (background 1.4x vs face 3.7x), B frames it right but the layer is upscaled 3.7x and soft. Overscan needs: pull 2.2x, pan+tilt 1.41x, dive 1.37x, so 15 % covers only small moves.
- 2D cannot do dives, big pull reveals, orbits/arcs, lateral dollies past near foreground, or any move where the lead grows more than ~1.3x. Route: A for pans/tilts/rolls/pushes up to 1.3x; B for dives/pulls, with the character layer generated at the END (close) framing; B plates need a character shadow/contact pass. INFERRED from 3 test moves.

## BA.5 (Dec 15 2026 ~23:55Z, thread "Match Rick's music and sound"): Antigravity T180 verdict, BA.4 downgraded
- Antigravity T180 (BY EAR, 90%): v2b > v2 > v3 >> v8. v3 is "too busy": the 6.0 s change cuts the opening hook before it settles; Rick holds 15-30 s per cue (2-3 cues + 1 drop-out per 60 s).
- Reading: BA.4's detector counts section changes INSIDE produced library cues (new instrument layer, breakdown), not only cue swaps. So Rick's bed does change every 8-10 s, but mostly within a cue. BA.4 guidance is now [uncertain] (measurers disagree) until Codex T178 counts swaps and sections separately.
- Decision: v2b stays the DEFAULT bed; v3 retired. Better route to Rick's movement: pick cues that have internal sections, not more swaps.
- Other T180 fixes queued: drop-out on "A book?" (~12.9 s) or held to ~16.6 s; crisp final cadence on "Not bad for homework"; release 150-250 ms; -1.5..-2 dB at 1.5-3.5 kHz on clarinet cues; 2-3 more diegetic hits (book stack ~10.5 s, stamp/lock ~42 s, page ~53 s) = density gap BA.3.

## AV.16 (Dec 16 ~00:15Z, sets thread S246-S250) zero-anomaly plates: set faults found in locked-camera renders
- Found+fixed: floating other-shot hats (shared HATS70 collection), foot-shadow dots on characterless plates, camera-parented fill light and camera-tracking cards drifting under a frozen camera, CS_ planes returning through shared animation. All in sets-kit/keyframes.py + genclean.py (yzrarr e9520b3d).
- Evidence: AG T164 (Rick sets 0/15 artefacts, native 3D); Codex T165 kfcheck flags set change between locked keys. Gate: run kflockcheck on every lock dir before generation, and --vs-plate on generated frames.

### AY.27 (Dec 16 2026 ~01:15Z, camera thread): model camera bench S11 + lead-track reroll gate
- camclip on the S11 bench (v2 keyframes, unlocked camera, seed 1): Wan 2.2 FLF 4/4 PASS (timing .973-.999), LTX-Video 0.9.8 2B 4/4 PASS (timing .867-.918, slight mid-clip lag), LTX-2.3 1/1 PASS (1.00); 0 % extra camera motion for all. Reference = Blender preview along the v2 path (kfpath undone, postman .938 at 777). Table out/bench/camclip_wan22_S11.csv. Camera is NOT the differentiator between these models on gentle moves.
- Character continuity is: ltx098 746-777 sends the postman out left and back in from the right. cam2/leadtrack.py (alpiq3 e965f76, sha 31b0eeeb) = reroll gate (exit 2): the lead head is tracked against its Blender-projected path (raw = real camera, lock = frozen start camera for composites); FAIL on lost / jump >.3 W in <3 f / stray >.2 W / end >.12 W. ltx098 746-777 FAIL; Wan 4/4, ltx098 3/4 others and ltx23 PASS. Lock mode is untested until the first composite exists.

## BA.6 (Dec 16 2026 ~01:35Z, thread "Match Rick's music and sound"): full-length Reykjavik mix
- Delivered handoff/2026-12-15_music/full/: mix_full_v2b.wav (59.53 s = shot plan f0-1786, -14.0 LUFS), stems, timing_full.json, edl_full.json. v2b bed kept (BA.5). 30 SFX = 30.2/min across all 21 shots, every planned contact, frames INFERRED from rvk6_shotplan; re-time on renders.
- Tool changes: rickmix2 tail_s (mix can run past the VO end to the last frame), SFXDENSITY counts the whole timeline; sfxsync accepts a per-action "file" pin; tools/timing_export.py writes the frame-based timing JSON.


## BB.1 (Dec 16 2026 ~02:10Z, thread "Write the Rick-style video playbook"): BUILD ORDER v1 + cloud-only render
- Owner Dec 16 01:25Z: one method for every future video, identical Rick style with no drift, creative per video only inside Rick's rules; PC off after Dec 16. Coordinator decision (owner delegated): no separate playbook; BUILD_ORDER_v1.md in this folder (pointer under RESUME core findings) + appendices build-order/v1/01-08 from an 8-agent sweep of the repos (5kt6vs a4ef81c, alpiq3 e965f76, yzrarr a0f8bcd, ajqd7l 326862e, tkrtgf b033b0e, 7vfm7p, f0d9k3, ygfz4h).
- MEASURED (cloud bench, day blend S04/S11, Blender 4.2.23 CPU 4 cores): 1440x2560 blend settings 45.7-47.9 s/frame, 11.3 GB; 1080x1920 same look 24.5-27.5 s/frame busy, 12-16 s/frame simple; reduced bounces 19-23 s/frame but darker grainy contact shadows; EEVEE headless 163 s/frame at 1080 and OOM at 2K (not viable). PC ~6.5 s/frame. Interior/night blends unmeasured. Recipe: 1080 master, ~200-frame resumable chunks, mp4 per chunk only.
- GAPS found by the sweep (not yet fixed; BUILD ORDER section G): v10 chain covers S04-S12 only; chain archives faces bbe12c42 (older than approved flat hair bbd03a69); asm7 pilot-hardwired and drops audio; captions567 multi-word cards vs 567 (build thread fixed in 5kt6vs d5ba7a2f); camrick DIVE ends at the cut while Rick ends 0/21 dives within 3 f of a cut (T145); night exteriors got interior finish MODE (sets thread making a 4th night blend); no coded check for 306 or 327; walk bob refit, walk arms, foot slide open; 3/4 heads don't foreshorten; T180 music items open; rigcheck not in chain; full rebuild not reproducible from git -> cloud source pack must be exported before the PC goes off.
- Cross-checks queued on mvp-bridge (e749954): Codex T189 (motion/camera targets vs Rick 34/35), T190 (cloudrender review), Antigravity T191 (locked list vs Rick), T192 (1080 vs 2K by eye).

## AU.33 (Dec 16 2026 ~02:20Z, faces thread): full Reykjavik rest shots: 5 unbuilt kinds + restcards drop-in
- Owner Dec 16 01:26Z: full ~60 s video in Blender by Thursday (AI clips paused). Rest shots S02 S03 S15-S17 S19-S21 S23-S27 used 5 kinds never built in the Rick stack (girl, girlF, kidS, archivist, singerW) -> they would render Dec 6 faces + egg bodies. Built with the approved stack (2600 face2cards + 114 bean v3 body cards, ygfz4h 24c5fab6).
- restcards.py: relinks packed card images by file name (rvk7faces PACKS cards: overwriting folders on the PC does nothing) + bean16.kidpost on all kid-build instances not yet scaled. RC_KIDS=0 = hair-only relink, used live on the v10 render via the nofs sidecar (5kt6vs d62d429b).
- LESSON: an approved card change must reach BUILT blends by a relink pass; check every shot's kinds against the card dirs before a full build (inventory script: <SHOT>_<name> with _hp, kind from the _d_ card image name).
- Open: look cards for the new kinds (eyeline), back-of-head cards show hair only on top (pilot-approved style; Rick back views carry full hair: check).

## BA.7 (Dec 16 2026 ~02:35Z, thread "Match Rick's music and sound"): Codex T178 second measurer
- Codex T178 (T121 routines, 35 Rick refs, MAD-normalised distance; MEASURED): v2b closest (11-metric sum 18.20; v3 19.48; v2 20.10; v8 30.39). Biggest remaining v2b gaps: LRA 1.1 vs Rick 2.2 LU; exposed SFX peaks +2.3 dB; bed ~-1 to -3 dB too loud under speech; stereo side +3.3 dB too wide (our width fix overshot); quiet-gap bass share 48 % vs 38 %. High band matches (11.5 vs 11.4 %).
- BA.4 settled: Codex's independent detector gives Rick 7.2 combined changes/min, 3.7 tonal, 2.1 section-only, and says v2b/v3 already sit near Rick's change density; "additional mandatory swaps: none supported". So: no extra cue swaps; v2b's 4 swaps stand. Codex also showed a real cue swap can read as section-only by chroma (same key), so tonal counts undercount swaps.
- Applied as full mix v2c (bed -1, side x0.77, low -1.75, SFX -2, duck +1). Open: LRA +1 LU (VO dynamics), minor-key share (v2b cue 1 Fancy Family + Magic in the Garden read major: prefer minor cues next time).
- Detector conflict (open): Codex's gap-burst count says v2b already has MORE quiet-gap bursts than Rick (30.5 vs 21.6/min), while BA.3 (same demucs pipeline both sides) says fewer SFX bursts (13 vs 33/min). Different definitions (Codex counts all transients in narration gaps incl. music). Keep 30 SFX but 2 dB quieter; recheck on the render.


## BB.2 (Dec 16 2026 02:40Z, owner correction): render on the owner PC whenever it is ON (check remote_control_status/list_devices first), cloud fallback only when OFF, move remaining work to the PC if it comes on mid-run. BB.1 "cloud-only" wording superseded; BUILD_ORDER_v1 section D amended (sha cf21edd5).

### AY.28 (Dec 16 2026 ~03:20Z, camera thread): camera for the full video's REST shots + dive landing
- v10 camrick touched only the pilot shots (SHOTS from the blend name). Rest shots (S02 S03 S15-S17 S19-S21 S23-S27) on cloud rvk7h day: camrick v16.2 reshaped 9/13; S02/S15/S17/S26 were held by guards. FIX: falling() now skips J* join objects (hidden by nojoins), render-hidden objects and props out of view (S03 had followed J3a_4).
- DIVE landing: Codex T145 measured 0/21 Rick dives ending within 3 f of a cut (closest 14 f, typical 14-45 f), but camrick v16-v16.2 dives ran into the cut. divehold.py (alpiq3 5212c5e) shifts the dive 16 f earlier and holds the landed close-up (tested S06/S27, no pop). camrick v16.3 has DIVEHOLD built in (not yet exercised by a planner run).
- Framing drop-ins: pairfix.py (one constant yaw per off-centre two-shot, grid search, protects the two nearest heads): S15 .38 -> .43; S26 .54 edge; S02 .60 stays (every centring yaw drops a pair head) -> restage or accept as guidance. keepwin.py (eased back-off with clearance + LOS checks): S03 f140-156 bookseller .03 -> .22 W, shopkeeper kept to f155. joincheck.py (double push / jump cut / pop at each hard cut): checked joins OK.


## BB.3 (Dec 16 2026 ~03:45Z, playbook thread): Rick's method settled; BUILD_ORDER v2
- Antigravity T187 (MEASURED, #34/#35 native 30 fps, 12 strips): no AI. Face/expression = 1-frame card swaps held 2-16 f (talking mouths every 1-3 f, ~7-11/s; listener holds 9-16 f); turns = 1-frame facing swap (35 f270); body: comedic 1-frame snaps (34 f1051-1052) AND smooth rigged 30 fps arcs for reaches/strokes/lowers and walks; outlines/text pixel-stable; camera moves every frame through holds. Codex T188: route A (deterministic Blender, held poses + articulated transitions + explicit face swaps + separate camera); ~1.5-2.5 pose changes/s; no identical frames within holds because the camera moves (MEASURED 30/30 unique hashes per second). AI video RETIRED as a method.
- Codex T189 corrections: pan up to ~31 %, tilt ~21 %; push p90 has no per-video floor (#34 +301 %, #35 +58 %); push p50 +17-21 %; move p10/50/90 7/15/36 f; hold share ~27 %; whips 0-3/video; lead head .22 W is a MEDIAN (47 % of Rick heads smaller), not a floor; turn holds may be 3-8 f; walk bob per walker .04-.37 HW (no .45 refit); carry steps 14-16 f with bob up to .10-.15 HW; bob low -1..+3 f around the widest stride; shot-length medians 1.3-2.25 s on small samples.
- Antigravity T191: captions match Rick; Rick centres mouths on front views; characters take scene lighting/rims/cast shadows; Rick uses several locations per video (not one hub), foreground occluders, bloom/glints and 2D comic cues; large tools/weapons are held two-handed.
- Antigravity T192: cloud 1080 (setting B) = 2K at phone size (88 %), softer only under 2x crops; reduced-bounce C rejected. Codex T190: cloud driver P0 fixes (per-shot dirs + handles, frame validation, camera after frame_set, manifest-driven assembly); untested replacement saved at handoff/2026-12-16_playbook/cloudbench/cloudrender_v2_T190_UNTESTED.py.
- research/rick-style-spec/BUILD_ORDER_v2.md (sha 0757dccd) supersedes v1 (kept).

## AU.34 (Dec 16 2026 04:20Z, faces/costumes thread): floating kid heads + raised arms across faces; headseat gate (blocking)
- OWNER (02:18Z, 02:40Z, 03:22Z marked sheet): heads float off the bodies (S15 kids, arms starting in empty space under the head). Rick (#13 t52.8 SOLD girl, #06 t62.5, #24 t4): head rests on the bean top (chin tucked), arm roots just under the head ON the body, a raised arm goes up BESIDE the head.
- CAUSE: bean16.kidpost stretches only root-level cards; kid SPLIT cards (btop*/blegs* under _whole/_lean) kept the old BSY .82 plane (h/w 1.076) while the bean texture is 1.312, so the torso was squashed 22 % and the head/arm pivots floated. Pilot S11_boy has it in v10 (+.25 HW).
- headseat v1 (de8b3458) was a FALSE PASS: world-z at mid-shot only, missed leaning kids. LESSON: measure along the torso card's own up axis on every frame, never one frame.
- FIX ygfz4h 6b86c014 gap-audit/kit/face2/headseat.py (blocking, chain_rvk7r after :restmotion): (1) kid split cards stretched to texture aspect; (2) head + arm pivots seated on each character's WORST frame (target -.078 HW); (3) arm roots off the body moved onto the torso under the head; (4) FACE: the DRAWN raised arm (evaluated <inst>_n3 curve, hooks b3/b3b/h3 + bevel) inside the head disc (r .54 HW) above the mouth line (-.35 HW) -> hooks keyed sideways per frame until clear. LESSON: hook modifiers offset the drawn curve from the hook empties; gate the evaluated geometry (f808783a measured empties and passed a visible fault).
- Faithful cloud copy (v10 stack > restcards > restmotion > headseat FIX), 13 rest shots + S11: 0 fails every 2nd frame. Sheet handoff/2026-12-16_full/faces/s15_kids_fixed.jpg. Motion told: beatpose raised-arm targets >= .58 HW beside the head.
- AU.34a (Dec 16 05:40Z): final headseat ygfz4h 56393cfc: FACE fails only at a push >= .12 HW (chin grazes fixed, not blocking); a hand AT the face (hand card within 1.15 HW of the head centre, below +.15 HW: mouth touch, blowing into hands) is a gesture and is skipped. Faithful copy, 14 shots / 43 chars: 0 fails. Worst-frame sheet + Rick kid refs: handoff/2026-12-16_full/faces/rest_worstframes_headseat.jpg. Pilot (v10, rendered): S06_bookseller raised arm over the head edge f304-356 = re-render candidate; S04_sailor/S06_fishwife graze only.
- AU.34b (Dec 16 08:55Z): headseat a7387664: the arm-root fix reused the seating step's 'seen' action set, so for a seated character the ap move was logged but skipped (real nightx blend: S20_customs, S27_fisherman ARM fails after FIX). LESSON: a FIX log line is not proof; re-check the same blend after FIX (the chain does) and test FIX on the real pack blend, not only the faithful copy.
- AU.34c (Dec 16 09:40Z): headseat 1cb37ed5 vs the render gate on real packs. BOB S15/S17 kids .26-.33 = stale v10 headpass HEADFIT delta_location keys fighting the new restmotion lean (sawtooth); FIX now drops them and re-fits only heads over HP_FITMAX (real day pack: under cap). JUMP S06/S19/S10 = raised-arm push starting as a one-frame step -> smoothstep ease 5 f each side. GRIP S21 stamp / S10 journal = pushed hand left the prop -> no push within .12 m of a moving prop, ramps fade before grip frames. Hook keys saved in o['hs_orig'] and restored on re-run (pushes never stack). LESSON: a gate pass that edits keys must be run against the downstream gate (clipgate) too, and any pass that fits to motion must re-run when motion is replaced.
- AU.34d (Dec 16 10:35Z): headseat 34228681: FACE counts only when cam_<shot> sees the head centre (S10 f620-628 journal insert flagged an off-frame arm). LESSON: every visual gate checks camera visibility first.
- AU.34e (Dec 16 11:55Z): headseat a1cf4af0 on the real day_f2/interior_f2 packs: headseat 0 fails, day clipgate PASS, BOB S15/S17/S10 <= .014. Bugs found: refit measured through the pre-camrick camera (never fired) -> camera-free; restcards' early FIX stored hook keys later restored over restmotion -> restore only if keys unchanged (hs_post hash); saved frame changed what clipgate loads (hide_render at load) -> keep the frame; near a prop grip only elbows move (S21 stamp arm now beside the head). Left for motion: S10 journal GRIP/JUMP, S19 JUMP 1182, S21 stamp GRIP/JUMP (identical before FIX). LESSON: test a fix on the real pack with the downstream gate before sending; a faithful copy hid three of these.

## BC.1 (Dec 16 2026 ~14:30Z, thread "Find the biggest gaps to Rick's style"): Reykjavik cloud render scored vs Rick, ranked gaps
Scored 32 of 60 s (15 chunks) with rickcheck + blockprobe + set-pixel measures + blind judge + staging census (kit: handoff/2026-12-16_gaps/). Ranking (closeness /10): 1 SETS 3 (untextured primitives in every day shot; set-pixel edges .037 vs Rick .074 median, tile colour std 9.3 vs 15.5, MEASURED 63 Rick frames), 2 LIGHT/SKY 4 (flat gradient skies, p2 .06-.09 vs .13-.16), 3 STAGING 4 (task verb with prop 8 % vs Rick 69 %, low camera 8 vs 45 %, 3/4 8 vs 52 %, fg occluder 8 vs 40 %; eye-judged n=42/12), 4 SOUND 6 (bed range 5.5 dB vs 8-14.5; strong onsets 13.6 vs 6.5-8 /10 s), 5 FACES/BODIES 6, 6 CAPTIONS 6 (stroke 7.5 vs 3.8 px), camera/joins/VO in band. Blind which-is-Rick: 12/12 correct, tells STAGING 4 SETS 3 LIGHT 3 CAMERA 1 RENDER 1. Earlier guess "render grain" REJECTED: flat-region noise equals Rick's. Tests on real pack_7r S04: detailpass on ground/wood/metal + overlay on painted walls + camera-only puresky HDRI -> edge .045 -> .080 with identity colours kept (S04_sets_sky_A_vs_D.jpg). LESSONS: a world Volume Scatter (.003) blacks out sky + sun in these blends; detailpass name rules must not substring-match identity props (W_bar hit the striped barrier). Render fault: S02 kid torso over lower face passed headseat (sent to lead thread). Folded as BUILD_ORDER_v3.md (sha b2caf7ff) section H + gates in steps 5/6/8/9/11/12.


## BB.4 (Dec 16 2026 ~13:45Z, playbook thread): full-video cloud run lessons -> BUILD_ORDER_v4 section I
Source: lead thread "Get Rick-style video ready for Thursday" (5kt6vs render-test/rvk7) + this thread's own cloud worker runs (S25/S26 night 125 f, S21a interior 58 f). MEASURED:
- Night frames blew out white: rickfinish on a nofs-finished blend cut the inksh_mix image feed. FIX nightxcomp.py after rickfinish (pack rvk7n_nightx_f2); f_1555 mean RGB 88/85/93, 0 of 125 frames flagged white.
- restcards with CASTJSON set finds 0 kids (silent). Unset it.
- World-keyed hands under _lean drift off held props when restage/camera/headseat FIX move the body -> grips re-keyed LAST (s21grip.py, restpost.sh); beatpose re-sorts fcurves.
- Arm across another character's face (S02) passed headseat + clipgate. New gate faceclear.py (FIX=0 probe, FIX=1 slide arm to own shoulder side; visibility-blind, so check flags on a still).
- Cloud: one Blender per 15 GB container (a second heavy Blender OOM-killed a render). PCT 75 SPP 16 1080: night ext 75-100 s/f, interior 120-150 s/f, 90-200 s/f overall; 2 h task windows end mid-shot -> re-run the worker (it resumes; delete zero-byte frames). ~60 f ranges spread across containers via cloud_worker.sh + ASSIGN.md.
- asm_full.py: one final encode; FORCE=1 black-fills missing ranges (review cuts only).
Doc change: BUILD_ORDER_v4.md (v3 kept), section I overrides the D "Sessions" bullet for time-critical runs.

## BC.2 (Dec 16 2026 ~16:45Z, thread "Find the biggest gaps to Rick's style"): full Reykjavik v1 (60 s) re-score
rickcheck 4 FAIL (p2 .082, tex 7.7, hard cuts 4.0/10 s, dark 4 %); captions + heads now in band. Blind judge (captions both sides) 12/12 decided; tells SETS 5, STAGING 4, LIGHT/RENDER/CAMERA 1 each; faces/bodies never a tell. Fault sweep: held props over faces at 22, 26-28, 38 s (+ known 10 s arm), night beat into a sunlit room 30-33 s, edge-cropped heads 44-48 s, white snow spheres read as artefacts. Folded into BUILD_ORDER_v3 H7 (sha 2483f11f); sent to the lead thread.

## BA.8 (Dec 16 2026 ~20:50Z, thread "Match Rick's music and sound"): owner "sound too loud in spots, too quiet in others"
- MEASURED (momentary 400 ms K-weighted loudness vs median, 26 Rick videos vs our full v2c): Rick p5 -4.0, p95 +2.6, max +4.0, last 3 s +0.2, 0 % of windows 12 LU under. Ours p5 -6.2, p95 +1.5, max +2.7, last 3 s -18.8, 4.6 % 12 LU under (the ending).
- ROOT CAUSES: (1) SFX peak-normalised -> loudness spread 50 dB (-44 to +6.6 vs VO); (2) 7 CC0 files have 0.3-1.0 s lead-in, so the hit landed late and soft (breaks the 0 f rule too); (3) narration gaps too deep; (4) music fell away after the VO ended.
- FIX (mix v2d): loudness-levelled SFX (VO -14 LU, spread now 4.4 dB), onset trim to the main hit, gap lift 6 dB, tail lift +18 dB + 0.4 s fade. Result p5 -3.1, p95 +1.5, max +3.5, last 3 s -0.6. VO unchanged (already more even than Rick's speech).
- RULE (guidance): never peak-normalise SFX; level by loudness; always trim lead-in so the hit is on the action frame; music never drops after the VO.

## BC.3 (Dec 16 2026 ~20:55Z, gap-ranking thread): owner review of v1 (20:42Z) ranked + light measured
Owner notes ranked by distance from Rick: 1 arm sockets (global), 2 hands through props / props over faces, 3 kid ink too thick, 4 face/outline 1-frame glitches, 5 light too bright, 6 motion (pull, kids), 7 props popping in, 8 floating crate, 9 ending not on poster, 10 loudness. Light MEASURED vs Rick #34/35: luma equal (.46/.47); clipped p90 .153 vs .108, top-bottom +.06 vs +.16, saturation .47 vs .34. S15 test: blown top = light ceiling plane (ceil600); multiply .3 + exposure -0.2 + sat .8 -> clipped .161 -> .033. Never-again gates in BUILD_ORDER_v5 section J. Bridge: T196-T201 (ChatGPT thread), T202-T205 (this thread) queued; pollers being resumed.

## BC.4 (Dec 16 ~21:05Z, gap-ranking thread) Antigravity second measurer confirms ranking
- T193 (AG blind which-is-Rick, 12 pairs from full v1): 12/12 correct; tells sets 6, staging 4, light 2. Faces/bodies never named. Matches cloud judges (12/12, sets/staging first).
- T195 (AG staging census): Rick 8/8 frames show an active task verb, ours 0/4; ours all front-facing; Rick foreground occluder 5/8 vs ours 1/4.
- Effect: BUILD_ORDER_v5 section H ranks (sets > staging > light) now two-measurer agreed; staging rules a-c (body toward task, hands on props, shoot through foreground + vary height) promoted from cloud-only to agreed.

## BC.5 (Dec 16 ~21:18Z, gap-ranking thread) bridge answers + texture cause
- Full v3 rickcheck: 4 FAIL, the same as v1 (tex 8.0, p2 .082, hard cuts 4.2/10 s, dark frames 4.5 %); 18 PASS.
- Texture FAIL = fine grey grain in scanned sea, snow, facades and ship. It is NOT render noise (16 vs 64 spp identical) and only partly the encode. Fix: scale scans up, soften bump, larger-scale colour variation (handoff/2026-12-16_gaps/research/texture_fail_v3.md). Supersedes BC.1's "grain rejected": the grain is in the textures, not the sampler.
- Folded into BUILD_ORDER_v5 J:
  - T197/T202: light targets per class, one-key lighting.
  - T198: loudness band, loudcheck.py.
  - T199: hand OVER the prop edge, pull 2/2/6-10/2-4 f, rigid card reveals.
  - T194/T203: colour variance -41 %, props 6 vs 12.
  - T204: 2.1 shots per sentence, 62 % of shots with no character moving, eye-height camera 72 %. The low-camera claim from the cloud census is downgraded to [uncertain]; the two measurers disagree.

## BC.6 (Dec 16 ~21:25Z, gap-ranking thread) Assembly dissolves = face "glitches"; motion and arm answers
- asm_full.py DISS dissolves 7 joins for 6 f each (S04 S09 S12 S15 S19 S20 S24). In v3 they overlay two shots' faces and bodies as see-through ghosts at ~5.9, 17.8, 38.9, 42.1 and 50.3 s. The owner's 43 s "faces glitch" matches 42.1 s. Rick dissolves only on time jumps (655). New gate 4b: max 1-2 dissolves, no face overlapping a face across one. Gate 4c: no 2-frame exposure dip (v3 ~30.0 s). Sent to the lead for v4 (assembly only, no re-render).
- Bridge answers folded into BUILD_ORDER_v5 J:
  - T196 arms: no sockets, round-capped stroke, root inside the chest over a closed outline.
  - T206 pull and kids: arm <= .32 body height, lean, staggered kids, straight legs.
  - T201 groups: zero idle bounce.
  - T208 cadence: weak evidence.
  - T205 staging_check.py: targets re-set by T204.
- Cut-rate note: automatic detectors undercount Rick's cuts, so the "hard cuts" FAIL is weak evidence. The real gap: 85 % of our cuts change location or palette, against Rick's ~50 % median. Rick groups 3-6 shots per location or moves the camera through one set.
- Guide addendum v2.99 (sha 8cd90db4).

## BC.7 (Dec 16 ~21:50Z, gap-ranking thread) Transitions, blacks, texture size, set gate
- **T209 (AG):** Rick dissolves on time skips and on jumps between non-adjacent sets: 40 % of transitions in #12, 22 % in #35, 0 % in #24. This corrects BC.6 / gate 4b. The fault in our v3 is faces overlapping at the mid-frame, not the dissolve itself.
- **Locations:** 7-12 visits per video, across 4-6 sets.
- **T210 (codex):** the p2 FAIL comes from too-dark day and night shadow AREAS. Day p50 is .32 vs Rick .49; night .08 vs .18. Interior shadows match Rick.
- **T211 (AG):** macro texture sizes match Rick. The gap is micro-grain under .05 HW and fine sea wavelets.
- **T212 (codex):** setcheck works as a diagnostic only. As a combined gate it rejects 4/6 Rick frames.
- **Test renders (S04, this thread):** the rickcheck tex metric does not respond to texture softening, so it is dropped as a set gate.

## BA.9 (Dec 16 2026 ~22:00Z, thread "Match Rick's music and sound"): Codex T240 + Antigravity T241 on mix v2d
- Codex T240 (MEASURED, 35 Rick refs): v2d momentary p5..p95 4.7 LU vs Rick 6.5; no window > +4 LU; only the ending dips/surges. Narration L/R correlation .986 vs Rick .998 (likely contamination by the music-only ending; check VO-only before touching width).
- Antigravity T241 (BY EAR): music solo surge after the VO then fade; wrap tear and book drop too heavy; wrong sound kinds (wood knock for a letter, book-close for book opens, wet kiss pops); 0.6 s -12 dB dip hollow. Its per-section volumedetect numbers are within 0.6 dB, so its "cue jumps" are timbre (bright vs dark cue), not level.
- Fix = mix v2f (tail lift 16.5, dip -8 dB, 2 SFX -3 dB, 4 SFX swapped to the right kind). LESSON: SFX kind must match the visible contact (letter = paper slide, not knock); prefer dry clicks over wet pops.
- v2e (minor cues) parked: AG prefers its mood but one cue reads swashbuckling; Codex measured the v2e file at -17.6 LUFS (render to re-check). Minor-cue picking moves to tools/cuepick.py for the next video.

## AU.35 (Dec 16 2026 ~22:30Z, faces thread "Fix arm sockets, kid outlines and face glitches"): owner v2/v3 review, faces/bodies items
- ARM SLOTS (2 s, 53 s) CAUSE: inkshadow v4.1 inner band is computed on the union of body ids 7|10. Arm tubes (id 9) in front of the torso punched holes in it, so the band ringed every arm root, and the 3 px dilated id-9 cut-out left a light gap: a dark rectangle around a light slot. Rick (AG T196, 12+ chars, #34/#35): no sockets at all; the arm is one round-capped near-black stroke (about 1.5x the torso outline) that crosses over a closed torso outline.
  FIX v4ink.py (ygfz4h 15658738): arm curves -> pass 14; band mask = U | (arms & close(U, 10 px)); cut-out = dilate(legs 9, 3) | arms 14 exact; arm bevel x.5.
- INK WIDTHS: our compositor ink was absolute px sized on the lead adult head. Kids (x.72 bodies) got adult or thicker lines. Gap thread: Rick ink ~ .6*sqrt(head px), kids 4-10 px, adults 6-12 px at 1080. AG: torso outline ~1.0 % and head ~1.4 % of body height.
  FIX v4ink: adults x.45; kids x.37 (kids = kind or |_whole scale| < .85 -> ids 11/12, own band chain with keyed curves copied, blended by a kid field).
- FACE VEIL (36 s S17 c2, 37 s kids) CAUSE: face cards sat .05-.12 m BEHIND the torso card in camera depth (S17 all chars; S26 guestW .10). The torso drew over the face with a noisy grey veil. FIX facefront.py: slide <inst>_hp toward the camera along the view ray, scaled by the distance ratio (screen unchanged), eased, frames where face-torso < .02 m. FF_MAX .15 skips card-origin offsets (S25 crowd .24-.30, no veil seen; pushing them failed headseat SIDE in 3D).
- S11 FLOATING HEAD (about 25 s, f740-776) was already in v3 (gap +.26 HW, arm roots in air): a motion pass after headseat moved it. headseat FIX HS_SHOTS=S11 re-seats (0 fails). LESSON: re-run the headseat CHECK as the last gate before every render, not only inside the rest chain.
- 43 s S20 grey dots on the customs face: not reproducible on cloud CPU (OIDN, 16 spp); not snow, not shadows (cards visible_shadow False, twins excluded via LL_twins). PC-only fireflies or denoiser: suggested sample_clamp_direct 10 + OIDN on the PC.
- GATES: headseat 0 fail-frames on 19 shots. clipgate: day PASS; interior only the known S10 motion items; night only the exempt barw. Stills handoff/2026-12-16_full/v4/faces/.

## BC.8 (Dec 16 ~22:15Z, gap-ranking thread) Sky/night recipe and two gate tools
- **T213 (AG):** our day sky top is too dark navy, with 0 % clouds, no haze, a hard hill card and brown shadows. Rick uses a cobalt-to-cream gradient, 15-75 % soft clouds, lavender distance haze, and cool violet shadows. Rick's nights keep mid-dark ground, a misty horizon, motivated practicals and cool rims.
- **T214 (codex) joincheck.py:** ghost threshold .35, calibrated on 15 Rick dissolves; also flags exposure dips.
- **T215 (codex) lumaclass.py:** per-class luma gate. It needs explicit class labels, and its mean bands are too broad on their own.

## AU.35a (Dec 16 ~22:50Z, faces thread): v4 stroke widths measured against Rick (AG T250 + Codex T251)
Both measurers agree. Ours v4 (v4ink 39a50235) arm stroke is 0.8-1.1 % of body height (Rick 1.6-1.8 %), torso outline 1.25-1.6 % (Rick 0.7-1.05 %), head outline 1.1-1.8 % (Rick 1.25-2.0, OK). That inverts Rick's order: his arm line is thicker than the body outline. FIX v4ink b730401f = DEFAULT for Thursday and every later build (v4 Reykjavik shipped the older widths for cut-to-cut consistency, lead decision): ARMW .85, A .30, K .24. Re-runs rescale already-patched trees. Codex inkgauge.py (bridge work/T251) gives PASS bands: head .98-1.82 %, torso .70-1.30 %, arm 1.19-2.21 % of body height. Open (AG): torso specular strip + cylinder gradient vs Rick's flat fills, jagged alpha on some torso edges (S17/S25), arm roots hugging the outline (inset 12-15 % of torso width). Rick kid widths: UNKNOWN (no kids in #34/#35).

## BC.9 (Dec 16 ~22:40Z, gap-ranking thread) Narration to action + shot-plan gate; capture lessons
- T216 (AG): Rick sentences use a prop 56 %, have one in hand 63 %, empty hands 25 %, a second character reacting 56 %, a comic cue 44 %. Ours (T195) 0/4 active.
- T217 (codex): staging_plan.py has 14 gates on the shot-plan JSON; 4 unit tests pass.
- Capture-thread lessons (BUILD_ORDER_v5 log):
  - Unsorted fcurve keys after FAST inserts: call fc.update().
  - Held-prop draw order: body > arm > prop > hand.
  - Ensemble reactions are staggered and the idle bounce is muted.
  - Grip targets must be within 0.32 BH of the shoulder. The v4 18 s lever was at 0.75.

## AU.35b (Dec 16 ~23:35Z, faces thread): torso shine (AG T252, 9 Rick torsos in #34/#35)
Rick has NO gloss strip (0/9). He does have a diffuse left-right gradient across the torso: dY 11-52 typical, 97 under a harsh lamp. Ours has a strip of 7-9 % width at +17..+93 luma. Two sources: (a) the Principled specular on the card materials, now off via v4ink V4MATTE=1 (ygfz4h dfb72a7b, default); (b) the painted bean16 gloss() streak in bodycards16b (switch BEAN16GLOSS). Removing (b) regenerates owner-approved cards, so a decision card was sent to the owner Dec 16 23:35Z (recommend remove). Keep the diffuse gradient, but soften the S02 adult hotspot (dY 93 -> <= 45, lighting).

## AU.35c (Dec 17 ~00:40Z, faces thread): 43 s speckle cause (supersedes the "PC-only" guess in AU.35)
The grey/dark speckle clusters on the S20 customs face and collar also show on cloud CPU renders (v4 nightx f1287/1290). Compositing off gives a clean frame. Cause: scattered index-0 pin-holes in IndexOB inside the character cards, and each hole grows its own ink ring in the inkshadow/rim chains, changing every frame. Ruled out: snow, fog, _SHW twins, card shadows, transparent bounces (32), pass alpha threshold. FIX idclose.py (ygfz4h 3a39738f): STEP closing of 3 px after every character ID Mask (7/10/11/12/14). Runs after v4ink; it is the default for every build. LESSON: when a speckle vanishes with compositing off, inspect the IndexOB pass first.

## AU.35d (Dec 17 01:15Z, faces thread): OWNER APPROVED (card 01:05Z) removing the painted torso shine streak (AU.35b, AG T252 Rick 0/9). BEAN16GLOSS default 0, bodycards16c (80 torso cards changed; the other 486 are byte-identical), nogloss.py for built blends. Rule 691a cards updated accordingly.

## BC.10 (Dec 17 ~02:30Z, gap-ranking thread) v4 production lessons, props, bare area
- **Lead v4 lessons, added to BUILD_ORDER_v5 section I:** hard cuts by default; idclose default; restore the frame after frame_set; never commit -a after deleting parts (0a2e05e); one job per PC chain ($b/$B collision); pcrender_pc on the GPU (17-30 s/f) vs cloud CPU (~175 s/f).
- **T218 (AG):** our props read blocky because they are 1-3 pristine primitives. Rick props have 5-10+ parts, 1-2 % chamfers, wear cues, and no ink outline.
- **T219 (codex):** overall bare area matches Rick (22 % vs 23 %). The gap is single large empty patches (largest region 10.5 % vs 5.9 %). This corrects AG T203's eye estimate.

## BC.11 (Dec 17 ~02:55Z, gap-ranking thread) v4 score, ergonomics, kids
- v4 rickcheck has 5 FAIL. Luma newly fails because interiors were over-darkened. Caption stroke went up to 5.5 px. Dissolve ghosts are fixed and the ending passes (v4_scorecard.md).
- T220 (AG): Rick's grip and work-surface heights in BH. Our 18 s lever sits at 1.25 BH; Rick's maximum is .74.
- T222 (AG): in kid ensembles at most 1/3 of the kids move. They stand in tight, staggered clusters angled toward each other, and at least one holds a prop.

## BC.12 (Dec 17 ~03:15Z, gap-ranking thread) Day fill fit; blind tells on v4
- **T221 (codex):** our day fill/sun is .25 vs Rick's .39. Fill accounts for about 56 % of the shadow gap. Rick's day shadows are neutral-warm (b* +12), not blue.
- **T225 (AG):** v4 is still separable 12/12. Tells are sets 6, staging 2, light 2, characters 2. Staging is down from 4 (T193), and captions are now a match.
- **Remaining top tells:**
  - placeholder orbs, mounds, flat window fills, monolith slabs and a cone tree;
  - torso gloss streak;
  - lineups and clipping;
  - light extremes;
  - cloned props.

## BC.13 (Dec 17 ~05:30Z, gap-ranking thread) Loudness pass; pop detector blocked
- T224 (codex): mix v2f passes Rick's loudness band. 3 s windows stay within 1.09 LU (central 80 %). The ending sits at the floor (-16.09 LUFS); an optional +0.5 dB from 56.25 s fixes it.
- T223 (codex): blocked by a host timeout. The hand pop is at 22.40-22.60 s of v3. Re-queued as T226.

## BD.1 (Dec 19 2026, story-gate thread) Story uniqueness gate and humour rows
Story uniqueness gate and humour rows added (BUILD_ORDER_v6 step 0b, rules 692-695 proposed). Evidence: cloud web search with site: operators returns no platform videos (2 queries), so Tier 2 must run on the PC. PC dry run (render PC, yt-dlp 2026.11.23, ytsearch8 flat, ~5 s/query, no login): "Eiffel Tower sold for scrap" FAILED the gate with 8 hits including two shorts of 78 s and 43 s on the same angle; flat mode lacks date/views; yt-dlp cannot search TikTok/IG/FB/Pinterest. Video lessons: 7 adopted, 1 ignored, retention claims logged.

## BD.2 (Dec 19 2026, thread "Analyze three workflow videos and skill") Workflow videos, WinkLore checks tested on Rick, hook motion gap
- Sources: WinkLore wE_JCZjTvrY (+ skill github WinkLore/ricksclips-style-shorts deb6f0e, MIT, code reviewed safe), Mr Quad 3vUAv0Hx8js, Elves Work JtFWx0ZAYkw. 43 claims scored; table in mvp-bridge claude/project-thread-mqwli3 research/yt-workflow-2026-12-18/FINDINGS.md.
- MEASURED (35 Rick openings, PC): WinkLore's picture-change meter reproduces on Rick (0.5 s p10/median 4.06/12.00 vs their 4.17/12.04). Its pass rule fails Rick 33/35 openings; smooth_camera fails Rick 35/35 (Rick uses compound takes, impact shakes, crash zooms). Neither is adopted as a gate.
- NEW GAP (ranked into fault 5 motion, hook): the Dec 17 Reykjavik final's 0-3.7 s scores 1.3-4.3 per window vs Rick median 12.7 (first-3 s mean 3.3 vs Rick p10 8.3) and is 62 % camera-still vs Rick max 54 %. AG T228 (gemini-helium-high): nobody acts from frame 0; Rick #01/#05/#15 open mid-action with a prop and 2-3 eased camera moves in 0-3 s. Codex T227 (gpt-6.3-astra) re-derived every number.
- Light (labstats, 35 Rick): ours L50 38.0 vs 48.4, chroma p90 39.8 vs 48.3, shadow area 34 % vs 23 %: confirms fault 3.
- Changes: BUILD_ORDER_v7 (step 9b hook motion preview + K), rules 696-701 (RULES_ADDENDUM_696-701_2026-12-19.md), guide v2.102, tools hookgate.py + vendored quieto/smooth_camera (mvp-bridge research/yt-workflow-2026-12-18/tools/).
- Open: seconds 3-5 hard-cut ban (v2) unmeasured on Rick; prop-through-prop collision coverage; moving face shade test; lock-diff tool for rule 701.

## BE.1 (Dec 19 2026, thread "Test ElevenLabs SFX and music") ElevenLabs music adopted; SFX mixer was the real gap
- Round 1 (shot S09-S12): EL music closer to Rick (mix distance 21.4 vs 30.5; minor). EL SFX with generic prompts not closer (59.3 vs 55.4).
- Round 2 (full v2f, 30 events, same VO and bed): EL Rick-tuned SFX 6.47 vs shipped CC0 9.40 (23/29 closer, p<0.001). Mixer alone (6 dB under VO peak + Haas 6 ms x0.3 + 192 auto-cap) 7.81 -> 6.47 (p=0.001). EL vs Kenney CC0 on the same impacts: no difference (p=0.37). Foley (paper/page/tear) is where CC0 was weakest and EL is clearly better.
- LP 2.6 kHz (rule 192) is further from Rick than 6 kHz (7.14 vs 6.47). Proposed rules 702-705 (RULES_ADDENDUM_702-705_2026-12-19.md). Owner adopted EL music Dec 19 with a key gate; "minor" obeyed 1 of 3 takes.
- Evidence: mvp-bridge claude/project-thread-3laqh6 work/sfxtest-2026-12-19/RESULT.md and round2/RESULT2.md.
- BE.1 update (01:03Z): owner adopted ElevenLabs SFX + new mixer (rule 703 now [C]) from the next video.

## BE.2 (Dec 19 2026, workflow-video thread) Video 3 adopted where applicable; its checks recalibrated on Rick
- Owner 01:16Z: "I want you to adopt video 3 where applicable." Re-checked every logged/ignored video-3 item (BUILD_ORDER_v8 section M).
- MEASURED: rickcam.py (WinkLore smooth_camera + quieto metrics + labstats, as a Rick envelope of 35 videos, 10 % margin) passes Rick 12/12 (7 cloud, 5 PC) and our Reykjavik final with no warnings: the stiffness gap is the opening only. hookgate.py now also limits the opening's dead camera rest to 15 f (Rick max): Reykjavik 19 f.
- MEASURED: blcollide.py (Blender port of WinkLore collisions.ts) on rvk7r_interior_v4c.blend S10 f582-689 step 2: 7 colliding pairs; lever through press side and screw through platen are intended mounts; journal through the printer torso/leg f608, printer hands into the press bed f582-588/618/654-668, journal into the bed f640 are likely real faults [INFERRED from overlap sizes, blcollide_inspect.py; not yet looked at in renders].
- Changes: BUILD_ORDER_v8 (steps 5/8/9/9b/13/15, section M), rules 706-712, guide v2.104. Proposed for the owner [INFERRED]: crowd extras copied; face-shade still test.

## BE.3 (Dec 19 2026 ~02:40Z, workflow-video thread) Still tests of the two INFERRED video-3 ideas
- Crowds: Rick copies one outfit/body for every extra of a role and varies the faces (#22 soldier row at 48 s, far army identical at 52 s; #34 soldiers). ADOPTED as rule 713.
- Face shade: Rick's faces stay evenly white beside a lit lantern (#04 46 s, L50 99.6 on all four sides); night only tints the whole face. WinkLore's moving shadow side REJECTED, rule 714.

## BE.4 (Dec 19 2026 ~03:00Z, workflow-video thread) Skill technical methods adopted + two 15 s samples
- Owner: adopt all of the skill's technical methods. Adopted as rules 715-722 (door-turn body, camera-facing head card, card-shaped and contact shadows, deterministic direction, lamp halo + motes, rounded shading on bodies only, action timing curve [INFERRED], Remotion texture/blackdetect guard). Rick-contradicting methods stay out (shine, plum ink, face tone, bell-only camera, SFX density, colour targets).
- Sample B (skill engine + our rules) learned: (1) the skill's palace look is far darker than Rick (L50 20.8 vs Rick median 48.4, shadow area 66 % vs 23 %), so a skill-style set needs a brighter key before use; (2) collisions.ts caught 2 real faults on the extended shot (official's pointing hand in a lamp stand, sword through the gardener's neck after the hook) and both were fixed by moving the actor / raising the arm; (3) Remotion rendered frames 0-1 black (texture race) -> rule 722.

## BE.5 (Dec 19 2026 ~08:45Z, workflow-video thread) Samples A, B v2, C and cloud Blender
- Sample A (Blender, S09 press pair, door-turn body, rules 715-722): hookgate PASS 12.6 / 26 % / 1 f; rickcam FAIL: 0 sudden zooms/min (Rick min 13.6) and quiet share 0.41 (Rick max 0.36), caused by smooth-only camera moves and a long slow poster push. A real video needs crash zooms and a shorter final push. Grade is inside Rick's range (L50 32, C90 38).
- Sample C (WinkLore starter as shipped) is the darkest (L50 18.8). B v2 (own cast drawn the skill author's way + our rules, brighter) reaches L50 31.
- Cloud Blender proven: pip bpy==4.2.0 (python3.11) renders the packed PC .blend identically at PCT 75, at about 91-120 s per frame on 4 cores. Agent isolation:remote is denied, so parallel cloud chunks need separate render threads (/mnt/project-files/research/yt-workflow-2026-12-18/samples/SAMPLE_A_RENDER_WORKER.md). A Remote Control drop is not the PC being off.
