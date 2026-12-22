cd /home/user/j; J=$1
/home/user/bpyenv/bin/python /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- /tmp/ls/$J.in.blend act/act_$J.py 2>&1 | grep -v "^Read" | tail -15
