#!/bin/bash
# refine_queue.sh LIST : extra closed-loop rounds (2,3) until lit L/C inside tolerance of the effective target
B=${BLENDER:-/home/user/blender-4.2.3-linux-x64/blender}; A=${ALIB_WORK:-/home/user/alib}
for id in $(cat $1); do
  for r in 7 8 9; do
    ok=$(python3 $A/tools/inband.py $id 2>/dev/null)
    [ "$ok" = "ok" ] && break
    python3 $A/tools/calibrate.py $id $r >/dev/null 2>>$A/ld/rick/$id.err || { echo FAIL$r $id; break; }
    rm -f $A/ld/rick/$id.png; $B -b -P $A/tools/lookdev.py -- $A/rick/$id/$id.gltf $A/ld/rick/$id.exr SPP=24 >/dev/null 2>&1
  done
  echo done $id $(python3 $A/tools/inband.py $id 2>/dev/null)
done
