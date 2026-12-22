# S17-S18, version 2 (owner notes of Dec 22)
- `run_j4c.sh OUTDIR [part]` builds everything (about 15 min on 4 cores). Parts: build, front, look, act, limbs, last. Change a pose: edit `j4c_act.py`, run from `act` (about 7 min). Change a place, direction or face: edit QUEUE in `j4c_build.py`, run from `build`.
- `j4c_v2.blend` = the scene to render, contacts and camera plan are inside.
- `shard.py` cuts a few people with the props in their hands out of the street; limbfix.sh takes 1 minute that way and had not finished after 10 on the full street.
- `limbcheck` reports `arm x0` on six people: those are the far arms the owner wants hidden. Nothing else is reported by it.
- Needs the worktrees and kit folder named at the top of run_j4c.sh (branches 8no9kp, 8lsacm, nomqq7, occupu, rnzi6r) and embed_inputs.py from mvp-bridge mockrun-r-queue.
