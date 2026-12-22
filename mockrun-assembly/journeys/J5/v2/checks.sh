# checks.sh BLEND: every shared check, in parallel, results in ck/
cd /home/user/j/v2; B=$(realpath $1); M=/home/user/w/8no9kp/mockrun/motion; P=/home/user/bv/bin/python; mkdir -p ck; rm -f ck/*; $P contacts.py ck/c.json; C=ck/c.json
R() { n=$1; shift; timeout 500 $P $M/bpyrun.py -- $B "$@" > ck/$n.log 2>&1; }
R armpose $M/armpose.py ck/armpose.json --contacts $C & R farhide $M/farhide.py ck/farhide.json --contacts $C & R knee $M/kneefix.py ck/knee.json & R hip $M/hipjoin.py ck/hip.json & wait
R grip $M/gripfix.py $C ck/grip.json & R insert $M/insertcheck.py ck/insert.json & R layer $M/armlayer.py ck/layer.json --contacts $C & R gap $M/shouldergap.py ck/gap.json & wait
R walkbody $M/walkbody.py $C ck/walkbody.json & R through $M/passthrough.py ck/through.json & R legmatch $M/legmatch.py ck/legmatch.json & R two $M/twohandcheck.py $C ck/two.json & wait
$P /home/user/w/occupu/mockrun-sets/shadowfix_j5.py $B check > ck/shadow.log 2>&1 & $P -I /home/user/w/nomqq7/camfollow/povcheck.py $B pov.json > ck/pov.log 2>&1 & R walkjoin $M/walkjoin.py ck/walkjoin.json & wait
for f in ck/*.log; do echo "== $f"; grep -vE "^(Info|Read|Saved|Blender|$)" $f | tail -${2:-7} | cut -c1-420; done
