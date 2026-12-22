#!/bin/bash
# last_j4c.sh IN.blend OUT.blend CONTACTS CAMFOLLOW_DIR : the last steps after run_j4c.sh (about 1 min). CAMFOLLOW_DIR = camfollow/ of mvp-media 7d0286be
set -e; H=$(dirname "$(realpath "$0")"); PY=${PY:-/home/user/bpyenv/bin/python}; W=${W:-/home/user/w}; T=$(mktemp -d)
$PY -I $4/finalcam.py $1 $T/1.blend S17 | grep -E "BEFORE|AFTER"
$PY $H/calmstart.py -- $T/1.blend $T/2.blend $4 | grep CALM
$PY $H/hem_clean.py $T/2.blend $T/3.blend | tail -1
$PY $W/8no9kp/mockrun/motion/bpyrun.py -- $T/3.blend $H/hipsocket.py x --check | grep HIPSOCKET
$PY $H/clothland.py -- $T/3.blend $T/4.blend | grep MOVED
$PY $W/8no9kp/mockrun/motion/bpyrun.py -- $T/4.blend $H/faceink.py | grep FACEINK
$PY $W/8no9kp/mockrun/motion/bpyrun.py -- $T/4.blend $W/bq/checks/embed_inputs.py $3 $H/camplan_j4c.json | grep EMBED
cp $T/4.blend $2; $PY $H/hem_clean.py --check $2 | tail -1
