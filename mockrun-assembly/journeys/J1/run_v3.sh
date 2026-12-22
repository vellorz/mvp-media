#!/bin/bash
# run_v3.sh: whole J1 v3 from the build to the hand-over blend. Order from tracks M (arms, legs), K (travel, inside the chain) and S (light, shadow).
H=${H:-/home/user}; J=$(cd "$(dirname "$0")" && pwd); M=$H/w/8no9kp/mockrun/motion; S=$H/w/occupu/mockrun-sets; PY=$H/bpyenv/bin/python; R="$PY $M/bpyrun.py --"; O=$H/j1/J1_out.blend; C=$H/j1/J1_v3.contacts.json; T=$H/j1/v3; mkdir -p $T
s() { echo "== $1 $(date +%T)"; shift; "$@" 2>&1 | grep -aE "^[A-Z]+(_[A-Z]+)* |_OK|Error|assert" | cut -c1-230; }
if [ "${FROM:-}" != tail ]; then bash $J/run_j1.sh || exit 1; cp $H/j1/chain/out.blend $O; bash $J/legfix_all.sh $O; cp $O $T/legs.blend; else cp $T/legs.blend $O; fi
s kneefix $R $O $M/kneefix.py $T/knee.json --fix $O
s walkjoin $R $O $M/walkjoin.py $T/wj.json --fix $O
s pushpose $R $O $M/pushpose.py $H/j1/J1_build.contacts.json $O $C
s keyfix $R $O $J/keyfix.py $O
s shoulder $R $O $M/shouldergap.py $T/sg.json --fix $O
for i in 1 2; do s armpose$i $R $O $M/armpose.py $T/ap$i.json --contacts $C --idleout S01_soldier:-1,S01_soldierL:-1 --fix $O; done
s insert $R $O $M/insertcheck.py $T/insert.json
s armcap $R $O $M/armcap.py $T/cap.json --fix $O
s linkfix $R $O $H/w/9j1jvm/mockrun-assembly/linkfix.py --fix $O
s bubbles $R $O $J/bubbles.py $H/w/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json $O $J/bubble_pops.json
s finish $R $O $J/finish_j1.py
s shadowfix $PY $S/shadowfix.py $O $T/sf.blend; [ -s $T/sf.blend ] && mv $T/sf.blend $O
echo RUN_V3_DONE
