# Rick's arms and mannerisms, read frame by frame (Dec 22 2026)
Continues LEG_AND_LIMB_RULES.md (legs, jumps, small props). Why: earlier tracks measured shapes (Q18, Q21, Q22) and 263 mannerisms (Q15), but the
timing of the 263 was read in steps of 6 frames, and our `narract.py` moves a hand in a straight line in 1-2 frames. This file has the missing part:
the exact frames, the path of the hand, and which part moves when. Rick's videos 04 10 12 22 24 34 35, every frame looked at, by eye, ONE reader, +-1 frame.
22, 24, 34 and 35 are not among the 18 videos of Q15.

## 1. The moments (frames in / hold / out at 30 fps)
| moment | in | hold | out | what the arm does | other parts |
|---|---|---|---|---|---|
| holds up the keys, #12 f95-112 | 5 | 12+ | - | from the chest up and out to shoulder height | grin lands with the hand; other hand drops 4 f later; the tag swings 12 f more |
| shows the paper, #10 f769-790 | 9 | 12+ | - | in to the chest (2 f), down and out (2 f), up (5 f) | eyes shut all through, other hand still, the paper unfolds 8 f after |
| fist, "every attack", #34 f1980-1999 | 3 | 16+ | - | hip to beside the head | blinks during the move; steam starts 1 f after it lands |
| "Are you insane?", #35 f839-862 | 3 | 14+ | - | fist up; drops and comes back up once at +8 | body sinks FIRST (3 f), forearm 2-3 f later, then stands up and throws the head back to shout |
| "you go check", #10 f597-650 | 5 | 44+ | - | folded over the chest, then open hand out to her | knee gives and body leans 5 f before; then he just stands there with the hand out |
| covers his ear, #34 f462-486 | 5 | 15 | 4 | in front of the belly, out to the side, up | eyes shut on the 2nd frame, mouth on the 3rd; peeks with one eye 3 f before the hand leaves |
| airbag, #35 f1242-1262 | 3 | 17+ | - | both hands up beside the head | blink on the frame before, round eyes on landing; the face changes twice more, the arms do not move |
| both hands on the wheel, #35 f1704-1722 | 5 | 13+ | - | up from the lap | worried to angry behind a 3-4 f blink during the move |
| waves, #10 f1352-1363 | 4 | 4 | 3 | up and out over shoulder height | while walking off |
| raises the cup, #10 f972-996 | 6 | 18+ | - | straight up, soft start and stop | nothing else |
| sips, #35 f884-899 | 4 | 5 | 5 | cup to the mouth and back to the same spot | content eyes start with the lift |
| opens the wall box, #12 f1606-1624 | 5 | 6 on the handle | 3 pull, 3 fall | first out and low, then up to the handle | body and legs still; hand falls back by itself |
| toast, #04 f706-712 | 2 | 2 | - | mugs meet, spill on contact | bodies step apart before it |
| slap, #22 f764-778 | 1 | - | - | 12 f of trembling and turning, then one frame | the other man's hat and body react on that frame |
| furious, #24 f878-898 | - | 20+ | - | both arms pressed down and out | knees bowed, only the hat shakes |
| arms crossed, #22 f1972-1998 | - | 27 | - | nothing | only brow, eyes and mouth change (3 f) |
| first drop of rain, #22 f884 | - | - | - | nothing | the face changes in ONE frame |

## 2. The rules
1. **In: 3 frames when he is hit or angry, 5 when he shows, points or takes something, 6-9 when he shows off slowly.** Out: 3-5. One frame only for a blow.
2. **The hand never goes in a straight line.** First in to the body with a folded elbow (or low and out), then out and up. Seen in 6 of 10 lifts (paper, go check, ear, wave, box, airbag).
3. **The face lands with the hand, plus or minus 1 frame, often behind a blink of 1-4 frames that covers the move** (fist, airbag, wheel; the ear with eyes shut). A new look and a new pose are one event.
4. **In the hold the hand is dead still, and the face goes on acting.** 12-17 frames is normal; a listener may keep a hand out for over 40.
5. **One arm acts, the other keeps its place** (9 of 10 one-arm moves; in the tenth it drops 4 frames later). Both arms: fright, fury, and grabbing the wheel.
6. **Body before arm in an argument** (sinks 3-5 frames earlier, both arguments), body not at all when he only takes or shows something.
7. **A hanging thing lags and swings on** for about 12 frames after the hand has stopped.
8. **The peek:** a held reaction ends with the eyes, 3 frames before the arm.
9. Nothing moves but the face is a mannerism too (arms crossed, rain). Use it at least as often as the big ones.
Counts are small (17 moments), so these are targets, not hard limits.

## 3. Code: armact.py
Ten arm moves (show, fist, sweep, ears, hands_up, wave, hip, mouth, stiff, reach) and nine whole mannerisms (show_off, shake_fist, argue, cover_ears,
startled, oh_really, furious, wave_off, take_cover) that start arm, body, head, legs and face on the frames above. Plan and options: header of the file; `example_arm_plan.json`.

    bpyrun.py -- X.blend armact.py PLAN.json A.blend --legs L.json --faces F.json      arm, body, head
    bpyrun.py -- A.blend legact.py L.json B.blend --contacts CONTACTS.json             legs, their shadows, hands pinned to fixed things
    bpyrun.py -- B.blend facekey.py F.json KIT/face2cards C.blend                      faces (track M, branch 8no9kp)
    then gripfix --front, hem_clean, shadowfix_legs.py if the blend has no shadows yet, checks

Which mannerism fits which line: `mannerplan.py suggest` (track M) and `Q15/MANNERISM_RULES.md`. Put "at" on the word.
The nine are building blocks. Invent more by adding a line to MAN: 2-3 parts, one carries the size (mannerisms/METHOD.md B).
Rick's sizes for things we changed: arm height and width come from Q22 and the frames above; head and body angles (3-9 degrees) are INFERRED from the pictures.

## 4. Tests and limits (Dec 22)
- S13, the shop man, scene frozen on f1030 and the nine mannerisms and the hop played one after another (405 frames, second version): every frame of the moves looked at. Arm length constant, no elbow flips, feet planted,
  leg shadows there. Sample: /mnt/project-files/mock-run-2026-12-19/motion/final/arm_and_mannerism_sample.mp4. The scene is frozen there; breathing was added by hand for the sample.
- S13 as it really plays, "bend" while he takes the tart: hand on the tray 0 mm off, tart arrives at the mouth (LEG_AND_LIMB_RULES.md section 3).
- S23, the baker, front view, both arms: startled, furious, show_off with the other arm, hip, cover_ears on 12 stills. Poses right. The FACE part did not run there: his face cards are not in the
  Lisbon kit folder (facekey says MISSING), give it the kit he was built from.
- Not tested: "reach" on an object, "mouth" with a real cup, side views, seated people, a person who walks during the move, the full check chain (limbchecks.sh) on a finished scene.
- On a 3/4 view the far arm is hidden (owner's rule), so two-armed moves show one arm there; armact prints HIDDENARM.

## 5. Changed after a viewer judged the first sample without its labels (Dec 22 22:12Z)
Where these differ from section 1, the viewer's eye won, not the measurement:
- The hand no longer folds in over the chest on the near side: on our people the elbow then bends inward over the coat and the arm looks broken. It swings out low, then up.
- When the elbow has to change sides, the lower arm turns first (a soft S for a frame) so the arm is never a straight stick.
- wave: three small swings (Rick swings once, while walking off). cover_ears: the head leans AWAY from the hand and the face scrunches. you_do_it reads as "oh really?", so it has that name.
- A bare duck means nothing without a face and a hand: take_cover = duck + hand to the head + scrunched face, then a worried look up.
- The hop crouches over 5 frames (Rick 3). Holds sink by a hair instead of standing frozen; breathing comes from the scene.
- furious uses the snarl card; the rage card's teeth look like a grid on the chin.

## 6. Verdict on the second version (independent viewer, no labels, Dec 23 00:03Z): PASS
Clear without words: wave 9/10, take_cover 8, show_off 7, furious 7. (shake_fist, argue, startled, hop: no score given.)
- cover_ears 6: the wink reads as "oops, silly me". Use it only with a loud noise on the same frame, or leave the wink out.
- oh_really 5: use it only when the line itself says it.
Open, small, not repaired: at the hop's landing the legs are straight for one frame between two bent ones; furious drops to a calm face in one frame, after the body
is already straight; in startled only one knee bends.
