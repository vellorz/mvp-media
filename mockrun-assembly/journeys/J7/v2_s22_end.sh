cd /home/user/j78; . code/env.sh; CF=$W/8lsacm/charfix; R="$PY $W/8no9kp/mockrun/motion/bpyrun.py --"; T=S22/v2; mkdir -p $T
export KITS=$CF/kit_lisbon:$CF/kit_cast2:$CF/kit_draft FACEDIR=$CF/kit_draft/face2cards BODYDIR=$CF/kit_draft/bodycards BODYDIRS=$CF/kit_lisbon/bodycards:$CF/kit_cast2/bodycards:$CF/kit_draft/bodycards FACEDIRS=$CF/kit_draft/face2cards:$CF/kit_lisbon/face2cards:$CF/kit_cast2/face2cards CARDPY=$(command -v python3)
python3 -c "import cv2,PIL" 2>/dev/null || export CARDPY=$PY
st(){ n=$1; shift; "$@" > $T/$n.log 2>&1; echo "$n $(date +%T) $(grep -aE '_OK|FAIL|PASS|Error' $T/$n.log | grep -v 'Not freed' | tail -2 | tr '\n' ' ' | cut -c1-220)"; }
st armrest $R $T/5.blend $CF/bl_armrest.py $T/6.blend --contacts $T/5.blend.contacts.json
st linkfix $R $T/6.blend code/linkfix.py --fix $T/6.blend
bash code/look.sh $T/6.blend S22/final.blend

st fdcheck $R S22/final.blend $CF/bl_facedir.py x --check
st headseat $R S22/final.blend $CF/bl_headseat.py x --check
M=$W/8no_n/mockrun/motion; $R S22/final.blend $M/worn.py S22/worn.json --contacts $T/5.blend.contacts.json --pop S22_crowd_3:1606:.12 --fix S22/v2/7.blend 2>&1 | grep "WORN\|crowd"; $R S22/v2/7.blend code/s22_arms.py S22/v5.blend $T/5.blend.contacts.json 2>&1 | grep ARMS22; echo V2_DONE
$R S22/v5.blend code/s22_modern.py S22/v6.blend 0 0.13 2>&1 | grep _OK; $R S22/v6.blend code/linkfix.py 2>&1 | grep LINKCHECK
