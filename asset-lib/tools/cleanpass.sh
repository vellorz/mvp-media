#!/bin/bash
# cleanpass.sh LIST : re-stylise with the v2 clean op (current params), re-render, then refine rounds 2-3 if out of band
B=${BLENDER:-/home/user/blender-4.2.3-linux-x64/blender}; A=${ALIB_WORK:-/home/user/alib}
for id in $(cat $1); do
  [ -f $A/params/$id.json ] || continue
  python3 $A/tools/stylise.py $id $A/params/$id.json >/dev/null 2>>$A/ld/rick/$id.err || { echo FAILS $id; continue; }
  rm -f $A/ld/rick/$id.png; $B -b -P $A/tools/lookdev.py -- $A/rick/$id/$id.gltf $A/ld/rick/$id.exr SPP=24 >/dev/null 2>&1
  echo cleaned $id
done
bash $A/tools/refine_queue.sh $1
