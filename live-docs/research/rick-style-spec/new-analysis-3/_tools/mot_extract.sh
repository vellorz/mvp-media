#!/bin/bash
# extract 540x960 gray raw frames per video (frame k at byte offset (k-1)*W*H)
for id in "$@"; do
  nice -n 10 ffmpeg -v error -threads 2 -i /root/work/src/$id.mp4 -vf scale=540:960:flags=area -f rawvideo -pix_fmt gray /root/work/scratch_motion/frames/$id.gray && echo done $id
done
