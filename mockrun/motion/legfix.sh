#!/bin/bash
# legfix.sh IN.blend OUT.blend [SHOTS]  (track M): repairs walk legs on a FINISHED blend: straight planted leg (walkstance), legs joined to
# the body + leftover leg tabs cleared (hipjoin), then re-checks. No chain rerun needed. RUN = your bpyrun command.
set -u; MO=$(cd "$(dirname "$0")" && pwd); RUN=${RUN:-"/home/user/bpyenv/bin/python $MO/bpyrun.py --"}; T=$(mktemp -d); S=${3:+--shots $3}
cp "$1" $T/a.blend
$RUN $T/a.blend $MO/walkstance.py $T/w.json $S --fix $T/a.blend | grep -E "^WALKSTANCE|^   "
$RUN $T/a.blend $MO/hipjoin.py $T/h.json $S --fix $T/a.blend | grep -E "^HIPJOIN"
cp $T/a.blend "$2"; echo "== recheck"
for g in walkstance hipjoin legjoin footlock; do $RUN "$2" $MO/$g.py $T/$g.json | grep -E "^[A-Z]+ (OK|FAIL)|^   [A-Z]"; done
