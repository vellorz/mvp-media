#!/bin/bash
# G165: Rick #02 14.24-22.24 (left) | ours int163 v2 = rickpack (right), 540x960 each, 30 fps, crf 24 (as int163/compose163.sh)
set -e
G=/root/g165; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
D=/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/characters/
lab() { echo "drawtext=fontfile=$FONT:text='$1':x=12:y=12:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.55,drawtext=fontfile=$FONT:text='f%{n}':x=12:y=46:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.55"; }
ffmpeg -v error -y -framerate 30 -start_number 1 -i "/root/g163/rk/rk_%04d.png" -framerate 30 -start_number 0 -i "$G/v2/f_%04d.png" -filter_complex \
 "[0:v]scale=540:960,setsar=1,$(lab "RICK 02 14.24 one strange rule")[a];[1:v]scale=540:960,setsar=1,$(lab "OURS G165 rickpack v2")[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
 -map "[v]" -r 30 -c:v libx264 -crf 24 -preset medium $G/g165_rickpack_shot_vs_rick.mp4
python3 /root/mm/gap-audit/kit/rickpack/strip165.py
cp $G/g165_rickpack_shot_vs_rick.mp4 $G/g165_rickpack_shot_strip.jpg $D
