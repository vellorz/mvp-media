# final.sh J : acting -> M legmatch + gripfix --front (mitten in front of what it holds; the other limbfix steps would redo the acting) -> S shadowfix -> embed. Result /tmp/lf/J.c.blend
J=$1; cd /home/user/j; M=/tmp/mn/mockrun/motion; R="/home/user/bpyenv/bin/python $M/bpyrun.py --"; mkdir -p /tmp/lf; rm -f /tmp/lf/$J.*; C=$J/${J}_act.contacts.json
rm -f /tmp/act/$J.blend; bash act/run.sh $J; [ -f /tmp/act/$J.blend ] || { echo ACTING FAILED; exit 1; }; $R /tmp/act/$J.blend $M/legmatch.py /tmp/lf/lm.json --fix /tmp/lf/$J.a.blend 2>&1 | grep "LEGMATCH "; [ -f /tmp/lf/$J.a.blend ] || cp /tmp/act/$J.blend /tmp/lf/$J.a.blend
MAXUP=.17 $R /tmp/lf/$J.a.blend $M/gripfix.py $C /tmp/lf/g.json --front /tmp/lf/$J.b.blend 2>&1 | grep "GRIPFIX"; [ -f /tmp/lf/$J.b.blend ] || cp /tmp/lf/$J.a.blend /tmp/lf/$J.b.blend
ROLL=1; [ $J = J3 ] && ROLL="-1=752:0,757:1;1=763:0,768:1"
[ $J = J3 ] && { (cd /tmp/fc/camfollow; /home/user/bpyenv/bin/python -I finalcam.py /tmp/lf/$J.b.blend /tmp/lf/$J.k.blend S11 2>&1 | grep -v "^Read\|^$" | tail -6 | cut -c1-260); mv /tmp/lf/$J.k.blend /tmp/lf/$J.b.blend; }
$R /tmp/lf/$J.b.blend /tmp/sf/sl.py /tmp/lf/$J.sl.blend --roll "$ROLL" 2>&1 | grep SLEEVES; [ -f /tmp/lf/$J.sl.blend ] || { echo SLEEVES FAILED; exit 1; }
/home/user/bpyenv/bin/python /tmp/sn/shadowfix.py /tmp/lf/$J.sl.blend /tmp/lf/$J.c.blend 2>&1 | grep "^SHADOWFIX" | cut -c1-250
$R /tmp/lf/$J.c.blend /tmp/mo/embed_inputs.py $C /tmp/kplan.json 2>&1 | grep -v Read | tail -2
/home/user/bpyenv/bin/python act/details.py /tmp/lf/$J.c.blend $J | grep DETAILS
$R /tmp/lf/$J.c.blend /tmp/sc/hipsocket.py /tmp/lf/$J.hs.blend 2>&1 | grep HIPS; [ -f /tmp/lf/$J.hs.blend ] && mv /tmp/lf/$J.hs.blend /tmp/lf/$J.c.blend
$R /tmp/lf/$J.c.blend /tmp/sc/hipsocket.py x --check 2>&1 | grep HIPS
[ $J = J3 ] && { /home/user/bpyenv/bin/python act/cupfix.py /tmp/lf/$J.c.blend /tmp/lf/$J.cf.blend 2>&1 | grep CUPFIX; mv /tmp/lf/$J.cf.blend /tmp/lf/$J.c.blend; }
$R /tmp/lf/$J.c.blend /tmp/ck/mockrun/motion/standsocket.py x --check 2>&1 | grep -a STANDS
/home/user/bpyenv/bin/python /tmp/sc/hem_clean.py /tmp/lf/$J.c.blend /tmp/lf/$J.h.blend | grep -i hem; mv /tmp/lf/$J.h.blend /tmp/lf/$J.c.blend; /home/user/bpyenv/bin/python /tmp/sc/hem_clean.py --check /tmp/lf/$J.c.blend | grep HEMCHECK
