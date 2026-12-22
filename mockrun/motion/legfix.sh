#!/bin/bash
# legfix.sh IN.blend OUT.blend [SHOTS]  (track M): repairs walk legs on a FINISHED blend: straight planted leg (walkstance), legs joined to
# the body + leftover leg tabs cleared (hipjoin), round arm root ends (armcap), then re-checks. No chain rerun needed. RUN = your bpyrun command.
set -u; MO=$(cd "$(dirname "$0")" && pwd); RUN=${RUN:-"/home/user/bpyenv/bin/python $MO/bpyrun.py --"}; T=$(mktemp -d); S=${3:+--shots $3}
cp "$1" $T/a.blend
$RUN $T/a.blend $MO/walkstance.py $T/w.json $S --fix $T/a.blend | grep -E "^WALKSTANCE|^   "
$RUN $T/a.blend $MO/legjoin.py $T/j.json --fix $T/a.blend | grep -E "^LEGJOIN"   # before hipjoin: it moves the feet
$RUN $T/a.blend $MO/hipjoin.py $T/h.json $S --fix $T/a.blend | grep -E "^HIPJOIN"
$RUN $T/a.blend $MO/armcap.py $T/c.json --fix $T/a.blend | grep -E "^ARMCAP"
$RUN $T/a.blend $MO/legmatch.py $T/m.json --fix $T/a.blend | grep -E "^LEGMATCH (OK|FAIL)"
$RUN $T/a.blend $MO/kneefix.py $T/k.json --fix $T/a.blend | grep -E "^KNEE"   # last leg step: a real knee, low swing foot, tops tucked in
cp $T/a.blend "$2"; echo "== recheck"
for g in walkstance hipjoin legjoin footlock armcap legmatch kneefix; do $RUN "$2" $MO/$g.py $T/$g.json | grep -E "^[A-Z]+ (OK|FAIL)|^   [A-Z]"; done
