# G100 Second out-of-sample test of plan92 v2
Dec 7 2026 12:34Z. Planner predictions (caption words only, cut times where detected) written BEFORE reading frames. Hit = +-3 f.

| id | clip | class, anchor | planner key | start |
|---|---|---|---|---|
| O7 | #02 stopwatch shown | offer, 'stopwatch.' f641 | 21.40 s / f642 | f639 |
| O8 | #03 boss bends + points at the gap | point, 'gap' f454 | 15.03 s / f451 | f449 |
| O9 | #05 bills flutter from the hand | throw, 'dollar.' f221 | 7.37 s / f221 | f210 |
| O10 | #12 gift box opens | offer, 'nothing.' f461 | 15.40 s / f462 | f459 |
| O11 | #22 sharpen on grindstone (FX/stroke on noun) | tool, 'swords,' f210 | 7.00 s / f210 | f182 |
| O12 | #04 grabs the cook by the collar | take, 'collar' f202 | 6.87 s / f206 | f201 |

## Results (traced 12:36Z from 30 fps bursts, Rick #02 #03 #04 #05 #12 #22)
| id | Rick | planner | diff | score |
|---|---|---|---|---|
| O7 | stopwatch already held from the dissolve (~20.45 s, 27 f before the noun); only a face squint/blink on 'stopwatch.' 21.30-21.37 | offer key f642 | pose -27 f, accent ~0 f | NEAR (right as pre-pose + face accent, but the 20 f window was too short) |
| O8 | boss bends + points 14.37-14.43, on 'finger-wide' (first word of the phrase), face wide on 'sees' | point on 'gap' f451 | -18 f | MISS (wrong anchor word) |
| O9 | bills fall in a continuous stream through the whole shot, no throw | throw f221 | n/a | MISS (wrong class: shed, not throw) |
| O10 | face swaps to a grin on 'is' (15.20), lid lifts 15.30, flies open 15.43-15.50 on 'nothing.' | offer f462 | +2 f | HIT |
| O11 | sparks run from the dissolve; no tool strokes; camera trucks right and a sword-holder enters ~1 f before 'swords,' | tool cycle f182-210 | n/a | MISS (wrong class: camera reveal) |
| O12 | captain's hand reaches the collar 6.70-6.73, on 'collar' | take f206 | -4 f | NEAR |

**Score: 1 hit, 2 near, 3 miss** (G93: 3/6). Timing is right whenever the class and anchor are right (O8 re-planned with the v3 anchor rule = -1 f, O10 +2 f, O12 +4 f). All three misses are input errors (anchor word or class), not timing errors.

## Lessons -> plan92 v3 (tkrtgf, verbplan.py)
1. **Point anchors on the FIRST word of the referring phrase** ("finger-wide gap" -> 'finger-wide'), not the head noun. Re-plan O8: -1 f.
2. **New class `shed`**: Rick shows a continuous stream (bills fluttering, sparks) running from the cut through the phrase; no throw key, no release pose.
3. **New class `reveal`**: when a noun names something not yet on screen, Rick trucks/pans the camera so it enters ~1 f before the noun; bodies stay still. Tool verbs over a group shot ("everyone else sharpens swords") become a reveal plus FX, not a stroke cycle.
4. **PREPOSE window 20 -> 30 f** (O7 pre-posed 27 f ahead through a dissolve). The anchor still gets a face accent.
5. Take stays +4 f (range +0..+9; O12 was +0). Moving it to +2 breaks in-sample #19, so it is left as is.
6. `python3 verbplan.py oos` runs the three re-traceable G100 cases: 2/3 within 3 f (O12 +4). In-sample stays 8/8.

Class choice is now the weak link, not timing. Next idea: a class picker from caption text (stream nouns -> shed; off-screen plural nouns -> reveal; adjective + noun phrase -> point on the adjective).
