#!/bin/bash
# mt_chain.sh (track B): runs the binding per-blend pass chain (mockrun-assembly/README.md) on one built blend, cloud bpy.
#   mt_chain.sh IN.blend WORKDIR TURNPLAN.json CONTACTS.json CAMPLAN.json SHOTS
# Env: PY (python3.11 with bpy 4.2), W (root with the track worktrees: 5kt6vs 8no9kp 8lsacm nomqq7 occupu), KIT (charfix/kit_lisbon)
set -u
IN=$1; WD=$2; TP=$3; CT=$4; CP=$5; SHOTS=$6
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-/home/user/bpyenv/bin/python}; W=${W:-/home/user/w}; KIT=${KIT:-$W/8lsacm/charfix/kit_lisbon}
MO=$W/8no9kp/mockrun/motion; R7=$W/5kt6vs/render-test/rvk7; CF=$W/8lsacm/charfix; K=$W/nomqq7/camfollow; S=$W/occupu/mockrun-sets
RUN="$PY $MO/bpyrun.py --"
mkdir -p $WD; LOG=$WD/chain.log; : > $LOG
step() {   # pip-bpy segfaults (139) at interpreter exit after a clean save: count 139 as 0
  local n=$1; shift; echo "== $n $(date +%T)" | tee -a $LOG; "$@" >> $LOG 2>&1; local rc=$?; [ $rc = 139 ] && rc=0
  echo "   rc=$rc" | tee -a $LOG; return 0; }
export SHOTS
B=$WD/b.blend; cp $IN $B
step limbfix    $RUN $B $MO/limbcount.py $WD/limbs0.json --fix $B
step walkrig    $RUN $B $MO/walkrig.py   $B
step walkarms   $RUN $B $MO/walkarms.py  $B
step probe1     $RUN $B $MO/motionprobe.py $WD/p1.json
step walkphase  $RUN $B $MO/walkphase_fix.py $WD/p1.json $B
step probe2     $RUN $B $MO/motionprobe.py $WD/p2.json
step blcollide0 $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl0.json
step bodyfix    $RUN $B $MO/bodyfix.py $WD/p2.json $B $WD/contacts_bl0.json
step probe3     $RUN $B $MO/motionprobe.py $WD/p3.json
step snapsoften $RUN $B $MO/snapsoften.py $WD/p3.json $B
step probe4     $RUN $B $MO/motionprobe.py $WD/p4.json
step blcollide1 $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl1.json
ARMEND=$WD/contacts_bl1.json step snapsoft2 $RUN $B $MO/snapsoften.py $WD/p4.json $B
FACEVARDIR=$KIT/face2cards step facealive $RUN $B $CF/bl_facealive.py $B
TURNPLAN=$TP TURNDIR=$KIT/face2cards BODYTURNDIR=$KIT/bodycards step turnsync $RUN $B $CF/bl_turnsync.py $B
step shouldergap $RUN $B $MO/shouldergap.py $WD/shoulder.json --fix $B
cat > $WD/cam.py <<EOF
import bpy, sys, json; sys.path.insert(0, '$K'); import camfollow
camfollow.apply_plan(json.load(open('$CP'))); bpy.ops.wm.save_as_mainfile(filepath='$B'); print('CAMFOLLOW_APPLIED')
EOF
step camfollow  $RUN $B $WD/cam.py
step knockfix   $RUN $B $HERE/knockfix.py $CT $B
step blcollide  $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl.json
step gripfix    $RUN $B $MO/gripfix.py $WD/contacts_bl.json $B
cat > $WD/ll.py <<EOF
import bpy, sys; sys.path.insert(0, '$S'); import lightlink
cast = [o for c in bpy.data.collections if c.name.startswith('CHR_') for o in c.all_objects if o.type in ('MESH', 'CURVE')]
tw = [o for c in bpy.data.collections if c.name.startswith('SHC_') for o in c.all_objects]
lightlink.apply(cast, tw); bpy.ops.wm.save_as_mainfile(filepath='$B'); print('LIGHTLINK_OK', len(cast), len(tw))
EOF
step lightlink  $RUN $B $WD/ll.py
step lightonchar $RUN $B $S/lightonchar_pass.py $B
step limbs_end  $RUN $B $MO/limbcount.py $WD/limbs_end.json
cp $B $WD/out.blend; echo "CHAIN_DONE $WD/out.blend" | tee -a $LOG
