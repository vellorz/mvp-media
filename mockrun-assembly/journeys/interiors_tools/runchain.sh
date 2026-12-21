#!/bin/bash
# runchain.sh J SHOTS RFSHOTS HJCUES
J=$1; cd /home/user/j/$J
export PY=/home/user/bpyenv/bin/python W=/home/user/w KIT=/home/user/j/kit MANNSEED=lisbon
export CUES=/home/user/w/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json RFPLAN=/home/user/j/$J/camplan_$J.json RFSHOTS=$3 HJCUES=$4
rm -rf chain; bash /home/user/w/9j1jvm/mockrun-assembly/mt_chain.sh ${J}_build.blend chain ${J}_build.turnplan.json ${J}_build.contacts.json camplan_$J.json $2 > chain_out.log 2>&1
echo CHAIN_EXIT >> chain_out.log
