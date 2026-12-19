# G119 Self-touch gestures (Dec 7 14:51Z)
Bursts (30 fps, /root/g61/v119): #02 53.8 hand to temple ('swore'), #03 36.8 hand on cap top (head scratch / "something comes"), #05 39.9 wipe eye with a bill then bill to forehead ('feels'/'bad'/'taking'), #01 27.0 hands at mouth ('snap'). n=4 (+ catalog rows: #03 15.5 hand on hip, #05 26.0 hand near mouth, #07 hand at holster).

| case | rise | lands vs word | contact | hold / exit |
|---|---|---|---|---|
| #02 temple | 3 f (1 in-between) with a blink under the swap | rise starts +3 f after 'swore', lands +5 f | near arm, forearm vertical, mitten on the head edge at EYE level, overlapping the outline ~0.1-0.15 HW; head tilts ~5 deg into the hand | held to the end of the next phrase (1 s+), body frozen |
| #03 cap top | pre-posed at the cut (shot opens with hand already on the head) | - (G93 prepose) | mitten on the head/cap top edge, elbow out wide, near arm | held the whole shot (25+ f) while the camera settles |
| #05 eye wipe | 5 f (calm), face swaps to cry 1 f before the arm moves | lands +5..+6 f after 'feels' | held prop (bill) pressed on the eye, mitten hidden behind it, head turns ~10 deg into it; small rocking while held | on the next phrase ('taking') hand slides UP to the forehead in 4 f with a face swap to smug, held |
| #01 mouth | 2-3 f, both hands | on 'snap' | both mittens together just below the mouth, covering the chin edge | held to the end of the sentence, then back on 'twig.' |

Grammar: same as G75 gestures: face leads 1 f, 1 in-between on ones (3 f energetic, 5 f calm), lands 0..+6 f after the verb/emotion word (feeling words land later than action words), END POSE HELD to phrase end while the face acts; the next phrase slides the same hand to a NEW contact point (no return to rest in between); far arm stays hidden/down. Contact = mitten overlapping the head outline 0.1-0.15 HW (never floating outside, never fully inside the face).
Ours (teacher_arm_pose_*): have scratch, hands_head, chin, chin_hi, palm, belly, akimbo. MISSING: temple (eye-level side of head), eye/brow wipe (hand or held prop on the eye), hand-over-mouth (both hands), forehead slap/hold. Also no "slide to the next contact without returning" chain; combos return to hang (rule 623 card covers the return timing).
No new rule (G75/623/626 cover timing). Pose gap: 4 cards to trace for the Reykjavik pose library (temple, eye_wipe, mouth_cover, forehead).

## G120 cards (Dec 7 14:57Z)
Kit gap-audit/kit/touch120/selftouch_cards.py (+ t120.py probe still), sheet A/characters/g120_selftouch_cards_v1.jpg (top Rick #02 54.0 / #05 40.3 / #05 40.8, bottom ours temple / eye_wipe / mouth_cover / forehead).
Lesson: Rick self-touch ELBOWS sit out beside the body at/below the shoulder and the forearm rises along the OUTSIDE of the head; the arm never crosses the face (only the mitten / held prop does). Plain 2-link IK put the elbow up at head height or across the face, so the cards use fixed elbow points (ELBOW dict) and lengths derived from them.
Still off: cast.pose_arm draws one bowed noodle, so the bend reads ~0.1 m higher than Rick's low elbow; head tilt into the hand (5-10 deg) is not applied; mouth_cover is inferred (no clean Rick sample: #01 27.3 was a cigarette, not a mouth cover). Add the 4 names to FRONT_POSES.


Correction (G121, 15:05Z): the #02 temple touch has NO head tilt (eye-line probe 0.2-0.8 deg). Head tilt 8-12 deg applies only when the hand/prop presses the eye or ear (#05 eye wipe, #13 phone).
