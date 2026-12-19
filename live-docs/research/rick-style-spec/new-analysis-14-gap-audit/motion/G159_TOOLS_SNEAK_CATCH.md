# G159 Tool use per tool, sneak/creep, catch (Rick 30 fps) (Dec 7 2026, measured 21:02-21:30Z)
Method: catalog/ALL.tsv rows for tool-use (32), creep (7) and catch (2), plus caption search for caught/catch/sneak/creep. Each row was checked on a 30 fps word-stamped burst (/root/g61/st78/burst.py; scratch /root/g159/b/). Head positions come from a white-pixel centroid trace (/root/g159/tools/trace.py, kit act159/trace.py). f = 1/30 s. Offsets are measured from the caption onset of the anchor word (negative = before). One reader, one pass. Frame counts are on the burst index (f0 = burst start), unless an offset is given.
Catalog label check: tools 11 of 13 rows confirmed. #22 6.0 'sharpens' shows soldiers standing by a grindstone with no visible stroke. #01 23.0 'cranks' is too small to read. Creep 5 of 5 confirmed, of which 2 are wide shots with a tiny figure. Catch 3 confirmed: #07 40.5, #23 44.0, and #08 39.7 (found by caption search). #13 37.5 'ready to catch' is NOT a catch: the bat pose is held.

## 1. Tool use: three motion classes, not one
G88 gives one recipe for every tool (2 strokes, period ~14 f). In the measured sample, only the saw follows it. Rick animates a tool in one of three ways, chosen by how the real tool moves.

| clip | tool | class | key vs word | drawings / period | hold | parts that move together | camera | FX / face |
|---|---|---|---|---|---|---|---|---|
| #03 0.0 'sawed gaps' | hacksaw | A reciprocating | starts at the cut | 2 strokes, period 14 f (G88) | tool stops at f21 and holds | whole upper body rocks with the stroke, head +-0.15 HW | hard push-in | sparks on stroke 2 = 'gaps' |
| #22 0.0 'drilled 82 holes' | hand brace drill | B rotary | cranking at the cut (pre-posed in motion) | crank ~9 f per turn on ones (handle up at f0, f10, ~f19, f26), never stops | none: cranks to the end of the shot and on in the ECU | crank arm only; the other hand presses the knob. Head x trace 200.7 -> 192.7 (f6) -> 205.1 (f16) -> 198.4 (f24) = smooth sway +-0.05 HW, period ~18-20 f | static medium 3/4, then a fast eased push f30-f36 into an ECU of the bit, on 'holes' (f36, 0 f) | face fixed (pursed 'o', half lids); sawdust specks on ones in the ECU from f37; the box face is already full of holes |
| #22 8.0 'still drilling' | same | B | continuous through the phrase | same cycle, by eye | none | arm only | static wide (castle gate); light shaft | face unchanged; the commander enters from the left on 'His' |
| #04 43.2 'sailors really' | ladle in a pot | B rotary | stirring at the cut (dissolve from the porthole) | ladle circles ~6-8 f per turn, by eye; continuous | none | arm only; head and torso still | continuous pull-back/truck left that reveals the cook | face swaps deadpan -> half-lid smug near 'really'; steam |
| #02 7.0 'and makes the guards' | stir stick in paint (insert) | B | stick enters f7 (-5 f before 'makes') | about 1 turn per 12 f | none | hand + stick only (top-down insert, G104) | slow push | white swirl spreads from 'makes'; red goes pink in 5 f on 'repaint' (f31-f35) |
| #02 57.5 'used it to calm' | knitting needles | B | knitting at the cut | needles cross/uncross every 3-4 f (period ~7 f) for 6 s | none | hands only; body and head frozen | push-in, then pull-back to a wide | eyes-closed smile held; the scarf is already floor length |
| #23 27.5 'swirls it in a pan' | gold pan | B | cut lands 1 f before 'swirls' | pan swirl at chest; head trace sways +-0.05 HW (period 12-18 f) | none | arms + pan; head sways with it | static | water splash drops f21-f25; cut to an ECU insert of the pan with the nugget, 'gold' +2 f |
| #02 0.0 'painted the jail' | paint roller on a pole | C single stroke | roller held at the top 6 f; the stroke starts f6 (-1 f before 'painted') | ONE eased stroke down, ~22 f (f6-f28) | crouched at the bottom, held | whole body: arms come down, then the knees bend and the torso drops in the last 6 f | static | the pink stripe grows behind the roller (the FX is the result) |
| #10 56.0 'got buried' | shovel scoop | C | planted f11-f15; scoop up in 1 f at f16 (-1 f before 'buried') | lift 1 f, hold the load 3 f, dump at f20 (+3 f) | shovel back to planted, held | arms + shovel; head and body still | static | snow clods fly 3 f, the mound grows over 4 f (f22-f25) |
| #10 44.2 'dig him up' | shovel lever | C | blade in the dirt ON 'dig' (f12, 0 f) | lever 8 f (f13-f21), slow | shovel snaps upright in 1 f at +1 after 'up' | arm + shovel | static | the buried man pops up 5 f, standing on 'up' (G153 R8) |
| #17 38.6 'made both out of' | hammer on an anvil | C | raise 4 f (f12-f15, +3..+6 after 'made') | hold up 5 f, then ONE strike frame at f20 (+3 after 'both') | follow-through held | arm + hammer; head still | static | white impact ring f20-f22, sparks on ones f22-f29, the bar pops into a shield ON 'out' (f27-f28) |

Findings
1. **A: reciprocating** (saw, file, grind). Use G88: 2 strokes, period 14 f, with the body rocking. n = 1.
2. **B: rotary/continuous** (crank, stir, knit, swirl), 5 of 11. It never stops during the shot, which goes against G88 'exactly 2 strokes'. One turn takes 6-9 f on ones (knitting ~7 f). Only the working hand moves. The head sways slowly, +-0.05 HW over a 12-20 f period, and the face stays fixed. The emphasis comes from the CAMERA (a push to an ECU of the result on the result noun, or a reveal pull-back) and from the result FX (sawdust, swirl, splash, colour change). The pose is already in motion at the cut.
3. **C: single stroke** (roller, hammer, shovel), 4 of 11. There is exactly one stroke. The load/raise comes before the word (-1..+6 f), and the impact or dump lands +3 f after the verb or object word. An impact frame is 1 f with a flash ring and sparks on ones. A long tool (roller) takes one slow eased stroke of ~22 f that ends in a body crouch. Then the pose holds.
4. Tool timing follows the planner 'tool' class only for A. For B the key is the CUT plus the camera push landing on the result noun (0 f). For C the key is the impact at +3 f.

## 2. Sneak / creep
| clip | staging | key vs word | drawings / timing | hold | parts | camera | FX / face |
|---|---|---|---|---|---|---|---|
| #25 25.8 'One guy creeps over, picks' | in-shot medium, front-facing, sidles right | startled freeze f0-f11 (O-eyes f0, head and eyes turn away f3); the creep starts ON 'creeps' (f12, 0 f) | hands clasp at the belly + knees bend at f12. Head trace glides with NO step bob, accelerating 4-6 px/f (f12-f17) -> 8-9 (f18-f24) -> 10-13 (f25-f29); travel stops f30; reach-bend 6 f (f30-f35) | bend held from 'picks' (f36) to 'up' (f48), then he stands with the bomb | body as one card; legs bent, long sideways steps | slow push-in through the whole shot, panning after him | sweat drop appears f3 and stays; wary eyes; squeezed eyes on the grab (f36) |
| #25 18.2 'he sneaks out the gate' | in-shot medium after a dissolve (+4 f after 'sneaks') | eyes swap O -> side-eye + sweat ON 'gate' (f12, 0 f); turns to a back view f24 (+3 after 'and') and exits through the door | hunched ~20 deg forward lean, arms bent carrying a lantern and a bomb, bent-knee tiptoe steps ~8-10 f each | - | whole body steady; only the legs step | truck following him (he stays put in the frame and the set scrolls) | side-eye at the guard; the guard sleeps in the foreground |
| #13 0.2 'A man snuck into' | in-shot medium, 3/4 tiptoe walk | turns front with O-eyes ('caught' glance at the lens) f5-f7, ON 'snuck' -2..0 f; turns to a back view 3 f (f14-f17); climbs the AC box f30-f35 | slow steps, arms bent up at the chest | - | body turns as one card | slow push; dissolve to the interior starts -2 f before 'every' | O-eyes on the glance |
| #01 22.0 'then sneaks in' | WIDE: the sneaker is tiny and far away | dissolve starts -1 f before 'sneaks' | tiny walk | - | - | static wide | foreground character sleeping (G64) |
| #06 34.5 'the guards swap shifts' | WIDE plaza at night, tiny figure crossing; watchers' backs in the foreground | cut on '3:00' | tiny | - | - | slow push | none |

Findings
1. There are two stagings. (a) Wide (2/5): a tiny distant sneaker, with a watcher or sleeper in the foreground. (b) In-shot medium (3/5): the sneak pose is a hunched or crouched body, hands at the belly or chest (or carrying the item), and bent-knee tiptoe steps. The head GLIDES with no bob, so this is not the walk cycle.
2. Before the creep there is a startled or wary beat: an O-eyes glance at the lens, or a freeze of 6-12 f. A sweat drop appears at the start of that beat and stays to the end of the shot.
3. The creep starts ON its verb (0 f). Steps are ~6 f (sidling) to ~8-10 f (forward tiptoe), which is slower than the brisk walk's 11 f per step because the steps are long and low. Travel speeds up over the phrase.
4. Eyes act during the creep: a side-eye toward the danger swaps ON the place noun ('gate', 0 f).
5. The camera follows: a truck that keeps the sneaker in place, or a slow push plus pan. The sneak ends in a back-view exit (turn +3 f after 'and') or a reach-bend landing on the next verb.

## 3. Catch
| clip | staging | key vs word | drawings / timing | hold | parts | camera | FX / face |
|---|---|---|---|---|---|---|---|
| #07 40.5 'realized it was falling' | seated man; a phone slides off the table | head turns from a back view to the front with O-eyes +1 f after 'realized'; the phone tumbles 9 f (rotating ~15-20 deg/f, slow, the 'time slowed' gag); the hand appears under it at -5 f; the phone is lifted to the chest in 5 f and arrives ON 'it' (0 f) | hand 1 pop, then a 5 f lift on ones | held ~38 f; the head turns to look DOWN at the phone (back of the head) +1 f after 'it'; it turns back to the lens with O-eyes +6 f after 'never' | arm + head; body still | continuous slow arc around the table for the whole sequence | onlookers' faces swap to O-mouths |
| #23 43.5 'the rich guy pays up' | passive catcher, pre-posed holding a stack at his chest | bundles thrown by the payer arc in 5 f each, one every ~6 f; the last one, on 'up', goes high: apex +3 f, lands ON HIS HEAD +5 f | arrivals by substitution (the stack grows one bundle per arrival) | held | the catcher's hands never move; the head tilts ~25 deg on the bonk | static | hat knocked askew, bills splay; squint face |
| #08 39.7 'caught a frog' | seated kid with a net on a dock | the frog appears ON 'frog' (0 f); the net scoops it up out of the water +5 f; it rises 6 f to an apex (+11 f) | 1 scoop + 6 f rise | held up, small sway | arm + pole + net; body still | static | splash ring and drops on the scoop; faces swap happy/wide +9 f |

Findings
1. A catch is staged as ARRIVAL + REACTION, not as a reach. The catcher's hands are already near the catch point (#23 hands never move; #07 hand pops in under the phone). The object's arrival lands ON the object pronoun or noun (0 f), or +5 f for a comedy bonk.
2. The falling or flying object is the animated element: tumbling ~15-20 deg/f, an arc of 5 f per throw, or a slow 9 f fall for a 'reflex' gag.
3. After the catch, the head turns to look at the caught object +1 f, held, and the face swaps later on the punch word (+6 f).

## 4. Builder recipes (f0 = anchor word onset)
**T-A reciprocating tool (saw/file/grind)**: G88 unchanged. Two strokes, period 14 f, whole upper body rocks +-0.15 HW, FX on the stressed noun, then the tool holds.
**T-B rotary tool (crank/drill/stir/knit/swirl/whisk)**:
- Pre-pose in motion at the cut: the working hand cycles continuously on ones, one turn per 8-9 f for cranks and 6-8 f for stirs and knitting. Draw one arm drawing per phase and loop them.
- The other hand holds or presses, frozen.
- The head sways +-0.05 HW, period ~18 f, with the torso rocking +-1.5 deg in phase. The face is fixed.
- Result FX (sawdust, swirl, splash) on ones near the tool, as a trickle.
- Emphasis: an eased push of 6 f into an ECU of the work point that lands ON the result noun (0 f), or a reveal pull-back. The cycle never stops inside the shot.
**T-C single-stroke tool (roller/hammer/shovel/axe)**:
- Load/raise 1-4 f before or around the verb (-1..+6 f).
- Short hold: 3-5 f.
- ONE impact or dump frame +3 f after the verb, with a white flash ring for 3 f and sparks or clods on ones for 8-10 f. The result object pops into its new state on the next stressed word.
- Follow-through held; return in 1 f on the next phrase.
- A long tool (roller) is instead one eased stroke of ~22 f that ends in a crouch.

**S1 in-shot creep**: frame table.

| frames | what happens |
|---|---|
| f-12..-1 | Frozen. O-eyes on f-12; head/eyes turn away at f-9; sweat drop from f-9, held to the end of the shot. |
| f-1 | One in-between: hands toward the belly, knees start to bend, head sinks 0.06 D, lean ~6 deg toward the travel. |
| f0 (verb) | Creep pose: hands clasped at the belly, bent-knee leg card. |
| f0..f+18 | Sidling tiptoe leg cycle, 4 drawings x 3 f (6 f per step). The root glides at 1.2 -> 2.0 -> 2.8 cm/f with no head bob. Eyes look along the travel. |
| f+18 | Stop, wide stance. |
| f+19..f+23 | Reach-bend toward the target: ~45-55 deg from the hips plus a squat, head with it, arm down. |
| f+24 (next verb) | Contact. Eyes squeeze on contact. Held. |

Camera: slow eased push + pan after him for the whole shot.
**S2 wide sneak**: a wide shot with the sneaker tiny (<10 % H) crossing on a diagonal. A sleeping or watching character sits in the foreground. Dissolve in at -1 f of the verb.
**S3 sneak past a guard**: a truck that keeps the sneaker in place. Hunched lean ~20 deg, carrying the item, ~8-10 f steps. Side-eye + sweat swap ON the place noun. Turn to a back view +3 f after the next 'and', then exit.

**K1 reflex catch**:

| frames | what happens |
|---|---|
| f-14 | Object leaves the edge; it tumbles ~15-20 deg/f, slow, for 9 f. |
| f-13 | O-eyes. |
| f-5 | Hand pops in under the object. |
| f-5..f0 | 5 f lift on ones to the chest; arrives ON the object pronoun or noun (0 f). |
| f+1 | Head turns to look down at the object. Held ~35 f. |
| punch word +6 f | Head back to the lens with O-eyes. |

Camera: a slow continuous arc.
**K2 passive catch**: the catcher is pre-posed with the hands at the chest. Items arc in 5 f, one every ~6 f, and the stack grows by substitution. The comedy last item lands on the head +5 f after its word, with a 25 deg head tilt, the hat askew and a squint. Static camera.
**K3 tool catch (net)**: the object appears ON its noun; the scoop comes +5 f later with a splash; a 6 f rise to the apex; faces swap +9 f.

## 5. G159 test clips (21:47Z)
Built the two most common of the three: tools (32 catalog rows) and creep (7). Catch has 2-3 rows, so there is no clip. Clips are characters/g159_tool_v1_vs_rick.mp4 (Rick #22 0.00-1.33 on the left) and characters/g159_sneak_v1_vs_rick.mp4 (Rick #25 25.80-27.20 on the left). Each has a _strip.jpg (every 2nd frame, Rick on top). Scripts are in kit/act159/:
- gen159.py: 9 IK crank arms, a knob arm, 2 reach-down arms, 5 creep leg cards, the holed box face and the sweat drop.
- t159tool.py, t159sneak.py.
- compose159.sh, strip159.py.
- trace.py: head-centroid tracer.
All drawings are on ones with constant keys, and every clip uses LF.apply.

Tool (T-B rotary), matched:
- Pre-posed in motion at the cut. The right arm turns the brace crank with 9 drawings at 40 deg/f (9 f per turn, Rick ~9). The 3D grip follows the drawn hand in every frame.
- The left hand presses the knob. It crosses in front of the torso (front depth).
- The head sways +-0.022 m (~0.05 HW) with an 18 f period, and the torso rocks +-1.6 deg in phase. The face is fixed (pursed 'whistle').
- Sawdust trickles from the bit on ones.
- The camera holds a static medium shot. An eased push runs f30-f36 into an ECU of the bit, landing on 'holes' (f36). The box face carries the 82 holes.

Sneak (S1), matched:
- f0 shock face.
- f3: head/eyes turn away and the sweat drop appears, held to the end.
- Body frozen f0-f10.
- f11: one in-between. Hands go to the belly and the react 'creep' profile applies: head -0.06 D, lean 6 deg toward the travel, shoulders up.
- f12 ('creeps'): bent-knee creep legs start. Sidling cycle C4-C1-C2-C3 at 3 f per drawing.
- The root glides and speeds up: 1.2 -> 2.0 -> 2.8 cm/f, stopping at f30. The head does not bob.
- f31-f35: reach-bend of 55 deg with a 0.12 m squat (C5 legs drawn shorter, so the feet stay on the floor). The arm goes down through 2 drawings.
- The hand reaches the bomb at f35-f36 ('picks'). Eyes squeeze at f35.
- The camera pushes in and pans after him through the whole shot.
- v1b fix (frames 24-41 re-rendered): the last shuffle is now C4-C3-C4. In v1 the lead foot planted behind the bomb at f27-f32.

Checked frame by frame:
- No missing limbs. The legs card is present on every frame.
- The hand meets the grip and the bomb.
- The bomb shadow sits on the floor.
- In the ECU (f34+), the crank arm enters from the frame edge.

Still off:
- Rick's drill push is faster. He reaches the ECU at f34 (-2 f before 'holes'); ours lands at f36.
- Rick's figure is bigger, leans ~15 deg into a knee-high box, and he is 3/4 to the box. Ours stands upright, front-on, next to a tall box.
- Rick's creep walks toward the lens on a diagonal and the body grows. Ours sidles across the frame.
- Rick bends ~90 deg in his own 3/4 view. Ours bends sideways in the card plane (55 deg).
- Rick holds a spear in the freeze; ours does not.
- Sets are plain stand-ins (stone-brick wall, flat night dirt, disc moon).
- Render cost: ~30 s per frame for one job and ~45 s with two jobs at 12 samples.

## G160 test (Dec 8 2026, 00:05Z)
Clips: characters/g160_sneak_v2_vs_rick.mp4 (Rick #25 25.80, 42 f) and characters/g160_catch_v1_vs_rick.mp4 (Rick #07 40.50, 54 f), each with a _strip.jpg (Rick on top). Rick is on the left, 540x960, Cycles 12 samples, 30 fps, LF.apply before L.init. Scripts are in kit/act160/: plan160.py (sneak path, camera and feet), gen160.py (cards), t160sneak.py, t160catch.py, compose160.sh, strip160.py, hands160.json, sneak_legs160.json. The scripts read cards from /root/g160/tex/.

**SNEAK v2 (S1)**, changed from v1:
- He creeps TOWARD the lens on a diagonal, from screen left to centre-right. The figure grows from a head of ~0.20 W to ~0.31 W (Rick 0.22 to 0.30). The framing is Rick's: the head top sits at ~0.2 H and the horizon at ~0.46 H.
- The camera is Rick's: a slow eased push-in plus a pan after him for the whole shot. Nothing else is added (rule 634).
- Freeze f0-f11: shock face f0, the face turns away and the blue sweat drop appears at f3 and stays. The spear is left standing where he froze.
- Hands clasp at the belly with 1 in-between and land ON 'creeps' (f12). The card drops 7 cm onto bent-knee legs. The head sinks 2 cm and glides with no bob.
- The steps quicken: 7, 6, then 5 f. Travel stops at f30.
- Each frame has its own legs drawing (plan160 + gen160). The planted feet are fixed in WORLD space and projected onto the card, so they do not slide. The swing foot lifts 7 cm.
- Reach-bend f31-f35 (pitch 34 deg toward the lens, roll 28 deg, squat 16 cm). The ball hand lands on the bomb ON 'picks' (f36), with the eyes squeezed.
- Frame check: legs are present on every frame, the feet sit on the floor and plant without sliding against the bomb reference, and the bomb and body shadows are on the floor.

**CATCH v1 (K1 reflex, Rick #07 'realized it was falling')**: the phone is what moves.
- It slides off the table edge f0-f1, then tumbles slowly at ~17 deg/f with a wobble for 9 f.
- The ball hand pops in under it at f10 (-5 f). The arm does a 5 f lift on ones to the chest, and the phone arrives ON 'it' (f15). The hand travels only ~0.2 m.
- The head turns to look down at the phone (back view) at +1 f (f16) and holds. O-eyes come back at +6 f after 'never' (f51).
- The two onlookers swap to O-mouths at the catch (f14/f16).
- The camera is Rick's: one continuous arc (azimuth -42 to -10 deg), fast at the start and easing out. It is high and looks down at the man and the round table, with the head ~0.35 W (Rick ~0.35).
- Body still, seated.
- Fixes before delivery: the phone is 1.5x cartoon scale. While in the hand it stands upright facing the camera, and an ink ball-hand disc sits at its lower edge. Without these, the phone hid the hand in every catch frame. The lamp is turned down so the tabletop is not blown out.

Still off:
- Sneak: Rick's bent legs stay close together. Ours bow wide at f28-f35, with the trail leg splayed out to the left.
- Sneak: Rick's bend is a 3/4 forward fold; ours is a front card pitched toward the lens.
- Catch: the arm line runs behind the phone, so only the ball hand shows under it (Rick shows fingers wrapped on the phone).
- Catch: our phone starts on the table behind the man. Rick's starts near the lens at bottom left.
- Catch: no hat, saloon dressing or vignette.
- Both: the sets are stand-ins.
- Render cost: ~1.3 min per frame with 2 jobs on 4 cores while other jobs share the machine.

## G164 fixes (Dec 8 2026, agent fix-faults)
- **Sneak v3:** `characters/g164_sneak_v3_vs_rick.mp4` (Rick #25 25.80 on the left, 42 f, crf 24) and `g164_sneak_v3_strip.jpg`. Re-rendered in Blender 4.2, Cycles 12 spp.
- **Cause of the wide legs.** Two things, checked against the Rick burst (25.8 s, 2.0 s).
  - The knees bowed outward, each to its own side, by 0.8 of the slack, which reached ~0.17 m per knee in the squat.
  - The step keys put the lead foot 0.16 m out and brought the trail foot up 0.12 m wide. At f28-35 the feet were 0.21-0.31 m apart under hips 0.12 m apart.
  - Rick keeps both legs close and parallel, with the knees pointing toward the travel.
- **Fix.**
  - `gen160.py`: both knees now bend toward the travel side (BOW_DIR = +1), with the bow at 0.5.
  - `plan160.py`: each step lands a little ahead on the path, the lead foot 0.08 m out and the trail foot 0.04 m in. Steps are 7, 6, 3 and 4 f. Feet are 0.13 m apart at f30 and 0.08 m from f32 on. They stay planted (world-fixed, as before).
- **Kit** (`kit/act160`): the scripts now import plan160 from their own folder. `t160sneak.py` reads cards from TX2 (default /root/g164/sneaktex/). `gen160.py OUT sneak` writes the legs only. `compose160.sh sneak3` builds the pair and the strip.
- **Still off:** the 3/4 forward fold (ours is a pitched front card) and the stand-in set.
