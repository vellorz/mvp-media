cd /home/user/j/v2; P=/home/user/bv/bin/python
$P build.py /home/user/j/base.blend t20.blend S19,S20 2>&1 | grep -E "Error|Trace|BUILD|reach|leg |File"
/home/user/bv/bin/python contacts.py c.json; $P /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- t20.blend /home/user/w/8no9kp/mockrun/motion/gripfix.py c.json /tmp/gr.json --front t20g.blend 2>&1 | grep -E "Error|GRIPFIX"
KICK=1.98 $P /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- t20g.blend /home/user/w/8no9kp/mockrun/motion/worn.py worn.json --contacts c.json --fix t20w.blend --pop S20_baker1:1488:.001,S19_baker1:1387:.001 2>&1 | grep -E "Error|no hat|baker1|WORN"
SF_SHARE=.62 $P /home/user/w/occupu/mockrun-sets/shadowfix_j5.py t20w.blend t20s.blend > sf.log 2>&1; grep -E "Error|share|_OK|added|FEET" sf.log
T=/mnt/project-files/mock-run-2026-12-19/render/final/tools; rm -f J5_v2.blend; $P $T/hem_clean.py t20s.blend J5_v2.blend 2>&1 | grep -E 'HEM FAIL|HEM_CLEAN|Error'
$P $T/hem_clean.py --check J5_v2.blend 2>&1 | grep HEMCHECK; $P /home/user/w/8no9kp/mockrun/motion/bpyrun.py -- J5_v2.blend $T/hipsocket.py --check 2>&1 | grep -E 'SOCKET|Error'
$P - <<'PY' 2>&1 | grep EMBED
import bpy, sys, runpy
bpy.ops.wm.open_mainfile(filepath='J5_v2.blend'); sys.argv = ['x', '--', 'c.json', '/mnt/project-files/mock-run-2026-12-19/camera/camera_plan.json']; runpy.run_path('embed_inputs.py')
PY
