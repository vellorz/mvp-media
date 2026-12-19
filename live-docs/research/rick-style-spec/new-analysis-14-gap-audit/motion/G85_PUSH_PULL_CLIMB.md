# G85 PUSH / PULL / DRAG / CLIMB (Rick, traced at 30 fps)
Dec 7 2026 ~11:30Z. Bursts: /root/g61/pp85 (p_14_29.5, p_06_13.2, p_02_50.4) + /root/g61/rc79/r_13_2.4 (tool /root/g61/st78/burst.py). Catalog rows: climb 7, push/pull 14 (A/motion/catalog/ALL.tsv).

## Rick samples
| # | t | verb words | what moves | what holds |
|---|---|---|---|---|
| 13 | 2.4-3.9 | "and MOVED every single thing" | ~6 f dissolve lands on "moved" (2.63-2.83) straight into the end state: burglar already leaning ~45 deg, both arms forward on the couch arm, legs braced back | body frozen 1 s+; only the face swaps (eyes to wide ~3.70) |
| 14 | 29.5-31 | "so he DRAGGED it up a hill" | ~6 f dissolve into a backlit sunset silhouette; whole group (him + cart + vase) slides slowly up the slope | lean forward ~30 deg, held; no walk cycle visible in silhouette; camera static |
| 02 | 50.4-51.4 | "he's TRYING to RIP the bench" | camera pushes in steadily (~25 % over 1 s); floor speed-lines + pebbles flicker on twos from "trying"; window light swings; face: gritted teeth, eyes squeeze shut on "rip" (51.03) then reopen | body pose held: seated-squat, knees bowed wide, arms straight down gripping the bench behind, lean ~15 deg; only tiny head jitter |
| 06 | 13.2-14.7 | "a wall SO TALL nobody's ever" | camera cranes UP the ladder (the camera does the travel); climber back-view, hands/feet barely change for 20 f; on "tall" end (13.87) head+body swap to FRONT in 2 f (one 3/4 in-between, arm swings out with the prop), then cling-hold facing lens | front cling pose held 25 f+, face acts |

## Grammar (from 4 samples, INFERRED where n=1)
1. Effort verbs (push, pull, drag, rip, lift-heavy, climb) do NOT show the movement cycle. Rick cuts or dissolves (~6 f) straight to the strained END pose on the verb word, then HOLDS it.
2. Strain is sold by everything except the body: camera push-in or crane, FX (speed lines/dust/pebbles on twos), light flicker, face (teeth, eyes squeeze on the stressed word). Body at most jitters (cf. G74 strain tremble: head x +-0.5 % W, 6 f period).
3. Travel during effort = whole-pose slide (#14) or camera travel (#06 crane), never a step cycle.
4. Push lean 30-45 deg forward with legs braced back; pull/rip lean 15-30 deg with knees bowed wide; climb = back view, then 2 f turn to front on the line end.
5. Result payoff (object moves/breaks) is a separate shot or lands on the next stressed word (#02: "bench" 51.37 the bench lifts).

## Ours vs Rick
- motion_combos.json has lean_reach (15-30 deg, legs planted) but no push/pull/strain combo; builders improvise with walk + lean_reach = a walking cycle into the object (the exact thing Rick avoids).
- Pose library (poses_g61) has lunge/wide/squat leg cards that cover the braced and bowed stances; no back-view climb card.
- GAP: missing "strain_hold" combo: dissolve/cut onto pose, hold, face swap on stressed word, optional jitter + FX + camera push. Proposed as PS3 (not carded yet; fold with 623-625 batch if the owner approves those).

## Proposed combo spec: strain_hold (INFERRED parameters, MEASURED shape)
- at 0 (verb onset): set pose (lean 30-45 push / 15-30 pull), legs 'lunge_back' or 'wide_bow', arms straight toward object; no in-between (dissolve or cut covers it).
- hold N = until next phrase; head jitter x +-0.005 W period 6 f from +6 f.
- face: 'strain' on stressed word, 'eyes_shut_strain' 3-5 f, back to 'strain'.
- camera: push-in 15-25 % over the hold, or crane along the travel axis.
- FX: speed lines/dust on twos (cast.fx fx_dust; speed-line card needed).

## Test v1 (11:35Z): A/characters/g85_strain_hold_v1_vs_rick.mp4 (+ .jpg), kit push85/t85.py
- Our split rig holds a Rick-like push: lunge leg card (front knee bent, back leg long), lean 45 deg, both arms straight to the object, head jitter on threes, angry_squint -> shock at f33 (Rick 3.70), push-in 15 %, dust on twos behind the back foot. Reads as a strained push with zero cycle, like Rick.
- Still off vs Rick: Rick frames it as a medium shot (body ~60 % of height) with the object at chest height; ours is wide and the box low. Rick's head stays front-facing on a 3/4 body. Dissolve-in not built (do in edit).
