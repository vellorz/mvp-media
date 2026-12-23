# chk.sh X : film checks
X=$1; F=/tmp/w/s/$X.mp4; P=/home/user/bpyenv/bin/python; K=/home/user/ref/pb3/playbook; O=/tmp/w/s/c_$X; mkdir -p $O; rm -f $O/*; cd /tmp/w/s
KIT=/tmp/w/k$X
$P -I $K/own/pipeline/cameracheck.py film $F > $O/camera 2>&1 &
$P -I $K/kit/gapkit/sets/setfilm.py $F > $O/setfilm 2>&1 &
$P -I $K/kit/camfollow/viewcheck.py $F > $O/view 2>&1 &
wait
$P $K/kit/camfollow/cutrate.py $F > $O/cutrate 2>&1 &
$P $K/own/pipeline/capcheck.py $KIT/script.txt /tmp/w/s/$X.captions.txt > $O/cap 2>&1 &
ffmpeg -hide_banner -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 > $O/loud &
wait; echo done > $O/done
