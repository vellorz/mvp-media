# Listening analyst A: known-answer results (step 1)

Tool: earshot (local CLAP + AudioSet AST, CPU, EARSHOT_THREADS=2). All numbers from code in `src/`. No tempo/key used.

**Outcome: nothing validated.** No instrument question that had a present-layer item was right on every known item, in either of two pre-registered rounds, and no non-trivial SFX class scheme reaches 99 % on the bank. (Round 1/2 result. Route 2 below, run at the coordinator's request, validates only the choir question; results.json / hints_unverified.json hold the real-video data.)

## Instruments

Known items: 29 rendered 20 s items (bed layers from music.py alone and in combinations; plus a snare/clap layer and a saw lead written in `src/render_known.py`, and patterns built from earshot bank marimba, glockenspiel and kick-like cut hit) + kt00 (our full bed) + kt01..kt08 (partial truth). Each item is checked on the whole item AND each 10 s window.

Forms (pre-registered in `src/questions.py` before scoring): A = CLAP calibrated z of a phrase >= 2.0; B = max AudioSet probability over listed classes >= 0.10. Round 2 (`src/questions_r2.py`, pre-registered after round 1 failed, scored on the SAME items, so weaker): HPSS + band filter per question, then CLAP z >= 2.0.

| question | items with it | R1 form A right/checks | R1 form B right/checks | R2 right/checks | min z (present) / max z (absent), R1 A whole | status |
|---|---|---|---|---|---|---|
| kick drum | 15 | 18/30 | 15/30 | 24/30 | -0.75 / 3.25 | NOT validated |
| snare or clap | 3 | 36/38 | 35/38 | 36/38 | -0.68 / 1.63 | NOT validated |
| hi-hat or shaker | 22 | 18/38 | 16/38 | 30/38 | -1.72 / 4.22 | NOT validated |
| sub or bass line | 23 | 15/38 | 15/38 | 26/38 | -0.4 / 2.79 | NOT validated |
| plucked string | 12 | 27/30 | 18/30 | 23/30 | 1.82 / 1.63 | NOT validated |
| mallet or bell | 15 | 35/38 | 21/38 | 31/38 | 2.21 / 2.92 | NOT validated |
| piano or keys | 0 | 38/38 | 38/38 | 38/38 | - / 0.7 | specificity only (untested yes) |
| synth pad | 13 | 21/30 | 15/30 | 17/30 | 1.14 / 2.19 | NOT validated |
| synth lead | 3 | 23/38 | 25/38 | 19/38 | 2.56 / 3.17 | NOT validated |
| strings | 0 | 38/38 | 38/38 | 36/38 | - / 1.33 | specificity only (untested yes) |
| brass | 0 | 37/38 | 38/38 | 33/38 | - / 2.4 | specificity only (untested yes) |
| woodwind or flute | 0 | 18/38 | 38/38 | 8/38 | - / 3.29 | specificity only (untested yes) |
| electric guitar | 0 | 38/38 | 38/38 | 38/38 | - / 0.71 | specificity only (untested yes) |
| choir or vocal pad | 0 | 38/38 | 38/38 | 38/38 | - / 1.0 | specificity only (untested yes) |

Observations (measured):
- CLAP reads several layers correctly when they play ALONE (kick alone: kick z 4.43; hats alone: hat z 5.12; sub bass alone: bass z 3.35; saw lead alone: lead z 2.91; bank marimba pattern: mallet z 3.14) but also gives false yes on single layers (hats alone: kick z 2.69; synthetic snare alone: hat z 4.22, kick z 3.25), and in a full mix the melodic layers dominate: full bed kick z -0.35, hat z -0.88, bass z 0.07 although all are present.
- The AudioSet tagger gives near-zero probabilities to every instrument class on these synthetic items (e.g. Bass drum 0.005 on the kick alone, Hi-hat <= 0.002 on hats alone), so form B fails every question with a positive item.
- For every question with present items, the present and absent value ranges overlap in round 1 (min present < max absent), so no threshold of these forms could have passed. In round 2, the bass question separates on whole items only (min present 3.86 > max absent 3.33) but fails on 10 s windows; this is a post-hoc observation, not a validation.
- Piano, strings, electric guitar and choir (and brass, flute with form B) gave no false yes, but no known item contains them, so their "yes" is untested: not validated. [uncertain]
- Validation on synthetic, sparse items is weaker evidence than real dense mixes would be [uncertain]; here even the synthetic items fail, so real stems would not be expected to do better.

## SFX types

Bank: all 252 sounds of the earshot bank (43 categories), rendered with seed 1. Category -> class map fixed in `src/sfx_classes.py` before classifying. voice/crowd and ambience have no bank sounds (untestable). Classifier: argmax over classes of the max CLAP z over 3-4 fixed phrases per class, on the trimmed sound.

| class | n | right clean | right under music (+8 dB over kt bed) |
|---|---|---|---|
| pop/click | 61 | 16 (26 %) | 8 (13 %) |
| impact/thud | 26 | 22 (85 %) | 0 (0 %) |
| riser/sweep | 29 | 13 (45 %) | 0 (0 %) |
| bell/ding | 34 | 31 (91 %) | 34 (100 %) |
| foley | 42 | 20 (48 %) | 2 (5 %) |
| whoosh/swish | 35 | 28 (80 %) | 4 (11 %) |
| other | 25 | 18 (72 %) | 12 (48 %) |

9-class accuracy: clean 58.7 %, under music 23.8 % (under music most sounds are typed bell/ding or other: the bed's mallet melody dominates).

Coarser schemes (exhaustive search over every partition of the 9 classes; best accuracy per number of groups):

| groups | clean | under music | joint |
|---|---|---|---|
| 1 | 100.0 % | 100.0 % | 100.0 % |
| 2 | 100.0 % | 100.0 % | 100.0 % |
| 3 | 100.0 % | 94.8 % | 97.4 % |
| 4 | 96.8 % | 83.7 % | 88.7 % |
| 5 | 90.5 % | 71.8 % | 80.2 % |
| 6 | 85.7 % | 60.7 % | 68.7 % |
| 7 | 78.2 % | 49.2 % | 60.9 % |
| 8 | 66.3 % | 38.5 % | 50.6 % |
| 9 | 58.7 % | 23.8 % | 41.3 % |

The 2- and 3-group schemes at 100 % are trivial: all seven bank classes are in one group and the other groups hold only voice/crowd or ambience, which the bank never contains. **No non-trivial scheme passes 99 %.** Best real split clean: bell/ding vs everything else, 96.8 %; the same split under music is 63.5 % (every bell/ding is right but 92 other sounds are typed bell/ding). Best real split under music: riser/sweep vs everything else, 83.7 %.

## Files
- `known_answers.json` (this summary, machine-readable); raw: `known_instruments_raw.json`, `known_instruments_score.json`, `known_instruments_r2_raw.json`, `known_instruments_r2_score.json`, `sfx_bank_raw.json`, `sfx_bank_score.json`, `sfx_partitions_best.json`
- items: `known_items/` (+ `items.json` truth), bank renders `bank/`, under-music mixes `bank_mix/`
- code: `src/render_known.py`, `src/questions.py`, `src/questions_r2.py`, `src/engine.py`, `src/engine_r2.py`, `src/score_instruments.py`, `src/score_instruments_r2.py`, `src/sfx_classes.py`, `src/sfx_bank.py`, `src/sfx_partitions.py`

## Route 2 (coordinator request): Demucs htdemucs_6s stems + measured rules

Rules and thresholds written to `src/route2_forms.py` BEFORE scoring; scored once. 55 known items: the 29 round-1 items, 17 new items in `known_items/items2.json` that CONTAIN the previously untested classes (clap, piano-like, string pad, brass-like stabs, flute-like, choir-like, distorted guitar-like: all synthesized in `src/render_known2.py`, weaker evidence than real instruments [uncertain]; plus the bank bell), kt00..kt08. Whole item and every 10 s window must be right.

| question / group | right / checks | items with it | result |
|---|---|---|---|
| kick | 44/47 | 20 | fail |
| snare | 31/55 | 7 | fail |
| hat | 48/55 | 27 | fail |
| bass | 54/55 | 29 | fail |
| pluck | 38/42 | 13 | fail |
| mallet | 48/52 | 17 | fail |
| piano | 52/55 | 3 | fail |
| pad | 26/43 | 15 | fail |
| lead | 32/49 | 3 | fail |
| strings | 52/55 | 3 | fail |
| brass | 43/55 | 2 | fail |
| flute | 38/55 | 2 | fail |
| eguitar | 53/55 | 2 | fail |
| choir | 55/55 | 2 | PASS |
| drums_any | 49/55 | 35 | fail |
| bass_any | 54/55 | 29 | fail |
| struck_any | 43/47 | 26 | fail |
| sustained_any | 30/45 | 23 | fail |
| melodic_any | 52/55 | 45 | fail |

Only **choir or vocal pad** passes (55/55, but only 2 synthetic choir items) [uncertain]. Bass misses by one item (54/55, piano_kick_hat_bass); kick 44/47 (false yes on hats, snare, clap alone); no coarse group passes.

### SFX by three physical classes (short transient / sweep / tonal ring)

Map fixed before classifying; dropped categories (67 sounds): cut_hit, glitch, impact, logo_sting, pro_glitch, pro_impact, pro_logo_sting, pro_shimmer, pro_sub_drop, pro_typing_run, pro_zip, sub_drop. 185 mapped sounds.

| signal | right | accuracy | best 2-class merge |
|---|---|---|---|
| clean | 112/185 | 60.5 % | short+sweep 77.8 % |
| mix | 26/185 | 14.1 % | short+tonal 43.8 % |
| other | 44/185 | 23.8 % | short+tonal 58.9 % |
| residual | 30/185 | 16.2 % | short+tonal 41.1 % |

No signal passes (clean 60.5 %; under music 14.1 %; Demucs other stem 23.8 %; residual drums+other 16.2 %). The "short" rule is right on 96/97 clean short sounds, but sweeps fall to short/unclassified and under music most things read as tonal (the bed rings).
