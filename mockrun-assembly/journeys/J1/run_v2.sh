#!/bin/bash
# run_v2.sh: whole J1 from the build to the hand-over blend: run_j1.sh, legs on every walk, key/zoom/face fixes, round arm ends, aliases + pack.
H=${H:-/home/user}; J=$(cd "$(dirname "$0")" && pwd); R="$H/bpyenv/bin/python $H/w/8no9kp/mockrun/motion/bpyrun.py --"; O=$H/j1/J1_out.blend
bash $J/run_j1.sh || exit 1
cp $H/j1/chain/out.blend $O; bash $J/legfix_all.sh $O
$R $O $J/armflow.py $O S01_soldier:1:16-42 S01_soldierL:-1:16-42 S01_soldier:1:62-98 S01_monk:-1:367-386 S01_monk:1:275-292:act S01_monk:1:300-346:act S01_monk:1:404-466:act | grep ARMFLOW   # again: contactfix and legfix move hands and bodies
$R $O $J/keyfix.py $O | grep -E "KEYFIX|KEY depth|FACES"; $R $O $H/w/8no9kp/mockrun/motion/armcap.py $H/j1/cap.json --fix $O | grep ARMCAP
$R $O $H/w/9j1jvm/mockrun-assembly/linkfix.py --fix $O | grep LINK   # light-link collections must stay exclude-only
$R $O $J/bubbles.py $H/w/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json $O $J/bubble_pops.json | grep BUBBLES
# M's arm rules (8no9kp@0870caa9) on the monk only: spoon in a bent-elbow hold; on the pushing soldiers the pass makes the elbows jump, armflow stays there
CHARS=S01_monk $R $O $J/armpose_one.py $H/j1/ap.json --contacts $H/j1/J1_build.contacts.json --fix $O | grep "ARMPOSE "
$R $O $J/elbowsmooth.py $O S01_monk:-1:349-374 S01_monk:-1:380-400 | grep ELBOW
$R $O $J/yard.py $O | grep YARD
$R $O $J/finish_j1.py | grep FINISH; echo RUN_V2_DONE
