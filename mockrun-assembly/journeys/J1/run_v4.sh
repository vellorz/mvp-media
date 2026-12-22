#!/bin/bash
# run_v4.sh (J1, owner notes of Dec 22): camera, then the hand-posed acting, on the set + cast blend that J1_chain.sh leaves behind.
#   run_v4.sh BASE.blend OUT.blend      env FC = monkfaces.py output, SF = bareheads.py output, KIT = merged kit
H=${H:-/home/user}; export J1DIR="$(cd "$(dirname "$0")" && pwd)"; J=$J1DIR; M=$H/w/8no9kp/mockrun/motion; S=${S:-$H/w/occupu/mockrun-sets}; PY=$H/bpyenv/bin/python; R="$PY $M/bpyrun.py --"
IN=$(realpath "$1"); OUT=$(realpath -m "$2"); KIT=${KIT:-$H/kitJ1v2}; FC=${FC:-$H/j1x/fc}; SF=${SF:-$H/j1x/sf}; T=$(mktemp -d); W=$H/w/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json
s() { echo "== $1 $(date +%T)"; shift; "$@" 2>&1 | grep -aE "^[A-Z0-9]+(_[A-Z0-9]+)* |_OK|Error|assert" | cut -c1-230; }
s camera $R $IN $J/j1cam.py $T/1.blend
s travel $PY -I $J/travel_k.py $T/1.blend $J/camera_plan_v2.json $T/2.blend
s framing $PY -I $J/k_j1cam.py $T/2.blend $T/2k.blend
s finalcam $PY -I $J/v4_inputs/camfollow/finalcam.py $T/2k.blend $T/2f.blend S04 S05      # K's last camera step, once, before anything is drawn towards the lens
s soldiers $R $T/2f.blend $J/act_soldiers.py $KIT $SF $T/3.blend ${COAST-$S/blends/coast_COAST.blend}
s monk $R $T/3.blend $J/act_monk.py $KIT $FC $T/4.blend
s bubbles $R $T/4.blend $J/bubbles.py $W $T/5.blend $J/bubble_pops.json
cp $T/3.sounds.json $J/sounds_v4.json; cp $T/5.blend $OUT
s sleeves env SLV=${SLV:-$J/v4_inputs/sleeves.py} $R $OUT $J/sleeves_j1.py $T/s.blend; [ -s $T/s.blend ] && mv $T/s.blend $OUT
s finish $R $OUT $J/finish_j1.py
s propfront $R $OUT $J/propfront.py $T/p.blend; [ -s $T/p.blend ] && mv $T/p.blend $OUT      # spoon out of and into the belt, in front of the sleeve
s leafhide $R $OUT $J/leafhide.py
s shadowfix $PY $S/shadowfix.py $OUT $T/6.blend; [ -s $T/6.blend ] && mv $T/6.blend $OUT
s bodyshade $R $OUT $J/bodyshade.py
s clipok $R $OUT $J/clip_ok.py
s faceink $R $OUT $J/faceink.py          # drawn faces: one ink colour, no plum stripe
# trees and bushes last (rick-foliage, kqj95e): the camera, acting and shadowfix steps are many times slower with them in the file
FOL=${FOL-$H/w/fol/rick-foliage/foliage_pass.py}; [ -n "$FOL" ] && { s foliage $PY $FOL $OUT $T/f.blend; [ -s $T/f.blend ] && mv $T/f.blend $OUT; }
# owner Dec 22 20:47Z, leg openings that come and go: clean hem on the body cards (Q), leg tops always behind the coat (J4), LAST
s hemclean $PY $J/hem_clean.py $OUT $T/h.blend; [ -s $T/h.blend ] && s hipsocket $R $T/h.blend $J/hipsocket.py $T/k.blend; [ -s $T/k.blend ] && mv $T/k.blend $OUT
rm -rf $T; echo RUN_V4_DONE $OUT
