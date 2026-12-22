#!/bin/bash
# limbchecks.sh X.blend CONTACTS.json [OUTDIR]: every check from the owner's notes of Dec 22 on arms, legs, hands and movement, side by side.
# NEEDS = this video's own table for planneeds.py (default needs_lisbon.json). Exit code 1 if one fails. RUN = your bpyrun command. Details per check in OUTDIR/*.txt. About 1 minute for a crowd blend, 20 s for two people.
set -u; MO=$(cd "$(dirname "$0")" && pwd); RUN=${RUN:-"/home/user/bpyenv/bin/python $MO/bpyrun.py --"}; D=${3:-$(mktemp -d)}; mkdir -p "$D"
$RUN "$1" $MO/armlayer.py $D/armlayer.json --contacts "$2" > $D/armlayer.txt 2>&1 &
$RUN "$1" $MO/armjump.py $D/armjump.json --contacts "$2" > $D/armjump.txt 2>&1 &
$RUN "$1" $MO/facedir.py $D/facedir.json --contacts "$2" > $D/facedir.txt 2>&1 &
$RUN "$1" $MO/headjoin.py $D/headjoin.json > $D/headjoin.txt 2>&1 &
$RUN "$1" $MO/movecheck.py $D/movecheck.json --contacts "$2" > $D/movecheck.txt 2>&1 &
( $RUN "$1" $MO/insertcheck.py $D/insertcheck.json; $RUN "$1" $MO/twohandcheck.py "$2" $D/twohand.json ) > $D/hands.txt 2>&1 &
for k in hipover propclip curbfeet handrules; do $RUN "$1" $MO/$k.py $D/$k.json --contacts "$2" > $D/$k.txt 2>&1 & done
$RUN "$1" $MO/planneeds.py $D/planneeds.json "${NEEDS:-$MO/needs_lisbon.json}" > $D/planneeds.txt 2>&1 &
wait; cat $D/armlayer.txt $D/armjump.txt $D/movecheck.txt $D/facedir.txt $D/headjoin.txt $D/hands.txt $D/hipover.txt $D/propclip.txt $D/curbfeet.txt $D/handrules.txt $D/planneeds.txt | grep -vE "^Read blend|^$"; echo "details: $D"
n=$(grep -hcE "^(ARMLAYER|ARMJUMP|MOVECHECK|FACEDIR|HEADJOIN|INSERTCHECK|TWOHAND|HIPOVER|PROPCLIP|CURBFEET|HANDRULES|PLANNEEDS) " $D/*.txt | paste -sd+ | bc); [ "$n" = 12 ] || { echo "LIMBCHECKS NOT RUN: only $n of 12 checks finished"; exit 2; }
grep -qhE "^(ARMLAYER|ARMJUMP|MOVECHECK|FACEDIR|HEADJOIN|INSERTCHECK|TWOHAND|HIPOVER|PROPCLIP|CURBFEET|HANDRULES|PLANNEEDS) +FAIL" $D/*.txt && { echo "LIMBCHECKS FAIL"; exit 1; }; echo "LIMBCHECKS OK"
