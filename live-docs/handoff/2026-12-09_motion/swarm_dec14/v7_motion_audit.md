# Motion audit: pilot v7 clips vs Rick (@RicksClips3000)

Scope: motion only (not set dressing, FX or camera). Our clips are 2 s each (60 frames; S08 is 52), 30 fps, 1440x2560.
Frame numbers below are 0-based clip frames (`f0` = first frame of the mp4). Rick frame numbers are absolute frame indices in the source mp4 at 30 fps.
Rick spans checked frame-by-frame (every 2nd frame): #03 f0-58 (sawing crouch), #03 f420-478 (bowler man leans in to camera), #03 f930-988 (newspaper hold), #04 f210-268 + f300-358 (captain talks, cook holds pot), #04 f1320-1378 (cook stirs), #12 f150-208 (boss walks employee), #12 f450-508 (boss opens gift box), #22 f270-328 (commander enters, driller reacts), #22 f870-928 ("throws his coat"), #24 f750-808 (pedestrian crosses street).

Honest caveat: Rick also holds static poses a lot (#03 f940-988 newspaper man barely moves; #22 f870-908 the soldier only changes his face). What separates him from us is not "more motion everywhere". It is (a) bodies that bend and lean, (b) hands that stay on the props they move, (c) heads that turn toward the event, and (d) quick 4-6-frame pose changes into held poses that still have a head tilt or a face change.

Working files: contact sheets `sheet_*.jpg` (ours, every 2nd frame), `z_*.jpg` / `ev_*.jpg` (close strips), `rk_*.jpg` (Rick spans), `rick_ov_*.jpg` (Rick 1 fps overviews), `cmp_*.jpg` (side-by-side sheets for the top 4).

---

## Per-clip fault log

### S04_0177 (harbour man, customs booth; notice gets slapped on the booth)
| # | Frames | Fault | Rick instead | Sev |
|---|---|---|---|---|
| a | f0-59 | The harbour man stands bolt upright with both arms pinned to his sides for the whole 2 s. The only changes are a blink and an eyebrow change (f26-28). No head tilt, no weight shift. | #04 f210-322: the captain's arm keeps moving through the line (hand up at collar f214-228, gesturing again f300-322). His head and moustache move too. | 4 |
| b | f0-20 | A paper notice bursts and lands on the booth beside him. He does not turn his head or eyes toward it and does not flinch. | #22 f276-292: the driller's head turns from the box to the commander as the commander enters. #12 f176-190: the employee's head snaps toward the boss and his eyes go wide. | 4 |
| c | f0-59 | Torso is a rigid vertical capsule and the legs are straight parallel sticks. No knee bend and no hip or waist pivot. | #03 f420-470: the bowler man leans his whole body about 30 degrees into the lens, then snaps back upright. | 3 |

### S04_0237 (harbour man, push-in; red X crate; he points)
| # | Frames | Fault | Rick instead | Sev |
|---|---|---|---|---|
| a | f0-43 | The frozen stance continues (about 3.5 s with S04_0177). Only the mouth and brows change. | as S04_0177 a | 4 |
| b | f44-59 | The pointing arm is a straight, rigid line that comes out horizontally at hip height toward the X crate. It has no elbow bend, no shoulder lift and no body turn. | #04 f300-322: the captain's gesture arm bends at the elbow, the hand rises to face height, and the head tilts with it. | 3 |
| c | f44-59 | He points at the crate but his head and eyes stay locked on camera. He never looks at what he is pointing at. | #22 f282-300: the driller looks up at the speaker. #24 f760-768: the pedestrian turns his head to the car. | 4 |

### S06_0304 (bookseller raises books; fishwife beside; crate)
| # | Frames | Fault | Rick instead | Sev |
|---|---|---|---|---|
| a | f0-50 | The bookseller's arm holds the book stack overhead for about 1.7 s with no secondary motion (no bob, no wrist change, no body lean under the weight). | #03 f0-58: the sawing arm cycles continuously, the head bobs, and the body is crouched over the work. | 3 |
| b | f52-59 | The books drop from overhead to below the hip in about 7 frames along one even arc. The arm then sweeps diagonally across the whole torso to the opposite hip (f57-59), so the limb is drawn across the body like a sash. There is no anticipation and no settle. | #03 f462-472: a big pose change happens in 4-6 frames, eases into the new pose, and is then held. | 3 |
| c | f53 | The books sit beside his head with no visible arm or hand connecting to them for a frame. They read as floating. | #12 f450-482: the boss's hands stay on the box edges the whole time, including while the lid opens. | 4 |
| d | f0-59 | The fishwife never touches or handles the crate the story gives her. Her hands are not visible doing anything. She only changes expression. | #04 f210-358: the cook's hand stays on the pot handle throughout and then tips the pot to pour (f330-358). | 4 |
| e | f40-59 | The fishwife's head overlaps or interpenetrates the bookseller's head. The two characters share the same space. | #04 f210-268: the captain and cook overlap in depth but read as two separate bodies, side by side. | 2 |
| f | f0-59 | Both characters are upright capsules on straight legs, with no lean toward each other while talking. | #12 f150-170: the boss walks the employee with an arm around him and both lean. | 3 |

### S08_0489 (bookseller alone, book in hand, snow/fluff)
| # | Frames | Fault | Rick instead | Sev |
|---|---|---|---|---|
| a | f0-7 | The book jumps from his left hand at knee level (f0-3) to centre (f4-5) to his right side at chest height (f6-7) as the arms snap into a crossed pose. Over 3 frames there is no readable hand path. The book effectively teleports between hands. | #12 f456-466: the hands stay on the box while it opens. #04 f1330-1360: the hand stays on the spoon while stirring. | 4 |
| b | f7-51 | After the snap the arms stay locked in the crossed pose for about 1.5 s. The head does tilt and the face changes (f20-30), which helps, but the body and arms are dead. | #03 f420-470: the face, a whole-body lean and the head all move. | 3 |
| c | f7-21 | The legs go from feet-together (f7) to a wide stance (f21) without a step. This reads as the feet spreading or sliding. The camera is moving at the same time, so this is low confidence. | Rick re-stances with a visible step (#22 f280-290, the commander steps in). | 2 |

### S11_0690 (postman walks, throws mail; grandma and boy at the house)
| # | Frames | Fault | Rick instead | Sev |
|---|---|---|---|---|
| a | f14-19, f47-51 | The letter appears above the postman's cap and rises from his head. It does not leave his throwing hand. The right arm makes only a small forward flick and never carries the letter. | #22 f914-928: the thrown coat starts at the body and the arc reads from its source. | 5 |
| b | f6-59 | Walk: the legs swing like compass sticks with no knee bend at the passing position. The torso stays upright with no bob, tilt or squash. The case hand is rigid at his side. | #12 f190-200: the knees bend in the walk. #24 f750-762: the pedestrian's body tilts and bobs, a knee bends, and the arm swings. | 3 |
| c | f6-59 | The postman faces the camera the whole time. His head never turns toward the house, the mailbox or the grandma he is throwing to. | #24 f760-768: the pedestrian turns to the car. #12 f176-190: the employee turns his head to the boss. | 4 |
| d | f38-42 | The grandma's arm swings out horizontally and passes behind or through the red mailbox post. | Rick keeps limbs clear of props, or puts the hand on them (#04 cook and pot). | 3 |
| e | f46-59 | The grandma's raised fist or wave is held completely still for about 0.5 s with no wave oscillation. Her eyes do not follow the incoming letter, and there is no reaction when the letter "poofs" at the house (f51+). | #22 f282-300: the listener reacts to the event with a head turn plus a face change. | 3 |

---

## Ranked top-8 motion gaps (severity x frequency; frequency = clips affected out of 5)

| Rank | Gap | Sev | Clips | Score | Evidence |
|---|---|---|---|---|---|
| 1 | **Rigid upright capsule bodies.** No waist bend, lean, crouch or knee bend in any pose or walk. | 4 | 5/5 | 20 | All clips. Rick: #03 f420-470, #03 f0-58, #12 f190-200, #24 f750-762. Sheet `cmp_1_rigid_body.jpg` |
| 2 | **Talkers and listeners with pinned arms** for 1.5-3.5 s (only the face moves). | 4 | 4/5 (S04 x2, S06 fishwife, S08) | 16 | Rick #04 f210-322 captain gestures every line. Sheet `cmp_2_frozen_talk.jpg` |
| 3 | **No look-at or reaction.** Heads stay locked frontal when pointing, throwing, or when something lands nearby. | 4 | 4/5 (S04 x2, S06, S11) | 16 | Rick #22 f276-292, #12 f176-190, #24 f760-768. Sheet `cmp_3_no_look.jpg` |
| 4 | **Props are not driven by hands.** The letter spawns from the cap, the book teleports between hands, the books float by the head, and the fishwife never touches the crate. | 5 | 3/5 (S06, S08, S11) | 15 | Rick #12 f450-482, #04 f1320-1378, #03 f0-58. Sheet `cmp_4_hand_contact.jpg` |
| 5 | **Straight-stick robotic limbs.** Rigid horizontal pointing arm, compass-leg walk, no elbow or knee bends. | 3 | 3/5 (S04_0237, S06, S11) | 9 | Rick #04 f300-322 bent-elbow gesture; #12 f190-200 knees |
| 6 | **Big moves on one even arc with no anticipation or settle**, plus snap-swaps that lose the hand path. | 3 | 2/5 (S06 f52-59, S08 f0-7) | 6 | Rick #03 f462-472: a 4-6-frame eased change, then a hold |
| 7 | **Limb or body interpenetration.** Arm drawn across the whole torso, grandma's arm through the mailbox, heads overlapping. | 3 | 2/5 (S06, S11) | 6 | Rick #04 f210-268: overlapping characters stay readable |
| 8 | **Dead holds.** A raised arm or fist frozen with zero secondary motion (books overhead about 1.7 s; grandma's fist about 0.5 s). | 2 | 2/5 (S06, S11) | 4 | Rick holds keep a head tilt or face beat: #03 f440-466 |

Not claimed: I could not confirm foot sliding in the S11 walk, because the road has no texture and the camera tracks with him. S08 c is low confidence for the same reason.

## Fix direction (brief)
1. Add a spine/hip pivot and knee bend to the character rig. Add a "lean-in" pose and a "crouch over prop" pose to the pose library. For walks, add a torso bob and tilt.
2. Give the talk layer an automatic arm-gesture track: one gesture per phrase, hold, return. Give listeners a secondary layer of head tilt and hand on prop or hip.
3. Add an automatic look-at: on any event (prop lands, point, throw target, speaker change), turn the head toward the target 2-4 frames before the event, plus a face beat.
4. Parent props to hand bones for the full duration of hold and throw, and release them on the arm's extension frame. Never spawn a prop from the head origin.
