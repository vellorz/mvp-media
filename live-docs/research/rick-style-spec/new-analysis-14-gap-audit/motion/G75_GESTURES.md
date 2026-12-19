# G75 Arm gestures at 30 fps: rise, hold, return (Dec 7 2026, ~10:15Z)

Catalog: 129 arm-gesture + talk-lean actions (G65). Talk-lean angles in the catalog text: 10 deg (11), 15 deg (13), 20 (5), 30 (5), 5 (2): median ~15 deg.
Traced per frame (kit gap-audit/kit/gest75, strip.py crops at 540x960, burst.py camera-removed residual):

| clip | gesture | word | rise | onset vs word | hold | return |
| #06 26.35 | shrug, both arms out, elbows bent down | "explain." f1 | 3 f (f2-5) on ones | +1 f | ~18 f, face swaps 4x inside | 2-3 f onto next phrase "And the", just before the cut |
| #09 2.9 | shrug from cards at chest | "garbage." f3 | 3 f (f6-8) | +3 f | held to the dissolve | cut takes it |
| #13 50.1 | hand to beanie, pull off (reveal) | "is" f5, "him." f11 | 3 f rise (f2-4), 3 f contact (f5-7), 3 f pull (f8-10) | -3 f | reveal swap on "him." | none (new state) |
| #11 29.3 | raise ticket beside head | "Wow," f6 | 5 f (f5-10), eased | -1 f | held >= 6 f | - |
| #08 32.0 | swing fanned bills from face to beside head | - | ~5-6 f, eased on ones | - | held | - |
| #13 28.45 | arm up stretch (behind a dissolve) | "the bed" | <= 3 f | - | held | - |

## Grammar
1. Rise on ones: 3 f energetic (2 in-betweens), 5-6 f calm/eased (props shown to camera, slow showing). Never 1-2 f pops for a full arm move.
2. Onset -3..+3 f of the word; the face swaps on the word or at the end of the rise, not after.
3. End pose HOLDS while the face keeps acting (2-4 swaps per 0.6 s); the arm does not drift.
4. Return is not timed by the gesture: arms drop in 2-3 f on the NEXT phrase, or the cut/dissolve ends the shot with the pose still up (2/6). No auto-return after a fixed length.
5. Contact gestures chain in 3 f blocks: reach 3, contact hold 3, act 3, result on the word.

## Ours (motion_combos.json, 29 combos; lib.gesture)
- Pose swap with one in-between (2 f rise) for most combos; victory_up / startle_recoil / double_take 1 f pops (inb False) = right for startles, too fast for shows/shrugs.
- Every gesture combo returns to 'hang' at a fixed offset (15-21 f: tilt_talk 16, lean_reach 17, point_out_tilt 19, eureka 21, dip_talk 15): Rick holds until the next phrase or the cut.
Gap: rise 2 f vs 3-6 f; fixed auto-return vs phrase/cut-timed return.

## Proposal PG5 (card)
Gesture timing: rise 3 f (energetic) or 5-6 f (calm, showing a prop) on ones, onset within -3..+3 f of the word; end pose held, arms still, face acting; return 2-3 f on the next phrase or let the cut take the pose; no fixed-length auto-return. Contact gestures in 3 f blocks. Startles/recoils keep 1 f pops (rule 614).
Builder change: lib.gesture inb -> n in-betweens (2 or 4-5), combos' final 'hang' moved to the next phrase start from the beat table (or dropped when the shot ends first).

## Shrug pose (rig probe, kit gest75 gen_shrug.py + seq_shrug.py)
Rick #06 shrug = arms almost straight, out and down from the shoulder, hands ~0.95-1.0 HW from the body centre at belt height, forearms near horizontal, palms out. Our first try (hands 0.78 HW out at 1.62 HW high) read as a bent-elbow "muscle" pose; v2 hands (+-0.98, 1.46) matches. Clip characters/g75_shrug_v2_vs_rick.mp4 (+ .jpg): Rick | ours now (2 f rise, auto-return f18) | G75 (3 f rise, held with 3 face swaps, return f24-26 on the next phrase).

## Carry (by eye, #09 53.0 box walk, #19 9.4 bucket stack; NCC tracks failed on occlusion, so no numbers)
Carried props are locked to the torso: no lag, bounce or swing of their own; the whole figure glides with the camera tracking it. Boxes at the waist with both forearms under/around them; tall stacks at the chest hiding most of the body; pots at the hip in one hand; shown props beside the head. Heavy carry = ~10 deg forward lean (catalog #07, #15). Matches rule 614 and the London carry lessons; no new rule.

## Vehicles (catalog 39 ride/drive actions; gest75/veh.py NCC + phase correlation)
- Road vehicles glide: #21 18.75 s red car toward the lens, the camera rides with it and the car is locked in frame (y drift 0 px for 28 f, then 3 px); no suspension bob, no roll. Cars move on diagonals toward/away from the lens.
- Drivers: seated, hands on the wheel, body still, face acts (#21, #24 sheriff: locked 22 f until the cut); a reaction is a lean out of the door (~20 deg, #24 17.5 s) or a braking jolt back ~5 deg (#21 0.5 s).
- Rail: #03 29 s train window: the whole frame jolts 3-5 px for 1-2 f every ~15 f (0.5 s "clickety"), still in between.
- Animals: horses gallop/plod in side view; riders crouch forward when racing (#05).
Builder note: no continuous sine bob on cars or boats; for trains, key 1-2 f jolts every ~15 f.

## Throws and falls at 30 fps (strips gest75 th1/fa1)
- Small toss (#11 5.0 s ticket flick): word "Not" f4, prop held ~8 f, raise 2 f, flick 2 f, ticket flies off; face swaps (eyes shut) on the release. Mug toss (#15 2.85 s): prop arcs ~12 f spinning ~20-30 deg/f, lands in the barrel with a splash on contact; the thrower's face turns smug on the landing, body barely moves (confirms 614 "small tosses only the prop flies").
- Face-plant from standing (#07 16.9 s): rigid body pivots about the planted feet from ~10 to ~80 deg in 12 f, accelerating (3-5 deg/f early, ~10 deg/f late), camera follows down, dust on landing f12-13, KO face throughout.
- Tip back off a bench (#14 23.3 s): ~60 deg over ~8 f, legs come up.
- Thrown off a bike (#08 12.4 s): body flips in 4 f and lands lying; the bike keeps sliding 4 more frames.
Confirms 614 (falls ~0.3 s, accelerating rigid rotation, no anticipation); adds that a full standing face-plant runs ~0.4 s and props/vehicles keep moving after the body lands.

## Real-rig patch (kit gest75 gesture623.py + shrug_low_cards.py + t623.py, tkrtgf 0a216b8) - apply only after 623 is approved
- Rule 361 (approved Nov 23) already says arm moves are drawn over 2-4 f (median 3 f, 81 calls); lib.gesture still draws one in-between (2 f). So the rise length is an implementation gap of an existing rule; 623's new parts are the calm 5-6 f rise and the phrase-timed return.
- gesture623.apply(L) adds inb_frames to lib.gesture: 2 = two drawn in-betweens (_m1 mix .33, _m2 mix .67) when the cards exist, else _m held 2 f; combo_hold() moves a combo's final 'hang' to the next phrase (2 f return) or drops it.
- cast.POSES 'shrug' (62,118) is the hands-up "come at me" shrug of #22/#10. Rick's "I don't know" shrug (#06 26.45 s, #09 3.2 s) is low and wide: new 'shrug_low' (50,88,270,305): forearm horizontal, hands in the upper third of the torso, ~1.17 HW from the body centre (#06 26.75 s at 1080).
- Real teacher rig, Rick | rig now | patch: characters/g75_shrug_rig623_vs_rick.mp4 (+ .jpg). ARM LENGTH CHEAT: Rick draws OUTSTRETCHED arms shorter than hanging ones. Shoulder-to-hand on a straight sideways arm = 0.78 HW (#14 40.6 s), 0.86 HW (#06 26.75 s), while a hanging arm spans ~1.0 HW (hand just above the torso bottom, T012). Our pose arms use the hanging length (330+372 px), so straight poses reached ~1.0 HW (hands 1.33 HW out). shrug_low now passes U,F = 270,305 (x0.82): hands 1.15 HW out = Rick. But arms flung UP in a U (#03 54.0 s) span ~1.2 HW shoulder-to-hand, so Rick varies arm length by pose rather than drawing every extended arm short: apply x0.82 only to sideways-horizontal poses after measuring each (small n: 2 sideways frames, 1 up frame) [INFERRED].

ARM LENGTH BY POSE, more samples (~10:30Z, sheet /root/g61/g623/reach6b.jpg, by eye on a 25 px grid at 540x960, shoulder-to-hand / head width):
| frame | pose | ratio |
|---|---|---|
| #14 40.6 | sideways straight | 0.78 |
| #06 26.75 | sideways straight | 0.86 |
| #03 54.0 | up-U | 1.2 |
| #21 13.1 | up-U both arms (yellow shirt) | ~1.1-1.3 |
| #23 37.6 | hand on hip, elbow out | ~0.75 |
| #23 16.9 | forearm across chest | ~0.7 |
| #11 29.9 / #21 28.6 / #25 31.1 | bent gesture arms | 0.55-0.67 |
Reading: bent arms read short because the elbow folds (expected, not a cheat). The only clean "shorter than hanging" cases are the two sideways-straight ones; up-U arms are full length or longer. Keep the x0.82 only for sideways-horizontal straight poses (shrug_low, point_out if straight). No rule; n is small and by eye [INFERRED].

## G79 reach / press / grab check (~10:45Z, 10 Rick moments, 30 fps word-stamped bursts in /root/g61/rc79)
- #06 39.3 "holds his breath and presses it": inhale face ON "breath" (+1 f), eyes squeeze 6 f later; lean + hand onto the button in 2 f on "and", i.e. contact 5 f (0.17 s) BEFORE "presses"; then frozen 1.1 s with eyes shut, other arm stretched out behind for balance; ends with a one-eye peek (face swap only).
- #22 24.4 "reaches for it": forward bend (~40 deg) complete 3 f before "reaches", hand reaches the coil ~0.15 s after; camera pushes in through it.
- #13 11.9 phone, #25 10.8 bomb toss, #16 21.8, #11 3.9, #19 22.2, #24 29.9: small or cut-covered; arm moves in 2 f blocks, body upright.
Reading: contact lands -0.17..+0.25 s around the verb, and the pose before contact (lean, inhale) lands on the word just before. Fits rules 612-615 (G64 grammar); no new rule. New details worth keeping in builds: balance arm out behind on a one-hand press; peek = one eye opens while the body stays frozen.
