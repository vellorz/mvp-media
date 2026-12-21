cd /home/user/mt/j2; PY="/home/user/bpyenv/bin/python /home/user/w/8no9kp/mockrun/motion/bpyrun.py --"; MO=/home/user/w/8no9kp/mockrun/motion; MM=/home/user/mm/mockrun-assembly; B=$PWD/lf11.blend; CT=$PWD/j2_build.contacts.json
cp lf5.blend $B; C=/home/user/w/8lsacm/charfix; $PY $B $MM/recard.py $B $C/kit_lisbon $C/kit_cast2 $C/kit_draft 2>&1 | grep -a "RECARD"; for x in rf cam; do sed "s#/home/user/mt/j2/chain/b.blend#$B#g" chain/$x.py > ${x}8.py; done
$PY $B $PWD/rf8.py 2>&1 | grep -a "RICKF\|Error\|line"; $PY $B $PWD/cam8.py 2>&1 | grep -a "CAMF\|Error"
$PY $B $MM/journeys/J2/j2_post.py 2>&1 | grep -a "POST\|Error\|line\|blink\|base"
$PY $B $MM/journeys/J2/j2_acting.py 2>&1 | grep -a "ACTING\|Error\|line"
$PY $B $MM/knockfix.py $CT $B 2>&1 | grep -a "_OK"
$PY $B $MO/legjoin.py /tmp/h.json --fix $B 2>&1 | grep -a "FIX_OK"; $PY $B $MO/hipjoin.py /tmp/h.json --fix $B 2>&1 | grep -a "FIX_OK\|^HIPJOIN [OF]"
$PY $B $MO/legmatch.py /tmp/lm.json --fix $B 2>&1 | grep -a "LEGMATCH"; $PY $B $MO/armpose.py /tmp/ap.json --contacts $CT --fix $B 2>&1 | grep -aE "^ARMPOSE"
$PY $B $MO/shouldergap.py /tmp/sg.json --fix $B 2>&1 | grep -aE "^SHOULDER|GAP"
$PY $B $MM/linkfix.py --fix $B 2>&1 | grep -a LINKCH
$PY $B $MM/screencheck.py $MM/journeys/J2/camplan_j2.json $CT /tmp/s7.json 467 748 2>&1 | grep -a "^SCREEN"
$PY $B $MM/camprobe.py $MM/journeys/J2/camplan_j2.json 2>&1 | grep -a "^CAM" | grep -v S05 | grep -o "FLAG[^|]*"
bash /tmp/g2.sh $B $CT $PWD/gates11 2>&1 | grep -v Segm > gates11.log & 
rm -rf s11; mkdir s11; PCT=26 $PY $B /home/user/mt/st.py $PWD/s11 486,487,489,515,526,550,561,568,600,605,611,624,637,643,652,662,680,692,710,725,740 >/dev/null 2>&1; cd s11; python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('f*.jpg'));w,h=Image.open(fs[0]).size;m=Image.new('RGB',(7*w,3*h))
for i,f in enumerate(fs): m.paste(Image.open(f),((i%7)*w,(i//7)*h))
m.save('m.jpg');print(m.size)"

wait; cat ../gates11.log
