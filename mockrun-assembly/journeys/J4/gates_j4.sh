#!/bin/bash
# gates_j4.sh OUT.blend CONTACTS GATEDIR PLAN SHOTS : B's gates.sh + the per-blend checks it leaves out (K camera, C faces/turns, M motion)
cd /home/user; B=$1; CT=$2; O=$3; PL=$4; export SHOTS=$5; mkdir -p $O; export PYTHONDONTWRITEBYTECODE=1
bash mvp-media/mockrun-assembly/gates.sh $B $CT $O
PY=/home/user/bpyenv/bin/python; MO=w/8no9kp/mockrun/motion; CF=w/8lsacm/charfix; L=w/rnzi6r/mockrun-2026-12-19/lead; RUN="$PY $MO/bpyrun.py --"
C=$L/plan/lisbon_cues_lead.json; W=$L/vo/take2_final.words.json
g(){ n=$1; shift; "$@" > $O/$n.log 2>&1; echo "$n: $(grep -aE 'PASS|FAIL|OK|faults|flags|found|Error' $O/$n.log | tail -1 | cut -c1-220)"; }
g camprobe $RUN $B mvp-media/mockrun-assembly/camprobe.py $PL &
g beatcheck $PY w/nomqq7/camfollow/beatcheck.py $B $PL $O &
g turnsync $RUN $B $CF/checks/turnsync.py $O/turnsync.json &
wait
g facealive $RUN $B $CF/checks/facealive.py $O/facealive.json &
g headgap $RUN $B $CF/checks/headgap.py --out $O/headgap.json &
g lipflap $RUN $B $CF/checks/lipflap.py $CF/talk/quotes_lisbon.json $O/lipflap.json &
wait
g talkcheck $RUN $B $MO/talkcheck.py $C $W $O/talkcheck.json &
g footlock $RUN $B $MO/footlock.py $O/footlock.json &
g handjitter $RUN $B $MO/handjitter.py $O/handjitter.json --contacts $CT --cues "$HJCUES" &
wait
g walkphase bash -c "$RUN $B $MO/motionprobe.py $O/probe.json && $PY $MO/walkphase.py $O/probe.json" &
g handprop $PY $MO/handprop.py $O/blcollide.json &
wait
