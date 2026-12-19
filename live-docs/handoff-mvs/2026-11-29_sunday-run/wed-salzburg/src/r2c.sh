#!/bin/bash
cd /root/cc; rm -rf style_r1_g lookcheck_r1
python3 src/stylepost.py style_r1 style_r1_g > grade_r1.log 2>&1; tail -3 grade_r1.log
python3 src/shotlist_slz.py 2>&1 | tail -2
python3 lc_mask/lookcheck.py /root/cc/shotlist_slz.json --stage stills --stills-dir /root/cc/style_r1_g --out /root/cc/lookcheck_r1 --probes /root/cc/probes_slz.json > lc_r1.log 2>&1
echo LC; sed -n 1,5p lookcheck_r1/LOOKCHECK.md | cut -c1-500; tail -3 lc_r1.log; date -u +%H:%M
