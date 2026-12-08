#!/bin/bash
# G160: Rick (left) | ours (right), 540x960 each, 30 fps, libx264 crf 24, plus strip jpgs (<300 KB, every 2nd frame, Rick on top)
set -e
D=/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/characters/
G=/root/g160; K=/root/mm/gap-audit/kit/act160; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
lab() { echo "drawtext=fontfile=$FONT:text='$1':x=12:y=12:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.55,drawtext=fontfile=$FONT:text='f%{n}':x=12:y=48:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.55"; }
pair() { ffmpeg -v error -y -framerate 30 -start_number 1 -i "$1" -framerate 30 -start_number 0 -i "$2" -filter_complex \
   "[0:v]scale=540:960,setsar=1,$(lab "$3")[a];[1:v]scale=540:960,setsar=1,$(lab "$4")[b];[a][b]hstack=inputs=2,format=yuv420p[v]" \
   -map "[v]" -r 30 -c:v libx264 -crf 24 -preset medium "$5"; }
case "$1" in
 sneak) pair "/root/g159/rk/sneak_%04d.png" "$G/sneak/f_%04d.png" "RICK 25 25.80 creeps over picks" "OURS G160 creep v2" $G/sneak_pair.mp4
        cp $G/sneak_pair.mp4 ${D}g160_sneak_v2_vs_rick.mp4
        python3 $K/strip160.py /root/g159/rk/sneak_%04d.png $G/sneak/f_%04d.png 0 42 "0:One,6:guy,12:creeps,24:over,36:picks" ${D}g160_sneak_v2_strip.jpg ;;
 catch) pair "$G/rk/catch_%04d.png" "$G/catch2/f_%04d.png" "RICK 07 40.50 realized it was falling" "OURS G160 catch v1" $G/catch_pair.mp4
        cp $G/catch_pair.mp4 ${D}g160_catch_v1_vs_rick.mp4
        python3 $K/strip160.py $G/rk/catch_%04d.png $G/catch2/f_%04d.png 0 54 "1:realized,15:it,17:was,22:falling,33:because,41:you,45:never,53:decided" ${D}g160_catch_v1_strip.jpg ;;
 sneak3) G=/root/g164   # G164: legs kept close (plan160 steps + gen160 knees toward the travel); cards in /root/g164/sneaktex/
        pair "/root/g159/rk/sneak_%04d.png" "$G/sneak/f_%04d.png" "RICK 25 25.80 creeps over picks" "OURS G164 creep v3" $G/sneak_pair.mp4
        cp $G/sneak_pair.mp4 ${D}g164_sneak_v3_vs_rick.mp4
        python3 $K/strip160.py /root/g159/rk/sneak_%04d.png $G/sneak/f_%04d.png 0 42 "0:One,6:guy,12:creeps,24:over,36:picks" ${D}g164_sneak_v3_strip.jpg ;;
esac
