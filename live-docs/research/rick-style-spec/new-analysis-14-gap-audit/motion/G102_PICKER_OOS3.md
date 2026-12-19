# G102 Third out-of-sample test: classpick + planner
Dec 7 2026 12:40Z. Predictions written BEFORE reading the frames. Facts come from catalog notes only. Hit = right class and key within 3 f.

| case | pick | key (frame) | why |
|---|---|---|---|
| P1 #08 card slid across counter | gesture on 'stranger' (1.80) | key 54 | put-down/press contact on the end word (G93 O5) |
| P2 #06 presses button | gesture on 'it,' (40.56) | key 1217 | put-down/press contact on the end word (G93 O5) |
| P3 #08 landlord hand out to woman | prepose on 'rent' (9.10) | key cut | pose arrives with the cut; anchor gets a face accent (G93 O1, G100 O7) |
| P4 #08 holds savings book open to lens | offer on 'one' (56.60) | key 1699 | on the stressed word of the object phrase (G93 O4, G100 O10) |
| P5 #10 holds death certificate | glint on 'death,' (40.76) | key 1223 | held prop named: FX on the noun, no body move (G93 O6) |
| P6 #08 pushes coin into slot | gesture on 'pays' (48.60) | key 1458 | put-down/press contact on the end word (G93 O5) |

## Results (traced from 30 fps bursts)
| case | Rick | score |
|---|---|---|
| P1 #08 1.8 | No hand at all. A close insert of the memory card is followed by a whip/pan on 'to a', and the receiver (the stranger) is revealed on 'stranger' at 0 f. | Class MISS (a reveal, not a gesture); the anchor and timing are right. My fact on_screen=True was wrong, because the receiver was off screen. |
| P2 #06 40.2 | Eyes squeeze on 'breath'. A lean onto the button lands at 40.07-40.10, -2..-3 f before the VERB 'presses'. The pose holds through 'it.', and the eyes peek on 'nothing' (+5 f). | MISS (-14 f): a pronoun object means the press keys on the verb. |
| P3 #08 9.1 | Dissolve 8.60-8.83 onto the landlord's arm already out (pre-posed). The woman's face goes worried +5..+7 f after 'rent'; the landlord's mouth opens on 'birthdays'. | HIT (pre-posed at the cut) |
| P4 #08 56.6 | Dissolve 55.93-56.03 onto a close-up with the book already open (pre-posed). The camera pushes into the book, and on 'good' the 2018 row glows at 0 f. | MISS (picked offer). The real pattern is pre-pose + camera push + FX on the stressed adjective. The cut_gap fact was missing. |
| P5 #10 40.8 | Dissolve 40.17-40.33 onto the certificate already held. The camera pulls back to reveal the smug face and the cash; a wink at 40.87-40.93, +3..+5 f after 'death,'. No glint. | NEAR (no body move is right; the accent is a face wink, not an FX glint) |
| P6 #08 48.6 | An insert shows the card pushed into the slot ON 'ever' (48.00, the sentence stress, 0 f). The camera then pulls back to reveal Jerry, whose eyes go wide on 'pays' (+1..+3 f). | MISS on the anchor (put-down on the stress word, 18 f early); the class is right. |

**Score: 1 hit, 1 near, 4 miss.** G93 scored 3/6 and G100 1 hit + 2 near.

## What this test teaches (more than the score)
1. **The facts decide.** Three of the four misses came from facts I guessed from catalog text: the receiver off screen, the cut_gap, and the stress word. Our builder's own shot plan knows these exactly, so the picker should be fed the plan, not guesses.
2. **Rick's dominant pattern for contact with a held prop is "insert or pre-pose, then the camera moves, then the face accents".** This held in 5/6 cases. The hand contact sits in a close insert (P1, P6) or is already done at the cut (P3, P4, P5). The narrated word gets a camera pull-back or push, or a face swap at +1..+5 f, or an FX on the stressed adjective.
3. **Contact verbs with a pronoun object** ('presses it') land -2..-3 f before the VERB, like the send verbs in G87/G89.
4. **Put-down lands on the sentence stress** ('best birthday he EVER had'), not on the verb.
5. **Pre-pose outranks glint.** A held prop with a cut <= 30 f before the anchor gets a face accent, not an FX.

classpick.py has been changed to match: prepose now comes before glint, PLACE verbs are added to prepose, there is a new pronoun rule (gesture_verb), and a stress input for put-downs. It still scores 12/12 in-sample on the old cases. The picker's real accuracy needs scoring on OUR shot plans, not on catalog prose.
