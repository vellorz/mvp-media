#!/bin/bash
# Salzburg style frames round 1 (75 %, graded, lookcheck --stage stills)
cd /root/cc
blender -b --python src/scene_slz.py > build_r2.log 2>&1; grep -E "SCENE_OK|Traceback|UNCLIP|LIGHTLINK|SUBLAYER" build_r2.log | head -5
grep -q SCENE_OK build_r2.log || { echo SCENE_FAIL; exit 1; }
FR="S01:12,S02:150,S03:224,S04:340,S05:460,S06:570,S07:660,S08:740,S09:830,S10:900,S11:1040,S12:1110,S13:1210,S14:1290,S15:1420,S16:1550,S17:1700"
rm -rf style_r1 style_r1_g maskbox
blender -b blend/slz.blend -P src/stills_sth.py -- /root/cc/style_r1 75 $FR > stills_r1.log 2>&1; echo STILLS $(ls style_r1 | wc -l) $(date -u +%H:%M)
blender -b blend/slz.blend -P src/boxdump_slz.py -- /root/cc/boxes.json $FR > box_r1.log 2>&1; echo BOX $(grep -c '^BOX' box_r1.log)
blender -b blend/slz.blend -P src/maskbox_sth.py -- /root/cc/maskbox $FR > maskbox_r1.log 2>&1; python3 src/maskmerge_sth.py > maskmerge_r1.log 2>&1
python3 src/stylepost.py style_r1 style_r1_g > grade_r1.log 2>&1; tail -2 grade_r1.log
python3 src/shotlist_slz.py 2>&1 | tail -1
python3 lc_mask/lookcheck.py /root/cc/shotlist_slz.json --stage stills --stills-dir /root/cc/style_r1_g --out /root/cc/lookcheck_r1 --probes /root/cc/probes_slz.json > lc_r1.log 2>&1
echo LC; sed -n 1,5p lookcheck_r1/LOOKCHECK.md | cut -c1-300; date -u +%H:%M
