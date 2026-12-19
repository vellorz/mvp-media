#!/bin/bash
# regrade raw stills R (e.g. r11) + seed pair, rerun shot list + look check into lookcheck_$2
cd /root/cc; R=$1; O=$2
rm -rf style_${R}_g style_s2_g
python3 src/stylepost.py style_${R} style_${R}_g > grade_${O}.log 2>&1
REUSE=1 python3 src/stylepost.py style_s2 style_s2_g > grade_s2_${O}.log 2>&1
sed -i "s#style_r[0-9]*[a-z]*_g#style_${R}_g#" src/shotlist_sth.py 2>/dev/null
python3 src/shotlist_sth.py | tail -1; rm -rf lookcheck_$O
LC=/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/shared-rig/lookcheck
python3 $LC/lookcheck.py shotlist_sth.json --stage stills --stills-dir style_${R}_g --out lookcheck_$O --probes probes_sth.json ${VER:+--verifier $VER} > lc_$O.log 2>&1
sed -n 3p lookcheck_$O/LOOKCHECK.md | cut -c1-300
