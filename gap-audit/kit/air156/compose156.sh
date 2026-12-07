#!/bin/bash
# G156: Rick (left) | ours (right), 540x960 each, 30 fps, libx264 crf 24, plus a strip jpg (<300 KB)
set -e
D=/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/characters/
G=/root/g156; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
lab() { echo "drawtext=fontfile=$FONT:text='$1':x=12:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.55,drawtext=fontfile=$FONT:text='f%{n}':x=12:y=48:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.55"; }
pair() { # rickpattern ourpattern ricklabel ourlabel out
  ffmpeg -v error -y -framerate 30 -start_number 1 -i "$1" -framerate 30 -start_number 0 -i "$2" -filter_complex \
   "[0:v]scale=540:960,setsar=1,$(lab "$3")[a];[1:v]scale=540:960,setsar=1,$(lab "$4")[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
   -map "[v]" -r 30 -c:v libx264 -crf 24 -preset medium "$5"; }
pair "$G/rk/air_%04d.png" "$G/air/f_%04d.png" "RICK 09 7.20 a guy got fired" "OURS G156 airborne v1" $G/air_pair.mp4
pair "$G/rk/pA_%04d.png" "$G/pA/f_%04d.png" "RICK 02 18.80 15 minutes" "OURS pre-pose + push" $G/pA_pair.mp4
pair "$G/rk/pB_%04d.png" "$G/pB/f_%04d.png" "RICK 05 9.80 a mirror" "OURS in-shot lift 8f" $G/pB_pair.mp4
printf "file '$G/pA_pair.mp4'\nfile '$G/pB_pair.mp4'\n" > $G/plist.txt
ffmpeg -v error -y -f concat -safe 0 -i $G/plist.txt -c:v libx264 -crf 24 -r 30 -pix_fmt yuv420p $G/prop_pair.mp4
cp $G/air_pair.mp4 ${D}g156_airborne_v1_vs_rick.mp4
cp $G/prop_pair.mp4 ${D}g156_prop_show_v1_vs_rick.mp4
