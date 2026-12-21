B=$1; CT=$2; O=$3; mkdir -p $O
PY=/home/user/bpyenv/bin/python; MO=/home/user/w/8no9kp/mockrun/motion; RP=/home/user/w/40i0lc/rick-pop; RUN="$PY $MO/bpyrun.py --"
g(){ n=$1; shift; "$@" > $O/$n.log 2>&1; echo "$n: $(grep -aE 'PASS|FAIL|OK|faults|pairs|found' $O/$n.log | tail -1 | cut -c1-200)"; }
g coplanar_pc $RUN $B $RP/coplanar.py --min-area 0.002 &
g limbcheck $RUN $B $RP/limbcheck.py --step 1 &
g contact $RUN $B $RP/contactcheck.py --step 1 &
wait
g attach $RUN $B $RP/attachcheck.py &
g limbcount $RUN $B $MO/limbcount.py $O/limbs.json &
g legjoin $RUN $B $MO/legjoin.py $O/legjoin.json &
wait
g limbroot $RUN $B $MO/limbroot.py $O/limbroot.json --contacts $CT &
g shoulder $RUN $B $MO/shouldergap.py $O/shoulder.json &
g armpose $RUN $B $MO/armpose.py $O/armpose.json --contacts $CT &
wait
g propground $RUN $B $MO/propground.py $O/propground.json &
g hipjoin $RUN $B $MO/hipjoin.py $O/hipjoin.json &
g blcollide $RUN $B $MO/blcollide.py --contacts --out $O/blcollide.json &
wait
