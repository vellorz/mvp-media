# Owner-taste rules from the Stockholm sth7 animatic review (owner, Dec 4 2026 01:04Z)

Source: the owner's 8 notes on the sth7 animatic (thread "Rebuild Stockholm Nobel video"), with his standing permissions in that message. The numbers are provisional, continuing after 481-495. The rules thread assigns the final numbers when it appends these to the rulebook. All are OWNER-TASTE rules: they are required, not guidance.

## 496 Realistic, layered SFX everywhere
Every on-screen action that makes a sound in real life gets a recorded (not synthesized) sound: impacts, doors, paper, coins, feet, cloth, glass, and room or street ambience under every scene. Big moments (explosions, slams) are layered from 3-4 recordings: the cause, the body, a sub thump, and the tail or debris. One thin synth whoosh or fizz on an explosion fails. Free-licence sources are allowed (rule 480), and the licence is logged.

## 497 Limbs: no wacky stretch, real grips
- Rubber or noodle arm gags must not make arms read as too long. In the sth7 animatic, arms stretched to 2.3x read as "wacky".
- When two characters hold one object (a tug-of-war, a handover), the object is keyed to the measured hand or mitten tips every 2 frames.
- The mittens draw over the object's edges, and the object moves with the pull.
- Hands hovering over or beside a held object fail.

## 498 Ink lines are clean
- Character outlines must not read pixelated or doubled at any size.
- The ink ring is grown from a hard matte that has been eroded 2 px, so the card texture's light fringe never shows between the baked line and the ring (sth fix r41).

## 499 More real 3D objects, none passing through another
- Every set carries semi-realistic 3D props at Rick's density, and each set has its own props.
- No prop may intersect another prop or a character.
- An automatic AABB prop check (tools/propcheck.py) must read 0 before stills go to the owner. The failing example was the armchair inside the masonry heater.

## 500 Transitions land on the narration word
- Every join and every key visual change is timed to the word that names it. For example, the map lands on Paris on "Paris", the vault door slams on "lock", and the medals pop on "science", "writing" and "peace".
- The build reads word frames from the VO word timings, never from estimates.

## 501 No join mismatch
- At a join, both sides of the hidden cut show the identical device. That means the same card at the same apparent size (scaled per lens), so nothing changes identity mid-move. The failing example was blinds becoming a window pane at ~58 s.
- A join check compares both sides of every cut before review.

## 502 Faces keep changing
- Expressions change every few frames, like Rick's.
- Inside every held face, the face flicks to a sibling of the same feeling for 4-8 frames every 8-16 frames, then back.
- Each featured character carries a library of 30+ faces.
- A face held unchanged for more than about 1 second (blinks aside) fails.

## 503 Every scene looks new
- No scene may look like an earlier one: each beat gets a new place, or a clearly new time of day or lighting for a room that comes back (for example, the parlour by day, then at evening).
- The aim is to keep the viewer hooked through to the poster payoff.
- Repeating a room with the same light and framing fails.
