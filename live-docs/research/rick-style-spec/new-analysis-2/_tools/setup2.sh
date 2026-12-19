cd /root/work
for v in 10_GM9UKnZ6JFw 14_VS1Z_Q-Klt8 22_i4hYq1oSXTg 24_aD73kaL_PtY; do
  mkdir -p $v/frames-540 $v/frames-1080 $v/audio
  ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,r_frame_rate -of csv=p=0 src/$v.mp4 > $v/probe.txt
  ffmpeg -v error -y -i src/$v.mp4 -vsync 0 -vf scale=540:960 -q:v 3 $v/frames-540/f%04d.jpg
  ffmpeg -v error -y -i src/$v.mp4 -vsync 0 -q:v 2 $v/frames-1080/f%04d.jpg
  ffmpeg -v error -y -i src/$v.mp4 -vn -ac 2 -ar 44100 $v/audio/mix.wav
  ln -sf /root/work/src/$v.mp4 vid/$v.mp4; ln -sfn /root/work/$v/frames-540 $v/f
  echo "$v frames540=$(ls $v/frames-540 | wc -l) frames1080=$(ls $v/frames-1080 | wc -l) probe=$(cat $v/probe.txt)"
done
echo SETUP2_DONE
