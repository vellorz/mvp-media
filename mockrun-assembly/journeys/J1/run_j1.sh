#!/bin/bash
# run_j1.sh: J1 build + chain. Needs the track worktrees under $H/w (see JOURNEY_BUILD_BRIEF.md), bpyenv (bpy 4.2) and the merged
# kit $H/kitJ1v2 (kit_lisbon + kit_cast2 links, soldier_h_X.png = soldier_h_X@F.png, blegsw1/2 = blegsW1/2, then kepi_cards.py).
H=${H:-/home/user}; cd $H; J=w/9j1jvm/mockrun-assembly/journeys/J1; L=$H/w/rnzi6r/mockrun-2026-12-19/lead; mkdir -p j1; rm -rf j1/chain j1/J1_build.blend
bpyenv/bin/python $J/J1_build.py w/9j1jvm/mockrun-assembly/rig/rig_bookseller.blend w/occupu/mockrun-sets/blends/gate_GATE.blend kitJ1v2 $L/plan/shotplan.json $L/vo/take2_final.words.json j1/J1_build.blend > j1/build.log 2>&1
grep -q J1_BUILD_OK j1/build.log || { tail -5 j1/build.log; exit 1; }
CUES=$L/plan/lisbon_cues_lead.json MANNSEED=lisbon KIT=$H/kitJ1v2 HWJSON=$H/j1/J1_build.handworld.json LFXHERO=S01_monk HERE=$H/w/9j1jvm/mockrun-assembly \
  $J/J1_chain.sh j1/J1_build.blend j1/chain j1/J1_build.turnplan.json j1/J1_build.contacts.json $J/camplan_J1.json S01 > j1/chain_out.log 2>&1   # WORKDIR relative: armsettle stops on an absolute one
echo RUN_J1_EXIT >> j1/chain_out.log
