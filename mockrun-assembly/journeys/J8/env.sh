W=/home/user/w; PY=/home/user/bpyenv/bin/python; RG=$W/9j1jvm/mockrun-assembly/rig/rig_bookseller.blend; WD=$W/rnzi6r/mockrun-2026-12-19/lead/vo/take2_final.words.json
b7(){ $PY code/j7_build.py $RG kit $W/occupu/mockrun-sets/blends/street_NOW.blend sets/VAULT.blend sets/SHOP.blend $WD $W/8lsacm/charfix/kit_draft/kit_draft.json J7/j7_build.blend > J7/build.log 2>&1; tail -1 J7/build.log; }
b8(){ $PY code/j8_build.py $RG kit sets/PAY.blend $WD J8/j8_build.blend > J8/build.log 2>&1; tail -1 J8/build.log; }
peek(){ $PY $W/8no9kp/mockrun/motion/bpyrun.py -- J7/j7_build.blend code/peek_cam.py J7/camplan_j7.json /tmp/peek.blend 2>&1 | grep -aE "Error|^RF"; $PY $W/8no9kp/mockrun/motion/bpyrun.py -- /tmp/peek.blend code/j78_handworld.py J7/j7_build.contacts.json /tmp/peek.blend | grep -a HANDW; }
