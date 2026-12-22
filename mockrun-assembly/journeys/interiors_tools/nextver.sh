# nextver.sh J : last steps for a finished journey: track M arm rule (shouldergap, armpose x2), track S light pass, embed inputs
J=$1; cd /home/user/j/$J; M=/tmp/mo/mockrun/motion; R="/home/user/bpyenv/bin/python $M/bpyrun.py --"; [ -f $M/bpyrun.py ] || R="/home/user/bpyenv/bin/python /home/user/w/8no9kp/mockrun/motion/bpyrun.py --"
C=${J}_build.contacts.json; mkdir -p nx; cp chain/out.blend nx/n.blend
$R nx/n.blend $M/shouldergap.py nx/sg.json --fix nx/n.blend
$R nx/n.blend $M/armpose.py nx/ap1.json --contacts $C --fix nx/n.blend
$R nx/n.blend $M/armpose.py nx/ap2.json --contacts $C --fix nx/n.blend
$R nx/n.blend $M/armpose.py nx/ap3.json --contacts $C
$R nx/n.blend $M/kneefix.py nx/knee.json --fix nx/n.blend   # last leg step (track M bbed5438)
[ $J = J5 ] && export LOC_DAY=1; /home/user/bpyenv/bin/python /tmp/lp.py $PWD/nx/n.blend $PWD/nx/n.blend
$R nx/n.blend /tmp/mo/embed_inputs.py $C /tmp/kplan.json; echo NXDONE
# after nextver.sh (track S 83848f5cd), last of all: python shadowfix.py nx/n.blend out.blend ; J5 also: python shadowtouch.py out.blend S19_shopman 0.3
