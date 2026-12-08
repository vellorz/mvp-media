#!/bin/bash
cd /home/user/kit; B=/home/user/blender-4.2.3-linux-x64/blender
BASE="FARSHORE=1 MOREBOATS=1 KIT2=1 SHED2=1 DETAIL=1 BOAT2=1 FB1X=2.4 FB1Y=9 BOATRZ=-3 LAMPW=900 EXPO=0.35 SAT=1.0 BOATS=0 SKYH=.16,.24,.42 SKYZ=.03,.05,.14 NEARH=-2.3,-0.3 CHX=-0.1 CHY=2.2"
run(){ env $BASE $2 $B -b -P test_harbour.py -- /home/user/bg/hb/st_$1.png 270 480 20 > /tmp/hst_$1.log 2>&1; grep -i traceback -A3 /tmp/hst_$1.log; }
run 1hero "YAW=2 PITCH=84 CAMLOC=-0.6,-0.4,1.3" &
run 2rev "YAW=185 PITCH=86 CAMLOC=-0.4,9,1.4" &
wait
run 3high "YAW=-30 PITCH=58 CAMLOC=-4,-6,9" &
run 4low "YAW=-60 PITCH=92 CAMLOC=-0.5,4.5,0.5" &
wait
run 5ins "YAW=27 PITCH=48 CAMLOC=-0.2,1.5,1.0 LENS=35"
