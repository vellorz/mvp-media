#!/bin/bash
# run_j2_act.sh IN.blend OUT.blend : new acting (owner notes) on the J2 v7 parts, then M's limb step, spoon, light, shadows, inputs. cwd = work dir.
W=/home/user/w; MO=$W/8no9kp/mockrun/motion; MM=/home/user/mm/mockrun-assembly; S=$W/occupu/mockrun-sets; J=$MM/journeys/J2; CI=$J/J2_contacts.json
B(){ /home/user/bpyenv/bin/python $MO/bpyrun.py -- "$@" 2>&1 | grep -a "_OK\|HEADSEAT\|FACEDIR\|FAIL\|FLICK\|FOLIAGE\|PASS\|FIXED\|Error\|line " | cut -c1-240; }
N=$PWD/act0.blend; L=$PWD/act1.blend; cp "$1" $N
python3 - $CI $PWD/c8.json <<'P'
import json,sys
d=json.load(open(sys.argv[1])); ev=d['events'] if isinstance(d,dict) else d
ev[:]=[e for e in ev if not (e.get('prop')=='S06_monk_spoon')]
for e in ev:
    if e.get('kind')=='push' and e['char']=='S06_shopman': e['kind']='hold'; e['f1']=e['release']=552
    if e.get('kind')=='knock' and e['char']=='S06_monk': e['hand']='h3-1'      # near arm knocks, the far one stays hidden
    e['release']=e.get('release',e.get('f1',e.get('grab')))
ev.append(dict(shot='S07',char='S06_monk',hand='h3-1',prop='S06_monk_spoon',grab=562,release=748,kind='hold',present=True))
json.dump(d,open(sys.argv[2],'w'))
P
B $N $W/8lsacm/charfix/bl_facedir.py $N; B $N $W/kqj95e/rick-foliage/foliage_pass.py $N; B $N $MM/knockfix.py $PWD/c8.json $N; B $N $J/j2_act2.py; B $N $J/j2_spoon.py
export BODYDIRS=/home/user/w/8lsacm/charfix/kit_lisbon/bodycards; B $N $W/8lsacm/charfix/bl_stance.py $N $J/J2_stances.json; B $N $W/8lsacm/charfix/bl_facedir.py $N
rm -f $L; bash $MO/limbfix.sh $N $PWD/c8.json $L 2>&1 | grep -v Segm
CT=$L.contacts.json; B $L $J/j2_armfinal.py; B $L $MM/onelegset.py; B $L $MM/footdown.py; B $L $J/j2_spoon.py; B $L $J/j2_armfinal.py flick; B $L $W/8lsacm/charfix/bl_headseat.py $L; B $L $MM/linkfix.py --fix $L
(cat $S/lightonchar_pass.py; echo; echo "bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)") > $PWD/loc_save.py; B $L $PWD/loc_save.py
B $L $S/shadowfix.py $L "$2"; B "$2" $W/8lsacm/charfix/bl_facedir.py x --check; B "$2" $W/8lsacm/charfix/bl_headseat.py x --check; B "$2" ${CHECKS:-/home/user/q/checks}/embed_inputs.py $CT $J/camplan_j2.json; B "$2" $J/j2_behinddoor.py; echo ACT_DONE; ls -la "$2"
