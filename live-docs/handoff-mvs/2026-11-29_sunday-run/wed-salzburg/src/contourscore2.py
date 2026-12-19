# r25: score row 7 exactly as lookcheck_mask does (contour_mask on the mask render), for ink sweeps
import sys,json,glob,numpy as np,cv2
sys.path.insert(0,'/root/cc/lc_mask'); import lookcore as lc
from PIL import Image
d=json.load(open('/root/cc/shotlist_sth.json')); G=sys.argv[1]; np_=0; nt=0; out=[]
for s in d['scenes']:
    fs=glob.glob(f'{G}/{s["id"]}_*.png')
    if not fs or not s.get('mask_npy'): continue
    a=np.asarray(Image.open(fs[0]).convert('RGB')); lc.W,lc.H=a.shape[1],a.shape[0]; cw=1080/a.shape[1]
    lc.MASKS[s['id']]=cv2.resize(np.load(s['mask_npy']).astype(np.int16),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_NEAREST)
    for c in s['char_boxes']:
        S=lc.cmask(s['id'],c.get('mask_id'))
        if S is None or S.sum()<=200: continue
        ht=lc.cmask(s['id'],c['mask_id'],1)|lc.cmask(s['id'],c['mask_id'],2)
        L=lc.contour_mask(a,S,ht,'left')*cw; R=lc.contour_mask(a,S,ht,'right')*cw
        lit,sh=(L,R) if c['key_side']=='left' else (R,L); ok=4<=lit<=8 and 8<=sh<=20; np_+=ok; nt+=1
        print(s['id'],c['name'],'lit',round(lit,1),'sh',round(sh,1),'PASS' if ok else 'fail')
print('CONTOUR2',np_,'/',nt)
