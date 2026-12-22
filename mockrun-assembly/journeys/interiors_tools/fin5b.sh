cd /home/user/j/J5; PY=/home/user/bpyenv/bin/python; R="$PY /home/user/w/8no9kp/mockrun/motion/bpyrun.py --"; MO=/home/user/w/lf/mockrun/motion; CF=/home/user/w/cf/charfix; export BODYDIRS=/home/user/j/kit/bodycards
cp chain/leg.blend /tmp/b5.blend; $R /tmp/b5.blend ../post_J5b.py > p5b.txt 2>&1; $R /tmp/b5.blend $MO/armcap.py armcap.json --fix /tmp/b5.blend >> p5b.txt 2>&1
$R /tmp/b5.blend $CF/bl_stance.py chain/out.blend stance.json > stance.txt 2>&1; echo FIN > fin_done
$R chain/out.blend ../post_J5c.py >> stance.txt 2>&1
