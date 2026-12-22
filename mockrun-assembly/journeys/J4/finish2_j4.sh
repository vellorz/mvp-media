#!/bin/bash
# finish2_j4.sh PART : version 2 last steps (owner notes Dec 22 02:31Z). chain_PART/out.blend -> chain_PART/final.blend. env OUT LPASS EMBED STANCEPLAN(optional json) HANDS(optional limbfix --hand list)
# order: side heads keep a three-quarter face (C) > standing cards (C) > legs (M legfix) > limbs + far arm (M limbfix) > light pass > last frame > see-through limit > camera reframe (K) > contacts + plan embedded
cd /home/user; p=$1; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; D=$OUT/chain_$p; T=$D/fin; mkdir -p $T
M=${MO2:-/home/user/w/8no9kp_m2/mockrun/motion}; C=${CF2:-/home/user/w/8lsacm_c2/charfix}; PY=/home/user/bpyenv/bin/python; RUN="$PY $M/bpyrun.py --"
export BODYDIRS=${BODYDIRS:-$C/kit_cast2/bodycards:$C/kit_draft/bodycards:/home/user/kit_j4/bodycards}
CT=$OUT/j4$p.contacts.json; s(){ n=$1; shift; "$@" > $T/$n.log 2>&1; echo "$n $(date +%T) $(grep -aE '^[A-Z_]+ ?(OK|PASS|FAIL)|_OK|Error|broke' $T/$n.log | tail -1 | cut -c1-170)"; }
export FACEDIRS=$C/kit_cast2/face2cards:$C/kit_lisbon/face2cards:$C/kit_draft/face2cards:/home/user/kit_j4/face2cards
s sideface $RUN $D/out.blend $C/bl_sideface.py $T/0.blend all; [ -s $T/0.blend ] || cp $D/out.blend $T/0.blend
s stance $RUN $T/0.blend $C/bl_stance.py $T/1.blend ${STANCEPLAN:-}; [ -s $T/1.blend ] || cp $T/0.blend $T/1.blend
s legfix bash $M/legfix.sh $T/1.blend $T/2.blend; [ -s $T/2.blend ] || cp $T/1.blend $T/2.blend
s limbfix bash $M/limbfix.sh $T/2.blend $CT $T/3.blend ${HANDS:+--hand $HANDS}; CT=$T/3.blend.contacts.json
F=$D/final.blend; cp $T/3.blend $F
s lightpass $RUN $F $J/lightpass.py ${LPASS:?} $F
[ $p = a ] && s lastframe $RUN $F $J/lastframe.py $F 1001 S12_extra
[ $p = b ] && s lastframe $RUN $F $J/lastframe.py $F 1210 S12_family
[ $p = a ] && s reframe $PY -I ${KF:-/tmp/cam/camfollow}/reframe.py $F ${KF:-/tmp/cam/camfollow}/plan/camera_plan.json $T/r.blend --shots S12 && [ -s $T/r.blend ] && cp $T/r.blend $F
s passlimit $RUN $F $J/passlimit.py $F
s embed $RUN $F ${EMBED:?} $CT $J/camplan_j4$p.json
echo FINISH2_DONE
