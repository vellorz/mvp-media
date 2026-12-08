#!/bin/bash
# five-station check (rule 657) for the livingroom preset
cd /home/user/kit; B=/home/user/blender-4.2.3-linux-x64/blender
BASE="CAMFILL=100 FX=1 CHARL=0.2,-0.7,0"
run(){ env $BASE $2 $B -b -P test_livingroom.py -- /home/user/bg/lrst/st_$1.png 270 480 20 > /tmp/lr_$1.log 2>&1; grep -i traceback -A3 /tmp/lr_$1.log; }
run 1hero "CAMLOC=1.6,-2.6,1.45 YAW=14 PITCH=78 LENS=20" &
run 2rev "CAMLOC=0.6,2.4,1.5 YAW=190 PITCH=82 LENS=18" &
run 3high "CAMLOC=-2.5,-2.5,2.4 YAW=-40 PITCH=62 LENS=16" &
wait
run 4low "CAMLOC=0.4,-1.6,0.5 YAW=0 PITCH=95 LENS=24" &
run 5ins "CAMLOC=1.3,1.0,1.0 YAW=-30 PITCH=72 LENS=35" &
wait
