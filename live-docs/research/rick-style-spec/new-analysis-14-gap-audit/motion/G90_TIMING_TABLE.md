# G90 VERB TIMING TABLE: key pose vs the narrated word (Rick, all traced classes so far)
Dec 7 2026 ~11:49Z. Generator for INFERRED moves: find the class nearest to the new verb, take its offset/duration/hold, then build the pose from the pose library. f = frames at 30 fps; "word" = ASR word onset in the json3 captions (which Rick's captions follow to 0/-1 f, G76a).
Sources: G64 (32 verbs, 10 fps), G66/G67 walk, G71 turns/stand/hits, G74 holds, G75 gestures, G78 startle/cheer, G80 turns, G82 fall, G83 drink/run, G84 airborne, G85-G89, G90 put-down/grab (below).

| class | which word | key pose lands | move length | after the key | n | doc |
|---|---|---|---|---|---|---|
| point / indicate | the word it refers to | -4..-3 f (BEFORE) | face 1 f ahead, 1 in-between | held to the phrase end | 2+cat | G87 |
| throw / flick / release | stressed word | release -3..-2 f | wind-up 1 f (flick) to 3 f (toss) | follow-through held 10 f+ OR 2 f snap back | 2 | G89 |
| gesture (shrug, open palm, present) | its word | -3..+3 f | rise 3 f energetic / 5-6 f calm, on ones | end pose held while the face acts; return 2-3 f on the next phrase or the cut | 12 | G75 |
| startle | the shock word | face 1-2 f before, body pose ON the word | 1 in-between | FREEZE; hat flies 10-17 f, sweat on the pose frame; group stagger 3-4 f | 6 | G78 |
| cheer | its word | on the word | 1 in-between | held with a bounce, no auto return | 3 | G78 |
| hit with a tool | verb | contact the frame after a single swing frame, ON the verb | 1 swing frame (+1 back-swing) | overshoot hold 5 f+, face back to deadpan 6-8 f later | 2 | G71 s8 |
| contact action (grab, press, pick up, hit a person) | OBJECT noun (first word of the object phrase); G91 | +0..+9 f after the noun (= ~+0.25 s after the verb, G64) | 3-6 f reach | hold on the end-state word | 32 (10 fps) | G64 |
| reach / press | verb | -5..+8 f | lean + arm within 0-1 f | balance arm sticks out behind | 4 | G75 G79 |
| effort (push, pull, drag, rip, climb) | verb | dissolve (~6 f) lands ON the strained END pose | none shown | body holds; strain = camera + FX + face; travel = slide or crane | 4 | G85 |
| tool cycle (saw, stir, knit) | verb ... stressed noun | 2 strokes, period ~14 f; FX on the noun | 0.5-0.7 s | tool holds, face acts | 1+cat | G88 |
| drink / sip | none needed (rides the phrase) | up in 2-3 f | cup covers the mouth | held sip, head/cup creep ~1 deg/f, eyes act; down 2 f on the next phrase | 3 | G83 |
| turn 3/4 <-> front | phrase start / listener cue | 2-3 f | head and torso same frame | group stagger 2-5 f | 6 | G80 |
| head turn to back | cue word | blink-dip 2 f, then sphere in-betweens 45/70/100 deg on ones | 4-5 f | torso swaps on the last frame | 2 | G71 |
| stand up | verb | 3-4 f energetic / 6 f calm | - | - | 3 | G71 |
| flop / sit | verb | on the word, squash 1 f | 3-4 f | - | 2 | G71 |
| fall | verb | tilt starts on it, impact ~13 f later | torso first, legs late | hat hangs 0.6-1 s, lands ~19 f after impact | 1 | G82 |
| knocked flying | the hit | contact frame = star; victim exits 4-6 f at ~45 deg/f | - | hitter holds the follow-through; next victim ~10 f later | 1 | G84 |
| run past the lens / exit | verb | covers frame in 6-10 f | - | - | 1 | G83 |
| vehicle jolt | sound/bump word | 2-3 f tilt 3-5 deg and back | - | riders rigid, props spill | 1 | G86 |
| put down / hand over | the object noun | object placed by the cut or on the noun; arm retracts in 3 f about 0.3 s later | - | object stays world-anchored | 1+cat | G90 |
| prop eruption (quantity payoff) | quantity word | face wide 1 f before the burst, joy +5 f | burst on ones | camera pulls back to reveal bystanders | 1 | G88 |
| hold (no verb) | - | - | - | body frozen 12/12, face swaps 10/12, camera always moves | 12 | G74 |

## Patterns (the generator's rules of thumb)
1. Things that POINT AT or SEND something (point, throw, flick, offer) land 2-4 f BEFORE their word: the viewer sees the action, then hears it.
2. Things that HIT or TAKE (strike, grab, pick up) land ON or after the verb (+0 to +7 f): the sound/word confirms contact.
3. Effortful or long actions are never shown as a cycle: either 2 strokes then hold (tools) or a cut/dissolve onto the end pose (effort, travel).
4. Every move ends in a HELD pose; returns happen on the next phrase or are hidden by the cut. Bodies freeze; faces, camera and FX keep moving.
5. The face leads the body by 1-2 f in every emotional move (startle, point, eruption).
6. Moves on ones for in-betweens; holds and normal acting on twos (T024).

7. (G91 blind test 3) Take/grab contact anchors on the object noun, not the verb; the verb word gets the face/FX power-up. Rick often skips the grab and shows the object in use, or whips to a close-up for the contact.
