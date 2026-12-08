#!/bin/bash
# five-station check (rule 657) for the bookshop preset: hero / reverse / high corner / low close / insert
cd /home/user/kit; B=/home/user/blender-4.2.3-linux-x64/blender
BASE="PRINT=1 FX=1 ROOM360=1 DETAIL=1 EXPO=-1.05 OUTE=0.9 WALLC=.42,.10,.08 SAT=0.9 WASHW=260 PENDW=150 RUGC=.36,.06,.06 KIT2=1 CEILTEX=brown_planks_05 CEILT=.30,.18,.11 CAMFILL=120 CHARL=1.0,0.1,0 NEARL=0.05,-0.45,0"
run(){ env $BASE $2 $B -b -P test_bookshop.py -- /home/user/bg/psst/st_$1.png 270 480 20 > /tmp/ps_$1.log 2>&1; grep -i traceback -A3 /tmp/ps_$1.log; }
run 1hero "CAMLOC=1.9,-1.3,1.6 YAW=28 PITCH=82 LENS=17" &
run 2rev "CAMLOC=-1.0,2.5,1.5 YAW=200 PITCH=84 LENS=17" &
wait
run 3high "CAMLOC=-2.5,2.8,2.9 YAW=215 PITCH=55 LENS=14" &
run 4low "CAMLOC=1.2,-0.8,0.6 YAW=20 PITCH=95 LENS=24" &
wait
run 5ins "CAMLOC=1.5,0.7,1.45 YAW=-5 PITCH=60 LENS=35"
