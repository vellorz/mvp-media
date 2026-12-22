cd /home/user/j/v2; P=/home/user/bv/bin/python
$P build.py /home/user/j/base.blend t20.blend S19,S20 2>&1 | grep -E "Error|Trace|BUILD|reach|leg |File"
/home/user/bv/bin/python contacts.py c.json; $P /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- t20.blend /home/user/w/8no9kp/mockrun/motion/gripfix.py c.json /tmp/gr.json --front t20g.blend 2>&1 | grep -E "Error|GRIPFIX"
SF_SHARE=.62 $P /home/user/w/occupu/mockrun-sets/shadowfix_j5.py t20g.blend t20s.blend > sf.log 2>&1; grep -E "Error|share|_OK|added|FEET" sf.log
