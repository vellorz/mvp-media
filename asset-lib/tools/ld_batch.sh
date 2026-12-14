#!/bin/bash
# ld_batch.sh LIST OUTDIR VARIANT(raw|rick)
B=${BLENDER:-/home/user/blender-4.2.3-linux-x64/blender}
for id in $(cat $1); do
  if [ "$3" = rick ]; then g=${ALIB_WORK:-/home/user/alib}/rick/$id/$id.gltf; else g=$(ls ${ALIB_WORK:-/home/user/alib}/cache/model/${id}_1k/*.gltf); fi
  [ -f $2/$id.png ] || $B -b -P ${ALIB_WORK:-/home/user/alib}/tools/lookdev.py -- $g $2/$id.exr SPP=24 >/dev/null 2>&1 && echo done $id
done
