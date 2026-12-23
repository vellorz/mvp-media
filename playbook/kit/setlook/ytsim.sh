#!/bin/bash
# ytsim.sh IN.png OUT.jpg : pass a still through a YouTube-like VP9 ~5 Mbit/s 1080x1920 encode (2 s clip, take frame 45)
in="$1"; out="$2"; t=$(mktemp -d)
ffmpeg -v error -y -loop 1 -t 2 -i "$in" -vf "scale=1080:1920:flags=area,format=yuv420p,noise=alls=0" -r 30 -c:v libvpx-vp9 -b:v 5M -deadline good -cpu-used 4 "$t/c.webm"
ffmpeg -v error -y -i "$t/c.webm" -vf "select=eq(n\,45)" -frames:v 1 -q:v 2 "$out"
rm -rf "$t"
