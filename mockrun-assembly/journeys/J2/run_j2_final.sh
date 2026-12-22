#!/bin/bash
# run_j2_final.sh V18.blend OUT.blend : final version on top of the version 2 blend: K's camera, details, sleeves (C), spoon into the sleeve, light. Shadows were fixed in the version 2 blend (shadowfix marks it)
W=/home/user/w; MO=$W/8no9kp/mockrun/motion; MM=/home/user/mm/mockrun-assembly; S=$W/occupu/mockrun-sets; J=$MM/journeys/J2
B(){ /home/user/bpyenv/bin/python $MO/bpyrun.py -- "$@" 2>&1 | grep -a "_OK\|SOCKET\|SLEEVES\|FEET\|SHOPHAND\|FAIL\|FIXED\|FRAMING\|LINK\|Error\|line " | cut -c1-240; }
L=$PWD/fin1.blend; cp "$1" $L; B $L $J/j2cam_apply.py; B $L $J/j2_feet.py; B $L $J/j2_details.py; /home/user/bpyenv/bin/python -I $W/nomqq7/camfollow/finalcam.py $L $L J2 2>&1 | grep -a 'BEFORE\|AFTER\|CALM\|Error' | cut -c1-400; B $L $MM/linkfix.py --fix $L; B $L $J/sleeves_j2.py $L; B $L $J/j2_sleevespoon.py; B $L $MM/linkfix.py --fix $L
B $L $J/hipsocket.py $L; /home/user/bpyenv/bin/python $J/hem_clean.py $L $L 2>&1 | grep "HEM_CLEAN\|FAIL"; B $L $J/faceink.py; cp $L "$2"; B "$2" $J/hipsocket.py x --check; /home/user/bpyenv/bin/python $J/hem_clean.py --check "$2" 2>&1 | grep HEMCHECK; B "$2" $J/sleeves_j2.py x --check; echo FINAL_DONE; ls -la "$2"
