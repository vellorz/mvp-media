# G78 Startles, flinches and celebrations: how Rick times them (Dec 7 2026, ~10:40Z)

Method: 30 fps bursts of every catalog startle/flinch/celebrate moment we could trace, with the caption word onsets from the json3 captions printed on each frame (kit startle78/burst.py; sheets in /root/g61/st78, not copied: Rick frames). By eye, frame counted.

## Rick samples
| clip | what | face | body | secondaries |
|---|---|---|---|---|
| #03 53.9 "get out." | reclined man startled upright | wince 1 f (-2), shock face -1 f | 1 in-between (-1), pose ON the word onset (0), arms up bent, head up ~0.3 HW; then FROZEN 10+ f until an 8 f dissolve | top hat tips on the in-between, leaves the head on the pose frame and flies up/right spinning ~11-15 deg/f, in frame ~10 f; sweat drop appears on the pose frame |
| #25 23.4 "dives" | 2 sitters hop then vanish | O-mouths before | sitter 1 hop +1..+3 f, gone behind the bench +4; sitter 2 starts ~3-4 f later (staggered) | hats left spinning in the air, fall over ~17 f (0.6 s); standing guard only stiffens |
| #16 33.5 "screamed" | priest anger scream | blink 2 f (-4), clenched face -2 f | arms rise 2 f landing on the word | red tint ramps over ~5 f after, steam puffs; camera pushes |
| #25 43.9 "thunder" | man near the lightning | worried + sweat on the word | hand to mouth ~4 f later (2 f move), then whole body lifts off the ground over ~10 f | hat rides up with him |
| #05 61.67 "out" | gamblers | O-mouth swap 1-2 f before the word | bodies still (face-only startle) | money column 0.2 s later |
| #07 15.0 "faster than" | fear | wide spiral eyes, gritted teeth, 4 sweat drops | knees knocked, body still; camera tilts up from the holster to the face | fire FX |
| #15 7.0 "smash through" | pirate in splinters | gritted, wide eyes | hands up by the head, legs splayed, held while the camera travels | splinter cloud |
| #13 29.6, #10 19.5 | mild | eye swap only | none / slide with the camera push | - |
| #22 25.7 (catalog said startle) | it is a slap: 2 f swing with a red smear arc | victim face on impact | - | victim's hat flies off |

Celebrations
| clip | what | timing |
|---|---|---|
| #11 34.6 "Then 10" | bored slump to V arms | head rights + face swap 1 f before "then"; face steps smug -> happy -> gritted grin over 5 f; head dips 2 f (anticipation); arms rise 2 f (1 in-between) and the V lands 2 f BEFORE "10"; then held ~5 s with a small seat bounce every 3-4 f |
| #23 36.3 "just laughs" | laugh with a knee kick | laugh face on "just" (+1 f), head tips back ~20 deg 2 f later, knee lifts and arms bend out 2 f BEFORE "laughs", pose held with small bobs |
| #21 28.0 "comes in so fast" | rises on a growing money pile | arms open out slowly over ~10 f as the pile lifts him, full V on "fast", held |

## Grammar
1. FACE FIRST: the face swaps 1-2 f before the body (wince or blink, then shock). Mild startles are face-only.
2. POP: the body goes from rest to the startle pose in 2 f (ONE in-between) and lands on the word onset (+-1 f). No anticipation dip on a startle (a dip belongs to a cheer: #11).
3. FREEZE: after the pop the body holds still (no landing squash, no face cycling, arms stay up) until the cut, a dissolve or the next phrase. Rick keeps acting with secondaries, not the body.
4. SECONDARIES CARRY THE MOTION: a hat leaves the head on the pose frame (it tips on the in-between) and keeps flying, spinning ~11-15 deg/f, slowing, in frame ~10-17 f; a sweat drop appears on the pose frame; tints/steam ramp over ~5 f after (anger).
5. GROUPS stagger by 3-4 f, never all on one frame (#25).
6. CHEERS: face leads 3-6 f, a 2 f head/body dip, arms rise in 2 f (1 in-between), the end pose lands ~2 f before the payoff word and is HELD (seconds) with a small bounce every 3-4 f; no auto return.

## Ours vs Rick (lib combos, motion_combos.json on the Reykjavik src)
- startle_recoil (APPROVED Nov 23): face and body on the same frame (no face lead); arms pop with no in-between; hop then a landing squash at f4; face changes at f2, f10 and f28, the right hand drops to the belly at f10 and the arm returns at f28, a head tremble f12-18. Rick freezes instead, and the hat stays on our head (lib has no hat flight).
- victory_up: 2 f arm dip, arms with no in-between, auto return to hang at f22. Rick: face lead, 1 in-between, held for seconds with a small bounce.
- double_take keeps its long build (owner asked for it, Nov 23), no change proposed.

## Test (real rig)
characters/g78_startle_v1_vs_rick.mp4 (+ .jpg): Rick #03 | our startle_recoil | Rick-grammar startle on the teacher rig with a hat card. Real time, then 1/3 speed. The grammar version: face 'startle' at -2, shock + arm in-between at -1, pose on the word, frozen hold, sweat on the pose frame, top hat tips then flies (vx 0.13 D/f, vz 0.20 D/f falling 0.012 D/f per f, -11 deg/f). Hat flight numbers fitted by eye to #03 (n=1 for the arc; 3 clips show hats leaving the head on a startle or hit).

## Proposal (card)
PS1 (rule 624): startles = face 1-2 f before, one in-between, pose on the word, frozen hold to the cut or next phrase, sweat drop on the pose frame, a worn hat leaves the head on big startles and hits and flies off spinning (~10-17 f), group startles staggered 3-4 f; mild startles face-only.
PS2 (rule 625): cheers/laughs = face leads, 2 f dip, 1 in-between, end pose ~2 f before the payoff word, held with a small bounce every 3-4 f, no auto return.

## G82 Hat physics by move (~10:55Z; bursts /root/g61/hat82 + G67/G70/G71 + the startles above)
| move | Rick hat | clips |
|---|---|---|
| walk | trails the head ~2 f, world tilt +8 deg (brim dips toward the walk) | #07 (G67/G70) |
| hold / talk / turn | stays on, same card front and back, no turn | G71, G74 |
| startle | tips on the in-between, LAUNCHED on the pose frame: up/out, spinning ~11-15 deg/f, slowing, in frame ~10-17 f | #03, #25 (x2 hats) |
| hit / slap | knocked off on the impact frame, flies with the smear | #22 25.9 |
| fall | leaves as the body starts to tip (1-2 f in), then HANGS near-still in the air (slow drift and sink, slight tilt) 0.6-1+ s while the body drops away under it; cartoon hang time, not ballistic | #07 16.9, #07 29.8 (2 riders) |
| put on | 2 f with one in-between, lands on the word, then a 1 f settle ~0.05 D lower | #05 16.6 |
| held and waved | rocks +-20 deg on a ~7 f period at arm's end | #05 15.5 |
Ours: hats are painted into the head texture (cast.py), so none of the off-head moves are possible. Helper kit startle78/hatfx.py (launch, hang, put_on, fan) drives a separate world-space hatkit card; shots that use it need a hatless head texture. Guidance until the owner rules on 624; the fall hang time is n=2 clips (3 hats).
Test (real rig, ~10:58Z): characters/g82_fall_hat_v1_vs_rick.mp4 (+ .jpg), kit hat82 t82.py on the teacher with a cowboy hatkit card. The hat hang reads like Rick. The BODY does not: ours pitches as one rigid card about the feet (same as the pose library's lie/dive _whole rotation). Rick #07: the torso bends forward at the hips first while the legs stay planted (f10-f16), the head stays near upright and readable, the legs leave the ground late and trail, and the body lands face-down along the camera diagonal with the head toward the lens. GAP noted for a fall rebuild (traced keys like the pick-up r8), not a rule yet.
Fall v2 (11:02Z): characters/g82_fall_hat_v2_vs_rick.mp4 (+ .jpg), kit hat82/t82b.py. Keys traced from #07 16.9 s on the lib split rig (whole at the feet = legs angle, lean at the hip = torso bend, head pivot counter-tilt):
| f from tilt | legs deg | torso rel deg | head rel deg |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 2 | 6 | 12 | -6 |
| 4 | 15 | 22 | -12 |
| 6 | 28 | 25 | -15 |
| 8 | 45 | 22 | -14 |
| 10 | 65 | 14 | -10 |
| 12 | 82 | 6 | -2 |
| 13 | 88 (land, 1 f squash 1.06/0.90) | 2 | 0 |
| 14+ | 90, held | 0 | 0 |
Torso bends first while the feet stay planted, then the legs go (accelerating, ~13 f tilt-to-impact), the body lifts by half its width only after 55 deg so it lies ON the ground, face swaps to shock 3 f before the tilt and to dizzy on impact, hat hangs. Reads close to Rick. Still missing: arms trailing back during the fall, a dust burst on impact, the camera dollying with the body. Rick #07 28.4 riders fall faster (5-7 f) and are staggered across the group.
Fall v3 (11:13Z): characters/g82_fall_hat_v3_vs_rick.mp4 (+ .jpg). Arms hang PLUMB with gravity while the body tips (arm pivot counter-rotated by 70 % of the total tilt; Rick #07 f14-f20 arms point at the ground), then lie along the body on impact; a dust card behind the body grows over 6 f from the impact frame; the camera follows the body only part way, so the hanging hat stays in the upper corner of frame the whole time, as in Rick. Remaining: Rick's head ends turned toward the lens with the face pressed into the dirt (our side view keeps the face sideways), and his dust is a big sandy cloud (ours is the small white fx_dust card).

## T026 fold (Antigravity second measurer, summary data/T026_R1_antigravity_secondary_motion_SUMMARY.md, folded ~11:19Z)
Agrees: head lags the torso 1-1.5 f and hats/props lag the head another 1-2.5 f with a small overshoot and a 3-5 f settle (= secondary.py drag omega 1.2 zeta 0.8, G68); action on ones, nods/settles on twos; walk hat floats on the drop (G67/G70).
Refines G78: T026 reads a ~3.5 % squash and ~11 deg tilt away on startles (n=6, INFERRED 70-90 % conf). In #03 no landing squash is visible after the pose frame, so rule 624 keeps "no landing squash" but allows a ~3 % stretch/squash on the 2 pop frames.
Disagrees (#07 16.8 hat): T026 says the hat lands 6-7 f after the face hits. Our 30 fps count: face hits at 17.30 s, the hat is still airborne at 17.80 and lands ON the back of his head, tipped, at ~17.93 s = ~19 f after impact (~1.0 s total airborne). Burst /root/g61/hat82/h_07_17.9.jpg. Keep hatfx.hang at 0.6-1 s and add: a fall hat can come down crooked on the fallen head and stay there (comic payoff).
Walk bob: T026 0.12 HW vs G67 0.22 HW p2p on #07 brisk; if T026 is amplitude (half p2p) they agree; the summary doesn't say. No change to gen_walk.
