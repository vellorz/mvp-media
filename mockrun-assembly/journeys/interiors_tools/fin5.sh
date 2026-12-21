cd /home/user/j/J5; PY=/home/user/bpyenv/bin/python; R="$PY /home/user/w/8no9kp/mockrun/motion/bpyrun.py --"; MO=/home/user/w/lf/mockrun/motion
bash $MO/legfix.sh /tmp/n_J5.blend chain/leg.blend S19,S20 > legfix.txt 2>&1; cp chain/leg.blend chain/out.blend; $R chain/out.blend ../post_J5b.py > p5b.txt; $R chain/out.blend $MO/armcap.py armcap.json --fix chain/out.blend >> p5b.txt
cd ..; bash post.sh J5 cam_S19 1390,1412,1441,1506 "1360 1412 1500"
