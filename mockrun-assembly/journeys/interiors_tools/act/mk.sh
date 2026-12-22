# mk.sh FRAMEDIR F0 OUT : 15 fps preview with the draft sound
D=${4:-0.0666667}; ls $1/f*.jpg | sort | awk '{print "file \x27"$0"\x27\nduration DD"}' | sed "s,DD,$D," > /tmp/l.txt
ffmpeg -y -v error -f concat -safe 0 -i /tmp/l.txt -ss $(python3 -c "print($2/30)") -i /mnt/project-files/mock-run-2026-12-19/audio/draft_lisbon/lisbon_mix_take2_richfx_v4.wav -map 0:v -map 1:a -shortest -r 30 -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac $3
