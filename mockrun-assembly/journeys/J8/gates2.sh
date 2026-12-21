#!/bin/bash
# gates2.sh J "SEAM FRAMES": the checks gates.sh does not run
J=$1; j=${J,,}; cd /home/user/j78; . code/env.sh; MO=$W/8no9kp/mockrun/motion; H=$W/9j1jvm/mockrun-assembly; R="$PY $MO/bpyrun.py --"; B=$J/${j}_out.blend; CT=$J/${j}_build.contacts.json; O=$J/gates; CP=$J/camplan_$j.json
$R $B $MO/footlock.py $O/footlock.json > $O/footlock.log 2>&1 &
$R $B $MO/handjitter.py $O/handjitter.json --contacts $CT --cues "$(cat $J/chain/mann_cues.json.spans 2>/dev/null || echo 600-655)" > $O/handjitter.log 2>&1 &
$R $B $H/screencheck.py $CP $CT $O/screen.json > $O/screen.log 2>&1 &
wait
$R $B $H/camprobe.py $CP > $O/camprobe.log 2>&1
grep -aE "^(FOOTLOCK|HANDJITTER)" $O/footlock.log $O/handjitter.log; grep -a -i "screen\|FAIL\|PASS\|HEAD\|CONTACT\|LEG" $O/screen.log | cut -c1-260 | head -40; grep -a -o "FLAG f[0-9]* [^|]*" $O/camprobe.log
