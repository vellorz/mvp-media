#!/bin/bash
# run mot_measure on the given videos sequentially
for v in "$@"; do
  nice -n 10 python3 /root/work/tools4/mot_measure.py /root/work/scratch_motion/jobs_$v.json /root/work/scratch_motion/real/res_$v.json > /root/work/scratch_motion/real/log_$v.txt 2>&1
done
