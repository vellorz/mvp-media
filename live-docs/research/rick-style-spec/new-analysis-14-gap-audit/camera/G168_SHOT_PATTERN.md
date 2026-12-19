# G168 How Rick breaks a narrated sentence into shots (Dec 8 2026; thread shot-plan; scratch /root/g168/)
Why: G163 found the second-biggest likeness gap. For the same ~8 s beat (#02 14.24-22.24), we built one shot and Rick used four framings. This doc measures how Rick cuts a sentence and gives a planner for it.
- Image: `g168_shot_pattern.jpg` (3 sentences, every 4th frame, with word stamps and verified joins marked J).
- Kit: `gap-audit/kit/shot168/shotplan.py` (imports plan92/camplan).
- Status: **I** (inferred). One reader labelled everything by eye. Out of sample, the planner beats a "1 shot, no join" baseline on onset joins only after a fix. Read section 5 before using it.

## 1. Method
- **Joins.** I used the existing verified join lists (`joins.verified.csv`, checked by eye in earlier rounds) for 10 videos: #03, #04, #10, #12, #14, #21-#25. These came from json3 with sentences split on . ? ! (closing quotes included), n = 173 sentences. I did not re-detect any cuts (`joinstats.py`, `joinstats2.py`).
- **Framings by eye.** I drew 50 sentences at random (seed 168, 1.5-8.5 s long, 5 per video). Quote splits make that **56 sentences**. Each got a contact sheet: every 4th frame, word stamps, verified joins (`sheet.py`, `sh/s*.jpg`). Each sentence was labelled framing by framing (`labels.txt`):
  - size: W / M / C / ECU / I (insert);
  - what the frame shows: subject, action, object, reaction, reveal or setting;
  - the anchor word;
  - how the framing is reached: open, cut, dissolve, wipe, or a camera move (push, pull, truck, pan, crane, arc, whip).
- **Definitions.** A *shot* runs between joins. A *framing* is a distinct frame the camera settles on, by a join or by a move. G163's "four shots" are framings: two dissolves and one push.
- **Held out.** 8 sentences, one each from #06, #08, #11, #13, #15, #16, #17, #18, none of them viewed before. Tags were written from the transcript only and the predictions frozen (`oos_pred_frozen.json`) before any frame was opened. Then I labelled them the same way (`labels_oos.txt`).

## 2. Measurements
**Shots per sentence (verified joins, n = 173, 10 videos).** 56 % of sentences open with a join (dissolve 76, cut 21). Of these 173, 63 % have no mid-sentence join, 24 % have one, 9 % have 2 or more. Mean shots visible per sentence = 1.46. The mid-sentence join rate is set by length:

| sentence length | n | no mid join | 1 | 2+ |
|---|---|---|---|---|
| < 2 s | 39 | 100 % | 0 | 0 |
| 2-3 s | 35 | 89 % | 11 % | 0 |
| 3-4 s | 30 | 60 % | 33 % | 7 % |
| 4-5 s | 28 | 54 % | 36 % | 11 % |
| 5-7 s | 34 | 38 % | 47 % | 15 % |
| >= 7 s | 7 | 0 % | 14 % | 86 % |

**Where mid-sentence joins land (n = 79).**
- Cuts (30): median +0.3 f from a word onset, 77 % within ±3 f. 63 % land on a content word. Only 10 % land on a phrase start after a comma.
- Dissolves (49, median 7 f): fully in at a median +0.8 f after a word onset, 71 % within ±3 f, 82 % on a content word. Only 4 % on a phrase start.
- So Rick does not cut on commas. He cuts on the word that names the new thing.

**Framings by eye (n = 56 sentences, 10 videos).**
- Framings per sentence: 1 = 11, 2 = 17, 3 = 15, 4 = 7, 5 = 6 (mean 2.6).
- Shots per sentence: 1 = 36 (64 %), 2 = 18, 3+ = 2 (mean 1.43, which agrees with the verified 1.46).
- **Framing changes inside a sentence: 66 of 92 are camera moves, 24 are joins, 2 are holds.** Of the 36 one-shot sentences, 25 (69 %) still reframe at least once by a camera move. Only 11 sentences (20 %) stay in one framing: quotes (5/5), held reactions, and short in-shot actions.
- Moves that reframe: push 23, pull 10, pan 7, truck 5, crane 5, arc 4, whip 3, follow/track/tilt 6. A push goes M->C in 11 of 23. Pulls and cranes go out to W (M->W 5, I->W 2, C->W 2).
- Sizes, all framings: M 58, W 38, C 27, insert 22, ECU 2. First framing: M 50 %, W 25 %, insert 16 %, C 9 %. Last framing: M 39 %, W 27 %, C 25 %.
- **Inserts:** 15/15 inserts inside a sentence are reached by a camera move (a push or a whip), none by a cut. 9 sentences OPEN on an insert, usually a carry-over from the last framing or an object/time noun at the sentence start.
- **Reactions:** 18 reaction framings: 14 reached by a move (a push to C, often after the last word), 4 by a join. Sizes C 10, M 8.

## 3. Rules of thumb (what the numbers and the sheets say)
1. **Joins follow PLACE, not grammar.** 19 of 24 mid-sentence joins sit where the place or point of view changes: inside to outside, a POV through a windscreen, another ship, the building exterior. 3 more mark time passing (#10 'all night ... until sunrise'). In about 15 of the ~17 sentences I counted where the clause brings a new subject or object in the SAME place, the camera goes to it with no cut: 'but there's no law' (#12 pan), 'and he's never made more money' (#24 arc), 'but the captain tosses it back' (#25 two-shot).
2. **Subject + action + object, same place:**
   - open M on the subject (the action is often already in progress or pre-posed);
   - if the object carries information (a detail, sign, counter, mechanism, paper, phone), the camera PUSHES to an insert that lands on the object noun;
   - if the object is big or plural (an army, a wave, the graves, 'all eight'), it PULLS or cranes out to W, landing on the noun;
   - a reaction or punchline ends with a push to C on the face, starting on the last word and landing about +8..+12 f after it (#04 'free?').
   - Example #14: M emperor > crane out to the army on 'biggest army' > crane back to M on 'about to run'.
3. **Subject + action + object, new place:** cut or dissolve on the clause.
   - A cut goes ON the conjunction or the action verb: 'because' (#21), 'and slams' (#24), 'snapped' (#14), 'drives' (#24).
   - A dissolve is fully in on the new clause's subject or place noun: 'while his' (#03), 'the guy next door' (#10), 'a wave' (#04), 'the corner' (#22).
   - Cut-led videos (#23, #24) cut; the others dissolve (rule 655).
4. **Explanation sentences are one take.** Mechanisms, definitions and lists of parts stay in one shot that pushes from part to part (#22 rockets: holes > rockets > paper > string; #25 flying thunder: ball > tube > fuse > face; #10 bell > coffin > finger).
5. **Quotes get one framing** (5/5): a speaker two-shot or over-the-shoulder with a slow push. If the speaker changes, the join lands 0..-4 f before the quote.
6. **Negated actions are not acted:** 'doesn't yell, doesn't even get out' = one held deadpan close (#21).
7. **Turn words** (But/So/Then at the start): by eye only 9 of 17 change the shot at the word (dissolve +4 f after it, or a cut); a 10th (#23 'But under his...') cuts +9 f later, on 'his'. The other 7 are carried by the running camera when the subject or place carries on (#04 'So the captain', #14 'Then all eight', #21 'Then he brings', #22 'Then he twists'). This is lower than G136's 91-95 %. G136's frame-difference detector may count big camera moves as joins, so treat both as ±15 %.
8. **Time words:**
   - Skip adverbs into a new beat (Eventually, That night, Now, At first) dissolved 5/5 in-sample (+4..+8 f after the word, 655).
   - ELAPSED-time phrases at the same place did NOT dissolve in 4/5 out of sample. The time passed inside the shot: a relight/day-night cycle (#17 'a whole week went by', #15 'a few minutes later'), face swaps (#11 '5 minutes go by, then 10'), or a crane-out (#06 'At 3:00 in the morning'). One sentence was a pure time-skip at a new place.
9. **A new subject entering beats a cut:** the buddy's car drives into the tracking shot (#21), and the expert is found by a push into the group (#23).
10. **Long sentences:** >= 7 s always had a join (7/7 verified). The longest one-shot sentence by eye was 6.9 s (#10, a pure explanation).

**#02 (the G163 beat) under these rules:** 'Then,' dissolves into the guard (turn word, new place). 'Every prisoner ... 15 minutes' stays in the same place, so there is no join, and an insert push lands on 'minutes' (Rick f591, plan f592). 'and he waits at the door' is a new angle, so a dissolve lands on the clause (Rick in on 'waits' f618, plan f608). That is 3 shots and 4 framings across the two sentences, which is Rick's structure. Our G163 build had 1 shot and 1 framing.

## 4. The planner (`gap-audit/kit/shot168/shotplan.py`)
- `plan_sentence(sent, fps=30, style='dissolve'|'cut', t_end=None)`; `plan_script(sents)` sets each `t_end` from the next sentence.
- **Input:** json3 words, plus one tag dict per clause:
  - `at`, `subject`, `subj_kind` (person / group / vehicle / place / object);
  - `new_subject`, `place` ('same' / 'new'), optional `place_word`;
  - `cls` (a verbplan class), `anchor`, `verb`;
  - `objects` [(word, kind)], where kind is detail / sign / time / prop / screen = insert, set / count / group / big = reveal, person = truck;
  - `tone` (punch / react / neg / quote / explain).
  - Optional `time`, `turn` (auto-detected otherwise). `[music]` tags are dropped and 2-word json3 segments are split.
- **Output:**
  - `joins`: a cut frame; a dissolve with start, full and length; or 'carry' = no join, the camera moves on.
  - `shots`: start_f, end_f, join_in.
  - `framings`: size, what it shows, anchor word and frame, and a camera event in the G166 camplan schema. For a class with a 634/G162 default the event is `camplan.cam_event()` (phone, reach, airborne...). Otherwise it is the planner's own push / pull / truck event, keyed by `camplan.cam_key()`.
- **Join timing:**
  - turn word: G143 `turn_join` (rule 630);
  - skip-time word: 9 f dissolve (655);
  - other onset joins: 630 (cut 0 f on the first word / dissolve in on the first content noun);
  - mid-sentence joins: rule 3 above.
- **Framing timing (INFERRED from the sheets, not traced per frame):**
  - push to an insert: -14..0 f, slow-build;
  - pull/crane reveal: -12..+4 f;
  - truck/pan to a person: -8..0 f;
  - reaction push: 0..+10 f after the last word.
- Run `python3 shotplan.py` to plan the #02 demo.

## 5. Test results (be careful with these)
| | n | shots exact | framings ±1 | onset join yes/no | first size | last size | mid joins hit (±1 word) |
|---|---|---|---|---|---|---|---|
| in-sample (tags written AFTER viewing; place tags leak the answer) | 56 | 0.86 | 0.93 | 0.98 | 0.62 | 0.61 | 11/24 |
| baseline "1 shot, M first" (in-sample) | 56 | 0.64 | - | - | 0.50 | - | - |
| **out-of-sample v1, frozen before viewing** | 8 | **5/8** | **5/8** | **3/8** | **2/8** | **3/8** | (0 labelled; 3 wrongly planned) |
| baseline "1 shot, no onset join" (OOS) | 8 | 7/8 | - | 5/8 | - | - | - |
| OOS after the v2 fix (same 8, NOT independent) | 8 | 5/8 | 5/8 | 6/8 | 2/8 | 3/8 | - |

- **The out-of-sample failure was real.** v1 put a dissolve on every time phrase (655) and lost to the "no join" baseline. v2 adds rule 8 (elapsed time at the same place = in-shot). That fix was learned from these 8 sentences, so it needs a fresh blind set.
- **The size calls are weak out of sample (2-3/8).** From text alone I tagged the subject kind and object kinds badly. For example, '5 minutes' became clock inserts, while Rick shows face swaps. The planner is only as good as the clause tags.
- **The shot count is the planner's most reliable output:** 0.86 in-sample against a 0.64 baseline. Out of sample, 5/8 sits under the 7/8 baseline, because v1 over-split two sentences: the #15 ship relight and the #18 corridor metaphor. Still not validated.
- **What a builder can trust today:**
  - the length table in section 2;
  - "joins follow place; new things in the same place are reached by a camera move";
  - "inserts are pushes, not cuts" (15/15);
  - "quotes = one framing" (5/5);
  - the #02 fix.

## 6. Open
- A second blind set (8+ sentences) for v2. (Done: section 7, G170.)
- Per-frame timing of reframing moves: the offsets are from 4-frame sheets, ±2 f.
- Tags currently need a human. A text classifier for `place` and `objects` kinds would be the next step.
- G136's rate vs this doc's rate for turn words.
- Rule 655's time-word line vs the elapsed-time cases.

## 7. Blind test 2 (G170, Dec 8 2026; scratch /root/g170/)
**Set.** 14 new sentences, drawn at random (seed 170, 1.5-8.5 s) from 8 videos with few prior samples: #01, #02, #05, #07, #09, #19 (2 each), #11, #13 (1 each). None is in `/root/g168/` (the #02 14-22 s demo beat was excluded). Caveat: #11_8 and #13_10 sit next to G168 OOS sentences, so their neighbours had been viewed in G168; I had not seen them.
**Freeze.** Clause tags were written from caption text only (`tags_blind.py`, 03:42:50). The v2 predictions were frozen at 03:42:54 (`pred_frozen_20261208T034254.json`, read-only, with the planner sha1). The first burst was rendered at 03:43:03.
**Labels.** I labelled by eye from `burst.py` sheets, using every 2nd frame (`v_bNN.jpg`), into `labels_blind.txt`, with the same format as `labels.txt`. Scoring is in `score.py`.

| v2 frozen, n = 14 | planner | baseline | margin |
|---|---|---|---|
| shots per sentence exact | **13/14** | 12/14 ("1 shot"); 11/14 (length rule: 1 if < 5 s, else 2) | +1 |
| onset join yes/no | **11/14** | 6/14 ("no join"); 8/14 ("always join") | **+5 / +3** |
| first framing size | 8/14 | 7/14 ("M") | +1 |
| framings ±1 | 9/14 | **13/14** ("2 framings") | **-4** |
| last framing size | 2/14 | **8/14** ("M") | **-6** |
| mid-sentence joins | 1 of 2 hit (b05 dissolve fully in on 'buddy': plan f463, Rick ≈ f463); 1 missed (b00 'climbs'); 0 false | - | - |

**Verdict.** v2 is **validated for the onset join decision only**. The other fields are not validated:
- **Onset join (validated).** It beat both baselines by 3 or more hits. In particular, rule 8 (elapsed time at the same place = no join) and the carry on same-place sentences held up.
- **Shot count (not validated).** +1 hit is inside noise. Rick used 1 shot in 12 of 14 sentences.
- **First size (not validated).** +1 hit is inside noise.
- **Framings and last size.** The planner is worse than the baselines on both.

**Which rules failed, from the frozen run:**
1. **S5 punch push to C.** 7 sentences were tagged 'punch'. None ended on a close: Rick ends on M or W, and the punch plays in the face or the action inside the running framing. This one rule caused most of the last-size misses and the extra framings.
2. **S4 inserts for 'prop' and 'time' objects.** 0 of 4 became inserts: the mirror (b04), the beers (b06), the bucket (b11) and '15 minutes' (b03, where a stopwatch swings into the M frame). Inserts did hold for info-bearing details: the ticket numbers in b08, pushed to ECU on 'either'.
3. **Entering subjects got their own framing.** In b12, the guy and two officers walk into a locked M frame. In b06, the man with the beers overtakes inside the tracking shot. Rule 9 applies, but the planner still trucked to them.
4. **Tagging errors, not rule errors:**
   - b06: a hypothetical tagged as a new place. Rick carried the shot.
   - b01: an explanation tagged as the same place. Rick dissolved onto the loop.
   - b00: 'and the rival climbs' tagged as the same place. Rick dissolved to the front cart, fully in on 'climbs'.
   - b13: 'By the end of the month' was missed by the elapsed-time regex. Rick craned up inside the shot, with no join.
5. **First size of object subjects.** The planner opened on an insert (I) for 'it', 'way' and 'hammer'. Rick opened on M (the person on screen) for 'it' and 'way', and on W for 'hammer'. This was not fixed.

**v3 fix (in `kit/shot168/shotplan.py`, v2 kept as `/root/g170/shotplan_v2_frozen.py`). UNTESTED: these changes were learned from these 14 sentences.**
- 'punch' no longer adds a push to C. Only 'react' does.
- `INSERT_KINDS` is now detail / sign / screen. 'prop' and 'time' stay in the running framing.
- A new subject with an entry verb (walks, followed, drives...) enters the current framing. It gets no new framing.
- The elapsed-time regex now also matches 'end of the month/...', 'N weeks later', 'within a year'.

Rescored on the same 14 sentences (NOT independent): shots 13, onset 12, first 8, framings ±1 12 (baseline 13), last size 5 (baseline 8).
Regression check:
- G168 in-sample is unchanged except framings exact 0.61->0.54, first 0.62->0.61 and last 0.61->0.59.
- G168 OOS: framings ±1 5/8->6/8, last 3/8->2/8.
- Known cost: the #02 demo loses its insert push on 'minutes' (prop tag). That push matched Rick in-sample, so 'time' inserts now run 1 of 4 across G168 and G170.

**What a builder can use now:**
- the onset-join decision (G168 rules 8 and 3 and S2);
- 1 shot per sentence under 5 s;
- "no reframing for props, punches or entering subjects".

Even after v3, framing counts and the last size are no better than "2 framings, end on M". Use the planner for joins, not for framing sizes.

**Still open:**
- a third blind set to test v3;
- a rule for the first size of object and abstract subjects;
- `place` tagging for hypotheticals and explanations. Each was 1 of 14 here, but they carry most of the onset errors.

## G173 blind test 3 (v3, out of sample) (Dec 8 2026; scratch /root/g173/)
**Set.** 14 fresh sentences (seed 173, 1.5-8.5 s, `pick.py`, same loader and json3/mp4 sources as G170: `joinstats.sentences` on `/root/gap/rick/`). 8 videos: #06, #08, #15, #16, #17, #18 (2 each), #05, #09 (1 each). None of the 10 verified-join videos. No sentence used in G168 (in-sample or OOS) or G170, and none adjacent (±1) to one. Caveat: c10/c11 (#18_3, #18_4) are neighbours of each other.
**Freeze.** Clause tags written from caption text only (sentence + previous sentence, `tags_blind.py`). v3 predictions frozen at 04:38:03 (`pred_v3_frozen.json` + read-only `pred_v3_frozen_20261208T043803.json`, planner sha1 e1db061f). First burst rendered at 04:38:14. `shotplan.py` not changed.
**Labels.** By eye from `burst.py` 30 fps sheets (every 2nd frame, `v_bNN.jpg`; full-rate crops where a join was unclear), `labels_blind.txt`, G170 format. Scored with the G170 `score.py` (paths only changed).

| v3 frozen, n = 14 | v3 | baseline (as in G170) | margin |
|---|---|---|---|
| shots per sentence exact | 10/14 | 10/14 ("1 shot"); 8/14 (1 if < 5 s, else 2) | 0 |
| onset join yes/no | 8/14 | 7/14 ("no join"); 7/14 ("always join") | +1 |
| first framing size | 5/14 | **8/14** ("M") | **-3** |
| framings ±1 | **13/14** | 7/14 ("2 framings"); 13/14 ("3 framings", INFERRED extra baseline) | +6 / 0 |
| last framing size | 4/14 | **7/14** ("M") | **-3** |
| mid-sentence joins | 1 of 6 hit (c10 dissolve on "headache's": plan f305, Rick full ≈ f307); 5 missed; 2 false (c01 'town', c12 'horse') | - | - |

For comparison only (computed after labelling, same tags): v2 scores shots 10, onset 8, first 5, framings ±1 10, last 2. So the v3 fixes (no punch push, no prop/time inserts) helped framings (+3) and last size (+2) against v2, but not enough to reach the baselines.

Rick on this set: mean 3.1 framings per sentence (G170: about 2.4); 10/14 one shot; 7/14 open with a join.

**Misses.**
1. **Onset (6 misses).** Four were place tags written as 'new' where the previous sentence's last framing already showed the place: c04 (pirate deck), c08 (forge), c10 (pill in the stomach), c13 (explanation tagged as a new place, carried push into the ticket). Rick carried the camera each time. The other two went the other way: c07 'He took' (Rick cut +3 f, on 'took', close knight -> wide forest; tagged same place) and c11 'So, how does' (Rick dissolved +8 f after 'So'; tagged same place). Tags remain the weak link (G170 'still open' item on `place`).
2. **Mid joins (5 missed).** Rick dissolved on a change of subject that the text did not mark as a new place: c03 brother -> Jerry (on 'no idea'), c07 coin -> priest (on 'priest'), c01 crowd ring -> row of starers (on 'staring'), and twice inside the c10 pill journey (stomach -> vessel on 'into', vessel -> 'HEADACHE 20 MIN' road on '20'). The c10 '20 minutes later' clause DID get a dissolve, against rule 8, because the place changes too.
3. **c12 (2 false: shots and mid).** The POV through the spyglass was reached by a push THROUGH the lens and then a whip, not a join. Rule S1 calls a POV a place change. INFERRED: a push-through/whip is Rick's way to change POV without a join (an iris-wipe reading would make this a hit).
4. **First size (9 misses).** Group/place subjects gave W, where Rick opened on M (c04, c08: the M was carried from the last sentence) or vice versa (c00, c07, c12: Rick opened W on a person subject). Object subjects opened on I where Rick showed M (c10, c11 pill). G170 'still open' item, unchanged.
5. **Last size.** The 'react' push to C failed 2/2 (c03 ended on M of Jerry after a dissolve; c10 ended M on the person). Reveal pulls to W were planned where Rick ended on M (c00, c06, c12). Rick's last framing here: M 7, W 5, I 2, C 0.
6. **What held.** No insert for props (coin, money, chest, weapon, ammo: 0 inserts, as v3 says). Detail inserts landed where the object carries text (c04 LANGRAGE/GARBAGE barrel, c07 pardon paper, c13 ticket). Explanations were one take (c04, c13). The quote (c09) was one shot with a push, 2 framings, as planned.

**Verdict.** On fresh data v3 is validated for **no field**: shot count and onset join tie their baselines (0 and +1, inside noise; the G170 onset win does not repeat), first and last size lose to "M" by 3, mid joins are 1 of 6, and framings ±1 beats "2 framings" only because Rick used about 3 framings here; a constant "3" ties it. Builders should still use the planner only as a checklist: 1 shot under 5 s, carry the camera when the last framing already shows the place, no inserts for props, inserts for objects with text, no push to C on punch or react (INFERRED from 0/9 across G170 and G173), and about 3 framings per sentence (INFERRED, n = 28 across G170 and G173).

**Still open:** a `place` rule that looks at the previous sentence's last framing (4 of 6 onset misses); a rule for subject-change dissolves (5 of 6 mid joins); POV by push-through.
