#!/bin/bash
# J2 (S06-S09) draft build + chain, cloud. Paths: /home/user/{bpyenv,w/<track worktrees>,mm}
cd /home/user; L=w/rnzi6r/mockrun-2026-12-19/lead; J=/home/user/mm/mockrun-assembly/journeys/J2; OUT=/home/user/mt/j2; mkdir -p $OUT
RIG=${RIG:-/home/user/mm/mockrun-assembly/rig/rig_bookseller.blend}
[ -f $OUT/j2_build.blend ] || timeout 1500 bpyenv/bin/python $J/j2_build.py $RIG w/occupu/mockrun-sets/blends/gate_GATE.blend w/occupu/mockrun-sets/blends/street_RIVER.blend w/8lsacm/charfix/kit_lisbon $L/plan/shotplan.json $L/vo/take2_final.words.json $OUT/j2_build.blend > $OUT/build.log 2>&1
rm -rf $OUT/chain; MANNSEED=lisbon CUES=/home/user/w/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json RFPLAN=$J/camplan_j2.json RFSHOTS=S05,S06,S07,S08,S09 KEEP=0 ENDGATES=${ENDGATES:-0} mm/mockrun-assembly/mt_chain.sh $OUT/j2_build.blend $OUT/chain $OUT/j2_build.turnplan.json $OUT/j2_build.contacts.json $J/camplan_j2.json S05,S06 > $OUT/chain_out.log 2>&1
echo J2_DONE >> $OUT/chain_out.log
