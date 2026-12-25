# VIEWER: the two reviews
You get every frame, the spoken words with their frames, and this page. The second reviewer gets no plan, no builder's note and no first verdict.
Why it is this strict: on Dec 23 two films with about 40 faults passed 18 checks and two reviews. The reviewers never asked "is it as rich as Rick's", looked at pictures 150-300 pixels wide, checked only changed frames, and let "minor" faults go.

## Three looks. No PASS without them; save the crops you judged (`--proof`, 700 pixels wide or more)
**1. Setting, before anything moves.** Full-size still beside 2-3 newest Rick frames of the same kind of place (`$PB/.bridge` branch claude/project-thread-08p9yu, reference/rick-new; private). Compare one by one: ground, walls, wood, plants, far background, food, main prop, clothes. Poorer in one = FAIL. Then the same still beside a Segment Zero frame of the same kind of place (`$PB/.bridge` branch claude/project-thread-c24n6t, reference/segment-zero; private): surfaces with wear, light warm and shade blue, far things in haze, the lead sharp and everybody who speaks readable, poster and signs not worn away. One NO = FAIL. Rick decides what stands there, Segment Zero how it looks. Also look for: a smooth empty hill; another ground or wall than the same place has in its other scenes; clean even paving; flat blue water; flowers that are coloured lumps; a blank wall over most of the picture; grey nothing behind an open door or window; a material that reads as another one (wood as rust). Put all scenes of one place side by side: ground, walls and materials are the same. Walk round the bottom edge of every tree, pillar, post, house and prop: a gap or missing foot shadow = floating = FAIL. The foot must be SEEN on the ground, or something solid stands in front of it; "touches in the file" is not enough. Look at the widest frame and at both ends of each travel: the ground or the street ends in view = FAIL. A bare wall without grain, joints or stains = FAIL. Good numbers don't replace the look.
**2. Objects and people, a full-size crop of each.** Write one line per person and per held thing, background people too, with its crop. No line = not reviewed.
- Prop: the second reviewer names every prop from its crop BEFORE reading the words. A wrong name = build it again. Right way up, all parts joined (wheels, heads), lettering readable and worth reading, frames not empty.
- Hands: closed round the thing. "Beside it" = FAIL. Count the hands on every held prop.
- Follow the whole arm: shoulder, elbow, hand, thing. It begins at the shoulder and doesn't change from in front of the body to behind it within a shot.
- Far arm: on a turned person it shows only past the outline of the body. Lying over the chest or coming out of a held thing = FAIL.
- Held things turn with the arm: look at every 3rd frame of every use of a thing, beside its steps in [HANDS.md](kit/hands/HANDS.md). A gun is held with both hands, eye behind the sights.
- Lettering fills its sign and lies on one piece, never over a seam or gap. Coins, cloth and wood show grain. An apron shows bib, straps, pocket, folds.
- Bodies: none ends in the air at a window, desk or edge. Soft things look soft: a dent or fold where they are held, no lumps.
- Arms, both, in every pose: the curve goes away from the body or down. Bent inward, or both the same way = FAIL.
- Chair, table, window, box, plants, water: look at the edge where they touch. Sunk in or passing through = FAIL. Sitting = ON the seat.
- Shelf and background things too: pans have handles, books have spines, sacks are tied, dough has folds and flour, burnt spots are flat marks and not loose lumps.
- Hands and arms: no hand that jumps, no arm that changes length from one frame to the next.
- Feet keep their shape, also in throws and falls, and stand ON the step or kerb, never sunk in or fading into it.
- Nothing reads as part of a person: no shadow like a second pair of legs, no edge or pole growing out of a head. Glasses, hats and blindfolds sit where they do their job.
- Costume: one calm colour, a second for trim, 4 or more kinds of sewing, hat with the same care. Dots or one pattern all over = FAIL, unless the garment really has it (armour, quilt).
**3. Motion, every frame at 700 pixels or wider.** Small first for the flow, then large.

If `logs/framecheck/faults.tsv` is there: do your own looks first, then open every frame it names at full size and answer each line. A line it missed counts as much as one it found.

A new version gets all three looks on every part, not only on changed frames. **Every repaired, waived or measured point is looked at again in the final picture; a number never closes it** (that is how the floating trees got through). Must-fix = frames, what a viewer sees, the smallest fix. "Minor" is a FAIL.

| # | Ask, sound off. One NO = FAIL, with frames | FAIL when |
|---|---|---|
| 1 | What does each person want, and why does each one move? Background people too | a move has no reason, however clean it is |
| 2 | Would Rick stage it like this? Name his moment, or say INFERRED and why | people swap, leave or wander without the line saying so |
| 3 | Is every real step of each action there, in order, and does the thing work as the real one does? (padlock: open shackle in, closed, key turned, out; writing from top to bottom, ink behind the nib) Write down how the lock, page or tube looks at each step, then compare the frames | a step is missing, in the wrong order or hidden by a hand; a closed lock goes through the slot |
| 4 | Is a hand on each prop that moves? Does the grip sit where a person holds it? | it moves alone, floats, appears or vanishes between two frames |
| 5 | Does anything pass through or cover something it shouldn't? | prop in a sleeve, arm, body or table; prop, rope, pole, hand or own arm over a face |
| 6 | Steps: one foot planted, knees bend? Jumps: crouch, push-off, bent landing? | place changes on straight legs, both feet slide, legs stretch |
| 7 | Leg openings the same on every frame? | a stub or hole shows and goes |
| 8 | Does a small flying or falling prop strain, snap, arc, bounce, settle in view? | it drops stiffly or disappears |
| 9 | Do arms bend outward and naturally, no two mirrored, none frozen over 1 s? | elbow flips, a hand moves in a straight line, arm glued to the chest |
| 10 | Does the face fit the word, change as often as Rick's (about every 21 frames), and stay the same person? Side people too | one expression stays on for 2 seconds or more without a reason; a side person is frozen; moustache or features change; mouth shut on a spoken quote |
| 11 | Do clothes, dirt, props and people carry on from the scene before? The same crowd from the other side has the same people | they change without a cause; the same food, mark or street looks different in another scene |
| 12 | Does the picture show what the words say at that word? | it contradicts them, or lands late |
| 13 | Which idea of its own does this scene have? Does the film have one thing that breaks or comes loose with a consequence, and a first-person view that starts and ends in first person? | you can't name it, or it was in the scene before or in an earlier video |
| 14 | Why is each person there, how did he get there, is the reason still true now? A gag shown again has a new reason | he only stands beside the thing; the first joke is over |
| 15 | Animals walk with all legs, vehicles have parts that work, windows show life, lettering adds something | a cat hops; a sign repeats the narrator |
| 16 | Is each joke understood at phone size without explaining? Is the main person clear of heads and props for the whole joke? | it can be read as a mistake (upside-down book) |
| 17 | Sample and film: every join, sign, caption; is the ending funny and new? | cut inside one place; a blurred swing; the poster hangs in a place we used before; the payoff is cut short, or nothing at all moves in it; no quotation marks on a spoken line; caption on a face, also during a push-in; a caption that changes its height while its word is on; poster cut or under 4 s; a head over its lettering, also while the camera arrives |

## Who catches what
| Fault | videokit scene | Lisbon-rig scene |
|---|---|---|
| Straight-leg hops, sliding, stretched legs | hopcheck | jumpstep |
| Things that pop in or out, flipping elbows | popcheck | seecheck, armjump |
| Leg openings | socketcheck | legtop |
| Face covered, two mouths, body through things | check, armface, seecheck, mouthcheck | seecheck, propclip |
| Skipped step, missing clothes or prop, flying prop | limbchecks with this video's tables; ropes and props the hands follow by eye (3, 4, 8, 11) | the same |
| The other person doesn't react in time | limbchecks (answercheck); if the reaction fits: eyes (1) | the same |
| Set, prop and plant detail, colour | setmatch (numbers), setscan (ball plants, flat lawns, flicker), viewcheck, viewscene, setfilm (far distance, wall filmed straight on, one-coloured ground). setmatch alone passed two films the owner rejected; richness: **eyes** (look 1) | the same |
| Wall, floor, coin or cloth without visible grain | graincheck; if it looks good: **eyes** (look 1) | the same |
| Dull props (few colours, flat light) | propcheck on crops; recognisable: **eyes** (look 2) | the same |
| Dotted or plain clothes | outfitcheck; beside Rick: **eyes** (look 2) | the same |
| Clothes that look the other way than head and shoes when somebody turns; a strap or waistcoat that stops halfway round | outfitcheck (turned cards); straps and backs: **eyes** (look 2) | the same |
| Reused prop or set; the same prop in three rooms of one film | propbook | propbook |
| Camera cuts inside one place, dead camera | linkcheck, cameracheck (zooms planned, then the film), camplan; if a travel makes sense: eyes | the same |
| Missing words or quotation marks in captions | capcheck | capcheck |
| Another narrator voice, raw take, pace | narratorcheck, pace | the same |
| Arms inward or both alike, folded, too long, two people in one pose | armcheck, armbend | armbend |
| Body or prop in chair, table, window; loose wheels or heads; loose grip; face held too long; small, upside-down or empty lettering and frames; eyes past dark glasses | setclip, partjoin, touchcheck, facehold, signcheck; if it reads right: eyes (look 2) | the same |
| Far arm over the body; arm or leg through a held thing; set parts through each other; tree or pillar in the air; held thing that doesn't turn; gun or telescope with one hand; closed lock going in; ink that is there already; end of the set in view | limbchecks, lines that begin with HARD (armlayer, armthrough, setpair, groundcheck, holdturn, stepcheck, inkcheck, viewcheck). By eye: a foot hidden by an edge, the pull on a rope, apron, watch, sign on a door (looks 1 and 2) | the same |
| Funny? A new ending? | payoffcheck compares with earlier ones; funny: **eyes** (17) | the same |
| No reason to move, not like Rick, dull or odd acting | **eyes only** (1, 2) | **eyes only** (1, 2) |
