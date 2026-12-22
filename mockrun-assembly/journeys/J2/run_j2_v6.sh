#!/bin/bash
# run_j2_v6.sh IN.blend OUT.blend : J2 v5 parts -> v6 (door hand, visible knock, spoon, furnished room, floor shadows). Work dir = cwd.
set -e; W=/home/user/w; MO=$W/8no9kp/mockrun/motion; MM=/home/user/mm/mockrun-assembly; S=$W/occupu/mockrun-sets; J=$MM/journeys/J2
B(){ /home/user/bpyenv/bin/python $MO/bpyrun.py -- "$@" 2>&1 | grep -a "_OK\|^V6\|^[A-Z]* OK\|FAIL\|PASS\|FIXED\|Error\|line " | cut -c1-260 || true; }
N=$PWD/v6work.blend; CT=$PWD/c6.json; cp "$1" $N
/home/user/bpyenv/bin/python $MO/bpyrun.py -- $N $J/j2_movehold.py >/dev/null 2>&1 || true
B $N $J/j2_v6.py $PWD/j2_build.contacts.json $CT ${J1:-/home/user/mt/j1v2/J1.blend}
B $N $MM/knockfix.py $CT $N; B $N $J/j2_room.py $S/blends/street_RIVER.blend; B $N $MM/linkfix.py --fix $N
B $N $MO/kneefix.py $PWD/k.json --fix $N; B $N $MM/footdown.py
B $N $MO/shouldergap.py $PWD/a.json --fix $N; for i in 1 2; do B $N $MO/armpose.py $PWD/a.json --contacts $CT --fix $N; done
(cat $S/lightonchar_pass.py; echo; echo "bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)") > $PWD/loc_save.py; B $N $PWD/loc_save.py
B $N $S/shadowfix.py $N "$2"; B "$2" ${CHECKS:-/home/user/q/checks}/embed_inputs.py $CT $J/camplan_j2.json
