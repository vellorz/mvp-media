#!/bin/bash
cd /root/cc
blender -b --python src/scene_sth.py > build_r29.log 2>&1; grep -E "SCENE_OK|Error|Traceback|INDOOR_LEG|UNCLIP|LIGHTLINK|OUTDOOR_LEG|TWIN_OFFSET" build_r29.log | head -6
grep -q SCENE_OK build_r29.log || { echo SCENE_FAIL; exit 1; }
(cd clipchk && timeout 900 python3 alphagrid.py > /dev/null); blender -b blend/sth.blend -P src/textframe.py -- "S01:8,S02:160,S03:290,S04:400,S05:520,S06:600,S07:740,S08:880,S09:940,S10:1060,S11:1150,S12:1244,S13:1330,S14:1480,S15:1600,S16:1740,S17:1941,S13:1300,S08:800" 2>&1 | grep TEXTFRAME > textframe_r29.log; tail -1 textframe_r29.log
timeout 2400 blender -b blend/sth.blend --python clipchk/clipcheck_ams.py -- /root/cc/clipchk/CLIP_r29.txt 6 > /dev/null 2>&1; tail -1 clipchk/CLIP_r29.txt; grep UNCLIP_MOVES build_r29.log
FR="S01:8,S02:160,S03:290,S04:400,S05:520,S06:600,S07:740,S08:880,S09:940,S10:1060,S11:1150,S12:1244,S13:1330,S14:1480,S15:1600,S16:1740,S17:1941"
EX="S01:12,S02:120,S02:138,S08:800,S09:930,S12:1246,S13:1300,S17:1840"
rm -rf blend/fgmask style_r29 style_r29_g style_s2 style_s2_g style_ex style_ex_g
blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_r29 75 $FR > stills_r29.log 2>&1; echo STILLS $(ls style_r29 | wc -l) $(date -u +%H:%M)
blender -b blend/sth.blend -P src/boxdump_sth.py -- /root/cc/boxes.json $FR > box_r29.log 2>&1; echo BOX $(grep -c '^BOX' box_r29.log); rm -rf maskbox; blender -b blend/sth.blend -P src/maskbox_sth.py -- /root/cc/maskbox $FR > maskbox_r29.log 2>&1; python3 src/maskmerge_sth.py
python3 src/stylepost.py style_r29 style_r29_g > grade_r29.log 2>&1; grep TORSO grade_r29.log; python3 src/shotlist_sth.py | tail -1
LC=/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck
python3 $LC/lookcheck.py /root/cc/shotlist_sth.json --stage stills --stills-dir /root/cc/style_r29_g --out /root/cc/lookcheck_r29 --probes /root/cc/probes_sth.json > lc_r29.log 2>&1
echo FIRST; sed -n 3p lookcheck_r29/LOOKCHECK.md | cut -c1-200
blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_ex 75 $EX > stills_ex.log 2>&1; cp gradeparams.pkl gp_main.pkl; cp scrim.json scrim_main.json; cp torsogain.json tg_main.json; cp torsotgt.json tt_main.json; python3 src/stylepost.py style_ex style_ex_g > grade_ex.log 2>&1; cp gp_main.pkl gradeparams.pkl; cp scrim_main.json scrim.json; cp tg_main.json torsogain.json; cp tt_main.json torsotgt.json; echo EXTRA $(ls style_ex_g | wc -l)
SEED=7 blender -b blend/sth.blend -P src/stills_sth.py -- /root/cc/style_s2 75 $FR > stills_s2.log 2>&1; REUSE=1 python3 src/stylepost.py style_s2 style_s2_g > grade_s2.log 2>&1
python3 src/shotlist_sth.py | tail -1; rm -rf lookcheck_r29
python3 $LC/lookcheck.py /root/cc/shotlist_sth.json --stage stills --stills-dir /root/cc/style_r29_g --out /root/cc/lookcheck_r29 --probes /root/cc/probes_sth.json > lc_r29b.log 2>&1
echo SEEDPASS; sed -n 3p lookcheck_r29/LOOKCHECK.md | cut -c1-200
rm -rf lookcheck_r29m; python3 lc_mask/lookcheck.py /root/cc/shotlist_sth.json --stage stills --stills-dir /root/cc/style_r29_g --out /root/cc/lookcheck_r29m --probes /root/cc/probes_sth.json > lc_r29m.log 2>&1
echo MASKLC; sed -n 3p lookcheck_r29m/LOOKCHECK.md | cut -c1-200
