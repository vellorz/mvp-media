#!/bin/bash
# chain_j4.sh PART CAMSHOTS SHOTS WALKERS HJ "SHARD1 SHARD2.."  : B's mt_chain.sh steps in the same order on one J4 part; the slow
# per-character steps (limbroot2..handjitter) run on character shards in parallel (charshard.py), then merge; + whipfix + M legfix.
# /tmp/j4_front.sh = mt_chain.sh cut before 'step limbroot2'.
cd /home/user; p=$1; S=$2; SH=$3; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; H=/home/user/mvp-media/mockrun-assembly; O=${OUT:-/home/user/mt/j4}; WD=$O/chain_$p; L=/home/user/w/rnzi6r/mockrun-2026-12-19/lead
MO=/home/user/w/8no9kp_n/mockrun/motion; RP=/home/user/w/40i0lc/rick-pop; RUN="/home/user/bpyenv/bin/python $MO/bpyrun.py --"; CT=$O/j4$p.contacts.json; IG='^win_hole|^fx_|FX|haze|dust|_src$'
export PYTHONDONTWRITEBYTECODE=1 KIT=/home/user/kit_j4 MANNSEED=lisbon HJCUES=$5 WALKERS="$4" CUES=$L/plan/lisbon_cues_lead.json RFPLAN=$J/camplan_j4$p.json RFSHOTS=$SH
# RESUME=1: keep the front chain's result, start again at regrab (b.blend1 = the blend before it)
if [ -n "${RESUME:-}" ]; then cp $WD/b.blend1 $WD/b.blend; else rm -rf $WD; mkdir -p $WD; fi
[ -n "${RESUME:-}" ] || bash /tmp/j4_front.sh $O/j4$p.blend $WD $O/j4$p.turnplan.json $CT $J/camplan_j4$p.json $S > $O/chain_$p.out 2>&1
s(){ echo "== $1 $(date +%T)"; shift; "$@" 2>&1; }
s whipfix0 $RUN $WD/b.blend $J/whipfix.py $WD/b.blend > $WD/whipfix0.log 2>&1   # before regrab: a wrong camera angle gives a wrong reach
s hipover0 $RUN $WD/b.blend $J/hipover.py $WD/b.blend > $WD/hipover0.log 2>&1   # hips over the feet before the hands are aimed
s regrab $RUN $WD/b.blend $J/regrab.py $CT > $WD/regrab.log 2>&1   # hands meet the props under the final camera
HJ="$5,$(cat $WD/mann_cues.json.spans)"; HJ=${HJ%,}; HJ=${HJ#,}
shard(){ i=$1; B=$WD/s$i.blend; { s cut $RUN $WD/b.blend $J/charshard.py cut $B $2
 s limbroot2 $RUN $B $MO/limbroot.py $WD/lr1_$i.json --contacts $CT --fix $B
 s footlock2 $RUN $B $MO/footlock.py $WD/fl_$i.json --fix $B
 s rootsync $RUN $B $MO/rootsync.py $B
 for k in 1 2; do s armpose$k $RUN $B $MO/armpose.py $WD/ap${k}_$i.json --contacts $CT --fix $B; s limbroot3_$k $RUN $B $MO/limbroot.py $WD/lr3${k}_$i.json --contacts $CT --fix $B; done
 s armsettle $RUN $B $H/armsettle.py $B
 s handjitter $RUN $B $MO/handjitter.py $WD/hj_$i.json --contacts $CT --cues "$HJ" --fix $B; echo SHARD_DONE; } > $WD/s$i.log 2>&1; }
n=0; LST=; for c in $6; do n=$((n+1)); shard $n $c & LST=$LST,$WD/s$n.blend; done; wait
B=$WD/m.blend
{ s merge $RUN $WD/b.blend $J/charshard.py merge $B ${LST#,}
s talk $RUN $B $MO/talk.py $CUES $L/vo/take2_final.words.json $B --report $WD/talk.json
s propground $RUN $B $MO/propground.py $WD/propground1.json --fix $B
[ -n "${LEGFIX_LATER:-}" ] || s legjoin2 $RUN $B $MO/legjoin.py $WD/legjoin1.json --fix $B      # finish2_j4.sh joins the legs again on the final cards, so not twice
s despike $RUN $B $H/despike.py $B
s attachfix $RUN $B $RP/attachcheck.py --fix --out $B
# contactfix left out: on J4 every finding is the monk's own tray read as ground (438 skips, 0 fixes, 4-20 min); gates_j4.sh still checks it
s coplanar $RUN $B $RP/coplanar.py --min-area 0.002 --fix --ignore "$IG" --out $B
s coplanargrow $RUN $B $RP/coplanar.py --min-area 0.002 --fix --grow --ignore "$IG" --out $B
s whipfix $RUN $B $J/whipfix.py $B
if [ -n "${LEGFIX_LATER:-}" ]; then cp $B $WD/out.blend; else s legfix bash $MO/legfix.sh $B $WD/out.blend; fi      # LEGFIX_LATER=1: finish2_j4.sh runs legfix and its checks on the newer blend
s legmatch $RUN $WD/out.blend $MO/legmatch.py $WD/legmatch.json --fix $WD/out.blend
s linkfix $RUN $WD/out.blend $H/linkfix.py $WD/out.blend --fix $WD/out.blend
[ $p = b ] && s castfix $RUN $WD/out.blend $J/castfix.py S16=S12
echo CHAIN_DONE; } > $WD/tail.log 2>&1
