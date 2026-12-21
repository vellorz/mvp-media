#!/bin/bash
S=$1; s=${S,,}; cd /home/user/j78; . code/env.sh; export W KIT=/home/user/j78/kit MANNSEED=lisbon KEEP=0 WALKERS=$2
export CUES=$W/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json RFPLAN=/home/user/j78/$S/camplan_$s.json RFSHOTS=$S
rm -rf $S/chain; bash $W/9j1jvm/mockrun-assembly/mt_chain.sh $S/${s}_build.blend $S/chain $S/${s}_build.turnplan.json $S/${s}_build.contacts.json $RFPLAN $S > $S/chain_out.log 2>&1
bash code/post.sh $S > $S/post_out.log 2>/dev/null; bash code/gates2.sh $S > $S/gates2_out.log 2>/dev/null; echo DONE >> $S/gates2_out.log
