#!/bin/bash
# cal_queue.sh LIST : for each id with a raw render: round0 params -> rick render -> round1 -> rick render (final)
B=${BLENDER:-/home/user/blender-4.2.3-linux-x64/blender}; A=${ALIB_WORK:-/home/user/alib}
for id in $(cat $1); do
  while [ ! -f $A/ld/raw/$id.png ]; do sleep 20; done
  [ -f $A/ld/rick/$id.r1.done ] && continue
  python3 $A/tools/calibrate.py $id 0 >/dev/null 2>$A/ld/rick/$id.err || { echo FAIL0 $id; continue; }
  $B -b -P $A/tools/lookdev.py -- $A/rick/$id/$id.gltf $A/ld/rick/$id.exr SPP=24 >/dev/null 2>&1
  python3 $A/tools/calibrate.py $id 1 >/dev/null 2>>$A/ld/rick/$id.err || { echo FAIL1 $id; continue; }
  rm -f $A/ld/rick/$id.png; $B -b -P $A/tools/lookdev.py -- $A/rick/$id/$id.gltf $A/ld/rick/$id.exr SPP=24 >/dev/null 2>&1
  touch $A/ld/rick/$id.r1.done; echo done $id
done
