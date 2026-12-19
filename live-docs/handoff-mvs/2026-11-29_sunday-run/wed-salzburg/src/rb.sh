#!/bin/bash
cd /root/cc
blender -b --python src/scene_slz.py > build_r3.log 2>&1; grep -E "SCENE_OK|Traceback" build_r3.log | head -3
blender -b blend/slz.blend -P src/fix_slz.py -- /root/cc/blend/slz.blend > fix_r3.log 2>&1; grep -E "R30_TRIM|R31_|FIXSLZ|Error" fix_r3.log
blender -b blend/slz.blend -P src/limbcheck/limbcheck_v2.py -- /root/cc/LIMBCHECK_r3.md > limb_r3.log 2>&1; grep -E "LIMBS ON ONES|Traceback|Error" limb_r3.log | head -5; date -u +%H:%M
