#!/bin/bash
# mt_chain.sh (track B): runs the binding per-blend pass chain (mockrun-assembly/README.md) on one built blend, cloud bpy.
#   mt_chain.sh IN.blend WORKDIR TURNPLAN.json CONTACTS.json CAMPLAN.json SHOTS
# Env: PY (python3.11 with bpy 4.2), W (root with the track worktrees: 5kt6vs 8no9kp 8lsacm nomqq7 occupu), KIT (charfix/kit_lisbon)
set -u
HARDARMS=${HARDARMS:-"S01_soldier:1:16-42 S01_soldierL:-1:16-42 S01_soldier:1:62-98 S01_monk:-1:367-386 S01_monk:1:275-292:act S01_monk:1:300-346:act S01_monk:1:404-466:act"}
IN=$1; WD=$2; TP=$3; CT=$4; CP=$5; SHOTS=$6
HERE=${HERE:-$(cd "$(dirname "$0")/../.." && pwd)}
PY=${PY:-/home/user/bpyenv/bin/python}; W=${W:-/home/user/w}; KIT=${KIT:-$W/8lsacm/charfix/kit_lisbon}
MO=$W/8no9kp/mockrun/motion; R7=$W/5kt6vs/render-test/rvk7; CF=$W/8lsacm/charfix; K=$W/nomqq7/camfollow; S=$W/occupu/mockrun-sets
RUN="$PY $MO/bpyrun.py --"
mkdir -p $WD; LOG=$WD/chain.log; : > $LOG
step() {   # pip-bpy segfaults (139) at interpreter exit after a clean save: count 139 as 0
  local n=$1; shift; echo "== $n $(date +%T)" | tee -a $LOG; "$@" >> $LOG 2>&1; local rc=$?; [ $rc = 139 ] && rc=0
  echo "   rc=$rc" | tee -a $LOG; return 0; }
export SHOTS
B=$WD/b.blend; cp $IN $B
step limbfix    $RUN $B $MO/limbcount.py $WD/limbs0.json --fix $B
step legstretch $RUN $B $MO/legstretch.py $B
step walkrig    $RUN $B $MO/walkrig.py   $B
step footlock   $RUN $B $MO/footlock.py $WD/footlock0.json --fix $B
step walkarms   $RUN $B $MO/walkarms.py  $B
step probe1     $RUN $B $MO/motionprobe.py $WD/p1.json
step walkphase  $RUN $B $MO/walkphase_fix.py $WD/p1.json $B
step probe2     $RUN $B $MO/motionprobe.py $WD/p2.json
step blcollide0 $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl0.json
step bodyfix    $RUN $B $MO/bodyfix.py $WD/p2.json $B $WD/contacts_bl0.json
step probe3     $RUN $B $MO/motionprobe.py $WD/p3.json
step narract    $RUN $B $MO/narract.py ${CUES:-/home/user/mt/cues_mt.json} ${WORDS:-$W/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json} $B --log $WD/narract.json
# M 8a6f2647: Rick's background mannerisms (Q15 ~5.2 body beats per visible actor-minute incl. cued acts; listener deadpan in quotes)
step mannerisms $RUN $B $MO/mannerisms.py $WD/mann_cues.json --acts $WD/narract.json --quotes ${QUOTES:-$CF/talk/quotes_lisbon.json} ${MANNSEED:+--seed $MANNSEED}
echo '[]' > $WD/nowords.json
step mannact    $RUN $B $MO/narract.py $WD/mann_cues.json $WD/nowords.json $B --log $WD/mannact.json
HJCUES="${HJCUES:-600-655}"; HJCUES="${HJCUES:+$HJCUES,}$(cat $WD/mann_cues.json.spans 2>/dev/null)"; HJCUES="${HJCUES%,}"
step snapsoften $RUN $B $MO/snapsoften.py $WD/p3.json $B
step probe4     $RUN $B $MO/motionprobe.py $WD/p4.json
step blcollide1 $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl1.json
ARMEND=$WD/contacts_bl1.json step snapsoft2 $RUN $B $MO/snapsoften.py $WD/p4.json $B
QUOTES=${QUOTES:-$CF/talk/quotes_lisbon.json} TALKDIR=$KIT/face2cards step lipflap $RUN $B $CF/bl_lipflap.py $B
FACEVARDIR=$KIT/face2cards step facealive $RUN $B $CF/bl_facealive.py $B
TURNPLAN=$TP TURNDIR=$KIT/face2cards BODYTURNDIR=$KIT/bodycards step turnsync $RUN $B $CF/bl_turnsync.py $B
step shouldergap $RUN $B $MO/shouldergap.py $WD/shoulder.json --fix $B
# J1: direct journey camera instead of rickframe + camfollow (see j1cam.py)
step j1cam      $RUN $B $HERE/journeys/J1/j1cam.py $B
# K 02:26Z: plain cuts inside the set become camera moves; done here so hands, bubbles and turns are solved with the final camera
echo "== travel $(date +%T)" | tee -a $LOG; $PY -I $K/travel.py $B $K/plan/camera_plan.json $WD/tr.blend >> $LOG 2>&1; [ -s $WD/tr.blend ] && mv $WD/tr.blend $B && echo '   travel ok' | tee -a $LOG
step knockfix   $RUN $B $HERE/knockfix.py $CT $B
step handworld  $RUN $B ${HWPY:-$HERE/journeys/J1/handworld.py} ${HWJSON} $B
step blcollide  $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl.json
step gripfix    $RUN $B $MO/gripfix.py $WD/contacts_bl.json $B
cat > $WD/ll.py <<EOF
import bpy, sys; sys.path.insert(0, '$S'); import lightlink
cast = [o for c in bpy.data.collections if c.name.startswith('CHR_') for o in c.all_objects if o.type in ('MESH', 'CURVE')]
tw = [o for c in bpy.data.collections if c.name.startswith('SHC_') for o in c.all_objects]
lightlink.apply(cast, tw); bpy.ops.wm.save_as_mainfile(filepath='$B'); print('LIGHTLINK_OK', len(cast), len(tw))
EOF
step lightlink  $RUN $B $WD/ll.py
step lightfx    $RUN $B $S/mt_light_fx.py $B $CT ${LFXHERO:-S06_monk}
RP=$W/40i0lc/rick-pop
step seamfix    $RUN $B $HERE/seamfix.py $B
step shouldergap2 $RUN $B $MO/shouldergap.py $WD/shoulder2.json --fix $B
step footlock2  $RUN $B $MO/footlock.py $WD/footlock1.json --fix $B
step rootsync   $RUN $B $MO/rootsync.py $B
# arms: track M's armpose alone, at the very end (run_v3.sh); nothing here, stacked arm passes flip the elbows
step talk       $RUN $B $MO/talk.py ${CUES:-/home/user/mt/cues_mt.json} ${WORDS:-$W/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json} $B --report $WD/talk.json
step propground $RUN $B $MO/propground.py $WD/propground1.json --fix $B
step legjoin2   $RUN $B $MO/legjoin.py $WD/legjoin1.json --fix $B
step despike    $RUN $B $HERE/despike.py $B
step attachfix  $RUN $B $RP/attachcheck.py --fix --out $B
step contactfix $RUN $B $RP/contactcheck.py --step 1 --fix --out $B
for i in 1 2 3; do step coplanarfix$i $RUN $B $RP/coplanar.py --min-area 0.002 --fix --ignore '^win_hole|^fx_|FX|haze|dust|_src$' --out $B; done
for i in 1 2; do step coplanargrow$i $RUN $B $RP/coplanar.py --min-area 0.002 --fix --grow --ignore '^win_hole|^fx_|FX|haze|dust|_src$' --out $B; done
step legjoin3   $RUN $B $MO/legjoin.py $WD/legjoin3.json --fix $B   # contactfix/coplanar move cards after legjoin2
step finish     $RUN $B $HERE/journeys/J1/finish_j1.py
cp $B $WD/out.blend; echo "CHAIN_DONE $WD/out.blend" | tee -a $LOG
