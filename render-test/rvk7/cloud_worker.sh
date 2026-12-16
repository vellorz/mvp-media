#!/bin/bash
# Cloud render WORKER for the full Reykjavik video (owner Dec 16 05:17Z: cloud renders while the PC is busy).
# Any cloud Claude session can run it. Resume-safe: re-run the same command after a stop, finished frames are skipped.
#   bash cloud_worker.sh BLEND "S15:940-1005,S16" OUTNAME
#   BLEND = rvk7r_day | rvk7r_interior | rvk7n_nightx | rvk7n_night  (prepped blends, parts in render-test/rvk7/pack_7r/ on 5kt6vs)
# Output: /mnt/project-files/handoff/2026-12-16_full/render/OUTNAME/<shot>_<f0>-<f1>.mp4 (x264 crf 14, 30 fps, 1080x1920) + done marker.
# Run inside a <=2 h background task; check frames in /tmp/w/frames_7r; re-run to continue.
set -u
BL=$1; RG=$2; NAME=$3; W=/tmp/w; mkdir -p $W
B=/tmp/bl/blender-4.2.23-linux-x64/blender
[ -x $B ] || { mkdir -p /tmp/bl && curl -sL https://download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz | tar -xJ -C /tmp/bl; }
S=$(dirname "$(readlink -f "$0")")
[ -s $W/$BL.blend ] || { cat $S/pack_7r/$BL.blend.part* > $W/$BL.blend; (cd $W && sed "s#  .*#  $BL.blend#" $S/pack_7r/$BL.sha256 | sha256sum -c) || { echo SHA_FAIL; exit 1; }; }
export PCT=${PCT:-75} SPP=${SPP:-16} RANGES=$RG
$B -b $W/$BL.blend -t ${T:-4} --python $S/pcrender_cloud.py -- $W/frames_7r >> $W/render_$NAME.log 2>&1
O=${OUTROOT:-/mnt/project-files/handoff/2026-12-16_full/render}/$NAME; mkdir -p $O
for t in ${RG//,/ }; do s=${t%%:*}; r=${t#*:}; [ "$r" = "$t" ] && r=""
  fs=$(ls $W/frames_7r/$s/f_*.png 2>/dev/null | sort); [ -z "$fs" ] && continue
  if [ -n "$r" ]; then a=${r%-*}; b=${r#*-}; fs=$(for f in $fs; do n=$(basename $f .png); n=$((10#${n#f_})); [ $n -ge $a ] && [ $n -le $b ] && echo $f; done); fi
  first=$(basename $(echo "$fs" | head -1) .png); last=$(basename $(echo "$fs" | tail -1) .png); fa=$((10#${first#f_})); fb=$((10#${last#f_}))
  ffmpeg -y -loglevel error -framerate 30 -start_number $fa -i $W/frames_7r/$s/f_%04d.png -frames:v $((fb-fa+1)) -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p $O/${s}_${first#f_}-${last#f_}.mp4
  echo "$s ${first#f_}-${last#f_} $(echo "$fs" | wc -l) frames" >> $O/done.txt
done
grep -h "SHOT_DONE\|ALL_DONE\|Error" $W/render_$NAME.log | tail -5
