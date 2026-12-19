#!/bin/bash
cd /root/cc
blender -b --python src/scene_slz.py > build_r1.log 2>&1; grep -E "SCENE_OK|Traceback" build_r1.log | head -2
FR="S01:12,S02:150,S03:224,S04:340,S05:460,S06:570,S07:660,S08:740,S09:830,S10:900,S11:1040,S12:1110,S13:1210,S14:1290,S15:1420,S16:1550,S17:1640,S17:1780"
rm -rf quick_r1; blender -b blend/slz.blend -P src/stills_sth.py -- /root/cc/quick_r1 50 $FR > stills_q1.log 2>&1; echo STILLS $(ls quick_r1 | wc -l) $(date -u +%H:%M)
