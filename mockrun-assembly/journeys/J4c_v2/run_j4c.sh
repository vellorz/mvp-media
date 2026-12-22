#!/bin/bash
# run_j4c.sh OUTDIR [FROM]: S17-S18 version 2, whole build. FROM = build | front | look | act | limbs | last (start again at that part); env TO = stop after that part.
# The acting is authored (j4c_act.py), so the passes that invent or bend motion (narract, mannerisms, bodyfix, snapsoften, walk tools) are left out.
cd /home/user; D=$1; F=${2:-build}; N=/home/user/mvp-media/mockrun-assembly/journeys/J4c_v2; J=$N/../J4; W=/home/user/w; MO=$W/8no9kp/mockrun/motion; CF=$W/8lsacm/charfix; K=$W/nomqq7/camfollow
PY=/home/user/bpyenv/bin/python; RUN="$PY $MO/bpyrun.py --"; L=$W/rnzi6r/mockrun-2026-12-19/lead; B=$W/occupu/mockrun-sets/blends; KIT=/home/user/kit_j4; CT=$D/c.contacts.json; mkdir -p $D
export PYTHONDONTWRITEBYTECODE=1 BPY=$PY
O=(build front look act limbs last); ix(){ for i in ${!O[@]}; do [ ${O[$i]} = $1 ] && echo $i; done; }; at(){ [ $(ix $1) -ge $(ix $F) ] && [ $(ix $1) -le $(ix ${TO:-last}) ]; }
s(){ local n=$1; shift; local t=$(date +%s); "$@" > $D/$n.log 2>&1; echo "$n $(( $(date +%s) - t ))s | $(grep -aE '_OK|OK |_FAIL|FAIL|Error' $D/$n.log | tail -1 | cut -c1-200)"; }
if at build; then
s build $PY $N/j4c_build.py $N/../../rig/rig_bookseller.blend $B/street_QUEUE_DAY.blend $B/street_QUEUE_DUSK.blend $KIT $L/plan/shotplan.json $L/vo/take2_final.words.json $D/build.blend
s split $RUN $D/build.blend $J/j4_split.py $D/c c; fi
if at front; then      # B's front chain without the motion passes: extra limbs off, blinks, turns, shoulders, camera, lights
grep -vE '^(ARMEND=\S+ )?step (legstretch|walkrig|footlock|walkarms|probe[0-9]|walkphase|blcollide[01]?|bodyfix|narract|mannerisms|mannact|snapsoften|snapsoft2|knockfix|gripfix) ' $J/run/j4_front.sh | sed 's/^ARMEND.*$//' > $D/front.sh
MO=$MO KIT=$KIT WALKERS=S12_monk RFPLAN=$N/camplan_j4c.json RFSHOTS=S17,S18 s front bash $D/front.sh $D/c.blend $D/chain $D/c.turnplan.json $CT $N/camplan_j4c.json S12
grep -aE "rror" $D/chain/chain.log | sort | uniq -c | head; fi
if at look; then       # own head, outfit and legs for everybody
FACEDIR=$KIT/face2cards BODYDIR=$KIT/bodycards CARDPY=$PY s queue $RUN $D/chain/b.blend $CF/bl_queue.py $D/q.blend OLD $D/stance.json
$PY - $D/stance.json <<'P'
import json, sys; p = json.load(open(sys.argv[1]))
p.update({'S12_monk': [[1211, ['tired', 'down', 'down']]], 'S12_shopman': [[1211, ['planted', 'hip', 'hip']]], 'S12_boy': [[1211, ['close', 'down', 'down']]]})
for n, legs in zip(range(1, 9), ('hipshot', 'crossed', 'attention', 'easy', 'bowed', 'close', 'planted', 'plain')): p[f'S12_crowd{n}'][0][1][0] = legs
json.dump(p, open(sys.argv[1], 'w'))
P
BODYDIRS=$KIT/bodycards:$CF/views19 s stance $RUN $D/q.blend $CF/bl_stance.py $D/st.blend $D/stance.json; fi
if at act; then cp $CT $D/act.contacts.json; s act $RUN $D/st.blend $N/j4c_act.py $D/act.blend $D/act.contacts.json; fi
if at limbs; then      # in three groups at once and without the street: 1 minute, on the full street it had not finished after 10
G=(S12_crowd1,S12_crowd2,S12_crowd3,S12_crowd4 S12_crowd5,S12_crowd6,S12_crowd7,S12_crowd8 S12_shopman,S12_monk,S12_boy)
lim(){ rm -f $D/l$1.blend; $RUN $D/act.blend $N/shard.py $D/s$1.blend $2 > $D/shard$1.log 2>&1; bash $MO/limbfix.sh $D/s$1.blend $D/act.contacts.json $D/l$1.blend > $D/limbs$1.log 2>&1; }
for i in 0 1 2; do lim $((i+1)) ${G[$i]} & done; wait; grep -aE "^(CHECK .*FAIL|BROKE)" $D/limbs?.log
s merge $RUN $D/act.blend $J/charshard.py merge $D/limb.blend $D/l1.blend,$D/l2.blend,$D/l3.blend; fi
if at last; then
s travel $PY -I $K/travel.py $D/limb.blend $K/plan/camera_plan.json $D/tr.blend --only 1307
S=$W/occupu/mockrun-sets
s legpool1 $PY $S/legpool.py $D/tr.blend $D/lp1.blend S17; s legpool2 $PY $S/legpool.py $D/lp1.blend $D/lp2.blend S18
s cloth $RUN $D/lp2.blend $N/clothdab.py $D/cl.blend
s foliage $PY $W/kqj95e/rick-foliage/foliage_pass.py $D/cl.blend $D/fo.blend      # leafy bushes, before the light
s light $RUN $D/fo.blend $J/lightpass.py $S/lightonchar_pass.py $D/li.blend
s shadow $PY $S/shadowfix.py $D/li.blend $D/sh.blend
CARDPY=$PY s coat $RUN $D/sh.blend $N/reoutfit.py $D/co.blend $CF $KIT/bodycards mustardcoat navy     # mustard coat + red waistcoat read as a hot dog
s offstage $RUN $D/co.blend $J/offstage.py $D/of.blend S12_crowd8:1211:1357 S12_monk:1211:1357 S12_boy:1211:1357      # 8 stands exactly behind 7; monk and boy have no part here and stood before the board
s pass $RUN $D/of.blend $J/passlimit.py $D/pa.blend
W8=$W/8no9kp_new PY=$PY s lastfix bash $N/lastfix.sh $D/pa.blend $D/act.contacts.json $D/lf      # weight shifts, far arm, elbow jumps, mittens, cloth
HL=$W/8no9kp_new/mockrun/motion; s steps $RUN $D/lf/h7.blend $N/steps.py $D/steps.blend      # jointed legs: real steps, bent knees
s hat $PY $HL/bpyrun.py -- $D/steps.blend $HL/worn.py $D/worn.json --contacts $D/act.contacts.json --fix $D/hat.blend
s details $RUN $D/hat.blend $N/details_v3.py $D/det.blend      # stepping out of the line, chalk
s review $RUN $D/det.blend $N/reviewfix.py $D/final.blend      # door light, dusk pool, push-in on the count, S18 widens to the board
$RUN $D/final.blend $CF/bl_facedir.py x --check 2>&1 | grep -aE 'FACEDIR' | tail -1
$PY - $D/act.contacts.json $D/final.contacts.json <<'P'      # monk and boy are off stage: their contacts go too
import json, sys; json.dump([e for e in json.load(open(sys.argv[1])) if e['char'] not in ('S12_monk', 'S12_boy')], open(sys.argv[2], 'w'), indent=1)
P
s embed $RUN $D/final.blend $W/bq/checks/embed_inputs.py $D/final.contacts.json $N/camplan_j4c.json; fi
echo RUN_DONE
