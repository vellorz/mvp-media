#!/bin/bash
cd /root/proof
for spec in "camA 0 94" "camC 86 158" "camB 150 232" "camD 222 299"; do
  set -- $spec; blender -b blend/proof.blend --python renderall.py -- $1 $2 $3 > /root/proof/log_$1.txt 2>&1
done
echo ALLDONE
