#!/bin/bash
# run_j2_final.sh V18.blend OUT.blend : final version on top of the version 2 blend: K's camera, details, sleeves (C), spoon into the sleeve, light. Shadows were fixed in the version 2 blend (shadowfix marks it)
W=/home/user/w; MO=$W/8no9kp/mockrun/motion; MM=/home/user/mm/mockrun-assembly; S=$W/occupu/mockrun-sets; J=$MM/journeys/J2
B(){ /home/user/bpyenv/bin/python $MO/bpyrun.py -- "$@" 2>&1 | grep -a "_OK\|SLEEVES\|LAND\|FAIL\|FIXED\|FRAMING\|LINK\|Error\|line " | cut -c1-240; }
L=$PWD/fin1.blend; cp "$1" $L; B $L $J/j2cam_apply.py; B $L $J/j2_details.py; B $L $MM/linkfix.py --fix $L; B $L $W/8lsacm/charfix/sleeves.py $L --roll 0; B $L $J/j2_sleevespoon.py; B $L $MM/linkfix.py --fix $L
cp $L "$2"; B "$2" $W/8lsacm/charfix/sleeves.py x --check --roll 0; echo FINAL_DONE; ls -la "$2"
