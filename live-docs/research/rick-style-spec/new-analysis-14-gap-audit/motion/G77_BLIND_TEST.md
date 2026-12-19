# G77 Blind test 2 (Dec 7 ~10:35Z): predict untraced Rick actions from the grammar, then look

Predictions written BEFORE viewing (verb + word time only, from verbs.json):
- P1 #04 27.60 "waves": gesture mode. Face swap on the word; arm rises in 3 f, onset -3..+3 f; hand waves on ones (side to side every ~3-4 f); body still, no lean; end pose held to the next phrase; slow camera push.
- P2 #18 25.64 "kicks": phrased hit (M2). Anticipation 5-14 f (leg drawn back, lean back ~10-15 deg), contact ~+0.25 s after the word (~+7 f), 1 swing frame, FX/impact on the contact frame, hold >= 5 f, deadpan/reaction face ~7 f later.
- P3 #21 4.64 "climbs": travel (M3). Alternating reach-and-pull steps of ~6-11 f each; camera tilts or cranes with the climber; key pose within -0.2..+0.3 s of the word.

## What Rick did (30 fps strips, kit gest75 bt*.jpg, ASR word times from json3)
- #04 27.60 "waves" is a NOUN ("in the waves"): no person; the ocean surge rises over the ship on the word (f10-18). Detector false positive, but the noun is still pictured literally on its word.
- #18 25.64 "It kicks the front door in": pill army marches toward the door while the camera pushes in (travel + push from "kicks"); the kick itself is never shown; the door is already burst open on "in" (26.48 s, 0 f) and the camera flies through it into the corridor on "and rips". P2 (contact ~+7 f after "kicks") WRONG.
- #21 4.64 "He climbs out holding his neck": dissolve to an observer POV through the other car's windshield on "climbs" (+4 f); the driver is already out beside his car on "out" (-2 f), small in frame; no climbing steps shown. P3 (reach-pull steps) WRONG.

## Score and lesson
My quick predictions used the generic mode guesses and scored 0/2 on the valid cases. The approved rules would have got both right: 613 "the held END pose lands on the word that names the end state" (door open on "in", man out on "out") and 612 lists "climbs out" as M1 SNAP+HOLD. 615: the camera goes to the aftermath (fly through the door).
Builder lesson (no new rule): for phrasal verbs (kick in, climb out, pick up, knock over) put the key frame on the PARTICLE word; the verb word itself gets the cut or the approach. The verb detector must check the word sense (noun "waves", idiom "kicks in"). Shot change at +4 f (#21) sits just past 613's -0.3..+0.1 s window: keep the window, note one dissolve at +0.13 s.
