#!/bin/bash
# phase 1 = strongest 5 s (f165-314) of A, B, C; phase 2 = the rest. Resume-safe.
cd /root/flo
find frames -size 0 -name '*.png' -delete 2>/dev/null
P1="A camC 165 262|A camD 248 314|B camC 165 262|B camD 248 314|C camC 165 262|C camD 248 314"
P2="A camA 0 98|A camB 84 152|A camC 136 164|B camA 0 98|B camB 84 152|B camC 136 164|C camA 0 98|C camB 84 152|C camC 136 164"
IFS='|'; for spec in $P1 $P2; do
  IFS=' ' read V CAM F0 F1 <<< "$spec"
  blender -b blend/flo_$V.blend --python renderall.py -- $V $CAM $F0 $F1 > log_r_${V}_$CAM.txt 2>&1
  echo "DONE $spec $(date +%H:%M)"
done
echo ALLDONE
