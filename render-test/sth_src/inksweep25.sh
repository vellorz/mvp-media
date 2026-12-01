#!/bin/bash
cd /root/cc; T="S02:160,S03:290,S04:400,S06:600,S08:880,S09:940"
for v in "6 8" "7 10" "5 7"; do set -- $v; d=ink25_$1_$2; rm -rf $d ${d}_g
INKPX="{\"ink_dil\":$1,\"ink_tr\":$2,\"ink_dil10\":$1,\"ink_tr10\":$2}" blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/$d 75 $T > $d.log 2>&1
REUSE=1 python3 src/stylepost.py $d ${d}_g > ${d}_grade.log 2>&1; echo DONE $d; LCD=/root/cc/lc_mask python3 src/contourscore.py ${d}_g | tail -1
done
