# Building J4 (S12-S18)
1. `run/v4.sh` = build all of J4 (about 5 min) and split into parts a (S12-S13), b (S14-S16), c (S17-S18). Paths are /home/user/w/<branch suffix> worktrees; KITDIR = kit_j4 (merge of charfix kits). Change the output folder (mt/v4) first.
2. `run/v4b.sh` = chain per part (chain_j4.sh, needs run/j4_front.sh at /tmp/j4_front.sh).
3. `finish_j4.sh PART` (env OUT, LPASS, EMBED), then `gates_j4.sh` with B=final blend (run/v5b.sh shows the arguments).
4. Camera steps last: camfollow/travel.py (nomqq7 @94e277d) then `hidetill.py` (people hidden at the old cut must stay until the move ends).
5. `pcstill.py` = stills through the PC script's own cast choice (needs pcrender_mock.py from mvp-bridge at /tmp/pcr.py). Always use it: normal stills hide missing-cast faults.
