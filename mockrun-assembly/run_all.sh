#!/bin/bash
cd /home/user
L=w/rnzi6r/mockrun-2026-12-19/lead
timeout 900 bpyenv/bin/python mm/mockrun-assembly/mt_build.py rvk7r_day_v4c.blend w/occupu/mockrun-sets/blends/gate_GATE.blend w/occupu/mockrun-sets/blends/street_RIVER.blend w/8lsacm/charfix/kit_lisbon /tmp/sp_new.json $L/vo/take2_final.words.json mt/mt_S05-S07_v0.blend 2>&1 | grep -E "MT_BUILD|KNOCK|J2_FRAMING|DOOR_SWING|GROUND|rror|Trace"
rm -rf mt/chain1; KEEP=0 SHOTS=S05,S06 mm/mockrun-assembly/mt_chain.sh mt/mt_S05-S07_v0.blend mt/chain1 mt/mt_S05-S07_v0.turnplan.json mt/mt_S05-S07_v0.contacts.json mt/camplan_mt.json S05,S06 > /dev/null 2>&1
grep -E "Trace|Error|no card" mt/chain1/chain.log | head -5
grep -h "LIMB\|LEGJOIN\|LIMBROOT\|SHOULDERGAP\|SEAMFIX\|NARRACT\|COPLANAR\|CONTACT\|ATTACH\|coplanar\|limbcheck\|LIMBCHECK" mt/chain1/chain.log | tail -12; grep KNOCKFIX mt/chain1/chain.log
cd mm/mockrun-assembly/astra2/A2; rm -rf /home/user/mt/gates1
for sh in S05 S06; do timeout 1500 /home/user/bpyenv/bin/python rungates.py /home/user/mt/chain1/out.blend --gatedir /home/user/mt/gsrc --shot $sh --out /home/user/mt/gates1 --camplan /home/user/mt/camplan_mt.json --only motionprobe,blcollide,walkphase,bodymotion,handprop,contactevents,shouldergap,turnsync,facealive,headgap,camfollow_check > /dev/null 2>&1; echo "== $sh"; grep -E "^\| " /home/user/mt/gates1/gates_$sh.md | cut -d'|' -f2,4,7 | cut -c1-200 | tail -n +2; done
echo RUN_ALL_DONE
