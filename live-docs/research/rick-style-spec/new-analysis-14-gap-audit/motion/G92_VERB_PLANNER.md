# G92 Word-timed verb planner (code)
Dec 7 2026 ~11:55Z. Kit: mvp-media claude/project-thread-tkrtgf gap-audit/kit/plan92/verbplan.py.
- `plan(words, actions)` takes caption word onsets (json3 or our VO alignment) and a list of actions {cls, anchor word, verb, flight} and returns frames: key pose, first moving frame, face-swap frame, release (throws), power-up on the verb word (takes), hold rule.
- The 15 classes and their offsets come from G90 (with the G91 take-on-object correction): point -3, re-aim -3, throw = prop exits/lands on the anchor (release = key - flight), gesture 0, calm -2 (8 f reach), startle 0 (face -2), cheer 0, hit 0, take +4 on the object noun, effort +5 (dissolve), tool (2 strokes x 14 f), turn, stand-up, jolt, erupt.
- Check: 8/8 traced Rick samples land within +-3 f (diffs 0, 0, +1, -1, +2, -3, 0, -1). This is IN-SAMPLE: the offsets were derived from these same clips. A fair out-of-sample test needs fresh clips (next blind test).
- Use in builds: run on the VO word timings, feed the frames to lib.combo / gesture calls. Applying it in a video build needs the owner's render go-ahead and, for the timing changes, the approval of the rule 623 card plus a PS3-PS7 card.

## G142 update (Dec 7 17:02Z, tkrtgf 7e45b9b)
New classes:
- strike: contact on the OBJECT noun +1 f;
- list_sign: the board pops each item +1 f, actor still;
- count_gesture: lands on the head noun;
- reveal_pronoun: swap +2 f after the pronoun.
New helper `join_after_turn(words, turn_t)` puts the join anchor on the first content word after a sentence-initial So/Then/But.
`python3 verbplan.py g142` on the 7 G135/G141 cases: old rules 1/7 within +-3 f, new 6/7. This is IN-SAMPLE, because the lessons came from these rows.
The one miss: #02 'Then, he gives them one strange rule' joins on 'one', not on the verb 'gives' (-13 f). Verbs of giving/telling may defer to the object phrase; this needs out-of-sample checks.
Earlier sets still pass: CASES 8/8, OOS 2/3. classpick.py has not been updated yet; it still needs the 'board/sign' and 'pronoun reveal' facts.
