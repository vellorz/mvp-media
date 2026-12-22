#!/bin/bash
# mt_chain.sh (track B): runs the binding per-blend pass chain (mockrun-assembly/README.md) on one built blend, cloud bpy.
#   mt_chain.sh IN.blend WORKDIR TURNPLAN.json CONTACTS.json CAMPLAN.json SHOTS
# Env: PY (python3.11 with bpy 4.2), W (root with the track worktrees: 5kt6vs 8no9kp 8lsacm nomqq7 occupu), KIT (charfix/kit_lisbon)
set -u
IN=$1; WD=$2; TP=$3; CT=$4; CP=$5; SHOTS=$6
HERE=/home/user/mvp-media/mockrun-assembly
PY=${PY:-/home/user/bpyenv/bin/python}; W=${W:-/home/user/w}; KIT=${KIT:-$W/8lsacm/charfix/kit_lisbon}
MO=$W/8no9kp_n/mockrun/motion; R7=$W/5kt6vs/render-test/rvk7; CF=$W/8lsacm/charfix; K=$W/nomqq7/camfollow; S=$W/occupu/mockrun-sets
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
# K rickframe (nomqq7 >= 6f101c3): Rick base pose per shot (low 3/4, hero size, sky, foreground prop) BEFORE camfollow
RFPLAN=${RFPLAN:-$K/plan/camera_plan.json}; RFSHOTS=${RFSHOTS:-$SHOTS}
cat > $WD/rf.py <<EOF
import bpy, sys, json; sys.path.insert(0, '$K'); import rickframe
plan = json.load(open('$RFPLAN')); want = set('$RFSHOTS'.split(',')); O = bpy.data.objects
plan['shots'] = [s for s in plan['shots'] if s['shot'] in want and s['cam'] in O]
for c in {s['cam'] for s in plan['shots']}: O[c].data.shift_x = O[c].data.shift_y = 0.0   # fresh base camera (K 07:09Z: no leftover lens shift)
def hero_of(sh):    # per-shot rig of the role (S05_monk for S05 although subjects maps monk -> S06_monk); K passes the shot dict
    shot = sh['shot'] if isinstance(sh, dict) else sh
    fs = next(s for s in plan['shots'] if s['shot'] == shot).get('frame_spec') or {}
    h = plan.get('subjects', {}).get(fs.get('hero'), fs.get('hero')) or ''
    alt = shot + '_' + h.split('_', 1)[-1]
    return alt if alt in O else h
import os
if plan.get('beats') and os.environ.get('BEATS', '1') != '0' and hasattr(rickframe, 'place_beats'):   # K e0680bb Q17 beat framing (script-driven)
    plan['beats'] = [b for b in plan['beats'] if b.get('shot') in want]; plan['beat_mode'] = True
    rep = rickframe.place_beats(plan, hero_of=hero_of)
else:
    rep = rickframe.place_journeys(plan, hero_of=hero_of)
json.dump(rep, open('$WD/rickframe.json', 'w'), indent=1, default=str); print('RF', json.dumps(rep, default=str)[:1500])
bpy.ops.wm.save_as_mainfile(filepath='$B'); print('RICKFRAME_APPLIED', len(rep))
EOF
step rickframe  $RUN $B $WD/rf.py
cat > $WD/cam.py <<EOF
import bpy, sys, json; sys.path.insert(0, '$K'); import camfollow
plan = json.load(open('$CP'))
if plan.get('beat_mode'):   # beats own the framing; chain/follow offsets are held to the camera's last frame and drift the face out of frame
    for s in plan['shots']: s.update(chain=False, follow=[], nochain=[])
camfollow.apply_plan(plan); bpy.ops.wm.save_as_mainfile(filepath='$B'); print('CAMFOLLOW_APPLIED')
EOF
step camfollow  $RUN $B $WD/cam.py
# beat plans without K's measured hold_zoom (nomqq7 >= 806775c keys the push itself): inferred slow lens push per beat
if python3 -c "import json,sys; p=json.load(open('$CP')); sys.exit(0 if p.get('beat_mode') and not any('hold_zoom' in b for b in p.get('beats',[])) else 1)" || { grep -q beat_mode "$CP" && ! grep -q hold_zoom $K/rickframe.py; }; then step beatpush $RUN $B $HERE/beatpush.py $CP $B; fi
step knockfix   $RUN $B $HERE/knockfix.py $CT $B
step blcollide  $RUN $B $MO/blcollide.py --contacts --out $WD/contacts_bl.json
step gripfix    $RUN $B $MO/gripfix.py $WD/contacts_bl.json $B
cat > $WD/ll.py <<EOF
import bpy, sys; sys.path.insert(0, '$S'); import lightlink
cast = [o for c in bpy.data.collections if c.name.startswith('CHR_') for o in c.all_objects if o.type in ('MESH', 'CURVE')]
tw = [o for c in bpy.data.collections if c.name.startswith('SHC_') for o in c.all_objects]
lightlink.apply(cast, tw); bpy.ops.wm.save_as_mainfile(filepath='$B'); print('LIGHTLINK_OK', len(cast), len(tw))
EOF
step lightlink  $RUN $B $WD/ll.py
step lightfx    $RUN $B $S/mt_light_fx.py $B $CT ${WALKERS:-S06_monk}   # S: rule 723 light-on-character pass + event FX; WALKERS = the journey's walker roots
RP=$W/40i0lc/rick-pop
step seamfix    $RUN $B $HERE/seamfix.py $B
step shouldergap2 $RUN $B $MO/shouldergap.py $WD/shoulder2.json --fix $B
echo FRONT_DONE
