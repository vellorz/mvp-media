# S17-S18, version 2 (owner notes of Dec 22)
- `run_j4c.sh OUTDIR [part]` builds everything (about 15 min on 4 cores). Parts: build, front, look, act, limbs, last. Change a pose: edit `j4c_act.py`, run from `act` (about 7 min). Change a place, direction or face: edit QUEUE in `j4c_build.py`, run from `build`.
- `j4c_v2.blend` = the scene to render, contacts and camera plan are inside.
- `shard.py` cuts a few people with the props in their hands out of the street; limbfix.sh takes 1 minute that way and had not finished after 10 on the full street.
- `limbcheck` reports `arm x0` on six people: those are the far arms the owner wants hidden. Nothing else is reported by it.
- Needs the worktrees and kit folder named at the top of run_j4c.sh (branches 8no9kp, 8lsacm, nomqq7, occupu, rnzi6r) and embed_inputs.py from mvp-bridge mockrun-r-queue.
- The shot is f1211-1356 (f1357 already belongs to the next scene).
- Coat: `reoutfit.py` swaps the mustard coat for navy. `offstage.py` hides the eighth person, who stood exactly behind the seventh. `clothdab.py` keeps the shop man's cloth off his eye while he wipes his brow.
- The saved `j4c_v2.blend` had coat, eighth person, bushes and cloth added after the light and shadow steps, in that order; `run_j4c.sh` now does cloth and bushes before the light, but that order has not been run from start to end yet.
- Preview: `bpyrun.py -- j4c_v2.blend preview.py OUTDIR 1211 1357 1` (360x640, needs the PC render script pcrender_mock.py, path in pcstill_v2.py).
- Known reports that are not faults on screen: limbcheck `arm x0` (hidden far arms), limbroot LEGORDER on the boy from f1244 (he is out of the picture by then), contactcheck SINK of the monk into J4_tray (it reads the tray he holds as ground).
- `reviewfix.py`: door light, dusk pool, softer change between the floor pools, push-in on the shop man counting (Q's review of 2dd260dc).
- Dropped from the plan: the SOLD OUT board in S18. The monk stands in front of it from there, so the shop man's shock is about the queue and the cloth he let fall.
- legjoin STUB reports are bumps of 0.011 head widths in the coat drawings, under a pixel or two at draft size; no gap or joint fault reported.
- `lastfix.sh IN.blend act.contacts.json WORKDIR`: last step after run_j4c.sh (weight shifts for people who stand still, far arm at the end, elbow jumps, mittens in front). The saved blend has been through these steps, run one by one.

## Final version (owner notes of Dec 22 19:13Z): `j4c_v3.blend`
- `run_j4c.sh OUTDIR` now runs everything in one go, about 8 min (build, act, limbs, lastfix.sh, worn.py for the hat, details_v3.py, reviewfix.py). Needs also the worktree 8no9kp_new (branch 8no9kp @9b5a28e6 or newer).
- Curb: the line stands 18 cm further out on the street; the cards face the camera, so a foot reaches up to .2 m towards the kerb. curbfeet.py (kbeb2u) passes on every frame.
- S18: the shop man turns at f1331 to the SOLD OUT board, the picture widens to it (lens and shift). Monk and boy are off stage in both shots, he stood in front of the board.
- The line (owner Dec 23 00:24Z: "a person walks out of line ... this is absurd"): copied from Rick's one real line (video 10 f1178-1208, motion/staging/LINES_AND_CROWDS.md). Shop door open, the monk serves in front of it, everybody faces him with a coin in the near hand, feet planted for the whole shot, nobody changes place. steps.py is gone.
- Who moves and why: 1 holds his coin out because the shop man is counting him (f1230-1238); 2 is annoyed at the wait (face only); 3 leans his head out to see how long it takes (f1264-1294); 4 lifts his coin and looks at it (f1262-1290); 5 yawns (f1282-1296); 6 counts his coins; 7 waits. Anything without a reason was taken out (straw hat jump, knee dips, waving, laughing).
- The long line: farline.py places everybody on a gentle curve (1.0-1.2 head widths apart near us) and adds 14 copies down the street; reviewfix.py backs the camera out into the street on "down the street" until about 14 people show, then goes back to the shop man. From f1290 the monk is inside the shop behind the closed half of the door: sold out. His rolled sleeves (sleeves.py, from branch 8lsacm @df8ba37b) are made last, after the camera.
- Chalk on the shop man's fingers and forehead; no dust from the board (read as snow).
- Then `last_j4c.sh`: K's finalcam (fast zooms 4 -> 2), calmer start, floating dust hidden, Q's hem_clean (leg openings), cloth clear of the kerb, faceink, contacts and plan embedded.
