# G101 Class picker for the verb planner (plan92/classpick.py)
Dec 7 2026 12:40Z. G93 and G100 showed the planner's timing is right once the class and anchor word are right; every miss came from choosing the wrong class or the wrong anchor word. The picker turns shot-plan facts into a class and anchor.

## Inputs (facts our builder knows from its own shot plan)
- verb
- object phrase words
- held: the prop is in hand at the cut
- on_screen: the object is visible at the cut
- mass: a stream or plural mass (bills, sparks, water)
- self_body: the object is the actor's own body part or a detail to look at
- cut_gap: frames from the shot start to the anchor word
- receiver: someone receives the object

## Ordered decision table (first match wins)
1. mass -> **shed**: a continuous stream from the cut through the phrase.
2. Not on screen -> **reveal**: the camera brings the object in ~1 f before its noun.
3. self_body -> **present**: a camera push-in; the hand stays put.
4. Held prop, not a send or offer verb -> **glint**: FX on the noun, no body move.
5. cut_gap <= 30 with a point, offer or hold verb -> **prepose**: the pose arrives with the cut; the anchor gets a face accent.
6. Send verb -> **throw**: the prop exits or lands on the stressed word.
7. Offer verb with a receiver -> **offer**: keyed on the first content word of the object phrase (the stressed adjective).
8. Take verb -> **take**: on the object noun.
9. Point or see verb -> **point**: keyed on the first content word of the referring phrase.
10. Put or press verb -> **gesture**: contact on the end word.

## Result
12/12 on the G93 and G100 cases, but this is **IN-SAMPLE**: the table was built from those same cases. It needs a third fresh-clip test (G102) before it can back a rule.

Rows 1-3 matter most. In each of them Rick moves the camera or the FX instead of the body, which matches the G85 finding that Rick never shows the effort cycle.
