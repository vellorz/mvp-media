#!/bin/bash
# render H3 hats front + q: run_soft.sh <ver> [hats...]
cd /home/user/mm/costumes16/hats; V=$1; shift; mkdir -p /home/user/c16/hats/h3
for h in ${@:-beanie toque nightcap crown kettle bicorne tricorn newsboy}; do
  s=$(python3 -c "import re;t=open('hats_soft.py').read();import ast;print(dict(re.findall(r'(\w+)=([0-9.]+)',t.split('SEAT = dict(')[1].split(')')[0]))['$h'])")
  for v in front q; do /home/user/blender-4.2.3-linux-x64/blender -b --python hatrig.py -- hats_soft $h /home/user/c16/hats/h3/${h}_${v}_$V.png $v $s 2>&1 | grep -iE "^Error|Traceback|Exception|Error:" -A3 | head -8; done
done
