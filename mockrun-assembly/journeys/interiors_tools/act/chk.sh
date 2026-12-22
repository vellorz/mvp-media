# chk.sh BLEND CONTACTS : track M limb checks on the finished blend
M=/tmp/mn/mockrun/motion; R="/home/user/bpyenv/bin/python $M/bpyrun.py --"
for t in armpose shouldergap gripfix farhide armlayer hipjoin legmatch kneefix passthrough; do case $t in gripfix) a="$2 /tmp/lf/x.json";; shouldergap|hipjoin|legmatch|kneefix) a=/tmp/lf/x.json;; passthrough) a="$2 /tmp/lf/x.json";; *) a="/tmp/lf/x.json --contacts $2";; esac; $R $1 $M/$t.py $a 2>&1 | grep -v "Read bl" | cut -c1-220 | head -${3:-7}; done
$R $1 /tmp/fd/mockrun/motion/facedir.py /tmp/lf/x.json --contacts $2 2>&1 | grep -v 'Read bl' | cut -c1-220 | head -6
bash $M/limbchecks.sh $1 $2 | grep 'FAIL\|MORPH\|UNHELD' | cut -c1-200
