#!/bin/bash
# s23_all.sh OUT.blend : S23 from v5 to the final file in one go (about 1 minute). Needs R, M's motion folder in MF, K's camfollow in CF, PL = camera plan
set -e; cd /home/user/j78; O=$1; T=S23/_a
$R S23/v5.blend code/s23_v3.py ${T}1.blend > /tmp/s1 2>&1 || true; $PY -I camfin/camfollow/finalcam.py ${T}1.blend ${T}2.blend S23 2>&1 | grep AFTER; $PY code/finish.py ${T}2.blend ${T}3.blend 2>&1 | grep FIN
$R ${T}3.blend $MF/hipfix.py /tmp/hf.json --fix ${T}4.blend >/dev/null 2>&1 || true; $R ${T}4.blend $MF/hipjoin.py /tmp/hj.json --fix ${T}5.blend 2>&1 | grep FIX_OK
$PY code/s23_bolt.py ${T}5.blend ${T}6.blend 2>&1 | grep BOLT; $PY /mnt/project-files/mock-run-2026-12-19/render/final/tools/hem_clean.py ${T}6.blend S23/S23_t.blend 2>&1 | grep -i hem | tail -1; $PY code/clipok.py S23/S23_t.blend $O | grep CLIPOK; $R $O code/embed_inputs.py S23/f1.contacts.json $PL 2>&1 | grep EMBED; $PY code/linkfix.py $O 2>&1 | grep LINKC
