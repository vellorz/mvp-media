# fin5.sh "stills" : everything after the chain for J5, in order, then all checks
cd /home/user/j/J5; PY=/home/user/bpyenv/bin/python; R="$PY /home/user/w/8no9kp/mockrun/motion/bpyrun.py --"; MO=/home/user/w/lf/mockrun/motion; CF=/home/user/w/cf/charfix; export BODYDIRS=/home/user/j/kit/bodycards
[ -f chain/out_raw.blend ] || cp chain/out.blend chain/out_raw.blend
cp chain/out_raw.blend /tmp/n_J5.blend; $R /tmp/n_J5.blend ../post_J5.py > p5.txt 2>&1
bash $MO/legfix.sh /tmp/n_J5.blend chain/leg.blend S19,S20 > legfix.txt 2>&1
bash ../fin5b.sh
