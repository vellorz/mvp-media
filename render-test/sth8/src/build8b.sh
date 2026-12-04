#!/bin/bash
# sth8 build: wait for cast textures, top-up faces added later, build, fix chain (r30 trim + medal drop, r50 generic), propcheck, stills
cd /root/cc
OUTBLEND=/root/cc/r50/b0.blend blender -b --python src/scene_sth8.py > r50/build.log 2>&1
grep -E "SCENE_OK|Error|Traceback" r50/build.log | head -5; grep -q SCENE_OK r50/build.log || { echo SCENE_FAIL; tail -30 r50/build.log; exit 1; }
blender -b r50/b0.blend -P src/fix_r30.py -- /root/cc/r50/b1.blend > r50/fix.log 2>&1
blender -b r50/b1.blend -P src/fix_r50.py -- /root/cc/r50/sth8.blend >> r50/fix.log 2>&1; ls -la r50/sth8.blend || { echo FIX_FAIL; tail -20 r50/fix.log; exit 1; }
echo FIXED $(date -u +%H:%M)
blender -b r50/sth8.blend -P tools/propcheck.py > r50/propcheck.log 2>&1; grep PROPCHECK r50/propcheck.log | tail -40
rm -rf r50/st2; blender -b r50/sth8.blend -P src/stills_sth.py -- /root/cc/r50/st2 25 S01:10,S01:40,S01:47,S02:47,S02:72,S02:130,S02:135,S03:135,S03:150,S03:175,S04:175,S04:200,S04:250,S04:300,S04:315,S05:315,S05:352,S05:420,S05:458,S06:458,S06:497,S06:545,S06:559,S07:559,S07:580,S07:600,S07:628,S07:647,S08:647,S08:690,S08:725,S09:725,S09:750,S09:760,S09:777,S10:777,S10:800,S10:844,S10:890,S10:903,S11:903,S11:920,S11:960,S11:983,S12:983,S12:1040,S12:1087,S13:1087,S13:1160,S13:1194,S14:1250,S14:1275,S14:1293,S15:1293,S15:1320,S15:1343,S16:1343,S16:1355,S16:1381,S16:1401,S17:1401,S17:1440,S17:1500,S17:1550,S17:1565,S18:1565,S18:1604,S18:1680,S18:1709,S18:1711,S19:1711,S19:1729,S19:1760,S19:1777,S20:1777,S20:1811,S20:1900 > r50/stills2.log 2>&1; echo STILLS2 $(ls r50/st2 | wc -l)
python3 src/music_sth8.py > r50/music.log 2>&1; python3 src/mix_sth.py >> r50/music.log 2>&1; tail -1 r50/music.log
echo ALLDONE
