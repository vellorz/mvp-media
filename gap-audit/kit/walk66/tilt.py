# tilt.py LABEL : after autohead.py, search head rotation (deg, + = counter-clockwise on screen) per frame at the
# tracked position/scale; prints series; writes /root/g61/heads/LABEL_tilt.json
import sys,glob,json,numpy as np
from PIL import Image
import os
lab=sys.argv[1]; TAG=os.environ.get('TAG',''); D=f'/root/g61/heads/{lab}'; d=json.load(open(D+TAG+'_hs.json')); x0,y0,W,H=d['box']; T=d['track']
fs=sorted(glob.glob(D+'/*.png'))
im0=Image.open(fs[0]).convert('L'); pad=int(max(W,H)*0.3)
big=im0.crop((x0-pad,y0-pad,x0+W+pad,y0+H+pad))
def nz(A): return (A-A.mean())/(A.std()+1e-6)
ANG=np.arange(-24,24.1,1.0); out=[]
for o,f in zip(T,fs):
    B=np.asarray(Image.open(f).convert('L'),dtype=np.float32); best=(-9,0)
    for a in ANG:
        r=big.rotate(a,resample=Image.BICUBIC).crop((pad,pad,pad+W,pad+H)).resize((max(8,int(W*o['sx'])),max(8,int(H*o['sy']))),Image.BILINEAR)
        Tm=nz(np.asarray(r,dtype=np.float32)); th,tw=Tm.shape
        for dy in (-2,0,2):
            for dx in (-2,0,2):
                xa=int(round(o['x']-tw/2))+dx; ya=int(round(o['y']-th/2))+dy; P=B[ya:ya+th,xa:xa+tw]
                if P.shape!=Tm.shape: continue
                s=float((nz(P)*Tm).mean())
                if s>best[0]: best=(s,float(a))
    out.append(best[1])
json.dump(out,open(D+TAG+'_tilt.json','w')); print(' '.join('%+.0f'%a for a in out))
