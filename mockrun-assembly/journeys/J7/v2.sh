# v2.sh SHOT [WALKER] : version 2 of one J7 shot: chain (own camera kept) > post > shot fixes > C's side faces > limbfix > light and shadows
S=$1; s=${S,,}; X=$S/${s}_out.blend; cd /home/user/j78; . code/env.sh; R="$PY $W/8no9kp/mockrun/motion/bpyrun.py --"
export W KIT=/home/user/j78/kit MANNSEED=lisbon KEEP=0 WALKERS=$2 ENDGATES=0 BOB="st:.08,nm:.08,br:.08" RFPLAN=/home/user/j78/$S/camplan_$s.json RFSHOTS=NONE
export CUES=$W/rnzi6r/mockrun-2026-12-19/lead/plan/lisbon_cues_lead.json
python3 -c "import json;d=json.load(open('$RFPLAN'));d['shots']=[];d['beats']=[];json.dump(d,open('$S/camplan_none.json','w'))"
if [ "$3" != tail ]; then
[ $S = S24 ] && export AUTOWALK=0
rm -rf $S/chain; bash $W/9j1jvm/mockrun-assembly/mt_chain.sh $S/${s}_build.blend $S/chain $S/${s}_build.turnplan.json $S/${s}_build.contacts.json $S/camplan_none.json $S > $S/chain_out.log 2>&1
cp $S/chain/b.blend $S/chain/out.blend; NOGATES=1 bash code/post.sh $S > $S/post_out.log 2>/dev/null

fi
[ $S = S24 ] && $R $X code/s24_tray.py $X 2>&1 | grep -a TRAY_OK
CF=$W/8lsacm/charfix; $R $X $CF/bl_facedir.py $X 2>&1 | grep -aE 'FACEDIR|Error' | tail -3; FACEDIRS=$PWD/kit/face2cards:$CF/kit_draft/face2cards:$CF/kit_lisbon/face2cards:$CF/kit_cast2/face2cards $R $X $CF/bl_sideface.py $X all 2>&1 | grep -aE "SIDE|Error|Trace" | tail -4
bash $W/8no_n/mockrun/motion/limbfix.sh $X $S/${s}_build.contacts.json $S/limb.blend $LFARGS > $S/limb.log 2>&1; grep "CHECK\|BROKE\|logs" $S/limb.log
[ $S = S23 ] && $PY $W/occupu/mockrun-sets/keylamp.py S23/limb.blend S23/limb.blend S23 watts=${KEYW:-60} side=left 2>&1 | grep KEYLAMP_OK
[ $S = S23 ] && export LOC_SHADE_F=.50 LOC_SHADE=.25
[ $S = S24 ] && export LOC_SHADE_F=.78
bash code/look.sh $S/limb.blend $S/final.blend
[ $S = S23 ] && $R $S/final.blend code/s23_final.py $S/final.blend 2>/dev/null | grep OK

# hats and heads follow the movement: always the last step (track M)
$R $S/final.blend $W/8no_n/mockrun/motion/worn.py $S/worn.json --contacts $S/limb.blend.contacts.json --fix $S/worn.blend 2>&1 | grep "WORN done"; [ -s $S/worn.blend ] && mv $S/worn.blend $S/final.blend
[ $S = S23 ] && $R S23/final.blend code/armfront.py S23/af.blend S23_baker_n3-1:1722-1736:.05 S23_baker_n31:1756-1759:.05 2>/dev/null | grep _OK && $R S23/af.blend code/s23_shh.py S23/final.blend 2>/dev/null | grep _OK
[ $S = S24 ] && cp S24/final.blend S24/_l.blend && $R S24/_l.blend code/s24_look.py S24/_m.blend 2>/dev/null | grep _OK && $R S24/_m.blend code/s24_arm.py S24/_n.blend 2>/dev/null | grep _OK && $R S24/_n.blend code/armfront.py S24/final.blend S24_baker2_n31:1843-1853:.10 2>/dev/null | grep _OK
echo V2_DONE $S $(date +%T)
[ "$1" = S24 ] && $PY -I code/s24cam.py S24/final.blend S24/_c.blend && $R S24/_c.blend code/s24_sill.py S24/final.blend 2>/dev/null | grep _OK
# S23 last step: $R S23/v5.blend code/s23_pocket.py S23/v6.blend (replaces the shh finger)
