cd /home/user/join; P=/home/user/bpyenv/bin/python
$P joinv.py /tmp/w/kA fA /tmp/w/mix_A.wav /tmp/w/s/A.mp4 --width 1080 --low 171:177:.89,1491:1571:.89,1694:1721:.89 > /tmp/w/jA.log 2>&1 &
$P joinv.py /tmp/w/kB fB /tmp/w/mix_B.wav /tmp/w/s/B.mp4 --width 1080 --low 188:256:.89,1450:1488:.89,1921:1930:.89,1961:2013:.89,2018:2067:.89 > /tmp/w/jB.log 2>&1 &
wait; bash /tmp/w/chk.sh A; bash /tmp/w/chk.sh B; echo READY > /tmp/w/joined
