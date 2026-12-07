#!/bin/bash
# usage: run.sh hat1 hat2 ...   renders front + q for each, 4 at a time
cd /home/user/mm/costumes16/hats
B=/home/user/blender-4.2.3-linux-x64/blender
jobs=()
for h in "$@"; do
  s=$(python3 -c "import re;t=open('hats_period.py').read();print(re.search(r\"\b$h=([0-9.]+)\",t).group(1))")
  for v in front q; do echo "$h $v $s"; done
done | xargs -P 4 -n 3 sh -c '/home/user/blender-4.2.3-linux-x64/blender -b --python hatrig.py -- hats_period $0 /home/user/c16/hats/per/$0_$1.png $1 $2 > /home/user/c16/hats/per/$0_$1.log 2>&1'
