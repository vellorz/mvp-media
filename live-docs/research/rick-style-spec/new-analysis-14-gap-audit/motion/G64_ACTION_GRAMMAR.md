# G64: Rick's action grammar (Dec 7 2026, 06:40Z)

Owner, 06:00Z: "you need to have a developed understanding of how Rick does his movements, so we can then infer how the other movements will look." This document is that understanding. It is measured from Rick's frames, not guessed.

## Sources
- **Full pose-by-pose trace** of the #25 pick-up (25.8-28.2 s), done at 30 fps and rebuilt in r8. Kit: tkrtgf gap-audit/kit/pick25.
- **31 more actions** traced by eye at 10 fps. Each window runs from -1.0 to +1.4 s around the narrated verb, using word times from the auto captions. They span 22 videos (#01-#25), and the per-action notes are in G64_action_traces.md.
  - One sample was a noun and was skipped.
  - #20 was not on disk.
- **T024** from Antigravity: 20 clips of 3 s each. Median peak lean is 19 deg. There are about 4 key poses per 3 s, each held about 0.58 s. Hits and falls run on ones with 5-14 f of anticipation and 2-6 f of overshoot; normal acting runs on twos.
- **Blind test**: 5 untraced verbs predicted from this grammar before the frames were looked at (G64_blind_test.md). 2 were right and 1 mostly right. The other 2 had the right shape but missed on timing or camera, and those misses are folded in below.

## 1. Every physical verb falls into one of four modes

| Mode | Share (32) | What Rick does | Examples |
|---|---|---|---|
| **M1 SNAP + HOLD** | 6 | The new pose or state appears in 1-3 frames with no in-betweens. A camera push or a dissolve usually hides the snap. Then it is held dead still for at least 0.5 s. | sits (#05), feet up (#12), crept closer (#13), point (#21), coat off (#22), dive = vanish behind cover (#25), climbs out (#21, blind test) |
| **M2 PHRASED HIT / REACH** | 7 | Anticipation of about 0.3 s, which is a wind-up or a walk-in. Contact comes on or just after the word. The overshoot pose is held 0.2-0.5 s, recovery takes about 0.3 s, then a still hold. | grabs (#01, #04), dig (#10), slap (#22), swing (#25), smash (#23, blind test), the #25 pick-up |
| **M3 TRAVEL** | 11 | A continuous path or arc. The whole body tilts along the travel by 15-40 deg, and the camera rides with the mover or the prop. The travel is fast (0.3-0.6 s) when the result matters and steady when the travel is the joke. | climbs into the car, rope swing, walks, drags, thrown, slips, pushes the cart, tosses (the camera follows the prop), falls |
| **M4 CAMERA / FX STAGED** | 8 | Bodies stay still while eyes and faces swap. The camera does the verb: a crane toward the target, a pan along the point line, or a crash zoom. Props pop in on their nouns. | points at the clouds (#04), catch (#07), jumps out (#09), pick/choose (#19, #21), laughs, axe arrives (#24) |

**Abstract or generic verbs are never acted with a body.** Examples are "you can pick", "picks them carefully" and "chair is pushed in". These get a shot of the new state.

## 2. Timing to the word
These offsets are measured from when the verb word starts.

| Event | Typical offset |
|---|---|
| Shot change (8 f dissolve or hard cut) | -0.3 to +0.1 s; 13 of 32 changed shot within that window |
| Snap poses | -0.1 to 0 s |
| Contact of hits and grabs | 0 to +0.4 s, median about +0.25 s (#25 swing 0, #22 slap +0.2, #23 smash +0.3, #04 grab +0.4) |
| Wind-up start | 0.1-0.4 s before contact |
| Reactions (face swap) | about +0.1 s |
| Camera push-in start | 0.3-0.6 s before the verb |

- **The held END pose lands on the word that names the end state, not on the verb.** Example: "lifts a hammer over his HEAD" puts the overhead key on "head", +0.9 s after "lifts". The verb word starts the approach.
- Vehicle and object impacts land exactly on the word (0 to +0.1 s).

## 3. Phrasing and stillness
- **The beat order is** anticipation (about 0.3 s), then key, overshoot held 0.2-0.5 s, recovery about 0.3 s, then a dead-still hold.
  - This matches T024: about 4 key poses per 3 s, held about 0.58 s each, with about 0.25 s of in-betweens.
- **Between actions, bodies are dead still.** Faces swap every 0.2-0.4 s in dialogue. Held gestures (a presenting hand, a raised arm) do not drift. This confirms rule 608.
- In-betweens are few. When a pose changes a lot, Rick snaps it and covers the snap with camera motion instead of drawing a long move.

## 4. Body recipes
- **Lowering to the floor goes through the knees, not the waist.** Torso lean stays at 20-26 deg. The knees fold forward, the heels lift onto tip-toe (the ankle bend), and for a floor pick-up the far knee goes to the floor with its shin behind. The head tilts down over the target (from the #25 trace).
- **Effort against a load** is a 35-45 deg diagonal lean with straight arms when pushing (#23). Pulling or dragging leans back about 15 deg and walks backward (#10).
- **Impact received** is a flinch back of about 15 deg with squeezed eyes, held (#15).
- **Falls** are a rigid whole-body rotation about the contact point. They take about 0.3 s, accelerate, have no anticipation, and the face may stay deadpan (#24). Being thrown is the same rotation in the air, followed by landing dust (#14).
- **Throws:** the thrower faces the target (back or 3/4 to the camera) and the camera rides the prop (#23). In small tosses only the prop flies and the bodies barely move (#25).
- **Startle** is a hop up for 0.1-0.2 s. A dive is that hop, then the character vanishes behind cover and leaves a prop flying (hats) (#25).
- **Anger** means stomping toward the lens with crack or vein FX and a dutch camera roll, the body squared to the lens (#24).
- **Points** snap one straight arm out and hold it, with no lean (#21).
- **Movers come toward or pass the lens on diagonals.** Exits pass the camera (#06, #10, #25 creep).
- **Creep walk** (#25 trace): long reaching steps on planted feet, feet skimming the ground, hands clasped at the belly, a small bob, and a startled hold of about 6 f before the first step.

## 5. Camera coupling
- **The push-in starts before the verb**, 0.3-0.6 s earlier.
- **The big camera move belongs to the aftermath or payoff.** Examples: a crane up after the slap following the flying helmet, following the thrown prop, gliding to the "days since crash" sign. It is not used on the hit itself.
- **A crash zoom** takes about 4 f and lands on a punchline (#07).
- **Attention verbs** (point, look): the camera travels along the line to the target.

## How to infer a move Rick never shows
1. Pick the mode (M1-M4) from what the narration needs: a state, a hit or reach, a travel, or attention.
2. Take timing from section 2. Put the end pose on the end-state word.
3. Take body mechanics from section 4, using the closest recipe. Lower through the knees, lean into effort, rotate rigidly for falls.
4. Couple the camera using section 5.
5. Hold still afterwards.
