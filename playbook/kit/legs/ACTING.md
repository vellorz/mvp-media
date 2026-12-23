# ACTING: from a script line to a move
Written by `actline.py page` from acttable.py, change it there. Rick column = video + frame (263 moments, 18 videos, 7 crowd scenes, one reader). Works on the videokit people (rig.py) and on finished Lisbon scenes (perf.py).

## 1. Per line, before building: LINES.json (example for the actions only: demo_bakery.py, its pace is refused)
1. **Change**: who gets, loses, learns or feels something? That person acts. Nobody: row `fact`, move the camera or the thing instead.
2. **Row** (`type`): fits the change, not the verb. None fits: add a row, do not bend one.
3. **Why**: "he wants ..., so he ...". No sentence, no move.
4. **Thing**: the body turns to it and touches it. It stays with its holder until a line hands it on.
5. **Other one**: answers 4 to 24 frames after the cause and looks at it. Everyone else: a reason to be still.
6. **Joke**: one line in six shows a result the words leave out, on the thing itself.

7. **Pace** (`pace`), from Rick's measurements only: 3.4 to 4.1 words a second, no pauses added between lines. 10 to 21 places a minute, middle one 3 s, 9 in 10 under 9 s, the first left within 10 s. One framing 7 s at most, 7 or more framings in the first 15 s. A story in one place gets short cutaways to other places. An action that needs longer than its words is cut down to its key poses; the voice never waits for it.

## 2. Rows
| type | line says | he does | the other one | clock | Rick |
|---|---|---|---|---|---|
| want | wants, needs, dreams of | body goes to the thing, hand starts for it and stops halfway | pulls it in, shoulder between | say | 09f288 06f48 03f420 |
| ask | asks, begs, please | open palm low, head tilts, small body | looks at the hand, then up, body still | say | 11f750 08f2058 12f1206 |
| offer | offers, pays, bets, price | brings the thing from the body up between both, holds it still | eyes drop to it, wait, flat look up | show | 16f6 16f666 05f1128 |
| refuse | no, never, refuses | face shuts first, shoulder turns away, thing goes out of reach | stays out there one beat, then sinks | say | 10f636 04f318 03f593 |
| order | orders, yells, sends | leans in hard, arm points at the job | jerks back, then moves | snap | 04f198 04f426 10f600 |
| argue | you go, no you go; it was you | knee gives, body sinks, then the fist comes up | leans away, answers after him, never with him | say | 35f839 10f600 07f954 |
| take | grabs, steals, bites, just takes | small pull back, then the whole body goes in 3-5 frames | sees it 6 frames late, too late to stop it | snap | 16f942 07f1206 06f1176 |
| give | gives, hands over | holds it out until the other hand has it, both on it 4 frames | hand meets it halfway, eyes on it | say | INFERRED |
| work | builds, digs, cooks, repairs | loads 6 frames back with the trunk, strikes in 3, weight goes with it | holds the job or the tool, or watches the spot | work | 01f0 01f450 10f1710 |
| carry | carries, pushes, heavy | trunk leans against the load, knees bent, short steps | takes the other end or gets out of the way | work | 16f828 13f1650 15f1230 |
| wait | waits, hours, in line | planted; one small business tied to the wish | also planted, own business, not the same | hold | 10f1178 17f504 12f1056 |
| arrive | comes, walks in, meets | steps in, stops, only then looks and speaks | head turns about 8 frames later, body after it | say | 12f894 09f1554 11f1272 |
| leave | walks out, gives up, goes home | one last look, shoulders turn, then the feet | watches him go, no step | sink | 11f186 11f258 14f1356 |
| search | looks for, checks, measures | trunk bends to the thing, eyes narrow, hand near it | follows his eyes to the same spot | say | 03f420 13f108 06f1254 |
| find | finds, there it is | eyes go round first, then the thing goes up to them | leans in to see it too | snap | 11f384 09f912 14f540 |
| realise | finds out, then he sees, wait | stops dead, two blinks, eyes widen, body comes up slowly | already knows: looks away | sink | 09f60 05f1836 02f1128 |
| doubt | really? suspicious, strange | head tilts, one brow up, hand on the hip | keeps smiling half a second too long | say | 13f528 09f480 03f498 |
| explain | because, you see, this is how | thing at chest height, other hand marks it, small nods | looks at the thing, not at him | say | 10f768 02f120 12f1608 |
| scheme | plan, secret, trick, whispers | bends close, eyes go sideways first, hand hides the mouth | leans in, then a slow grin | say | 17f726 05f264 01f810 |
| lie | pretends, claims, swears | smile too big, eyes away, the proof goes behind the back | leans in, one brow up | say | 01f586 11f96 13f60 |
| show_off | best, first, perfect, proud | slow: chest opens, thing goes up into the light, held | eyes follow it up | show | 17f24 16f42 16f1062 |
| win | wins, works, cured, rich | knees give, then everything goes up; done once | caught up in it a beat later, or the loser goes flat | snap | 09f1302 08f1206 08f2022 |
| fail | loses, broke, nothing left | looks at it, nothing for half a second, then the air goes out | steps back half a step, or gloats | sink | 07f594 08f2202 08f1560 |
| hurt | hits, breaks, pain, sick | snaps away from the cause, hand to the spot, eyes shut | flinches with him, smaller | snap | 18f42 15f210 09f234 |
| afraid | scared, danger, risk | gets small: leans off, arms in, one sweat drop | does not see the danger yet | snap | 18f204 03f90 10f1266 |
| startle | suddenly, bang, wakes | face, then shoulders up, then one step off, looks at the cause | turns to it 4-8 frames later | snap | 13f1170 06f1884 11f1272 |
| angry | furious, had enough | goes still, colour rises, hand to hip, then it blows | the face goes first, then a step back | hold | 03f498 03f510 24f873 |
| mock | laughs at, jokes | head thrown aside, trunk rocks 2-3 times | stays flat; that is the joke | hold | 05f126 14f690 01f640 |
| shamed | laughed at, caught | holds still, eyes go down, shoulders after them | the crowd turns to him one by one | sink | 03f1380 14f1356 11f852 |
| greet | hello, thanks, bye | hand up by the head, small nod, down again | answers after him, smaller | say | 01f122 07f348 15f102 |
| comfort | loves, helps, family | goes beside him, same height, hand on him | leans a little against it | sink | 08f2202 06f1950 |
| tired | all night, exhausted, sleeps | lids first, head sinks, jerks up once | goes on with his thing | sink | 13f1140 10f1488 14f996 |
| eat | eats, drinks, tastes | head goes to the food as the hand comes up, chew, then the verdict in the face | waits for the verdict | say | 18f12 04f1452 03f376 (chew INFERRED) |
| decide | so he, all right then | eyes shut a moment, jaw sets, one nod, then he goes | sees it coming | say | 01f438 06f1176 07f1428 |
| guard | hides, locks, keeps secret | body goes between the thing and the others, looks over the shoulder | stretches to see past him | say | 10f450 06f60 01f810 |
| admire | amazed, the crowd watches, famous | stops, face opens, body rises a little towards it | enjoys being looked at, or takes no notice | sink | 06f498; hold INFERRED |
| idea | has an idea, remembers, thinks | eyes leave the thing and go up, small tilt, then the finger comes up | waits for it, looks at him | say | 18f354 02f1584 06f642 |
| sorry | sorry, begs pardon | takes the hat off or puts the thing down first, then bows | does not answer at once | sink | 16f498; bow INFERRED |
| admit | never, not really, he had no idea | short shrug, eyes stay on the asker, back to what he did | face falls 8 frames later | snap | 01f604 11f186 |
| attack | shoots, fights, chases | braces first, back foot out, then the blow comes with the trunk | goes down or away before he looks back | work | 07f414 15f864 17f150 |
| catch | arrests, locks up, stops him | hand on collar or arm first, then pulls him along | feet stay behind, body goes, looks at the hand | snap | 04f198 07f1206; pulling INFERRED |
| travel | goes far, days, across the country | walks, one bob a step; load and mood show the distance | goes with him, own step | work | 02f1458 08f1560 |
| flee | runs away, escapes | jumps once on the spot, turns, then is gone with the arms in front | looks after him, half a second behind | snap | 14f1074; turn INFERRED |
| fact | a number, a place, a year, how it works | nobody acts; camera or the thing itself carries it | - | hold | 1 line in 3 |

Clock (frames): **snap** in 3-6, hold 7, out 6; **say** in 6-8, hold 13, out 5; **show** in 12-15, hold 13-25, out 6; **sink** in 12-18, hold 19-49; **hold** in 6-12, hold 20+, small life only; **work** load 6, strike 3, repeat as often as the job. Start 3 before the word, land about 6 after. Between two moves `life()` shifts the weight, nobody freezes.

## 3. Bend the row to the moment (`tune`)
- Fear small and fast. Pride wide and slow. Anger still, then sudden. Tired and beaten long.
- The boss takes space and moves less. The small one bends, waits, looks up.
- Hands full: the thing makes the gesture. Hand on a person or fixed thing: arm spot `('w', fn)`.
- Same row twice: change the thing or the body part, not only the timing.
- **Seen first, then felt**: a face reacts only after its cause is visible in the picture, not when the word falls.
- **Contact in plain sight**: a bite at the open mouth, a grab at the hand. A held thing never covers the eyes of the one who acts.
- **From somewhere, to somewhere**: a small thing comes out of a pocket or from the table and goes back there.
- **A new view on each beat**: no framing over 3 s. Close on the thing that decides the joke, wide for the answer.
- **A blink changes the eyes only**: use the `<face>+blink` card, never the plain `blink` (actline.py does this by itself).
- **Words and picture agree**: no line the picture disproves, no half sign or cut-off word in view.
- Lines and crowds: `$PB/own/LINES_AND_CROWDS.md`.

## 4. Commands
    python3 $PB/acting/actline.py check LINES.json
    in the scene: T = actline.tracks(P, f0, f1); S = actline.perform(P, T, cam, f0, f1, kit=rig)     then bake. demo_videokit.py = new people, demo_bakery.py = Lisbon people (no kit)
    $PB/motion/limbchecks.sh X.blend CONTACTS.json                                                   contacts: actline.contacts(P, f1); scene["shots"] and scene["gate_answers"] = json of actline.answers(P) must be set
    one more gesture on a finished Lisbon scene: $PB/legs/armact.py, then legact.py, then $PB/motion/facekey.py (not for videokit people)

## 5. Must pass, in this order
| Rule | Caught by |
|---|---|
| change, why and thing per line; a job or a reason for everyone; answer after its cause; no row twice running; one joke; things stay with their holder; as quick as Rick | actline.py check (rickpace.py; `--rick` = his own 7 videos pass) |
| the voice is the finished narrator, never the raw take | $PB/own/pipeline/narratorcheck.py |
| nobody freezes over 24 frames, no arm moves alone or stays put over 48, steps not hops, elbows, leg openings, held things, nothing through a body | limbchecks.sh (it also times the answers in the blend) |
| every step of a job is there | stepcheck.py (STEPS table) |
| "No sound, no plan: what does this person want and why do they move?" Every person. No sentence, or another one than the line = FAIL | viewer |
| "Next to the nearest Rick moment, what would he not do here?" Who acts, where they face, how many at once = FAIL; small pose differences are notes | viewer |
| the one who reacts looks at the cause; a thing from one shot is still there in the next | viewer |
| the six bold rules of section 3 | viewer, first on stills of every contact, then on every 4th frame |

Viewer = somebody who gets frames and the spoken line only. The owner sees nothing before all eight pass.
