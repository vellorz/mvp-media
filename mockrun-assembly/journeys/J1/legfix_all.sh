#!/bin/bash
# legfix_all.sh BLEND: track M's walkstance + hipjoin fixes on EVERY walk of every character (base span first, then .001, .002), in place.
B=$1; H=${H:-/home/user}; MO=$H/w/8no9kp/mockrun/motion; R="$H/bpyenv/bin/python $MO/bpyrun.py --"; J=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d)
for n in ${SPANS:-0 1 2}; do
  [ $n = 0 ] || $R $B $J/legswap.py $n $B | grep LEGSWAP
  $R $B $MO/walkstance.py $T/w.json --fix $B | grep -E "^WALKSTANCE|^   "
  $R $B $MO/hipjoin.py $T/h.json --fix $B | grep -E "^HIPJOIN"
  $R $B $MO/walkstance.py $T/w2.json | grep -E "^WALKSTANCE" | sed 's/^/recheck /'; $R $B $MO/hipjoin.py $T/h2.json | grep -E "^HIPJOIN" | sed 's/^/recheck /'
  [ $n = 0 ] || $R $B $J/legswap.py $n $B | grep LEGSWAP
done
