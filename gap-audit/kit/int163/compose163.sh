#!/bin/bash
# G163: Rick #02 14.24-22.24 (left) | ours integration v1 (right), 540x960 each, 30 fps, crf 24; strip jpg < 300 KB
set -e
G=/root/g163; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
lab() { echo "drawtext=fontfile=$FONT:text='$1':x=12:y=12:fontsize=24:fontcolor=white:box=1:boxcolor=black@0.55,drawtext=fontfile=$FONT:text='f%{n}':x=12:y=46:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.55"; }
ffmpeg -v error -y -framerate 30 -start_number 1 -i "$G/rk/rk_%04d.png" -framerate 30 -start_number 0 -i "$G/v1/f_%04d.png" -filter_complex \
 "[0:v]scale=540:960,setsar=1,$(lab "RICK 02 14.24 one strange rule")[a];[1:v]scale=540:960,setsar=1,$(lab "OURS G163 all kits v1")[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
 -map "[v]" -r 30 -c:v libx264 -crf 24 -preset medium $G/g163_integration_v1_vs_rick.mp4
python3 $G/strip163.py
