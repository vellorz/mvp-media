# headscale.py DIR x y w h [n] [start]: track a HEAD box with translation + independent x/y scale (NCC).
# Prints per frame centre x,y and sx, sy (template scale), squash = sx/sy (>1 wider/flatter). Writes DIR_hs.json
import sys,glob,json,numpy as np
from PIL import Image
d=sys.argv[1]; x,y,w,h=map(int,sys.argv[2:6]); fs=sorted(glob.glob(d+'/*.png'))
n=int(sys.argv[6]) if len(sys.argv)>6 else len(fs); st=int(sys.argv[7]) if len(sys.argv)>7 else 0
fs=fs[st:st+n]
G=lambda f: np.asarray(Image.open(f).convert('L'),dtype=np.float32)
a=Image.open(fs[0]).convert('L'); T0=a.crop((x,y,x+w,y+h))
S=np.arange(0.84,1.161,0.02)
def nz(A): return (A-A.mean())/(A.std()+1e-6)
TT={}
for sx in S:
    for sy in S:
        tw,th=int(round(w*sx)),int(round(h*sy)); TT[(round(sx,2),round(sy,2))]=nz(np.asarray(T0.resize((tw,th),Image.BILINEAR),dtype=np.float32))
cx,cy=x+w/2,y+h/2; out=[]; R=16
for i,f in enumerate(fs):
    b=G(f); best=(-9,cx,cy,1.0,1.0)
    def score(T,ccx,ccy):
        th,tw=T.shape; x0=int(round(ccx-tw/2)); y0=int(round(ccy-th/2))
        P=b[y0:y0+th,x0:x0+tw]
        if P.shape!=T.shape: return -9
        return float((nz(P)*T).mean())
    T1=TT[(1.0,1.0)]
    for yy in range(int(cy)-R,int(cy)+R+1,2):
        for xx in range(int(cx)-R,int(cx)+R+1,2):
            s=score(T1,xx,yy)
            if s>best[0]: best=(s,xx,yy,1.0,1.0)
    s0,bx,by,_,_=best
    for (sx,sy),T in TT.items():
        for yy in range(int(by)-3,int(by)+4):
            for xx in range(int(bx)-3,int(bx)+4,1):
                s=score(T,xx,yy)
                if s>best[0]: best=(s,xx,yy,sx,sy)
    s,cx,cy,sx,sy=best; out.append(dict(f=i+st,x=cx,y=cy,sx=sx,sy=sy,s=round(s,3))); R=10
json.dump(out,open(d+'_hs.json','w'))
for o in out: print('%2d x %5.1f y %5.1f sx %.2f sy %.2f squash %.3f (%.2f)'%(o['f'],o['x'],o['y'],o['sx'],o['sy'],o['sx']/o['sy'],o['s']))
