#!/bin/bash
# s24_all.sh OUT.blend: S24 from r7 (s24cam.py done) to the final file. Needs R, PY, PL
set -e; cd /home/user/j78; O=$1; T=S24/_a; TL=/mnt/project-files/mock-run-2026-12-19/render/final/tools
$R S24/r7.blend code/s24_v3.py ${T}1.blend 2>&1 | grep "OK\|Err\|line\|EGG" ; $PY -I camfin/camfollow/finalcam.py ${T}1.blend ${T}2.blend S24 2>&1 | grep AFTER; $PY code/finish.py ${T}2.blend ${T}3.blend 2>&1 | grep FIN
$PY code/s24_arm3.py ${T}3.blend ${T}4.blend 2>&1 | grep ARM3; $R ${T}4.blend tools_q/hipsocket.py ${T}5.blend 2>&1 | grep SOCKET_OK || cp ${T}4.blend ${T}5.blend
$PY code/clipok.py ${T}5.blend ${T}6.blend | grep CLIPOK; $R ${T}6.blend code/embed_inputs.py S24/f1.contacts.json $PL 2>&1 | grep EMBED; $PY tools_q/hem_clean.py ${T}6.blend $O 2>&1 | grep "done"; $PY code/linkfix.py $O 2>&1 | grep LINKC; rm -f S24/_a*
