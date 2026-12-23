#!/bin/bash
# lastfix.sh IN.blend CONTACTS.json WORKDIR : the last small repairs (track M's notes, Dec 22) on the finished S17-S18 scene; result WORKDIR/h7.blend. About 3 min.
# Needs mvp-media branch 8no9kp @b650d2b4 or newer in W8 (armjump, armsmooth, actbody, farhide, gripfix). PREP/ACT near 0: only the people who stand still get a weight shift.
set -e; J=$(cd "$(dirname "$0")"; pwd); M=${W8:?worktree of 8no9kp}/mockrun/motion; R="${PY:-python} $M/bpyrun.py --"; D=$3; C=$2; mkdir -p "$D"
run(){ out=$1; shift; "$@" > "${out%.*}.log" 2>&1 || true; [ -e "$out" ] || { echo "FAILED $out"; exit 1; }; }      # bpy can crash on exit after it has saved: judge by the file
run $D/h1.blend $R "$1" $J/farend.py $D/h1.blend
PREP=.01 ACT=.01 run $D/h2.blend $R $D/h1.blend $M/actbody.py $C $D/act.json --fix $D/h2.blend
REL=4 run $D/h3.blend $R $D/h2.blend $M/farhide.py $D/far.json --contacts $C --fix $D/h3.blend
run $D/aj1.json $R $D/h3.blend $M/armjump.py $D/aj1.json --contacts $C
run $D/h4.blend $R $D/h3.blend $M/armsmooth.py $D/aj1.json $C --fix $D/h4.blend
run $D/h5.blend $R $D/h4.blend $M/gripfix.py $C $D/grip.json --front $D/h5.blend
rm -f $D/h6.blend; $R $D/h5.blend $M/shouldergap.py $D/sg.json --fix $D/h6.blend > $D/h6.log 2>&1 || true; [ -e $D/h6.blend ] || { grep -q 'SHOULDERGAP OK' $D/h6.log && cp $D/h5.blend $D/h6.blend; }      # nothing to repair = no file written
run $D/h7.blend $R $D/h6.blend $J/clothdab.py $D/h7.blend; echo LASTFIX_OK $D/h7.blend      # armsmooth once only: a second pass folded the arm of crowd3
