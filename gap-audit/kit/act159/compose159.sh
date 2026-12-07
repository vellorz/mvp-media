#!/bin/bash
# G159: Rick (left) | ours (right), 540x960 each, 30 fps, libx264 crf 24, plus strip jpgs (<300 KB, every 2nd frame, Rick on top)
set -e
D=/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/characters/
G=/root/g159; K=$G/kit; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
lab() { echo "drawtext=fontfile=$FONT:text='$1':x=12:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.55,drawtext=fontfile=$FONT:text='f%{n}':x=12:y=48:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.55"; }
pair() { ffmpeg -v error -y -framerate 30 -start_number 1 -i "$1" -framerate 30 -start_number 0 -i "$2" -filter_complex \
   "[0:v]scale=540:960,setsar=1,$(lab "$3")[a];[1:v]scale=540:960,setsar=1,$(lab "$4")[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
   -map "[v]" -r 30 -c:v libx264 -crf 24 -preset medium "$5"; }
case "$1" in
 tool)  pair "$G/rk/tool_%04d.png" "$G/tool/f_%04d.png" "RICK 22 0.00 drilled 82 holes" "OURS G159 rotary tool v1" $G/tool_pair.mp4
        cp $G/tool_pair.mp4 ${D}g159_tool_v1_vs_rick.mp4
        python3 $K/strip159.py $G/rk/tool_%04d.png $G/tool/f_%04d.png 0 40 "0:He,2:drilled,14:82,36:holes" ${D}g159_tool_v1_strip.jpg ;;
 sneak) pair "$G/rk/sneak_%04d.png" "$G/sneak/f_%04d.png" "RICK 25 25.80 creeps over picks" "OURS G159 creep v1" $G/sneak_pair.mp4
        cp $G/sneak_pair.mp4 ${D}g159_sneak_v1_vs_rick.mp4
        python3 $K/strip159.py $G/rk/sneak_%04d.png $G/sneak/f_%04d.png 0 42 "0:One,6:guy,12:creeps,24:over,36:picks" ${D}g159_sneak_v1_strip.jpg ;;
esac
