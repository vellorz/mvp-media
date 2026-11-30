#!/bin/bash
cd /root/cc
blender -b --python src/scene_sth.py > build_r18.log 2>&1; grep -E "SCENE_OK|Error|Traceback" build_r18.log | head -4
grep -q SCENE_OK build_r18.log || { echo SCENE_FAIL; exit 1; }
FR="S01:8,S02:160,S03:290,S04:400,S05:520,S06:600,S07:700,S08:880,S09:940,S10:1060,S11:1150,S12:1244,S13:1330,S14:1480,S15:1600,S16:1740,S17:1941"
EX="S01:12,S02:120,S02:138,S08:800,S09:930,S12:1246,S13:1300,S17:1840"
rm -rf style_r18 style_r18_g style_s2 style_s2_g style_ex style_ex_g
blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_r18 75 $FR > stills_r18.log 2>&1; echo STILLS $(ls style_r18 | wc -l) $(date -u +%H:%M)
blender -b blend/sth.blend -P src/boxdump_sth.py -- /root/cc/boxes.json $FR > box_r18.log 2>&1; echo BOX $(grep -c '^BOX' box_r18.log)
python3 src/stylepost.py style_r18 style_r18_g > grade_r18.log 2>&1; python3 src/shotlist_sth.py | tail -1
LC=/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck
python3 $LC/lookcheck.py /root/cc/shotlist_sth.json --stage stills --stills-dir /root/cc/style_r18_g --out /root/cc/lookcheck_r18 --probes /root/cc/probes_sth.json > lc_r18.log 2>&1
echo FIRST; sed -n 3p lookcheck_r18/LOOKCHECK.md | cut -c1-200
blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_ex 75 $EX > stills_ex.log 2>&1; cp gradeparams.pkl gp_main.pkl; cp scrim.json scrim_main.json; python3 src/stylepost.py style_ex style_ex_g > grade_ex.log 2>&1; cp gp_main.pkl gradeparams.pkl; cp scrim_main.json scrim.json; echo EXTRA $(ls style_ex_g | wc -l)
SEED=7 blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_s2 75 $FR > stills_s2.log 2>&1; REUSE=1 python3 src/stylepost.py style_s2 style_s2_g > grade_s2.log 2>&1
python3 src/shotlist_sth.py | tail -1; rm -rf lookcheck_r18
python3 $LC/lookcheck.py /root/cc/shotlist_sth.json --stage stills --stills-dir /root/cc/style_r18_g --out /root/cc/lookcheck_r18 --probes /root/cc/probes_sth.json > lc_r18b.log 2>&1
echo SEEDPASS; sed -n 3p lookcheck_r18/LOOKCHECK.md | cut -c1-200
