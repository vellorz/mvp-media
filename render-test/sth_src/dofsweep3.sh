#!/bin/bash
cd /root/cc
for v in "1.4 10" "2.0 6" "2.8 4"; do set -- $v; d=dof3_$1_$2; rm -rf $d ${d}_g
FST=$1 FGS=$2 blender -b blend/sth.blend -P src/dofwrap2.py -- /root/cc/$d 75 S08:880 > $d.log 2>&1
REUSE=1 python3 src/stylepost.py $d ${d}_g > ${d}_grade.log 2>&1
python3 - $d <<'PY'
import sys,json,numpy as np,cv2; sys.path.insert(0,'/root/cc/lc_mask'); import lookcore as lc
from PIL import Image
a=np.asarray(Image.open(f'/root/cc/{sys.argv[1]}_g/S08_0880.png').convert('RGB')); lc.W,lc.H=a.shape[1],a.shape[0]
s=[x for x in json.load(open('/root/cc/shotlist_sth.json'))['scenes'] if x['id']=='S08'][0]
lc.MASKS['S08']=cv2.resize(np.load(s['mask_npy']).astype(np.int16),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_NEAREST)
fm=lc.cmask('S08',5); fm=cv2.morphologyEx(fm.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)).astype(bool)
ot=np.zeros_like(fm)
for c in s['char_boxes']:
    m=lc.cmask('S08',c.get('mask_id'))
    if m is not None: ot|=m
fm&=~cv2.dilate(ot.astype(np.uint8),np.ones((31,31),np.uint8)).astype(bool)
print('DOF',sys.argv[1],lc.blur_sigma(a,s['fg_box'],s['focus_box'],fgmask=fm),flush=True)
PY
done
