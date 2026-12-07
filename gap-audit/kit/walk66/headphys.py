# headphys.py DIR fx fy fw fh hx hy hw hh [n]
# Tracks FACE and HAT separately with rotation-aware NCC: per frame centre x/y + tilt (deg, + = counter-clockwise on screen).
# Hat-minus-face gives the secondary motion (lag / overshoot of the hat on the head).
import sys,glob,json,math,numpy as np
from PIL import Image
d=sys.argv[1]; F=list(map(int,sys.argv[2:6])); Hb=list(map(int,sys.argv[6:10]))
fs=sorted(glob.glob(d+'/*.png'))
if len(sys.argv)>10: fs=fs[:int(sys.argv[10])]
def L(f): return Image.open(f).convert('L')
ANG=np.arange(-16,16.1,1.0)
def tmpls(im,box):
    x,y,w,h=box; pad=int(max(w,h)*0.35); big=im.crop((x-pad,y-pad,x+w+pad,y+h+pad)); out=[]
    for a in ANG:
        r=np.asarray(big.rotate(a,resample=Image.BICUBIC),dtype=np.float32)[pad:pad+h,pad:pad+w]
        out.append((r-r.mean())/(r.std()+1e-6))
    return out
def track(box,R=14):
    x,y,w,h=box; T=tmpls(L(fs[0]),box); res=[]; px,py=x,y
    for f in fs:
        b=np.asarray(L(f),dtype=np.float32); best=(-9,px,py,0)
        for yy in range(py-R,py+R+1):
            for xx in range(px-R,px+R+1):
                P=b[yy:yy+h,xx:xx+w]
                if P.shape!=(h,w): continue
                P=(P-P.mean())/(P.std()+1e-6)
                s0=float((P*T[16]).mean())
                if s0>best[0]-0.15:
                    for k in range(0,len(ANG),2):
                        s=float((P*T[k]).mean())
                        if s>best[0]: best=(s,xx,yy,k)
        s,xx,yy,k=best
        # refine angle +-1 around best
        P=b[yy:yy+h,xx:xx+w]; P=(P-P.mean())/(P.std()+1e-6)
        kk=max(range(max(0,k-2),min(len(ANG),k+3)),key=lambda j:float((P*T[j]).mean()))
        res.append((xx+w/2,yy+h/2,float(ANG[kk]),round(s,2))); px,py=xx,yy
        R=8
    return res
fa=track(F); ha=track(Hb)
out=[dict(f=i,fx=a[0],fy=a[1],fang=a[2],fs=a[3],hx=b[0],hy=b[1],hang=b[2],hs=b[3]) for i,(a,b) in enumerate(zip(fa,ha))]
json.dump(out,open(d+'_headphys.json','w'))
for o in out: print('%2d face %5.1f %5.1f %+5.1f (%.2f)  hat %5.1f %5.1f %+5.1f (%.2f)  hat-face dx %+5.1f dy %+5.1f dang %+5.1f'%(o['f'],o['fx'],o['fy'],o['fang'],o['fs'],o['hx'],o['hy'],o['hang'],o['hs'],o['hx']-o['fx'],o['hy']-o['fy'],o['hang']-o['fang']))
