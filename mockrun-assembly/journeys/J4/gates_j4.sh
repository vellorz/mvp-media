#!/bin/bash
# gates_j4.sh PART SHOTS "SHARD1 SHARD2.." : B's full gates.sh list + K camera, C faces/turns, M motion, B screencheck on one finished J4 part.
# Character-only checks run per shard (set and other characters removed, same frames, same thresholds); set checks run on the full blend.
cd /home/user; p=$1; export SHOTS=$2 PYTHONDONTWRITEBYTECODE=1; J=/home/user/mvp-media/mockrun-assembly/journeys/J4; O4=${OUT:-/home/user/mt/j4}; B=${B:-$O4/chain_$p/out.blend}; CT=$O4/j4$p.contacts.json; PL=$J/camplan_j4$p.json; O=$O4/gates_$p
mkdir -p $O; PY=/home/user/bpyenv/bin/python; MO=${MOW:-w/8no9kp_m3}/mockrun/motion; CF=w/8lsacm_c2/charfix; RP=w/40i0lc/rick-pop; H=mvp-media/mockrun-assembly; L=w/rnzi6r/mockrun-2026-12-19/lead; RUN="$PY $MO/bpyrun.py --"
C=$L/plan/lisbon_cues_lead.json; W=$L/vo/take2_final.words.json; HJ="$3,$(cat $O4/chain_$p/mann_cues.json.spans)"; HJ=${HJ%,}; HJ=${HJ#,}
g(){ n=$1; shift; [[ " ${SKIP:-} " = *" $n "* ]] && return; "$@" > $O/$n.log 2>&1; echo "$n: $(grep -aE 'PASS|FAIL|OK|faults|flags|found|Error' $O/$n.log | tail -1 | cut -c1-230)"; }
n=0; for c in $4; do n=$((n+1)); $RUN $B $J/charshard.py cut $O/s$n.blend $c > $O/cut$n.log 2>&1 & done
$RUN $B $J/notray.py $O/notray.blend > $O/notray.log 2>&1 & wait
JOBS=()
q(){ while [ $(jobs -rp | wc -l) -ge ${PAR:-4} ]; do sleep 0.5; done; g "$@" & }
q coplanar $RUN $B $RP/coplanar.py --min-area 0.002
q limbcheck $RUN $B $RP/limbcheck.py --step 1
q limbcheck_mw $RUN $B $J/limbcheck_mw.py --step 1
q contact_notray $RUN $O/notray.blend $RP/contactcheck.py --step 1
q attach $RUN $B $RP/attachcheck.py
q legjoin $RUN $B $MO/legjoin.py $O/legjoin.json
q propground $RUN $B $MO/propground.py $O/propground.json
q legmatch $RUN $B $MO/legmatch.py $O/legmatch.json
q hipjoin $RUN $B $MO/hipjoin.py $O/hipjoin.json
q blcollide $RUN $B $MO/blcollide.py --contacts --out $O/blcollide.json
q facedir $RUN $B /home/user/w/8no9kp_m3/mockrun/motion/facedir.py $O/facedir.json --contacts $CT      # row 53 (Q)
q foliage /home/user/bpyenv/bin/python /home/user/w/foliage/foliagecheck.py $B --frames ${FOLF:-931,1000,1077}
q hipover $RUN $B $J/hipover.py --check      # row 56
KB=${KB:-/home/user/w/kb}      # checks thread kbeb2u: rows 56, 57, 59 (final version)
q hemclean $PY $J/hem_clean.py --check $B
q hipsocket $RUN $B $J/hipsocket.py x --check      # owner Dec 22 20:47Z
q standsocket $RUN $B $J/standsocket.py x --check
q stiffhop $RUN $B $J/stiffhop.py $O/stiffhop.json      # owner Dec 22 21:31Z
q hipover56 $PY $KB/bpyrun.py -- $B $KB/hipover.py $O/hipover56.json
q curbfeet59 $PY $KB/bpyrun.py -- $B $KB/curbfeet.py $O/curbfeet59.json
q handrules60 $PY $KB/bpyrun.py -- $B $KB/handrules.py $O/handrules60.json
q planneeds62 $PY $KB/bpyrun.py -- $B $KB/planneeds.py $O/planneeds62.json ${NEEDS:-/mnt/project-files/mock-run-2026-12-19/plans_v3/needs_table.json}
q propclip57 $PY $KB/bpyrun.py -- $B $KB/propclip.py $O/propclip57.json
q sleeves65 $RUN $B $CF/sleeves.py x --check --roll 1
q orphan $RUN $B $J/orphancheck.py
q headseat $RUN $B $CF/bl_headseat.py x --check
q handjoin $RUN $B $J/palm.py x --check      # hand on the end of its arm
q camprobe $RUN $B $H/camprobe.py $PL
q beatcheck $PY w/nomqq7/camfollow/beatcheck.py $B $PL $O
q screencheck $RUN $B $H/screencheck.py $PL $CT $O/screencheck.json
for i in $(seq $n); do S=$O/s$i.blend
q limbcount_$i $RUN $S $MO/limbcount.py $O/limbs_$i.json
q limbroot_$i $RUN $S $MO/limbroot.py $O/limbroot_$i.json --contacts $CT
q shoulder_$i $RUN $S $MO/shouldergap.py $O/shoulder_$i.json
q armjump_$i $RUN $S $MO/armjump.py $O/armjump_$i.json --contacts $CT
q walkbody_$i $RUN $S $MO/walkbody.py $CT $O/walkbody_$i.json
q farhide_$i $RUN $S $MO/farhide.py $O/farhide_$i.json --contacts $CT
q armpose_$i $RUN $S $MO/armpose.py $O/armpose_$i.json --contacts $CT
q footlock_$i $RUN $S $MO/footlock.py $O/footlock_$i.json
q walkstance_$i $RUN $S $MO/walkstance.py $O/walkstance_$i.json
q handjitter_$i $RUN $S $MO/handjitter.py $O/handjitter_$i.json --contacts $CT --cues "$HJ"
q turnsync_$i $RUN $S $CF/checks/turnsync.py $O/turnsync_$i.json
q facealive_$i $RUN $S $CF/checks/facealive.py $O/facealive_$i.json
q headgap_$i $RUN $S $CF/checks/headgap.py --out $O/headgap_$i.json
q lipflap_$i $RUN $S $CF/checks/lipflap.py $CF/talk/quotes_lisbon.json $O/lipflap_$i.json
q talkcheck_$i $RUN $S $MO/talkcheck.py $C $W $O/talkcheck_$i.json
q walkphase_$i bash -c "$RUN $S $MO/motionprobe.py $O/probe_$i.json && $PY $MO/walkphase.py $O/probe_$i.json"
done; wait
g handprop $PY $MO/handprop.py $O/blcollide.json
echo GATES_DONE
