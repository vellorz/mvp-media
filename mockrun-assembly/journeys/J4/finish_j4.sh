#!/bin/bash
# finish_j4.sh PART : last look steps on a finished chain (env OUT, LPASS = lightonchar_pass.py of mockrun-sets). out.blend -> final.blend (gates run on final.blend: B=...)
cd /home/user; p=$1; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; D=$OUT/chain_$p; RUN="/home/user/bpyenv/bin/python /home/user/w/8no9kp_n/mockrun/motion/bpyrun.py --"; F=$D/final.blend
cp $D/out.blend $F
[ $p = b ] && $RUN $F $J/facefix.py $F S13_boy:1121:1151 content@1121,surprise@1130,starstruck@1139
[ $p = b ] && $RUN $F $J/facefix.py $F S12_boy:1114:1121 happy~PR@1114   # was a scowl on the bite
[ $p = a ] && $RUN $F $J/facefix.py $F S13_shopman:1061:1078 deadpan+tP~QL@1061,deadpan+tL~QL@1064,deadpan+tP~QL@1070,deadpan+tC~QL@1074   # 'burnt' sounds f1061-1077 in the voice file, the word list says 1069
[ $p = c ] && $RUN $F $J/offstage.py $F S12_crowd1:1307:1357 S12_monk:1307:1357 S12_crowd6:1211:1307 S12_crowd8:1211:1307   # 6 and 8 stand exactly behind 5 and 7: only their arms show, which reads as a person with four arms
[ $p != a ] && $RUN $F $J/sideface.py $F /home/user/kit_j4 boyL
# last arm steps (track M @bbed5438): shoulders, then the arm rule twice
MF=/home/user/w/8no9kp_k/mockrun/motion; CT=$OUT/j4$p.contacts.json
$RUN $F $MF/shouldergap.py $D/fin_sg.json --fix $F
IDLE=''; [ $p = c ] && IDLE='--idleout S12_crowd2:-1,S12_crowd4:-1,S12_crowd6:-1,S12_crowd8:-1,S12_crowd10:-1'   # queue arms that hung across the body
for k in 1 2; do $RUN $F $MF/armpose.py $D/fin_ap$k.json --contacts $CT $IDLE --fix $F; done
$RUN $F $MF/kneefix.py $D/fin_knee.json --fix $F   # real knees, last leg step
if [ $p = b ]; then   # the boy steps into and out of his stance instead of snapping; the family is still walking at the cut
  $RUN $F $J/closestep.py $F S12_boy::end:1099:3 S12_boy:.001:start:1154:3 S12_boy:.001:end:1177:3 S12_boy:.002:start:1184:2 S12_boy:.002:end:1207:3
  $RUN $F $J/lastframe.py $F 1210 S12_family
fi
$RUN $F $J/lightpass.py ${LPASS:?} $F
[ $p = a ] && $RUN $F $J/lastframe.py $F 1001 S12_extra   # the walkers are still walking at the cut
if [ -n "${SHADOW:-}" ]; then $RUN $F $SHADOW $F $D/final_sh.blend; cp $D/final_sh.blend $F; fi   # opt-in: track S shadowfix.py @83848f5cd draws a hard vertical line on the kerb in S13 (f1050)
$RUN $F $J/passlimit.py $F   # crowds: black patches behind stacked cards
$RUN $F ${EMBED:?} $CT $J/camplan_j4$p.json   # contacts + camera plan travel inside the blend (mvp-bridge mockrun-r-queue checks/embed_inputs.py)
echo FINISH_DONE
