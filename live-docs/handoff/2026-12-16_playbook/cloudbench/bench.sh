#!/bin/bash
# bench.sh SHOT FRAME MODE NFRAMES TIMEOUT [extra env]
cd /tmp/bench
python3 -I scripts/run.py logs/$1_$3.log $5 /tmp/blender/blender -b day_S04S11_sets_faces_posed_held_facelock_kfpath.blend -t 4 -P scripts/bench.py -- $1 $2 $3 /tmp/bench/out $4
grep -E "BENCH|^RUN|rror" logs/$1_$3.log | head -20
