cd /home/user/j78; . code/env.sh; CF=$W/8lsacm/charfix; R="$PY $W/8no9kp/mockrun/motion/bpyrun.py --"; T=S22/v2; mkdir -p $T
export KITS=$CF/kit_lisbon:$CF/kit_cast2:$CF/kit_draft FACEDIR=$CF/kit_draft/face2cards BODYDIR=$CF/kit_draft/bodycards BODYDIRS=$CF/kit_lisbon/bodycards:$CF/kit_cast2/bodycards:$CF/kit_draft/bodycards FACEDIRS=$CF/kit_draft/face2cards:$CF/kit_lisbon/face2cards:$CF/kit_cast2/face2cards CARDPY=$(command -v python3)
python3 -c "import cv2,PIL" 2>/dev/null || export CARDPY=$PY
st(){ n=$1; shift; "$@" > $T/$n.log 2>&1; echo "$n $(date +%T) $(grep -aE '_OK|FAIL|PASS|Error' $T/$n.log | grep -v 'Not freed' | tail -2 | tr '\n' ' ' | cut -c1-220)"; }
if [ "$1" != tail ]; then
st s22act $R S22/s22_v6.blend code/s22_act.py $T/0.blend
st facedir $R $T/0.blend $CF/bl_facedir.py $T/0.blend
st act $R $T/0.blend $CF/bl_act.py $T/1.blend $CF/plans/queue_now.json
st queue $R $T/1.blend $CF/bl_queue.py $T/2.blend NOW $T/stance.json
st stance $R $T/2.blend $CF/bl_stance.py $T/3.blend $T/stance.json
st side $R $T/3.blend $CF/bl_sideface.py $T/4.blend all
st window $PY $W/occupu/mockrun-sets/windowfix.py $T/4.blend $T/4.blend
st tram $R $T/4.blend code/s22_tram.py $T/4.blend
st foliage $PY $W/kqj95e/rick-foliage/foliage_pass.py $T/4.blend $T/4.blend
fi
bash $W/8no_n/mockrun/motion/limbfix.sh $T/4.blend S22/s22_build.contacts.json $T/5.blend > $T/limb.log 2>&1; grep "CHECK\|BROKE\|logs" $T/limb.log
st armrest $R $T/5.blend $CF/bl_armrest.py $T/6.blend --contacts $T/5.blend.contacts.json
st linkfix $R $T/6.blend code/linkfix.py --fix $T/6.blend
bash code/look.sh $T/6.blend S22/final.blend

st fdcheck $R S22/final.blend $CF/bl_facedir.py x --check
st headseat $R S22/final.blend $CF/bl_headseat.py x --check
