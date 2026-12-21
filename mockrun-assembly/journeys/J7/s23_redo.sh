cd /home/user/j78; . code/env.sh
b7; $PY code/split.py J7/j7_build.blend S23 S23/s23 J7/camplan_j7.json 2>&1 | grep SPLIT
ENDGATES=0 bash code/run_shot.sh S23 ""
