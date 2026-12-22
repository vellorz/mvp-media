cd /home/user; i=$1; c=$2; idl=$3
bpyenv/bin/python w/8no9kp_n/mockrun/motion/bpyrun.py -- /home/user/mt/v8/src.blend mvp-media/mockrun-assembly/journeys/J4/charshard.py cut /home/user/mt/v8/s$i.blend $c
for k in 1 2; do bpyenv/bin/python w/8no9kp_n/mockrun/motion/bpyrun.py -- /home/user/mt/v8/s$i.blend w/8no9kp_k/mockrun/motion/armpose.py mt/v8/ap$i$k.json --contacts mt/v5/j4c.contacts.json --idleout $idl --fix /home/user/mt/v8/s$i.blend; done; echo IDLE_DONE
