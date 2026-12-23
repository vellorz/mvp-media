#!/bin/bash
# limbchecks.sh X.blend CONTACTS.json [OUTDIR]: every check from the owner's notes of Dec 22 and 23 on arms, legs, hands, movement, faces, clipping, grips and lettering, side by side.
# NEEDS and STEPS = this video's own tables for planneeds.py, stepcheck.py, propfly.py and seecheck.py (default needs_lisbon.json, steps_lisbon.json). Exit code 1 if one fails. RUN = your bpyrun command. Details per check in OUTDIR/*.txt. About 2 minutes for a blend of five scenes (seecheck looks at every frame), 1 for a crowd blend, 20 s for two people.
set -u; MO=$(cd "$(dirname "$0")" && pwd); RUN=${RUN:-"/home/user/bpyenv/bin/python $MO/bpyrun.py --"}; D=${3:-$(mktemp -d)}; mkdir -p "$D"
slot() { while [ "$(jobs -rp | wc -l)" -ge "${J:-6}" ]; do wait -n; done; }      # at most J checks at a time: 14 on a crowd blend need more than 15 GB
slot; $RUN "$1" $MO/armlayer.py $D/armlayer.json --contacts "$2" > $D/armlayer.txt 2>&1 &
slot; $RUN "$1" $MO/armjump.py $D/armjump.json --contacts "$2" > $D/armjump.txt 2>&1 &
slot; $RUN "$1" $MO/facedir.py $D/facedir.json --contacts "$2" > $D/facedir.txt 2>&1 &
slot; $RUN "$1" $MO/headjoin.py $D/headjoin.json > $D/headjoin.txt 2>&1 &
slot; $RUN "$1" $MO/movecheck.py $D/movecheck.json --contacts "$2" --steps "${STEPS:-$MO/steps_lisbon.json}" > $D/movecheck.txt 2>&1 &
slot; ( $RUN "$1" $MO/insertcheck.py $D/insertcheck.json; $RUN "$1" $MO/twohandcheck.py "$2" $D/twohand.json --steps "${STEPS:-$MO/steps_lisbon.json}" ) > $D/hands.txt 2>&1 &
for k in hipover propclip curbfeet handrules legtop jumpstep; do slot; $RUN "$1" $MO/$k.py $D/$k.json --contacts "$2" > $D/$k.txt 2>&1 & done
slot; $RUN "$1" $MO/planneeds.py $D/planneeds.json "${NEEDS:-$MO/needs_lisbon.json}" > $D/planneeds.txt 2>&1 &
slot; $RUN "$1" $MO/stepcheck.py $D/stepcheck.json "${STEPS:-$MO/steps_lisbon.json}" > $D/stepcheck.txt 2>&1 &
slot; $RUN "$1" $MO/seecheck.py $D/seecheck.json "${STEPS:-$MO/steps_lisbon.json}" --contacts "$2" > $D/seecheck.txt 2>&1 &
for k in armbend facehold setclip partjoin touchcheck signcheck armthrough setpair groundcheck viewcheck inkcheck; do slot; $RUN "$1" $MO/$k.py $D/$k.json > $D/$k.txt 2>&1 & done      # Dec 23, balloon and Beethoven notes, and the learning notes of the same evening
slot; $RUN "$1" $MO/holdturn.py $D/holdturn.json --contacts "$2" > $D/holdturn.txt 2>&1 &
slot; $RUN "$1" $MO/mouthcheck.py $D/mouthcheck.json > $D/mouthcheck.txt 2>&1 &
slot; $RUN "$1" $MO/answercheck.py $D/answercheck.json > $D/answercheck.txt 2>&1 &
slot; $RUN "$1" $MO/propfly.py $D/propfly.json "${STEPS:-$MO/steps_lisbon.json}" > $D/propfly.txt 2>&1 &
wait; cat $D/armlayer.txt $D/armjump.txt $D/movecheck.txt $D/facedir.txt $D/headjoin.txt $D/hands.txt $D/hipover.txt $D/propclip.txt $D/curbfeet.txt $D/handrules.txt $D/planneeds.txt $D/legtop.txt $D/stepcheck.txt $D/jumpstep.txt $D/propfly.txt $D/seecheck.txt $D/answercheck.txt $D/mouthcheck.txt $D/armbend.txt $D/facehold.txt $D/setclip.txt $D/partjoin.txt $D/touchcheck.txt $D/signcheck.txt $D/armthrough.txt $D/setpair.txt $D/groundcheck.txt $D/viewcheck.txt $D/holdturn.txt $D/inkcheck.txt | grep -vE "^Read blend|^$"; echo "details: $D"
n=$(grep -hcE "^(ARMLAYER|ARMJUMP|MOVECHECK|FACEDIR|HEADJOIN|INSERTCHECK|TWOHAND|HIPOVER|PROPCLIP|CURBFEET|HANDRULES|PLANNEEDS|LEGTOP|STEPCHECK|JUMPSTEP|PROPFLY|SEECHECK|ANSWERCHECK|MOUTHCHECK|ARMBEND|FACEHOLD|SETCLIP|PARTJOIN|TOUCHCHECK|SIGNCHECK|ARMTHROUGH|SETPAIR|GROUNDCHECK|VIEWCHECK|HOLDTURN|INKCHECK) " $D/*.txt | paste -sd+ | bc); [ "$n" = 31 ] || { echo "LIMBCHECKS NOT RUN: only $n of 31 checks finished"; exit 2; }
python3 $MO/hardlist.py "$D"      # what stops the release, by itself
grep -qhE "^(ARMLAYER|ARMJUMP|MOVECHECK|FACEDIR|HEADJOIN|INSERTCHECK|TWOHAND|HIPOVER|PROPCLIP|CURBFEET|HANDRULES|PLANNEEDS|LEGTOP|STEPCHECK|JUMPSTEP|PROPFLY|SEECHECK|ANSWERCHECK|MOUTHCHECK|ARMBEND|FACEHOLD|SETCLIP|PARTJOIN|TOUCHCHECK|SIGNCHECK|ARMTHROUGH|SETPAIR|GROUNDCHECK|VIEWCHECK|HOLDTURN|INKCHECK) +FAIL" $D/*.txt && { echo "LIMBCHECKS FAIL"; exit 1; }; echo "LIMBCHECKS OK"
