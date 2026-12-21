#!/bin/bash
# J4 (S12-S18) draft build + chain, cloud. KIT = merged symlink dir of charfix kit_lisbon + kit_cast2 + kit_draft (face2cards/ bodycards/).
# CHAIN: mt_chain.sh (this run used a copy whose read-only *_end checks run 4 at a time and lightfx walker = S12_boy)
cd /home/user; L=w/rnzi6r/mockrun-2026-12-19/lead; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; OUT=/home/user/mt/j4; export KIT=${KIT:-/home/user/kit_j4}
B=w/occupu/mockrun-sets/blends; mkdir -p $OUT
python3 $J/make_camplan.py w/nomqq7/camfollow/plan/camera_plan.json $J/camplan_j4.json
bpyenv/bin/python $J/j4_build.py mm/mockrun-assembly/rig/rig_bookseller.blend $B/street_QUEUE_DAY.blend $B/street_QUEUE_DUSK.blend $KIT $L/plan/shotplan.json $L/vo/take2_final.words.json $OUT/j4_build.blend > $OUT/build.log 2>&1
grep -q J4_BUILD_OK $OUT/build.log || exit 1
MANNSEED=lisbon HJCUES=${HJCUES:-1300-1357} CUES=/home/user/$L/plan/lisbon_cues_lead.json RFPLAN=$J/camplan_j4.json RFSHOTS=S12,S13,S14,S15,S16,S17,S18 bash ${CHAIN:-/home/user/mvp-media/mockrun-assembly/mt_chain.sh} $OUT/j4_build.blend $OUT/chain $OUT/j4_build.turnplan.json $OUT/j4_build.contacts.json $J/camplan_j4.json S12,S13 > $OUT/chain_out.log 2>&1
echo J4_DONE >> $OUT/chain_out.log
