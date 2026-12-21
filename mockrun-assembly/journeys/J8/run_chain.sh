#!/bin/bash
cd /home/user/j78
export W=/home/user/w KIT=/home/user/j78/kit MANNSEED=lisbon KEEP=0 WALKERS=S25_monk
export CUES=$W/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json RFPLAN=/home/user/j78/J8/camplan_j8.json RFSHOTS=S25
rm -rf J8/chain
bash $W/9j1jvm/mockrun-assembly/mt_chain.sh J8/j8_build.blend J8/chain J8/j8_build.turnplan.json J8/j8_build.contacts.json J8/camplan_j8.json S25 > J8/chain_out.log 2>&1
echo CHAIN_EXIT >> J8/chain_out.log
