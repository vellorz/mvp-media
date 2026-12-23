# How people hold and use things
For every video after Dec 23. Adds to GRIPS.md (where the dots go) and ARMS.md (arm shape). Code: `use.py` (videokit), example of each move in `demo_use.py`. Rick = video + frame at 30 fps, read by eye on full-size frames of 7 videos; (G) = Gemini's reading of all 35, not looked at again by us. INFERRED = no Rick example found; the nearest one is named.

## Rules
1. **Far arm.** On a turned person the far arm is not drawn at all until it reaches past the outline of the body (mug: only the near arm, 34 f756; bucket hand past the front edge, 34 f616-634; both arms past the chin, 34 f1784). What must be seen goes into the near hand. Nothing held by the far hand lies over the body.
2. **The dot sits ON the part a hand takes and is drawn in front of it** (rifle 34 f1218, brush 34 f616, key ring). Only a thing resting on the palm or a flat sheet hides part of the dot.
3. **A held thing turns with the forearm.** Brush: the forearm drops about 30 degrees and the brush turns about 39 with it, 34 f616-634; axe: upright beside the head, level at the hit, 34 f4-8. Hammer and sword keep within 15 degrees of their angle to the forearm (G, 25 f1693, f976). One apple is lifted upright, 31 f1060; a bone with a handle counts as a tool. The wrist adds 35 degrees at most either way (INFERRED). Exceptions: cup and tray stay level, bags, buckets and lanterns hang.
4. **Two hands on one thing: the thing leads, both hands stay on their places** for the whole move. One lets go only to do something (bolt of the rifle, 34 f1227-1234, back on the grip 7 frames later).
5. **A hand waits on its handle before the thing moves**: door handle about 6 frames, 12 f213-219; panel door 10 frames, 12 f1610-1619. Then it is quick: panel open in 5 frames.
6. **A soft or big thing in the arms** covers the shoulder and upper arm; the forearm comes out round its edge and lies on it. Rick: jar of a brain, body, jar, near arm across its front, 32 f149. A pillow itself is INFERRED.
7. **Nothing goes through anything.** An arm round a frame, pane, sign or person goes past its edge. Open the window before a hand comes out of it.

## Recipes (every step is seen, in this order)
| Thing | Steps | From |
|---|---|---|
| Rifle, two hands | turned 75; front foot one step ahead, knees soft, weight forward; butt at the shoulder, cheek on the stock, eye behind the rear sight; near hand at the trigger, far hand under the barrel past the body; shot: 1 frame back, 8 to settle, muzzle up 4 degrees; bolt before the next shot | hands, bolt: 34 f1218-1240; both hands also 23 f51. Eye exactly behind the sights (Rick: scope at chin height), feet and kick INFERRED |
| Pistol | both hands at the grip in front of the chest; shot: barrel up 55 to 60 degrees within 2 frames, big flame, dust at the feet, body back a little | 07 f18-22 |
| Telescope | closed in both hands at chest height; one hand on the thin tube, one on the thick one; pull apart, 14 frames; up to the eye, 10 frames; small push and pull = focus; down FIRST, then push shut with the same two hands | two hands, eye at the end: 34 f1746-1842. Opening, focus, closing INFERRED |
| Look through it, own hands | all in one first-person shot: hands bring it up closed (10), pull it open (12), push and pull once (9), it comes to the eye (10), black, round soft picture opens (9), gets sharp (20), opens to the full picture (14) | round window: 34 f1843-1859. The rest INFERRED |
| Look through it, seen from outside | person looks; the view opens as a ragged round window at the glass and fills the picture in 16 frames, drifting to the middle: `irisjoin.py` | 34 f1843-1859 |
| Pen, quill, brush | top line first, left to right; ink ends at the nib on every frame; hand below and right of the line, so written words stay free; between lines the pen lifts and goes back in 6 frames; 1 letter a frame for a signature, 1 every 2 frames for a letter; never upwards | signature 10 f1211-1217, cheque 29 f0-20, line follows the brush downwards 34 f616-634. Several lines INFERRED |
| Padlock | open lock comes up; free leg of the shackle through the slot (12); lock turns straight (5); shackle pushed in, small jerk (7); key in (9); quarter turn (8); key out (8); one tug | only a shut one, 12 f1530. INFERRED from how it works |
| Gate or door | hand on the handle, wait, door swings with the hand on it (f222), or gets flung and the hand is off half way (f1622) ; lever goes down first (INFERRED) | 12 f204-228, f1606-1624 |
| Stopwatch, compass, coin | beside the face at chin to cheek height, a third of the head wide, forearm straight up from a low elbow, dot behind the lower rim, dial and crown free, eyes on it, camera goes in on the dial; press = other hand's dot on the crown (INFERRED) | 02 f570-660 |
| Food on a bone, tool | `in_hand`: bone end in the fist, thing in line with the forearm: up beside the mouth when the arm is bent, down when it hangs | rule 3; swinging meat INFERRED |
| Cup | level at the belly; to the mouth in 4 to 6 frames, tips 15 to 20 degrees there | 34 f776-788 |
| Picture, box, board | a dot on each side edge, lower half, arms OUTSIDE the frame | GRIPS.md, 04 f4 |
| Pillow, sack | rule 6, `hug` | 32 f149 |
| Sign on a door handle | person stands beside the door, not in front of it; sign held by its string, string over the handle, hand off, sign swings 2 to 3 times and hangs still | INFERRED |
| Hand crank | near dot on the knob and round with it, far dot on the fixed knob, one turn in 12 frames | 22 f0-32 |
| Rag, cover, cloak pulled off | both hands on the edge, lean back, pull, cloth flies on and out | 22 f1456-1480 |

## First person
Rick: 8 shots in 4 of our 7 videos; 13 in all 35 by (G), which missed four of ours. With hands about half. Button hammered 12 f0-36; phone on the desk 12 f528-576; walk with mug, then phone 12 f700-764; driving 24 f1304-1370, f1480-1540, f1640-1750; drill and spike 35 f606-722; view through the glasses 34 f1858-1960.
1. One or more in every video, at a moment where the viewer should do the thing himself. 1.3 to 5 s, middle 2.1.
2. Before it: the person, best the face. After it: the face or the consequence. In and out by a 4 to 8-frame blend (35 f604, f723; 12 f576) or a straight cut (24 f1640, 23 f866). As the very first shot it needs nothing before it.
3. In view: hands and forearms only, out of the lower edge or corners, never a body. Dot 11 % of the picture's width at arm's length, 15 at a wheel, 21 to 26 close up. A cuff ring behind the dot tells whose hand it is (12 f0, 35 f611).
4. The hands DO something from the first second: hit, steer, tap, drill, screw. An action shown in first person ends in first person.
5. The thing being used is in the middle, sharp; the room behind may be soft (12 f6-30). The camera leans toward it all the time.
6. Several steps in one shot are fine: drill, drill away, spike in, hand off, spike glints (35 f606-690).
Good places: telescope, letter, lock and key, food coming closer, steering, a pan or tray held by both rims (23 f890), a door handle, a thing that breaks off in the hand.

## Use
`import use` in the scene. Before `bake`: `rifle`, `two_hands`, `Ink.arm`. After `bake`: `place`, `in_hand`, `hangs`, `hug`, `Ink.pen`. First person: `Pov(cam, a, b).hand / .M / .mask`, `zoom`, `blur`. Things with working parts: `Telescope`, `Padlock`, `watch` (plain shapes: put the video's own detailed ones over them, same origins).
Last line of the scene: `use.audit(a, b)`. It prints FAR ARM, OUT OF REACH, LOOSE GRIP, BENT WRIST or `USE OK (n holds)`; n must be the number you placed. Out of reach: bring the thing closer, never stretch.
Look at the film, not at stills: every 3rd frame of every use of a thing.

## For the checks (what can be measured on a scene file)
| Check | Fails when |
|---|---|
| far hand | near side of a turned person hides it, hand over the body box (x under .135 from the middle, z -.02 to .30, body units) for 3 frames |
| grip | dot more than .035 body units from its place on the thing for 3 frames |
| turn | angle thing to forearm changes more than 70 degrees in one hold (not cup, bag, sheet) |
| two hands | gun, telescope, pole at work, big box with one hand for 10 frames |
| ink | end of the ink more than .01 m from the nib; a later line above an earlier one |
| lock | order of the frames: through, straight, click, key in, turned, key out; shackle meets the slot |
| first person | none in the film; body in view; dot under 9 or over 28 % wide; shorter than 1.2 s |
