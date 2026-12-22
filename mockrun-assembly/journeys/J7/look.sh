# look.sh IN OUT : light on characters, then floor shadows (track S), env LOC_*
cd /home/user/j78; . code/env.sh; $PY code/loc.py $W/occupu/mockrun-sets $1 /tmp/look_$$.blend 2>&1 | grep -aE "LOC_SAVED|Traceback|Error:"
$PY $W/occupu/mockrun-sets/shadowfix.py /tmp/look_$$.blend $2 2>&1 | grep -aE "SHADOW|SF|Trace|Error|OK" | tail -5; rm -f /tmp/look_$$.blend
