#!/bin/bash
# run_s25.sh: builds S25 version 2 from the finished J8 blend (l2frpb @205395650fe2). About 1 minute.
# Needs worktrees under $W named by branch suffix: l2frpb, 8lsacm (charfix + kit_lisbon), 8no9kp (@45896c94f or newer), occupu (shadowfix.py @b9b9a3256 or newer)
# and SPOON = any blend that holds the object spoon_S01 (J1_out.blend, db4ph9).
#   SPOON=.../J1_out.blend run_s25.sh WORKDIR
set -e
S=$(cd "$(dirname "$0")" && pwd); W=${W:-/home/user/w}; PY=${PY:-/home/user/bpyenv/bin/python}; M=$W/8no9kp/mockrun/motion; R="$PY $M/bpyrun.py --"; D=$1; mkdir -p "$D"; cd "$D"; rm -f [1-8].blend 7s.blend 2f.blend S25_v2.blend ct.json   # never carry on with a file from an older build
KIT=$W/8lsacm/charfix/kit_lisbon; export BODYDIRS=$KIT/bodycards
step() { [ -s "$1" ] || { echo "BROKE at $1"; exit 1; }; }
$R $W/l2frpb/mockrun-assembly/journeys/J8/J8_draft.blend $S/s25_act.py 1.blend $KIT "$SPOON" ct.json || true; step 1.blend
$R 1.blend $W/8lsacm/charfix/bl_stance.py 2.blend $S/stance.json || true; step 2.blend
# coat and toes the way the face looks (row 53), before the leg steps
$R 2.blend $W/8lsacm/charfix/bl_facedir.py 2f.blend || true; step 2f.blend; mv 2f.blend 2.blend
# legs only. No legjoin (it cancels the hop), no armpose / shouldergap --fix (s25_act.py owns the arms)
n=2; for g in hipjoin legmatch kneefix walkjoin; do k=$((n+1)); $R $n.blend $M/$g.py $g.json --fix $k.blend || true; [ -s $k.blend ] || cp $n.blend $k.blend; n=$k; done
$R $n.blend $M/farhide.py farhide.json --contacts ct.json --fix 7.blend || true; step 7.blend
# rolled-up sleeves on the monk (8lsacm charfix/sleeves.py @bae3a59ca or newer), after every arm step
$R 7.blend $W/8lsacm/charfix/sleeves.py 7s.blend --roll 1 || true; step 7s.blend
$R 7s.blend $S/s25_feet.py 8.blend || true; step 8.blend
$PY $W/occupu/mockrun-sets/shadowfix.py 8.blend S25_v2.blend || true; step S25_v2.blend; echo RUN_S25_OK
