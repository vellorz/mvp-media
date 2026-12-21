#!/bin/bash
# post.sh J (J7|J8): passes after mt_chain: [J8 camera pull] -> world-space hands -> the chain's own arm/leg settle passes -> gates
J=$1; j=${J,,}; cd /home/user/j78
PY=/home/user/bpyenv/bin/python; W=/home/user/w; MO=$W/8no9kp/mockrun/motion; H=$W/9j1jvm/mockrun-assembly; RP=$W/40i0lc/rick-pop
R="$PY $MO/bpyrun.py --"; B=$J/${j}_out.blend; CT=$J/${j}_build.contacts.json; L=$J/post.log; : > $L
s(){ echo "== $1 $(date +%T)" >> $L; shift; "$@" >> $L 2>&1; }
cp $J/chain/out.blend $B
[ $J = J8 ] && s pull $R $B code/j8_pull.py $B && s j8fix $R $B code/j8_fix.py $B 1917 11
[ $J = S22 ] && s s22fix $R $B code/s22_fix.py $B
s hands $R $B code/j78_handworld.py $CT $B
N='1 2'; [ $J = S22 ] && N=1   # 12 people: one round is enough, the checks below decide
for i in $N; do
 s armpose $R $B $MO/armpose.py $J/ap.json --contacts $CT --fix $B
 s limbroot $R $B $MO/limbroot.py $J/lr.json --contacts $CT --fix $B
done
s armsettle $R $B $H/armsettle.py $B
s legjoin $R $B $MO/legjoin.py $J/lj.json --fix $B
s handjitter $R $B $MO/handjitter.py $J/hj.json --contacts $CT --cues "$(cat $J/chain/mann_cues.json.spans 2>/dev/null)" --fix $B
s limbroot_last $R $B $MO/limbroot.py $J/lr.json --contacts $CT --fix $B
s lrcheck $R $B $MO/limbroot.py $J/lrw.json --contacts $CT
s limbw $R $B code/limbw.py $J/lrw.json $B
s legstub $R $B $W/8no_new/mockrun/motion/legjoin.py $J/lj2.json --fix $B
s legfix bash $W/8no_new/mockrun/motion/legfix.sh $B $J/lf.blend; [ -s $J/lf.blend ] && mv $J/lf.blend $B
[ $J = S22 ] && s linkfix $R $B code/linkfix.py --fix $B
s walkink $R $B code/walkink.py $B
s despike $R $B $H/despike.py $B
s tarts $R $B code/j78_tart.py $B
s whip $R $B code/whip.py $B ${J/J8/S25}
[ "$NOGATES" = 1 ] || bash $H/gates.sh $B $CT $J/gates 2>&1 | grep -a ":" | grep -v Segm
grep -aE "Traceback|Error:" $L | grep -v "Not freed" | head
