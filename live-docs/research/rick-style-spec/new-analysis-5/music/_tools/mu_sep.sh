#!/bin/bash
# mu_sep.sh WHICH(uvr|demucs) - runs the loop-3 separators on every known-answer clip (enc.m4a = AAC 128k of master.wav)
cd /root/work/scratch_music/known
for d in k*/; do d=${d%/}
  if [ "$1" = uvr ]; then [ -f $d/uvr/nonvocal.wav ] || OMP_NUM_THREADS=2 nice -n 19 python3 /root/work/tools4/au_sep.py $d/master.wav $d/uvr
  else [ -f $d/dm/d_nonvocal.wav ] || nice -n 19 python3 /root/work/tools4/au_demucs.py $d/enc.m4a $d/dm; fi
done; echo DONE $1
