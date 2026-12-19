# G91 BLIND TEST 3: G90 timing table vs untraced Rick actions
Dec 7 2026 11:52Z. Predictions were written BEFORE looking at the frames (words from json3 only). Score: hit = within +-3 f of the prediction; near = 4-6 f; miss = beyond that.

## Predictions
| id | clip | words (onset s) | class used | prediction |
|---|---|---|---|---|
| P1 | #07 13.6-15.0 gun draw | grab 13.80, for 14.12, your 14.24, gun 14.36, faster 14.64 | take (contact +0..+7 f after verb) + hit-like jerk on the object noun | hand on the gun at 13.87-14.03; gun jerked up within +-3 f of "gun" 14.36; end pose held |
| P2 | #24 29.8-31.2 axe grab | grabs 30.10, an 30.40, axe 30.50, off 30.80 | take | hand on the axe 30.10-30.33; axe up (end state) by "axe" 30.50 +-3 f; held, no return |
| P3 | #19 21.8-23.8 tiny token | tiny 22.48, plastic 22.84, tokens 23.28 | present/indicate (lands BEFORE the noun) | token shown/held up at 23.15-23.18 (-4..-3 f of "tokens"); face 1 f ahead |
| P4 | #13 11.6-13.0 phone grab (unnarrated) | dad 11.68, pretty 12.12, sure 12.48, losing 12.92 | gesture riding the phrase | reach 3-6 f, phone at the ear on a stressed word (sure 12.48 +-3 f), held |

## Results (30 fps bursts /root/g61/gr90 b07 b24 b19 b13, read after the predictions)
| id | what Rick does | score |
|---|---|---|
| P1 #07 | Shot opens on a dissolve. On "grab" (13.80) the face blinks and goes wide (+2 f). The arm flexes out to the side with a dust burst at the feet, and a golden aura erupts (+3 f on). Eyes glow on "for/your". A camera WHIP into a holster close-up lands ON "gun" (14.37); the hand closes on the gun at 14.40-14.47 (+1..+3 f) and a flash fires at 14.50. | contact prediction MISS (I put it on the verb; Rick puts it on the object noun). The jerk on "gun" is a HIT (+1..+3 f). |
| P2 #24 | Furious walker, debris flying. The grab itself is NOT shown. The axe appears in the air at the left at 30.60-30.77, +3..+8 f after "axe" (30.50). | NEAR / unclear (the grab is skipped and the object is shown in use) |
| P3 #19 | Clerk hands it over on "few". The customer takes it and brings it to his chest +4..+9 f after "tiny" (22.47), the first word of the object phrase. Face goes happy-closed at the same time. Held through "tokens" (23.28), with no show-off at the noun. | MISS (I predicted a present-before-noun pose; it is a take on the object phrase) |
| P4 #13 | Phone lifted from 12.10. Phone at the ear with the head tilted at 12.37-12.43, -3..-1 f before "sure" (12.47), held to the end. Reach ~8 f (calm). | HIT |

Score: 1 hit + 1 partial hit (P1 jerk) + 1 near + 2 misses on placement.

## Correction to the table (G90)
- TAKE/GRAB contact anchors on the OBJECT noun or the first word of the object phrase (+0..+9 f), not on the verb. G64's "+0.25 s after the verb onset" is the same fact seen from the verb, because the object usually follows the verb by ~0.2-0.4 s. In a long phrase ("grab for your gun") the verb word gets the face/FX power-up and the contact waits for the noun.
- Rick often skips the grab entirely and shows the object already in use (#24) or cuts/whips to a close-up for the contact (#07).
- Calm unnarrated actions (phone to ear) ride the phrase and land just before a stressed word (-3..-1 f), with a slower 8 f reach.
