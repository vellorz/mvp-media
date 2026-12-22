# mkall.sh FRAMEDIR F0 OUT.mp4 : every-frame preview at 30 fps with the draft sound, one picture per frame (mk.sh's concat list doubled a frame)
W=$(grep -o '/[^ ]*lisbon_mix[^ ]*wav' /home/user/j/act/mk.sh | head -1); T=$(mktemp -d); i=0; for f in $(ls $1/*.jpg | sort); do ln -s $f $T/$(printf %05d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -framerate 30 -i $T/%05d.jpg -ss $(python3 -c "print($2/30)") -i $W -t $(python3 -c "print($i/30)") -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac $3; rm -r $T
