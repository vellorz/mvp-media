set -x
cd /root/work
for v in 03_7xS87iActkU 12_0m6G8pDtzNs 04_Mz72MuPgnGY; do
  mkdir -p $v/frames-540 $v/frames-1080 $v/audio
  ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,r_frame_rate,avg_frame_rate,duration -of csv=p=0 src/$v.mp4 > $v/probe.txt
  ffmpeg -v error -y -i src/$v.mp4 -vsync 0 -vf scale=540:960 -q:v 3 $v/frames-540/f%04d.jpg
  ffmpeg -v error -y -i src/$v.mp4 -vsync 0 -q:v 2 $v/frames-1080/f%04d.jpg
  ffmpeg -v error -y -i src/$v.mp4 -vn -ac 2 -ar 44100 $v/audio/mix.wav
  echo "$v frames540=$(ls $v/frames-540 | wc -l) frames1080=$(ls $v/frames-1080 | wc -l) probe=$(cat $v/probe.txt)"
done
pip install -q opencv-python-headless librosa soundfile scipy pandas scenedetect pyloudnorm pillow scikit-image 2>&1 | tail -2
pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu 2>&1 | tail -2
pip install -q demucs 2>&1 | tail -2
pip install -q "rea-video[ocr,asr] @ git+https://github.com/JuneYaooo/rea-video" 2>&1 | tail -3
echo SETUP_DONE
