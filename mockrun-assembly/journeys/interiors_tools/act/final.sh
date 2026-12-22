# final.sh J : acting -> M legmatch + gripfix --front (mitten in front of what it holds; the other limbfix steps would redo the acting) -> S shadowfix -> embed. Result /tmp/lf/J.c.blend
J=$1; cd /home/user/j; M=/tmp/mn/mockrun/motion; R="/home/user/bpyenv/bin/python $M/bpyrun.py --"; mkdir -p /tmp/lf; rm -f /tmp/lf/$J.*; C=$J/${J}_act.contacts.json
rm -f /tmp/act/$J.blend; bash act/run.sh $J; [ -f /tmp/act/$J.blend ] || { echo ACTING FAILED; exit 1; }; $R /tmp/act/$J.blend $M/legmatch.py /tmp/lf/lm.json --fix /tmp/lf/$J.a.blend 2>&1 | grep "LEGMATCH "; [ -f /tmp/lf/$J.a.blend ] || cp /tmp/act/$J.blend /tmp/lf/$J.a.blend
MAXUP=.17 $R /tmp/lf/$J.a.blend $M/gripfix.py $C /tmp/lf/g.json --front /tmp/lf/$J.b.blend 2>&1 | grep "GRIPFIX"; [ -f /tmp/lf/$J.b.blend ] || cp /tmp/lf/$J.a.blend /tmp/lf/$J.b.blend
/home/user/bpyenv/bin/python /tmp/sn/shadowfix.py /tmp/lf/$J.b.blend /tmp/lf/$J.c.blend 2>&1 | grep "^SHADOWFIX" | cut -c1-250
$R /tmp/lf/$J.c.blend /tmp/mo/embed_inputs.py $C /tmp/kplan.json 2>&1 | grep -v Read | tail -2
