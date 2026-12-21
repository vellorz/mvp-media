#!/bin/bash
cd /home/user; L=w/rnzi6r/mockrun-2026-12-19/lead
[ -f mt/v4/mt_v4_build.blend ] || timeout 1200 bpyenv/bin/python mm/mockrun-assembly/mt_build.py rvk7r_day_v4c.blend w/occupu/mockrun-sets/blends/gate_GATE.blend w/occupu/mockrun-sets/blends/street_RIVER.blend w/8lsacm/charfix/kit_lisbon /tmp/sp_new.json $L/vo/take2_final.words.json mt/v4/mt_v4_build.blend > mt/v4/build.log 2>&1
rm -rf mt/v4/chain; CUES=/home/user/w/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json RFPLAN=/home/user/mt/camplan_k_mt.json RFSHOTS=S05,S06,S07,S08 KEEP=0 mm/mockrun-assembly/mt_chain.sh mt/v4/mt_v4_build.blend mt/v4/chain mt/v4/mt_v4_build.turnplan.json mt/v4/mt_v4_build.contacts.json mt/camplan_k_mt.json S05,S06 > mt/v4/chain_out.log 2>&1
echo V4_DONE >> mt/v4/chain_out.log
