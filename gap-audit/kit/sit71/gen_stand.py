# G71 startled stand-up from a seat, keys by eye from Rick #14 18.3 s ('fell') at 30 fps (research probe, not a video render)
import json, math, os, sys
from PIL import Image, ImageDraw
OUT=os.environ.get('PD','/root/g61/seq/outst'); os.makedirs(OUT+'/legs',exist_ok=True)
ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2; K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
SIGN=float(os.environ.get('LSIGN','1'))
def lerp(a,b,t): return a+(b-a)*t
def lv(a,b,t): return [lerp(x,y,t) for x,y in zip(a,b)]
# key: f -> hip[x,z] (HW), lean deg (+ = falls back to screen left), knee/foot per leg (x,z HW, root frame), hands, face
SEAT=dict(hip=[0,0.80],lean=4,L=([-0.26,0.74],[-0.20,0.0]),R=([0.26,0.74],[0.20,0.0]),hL=[-0.30,0.80],hR=[0.30,0.80])
STAND=dict(hip=[0,1.45],lean=0,L=([-0.12,0.72],[-0.20,0]),R=([0.12,0.72],[0.20,0]))
KEYS={0:dict(SEAT,face='sleepy'),5:dict(SEAT,face='sleepy'),
 6:dict(SEAT,hip=[0,0.82],face='startle'),                                                     # eyes snap open, tiny jolt
 7:dict(hip=[0,1.08],lean=-8,L=([-0.15,0.74],[-0.20,0]),R=([0.15,0.74],[0.20,0]),hL=[-0.45,1.20],hR=[0.45,1.20],face='startle'),
 8:dict(hip=[0,1.36],lean=-3,L=([-0.13,0.72],[-0.20,0]),R=([0.13,0.72],[0.20,0]),hL=[-0.62,1.62],hR=[0.62,1.62],face='startle'),
 9:dict(STAND,hip=[0,1.52],lean=2,hL=[-0.72,1.92],hR=[0.72,1.92],face='startle'),               # overshoot: tall, arms flung out
 10:dict(STAND,hL=[-0.66,1.80],hR=[0.66,1.80],face='shock'),
 23:dict(STAND,hL=[-0.66,1.80],hR=[0.66,1.80],face='shock')}
N=24; ks=sorted(KEYS); plan=[]   # v2: Rick's drop starts 1 f later
for f in range(N):   # Rick is on ones here: hold the key until the next (no tween), like his drop
    A=KEYS[max(k for k in ks if k<=f)]
    p=dict(f=f,root=[0,0],hip=A['hip'],lean=SIGN*A['lean'],top='F',L=A['L'],R=A['R'],hL=A['hL'],hR=A['hR'],face=A['face']); plan.append(p)
def cr(P,n=24):
    Q=[P[0]]+P+[P[-1]]; out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(n):
            t=j/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t2+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t3) for c in (0,1)))
    out.append(P[-1]); return out
for p in plan:
    im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im); hx,hz=p['hip']
    def px(pt): return ((400+(pt[0]-hx)*ROWS)*SS,(HIPROW+(hz-pt[1])*ROWS)*SS)
    for s in ('L','R'):
        sgn=-1 if s=='L' else 1; hipj=[hx+sgn*0.07,hz+0.02]; kn,ft=p[s]
        C=cr([px(hipj),px(kn),px(ft)]); col=LEGC if s=='R' else tuple(int(c*0.85) for c in LEGC[:3])+(255,)
        d.line(C,fill=K,width=LW*SS,joint='curve'); d.line(C,fill=col,width=LWI*SS,joint='curve')
        for q in (C[0],C[-1]): d.ellipse([q[0]-LW*SS/2,q[1]-LW*SS/2,q[0]+LW*SS/2,q[1]+LW*SS/2],fill=K)
        fx,fy=C[-1]; d.ellipse([fx-14*SS,fy-12*SS,fx+50*SS,fy+12*SS] if ft[1]>0.2 else [fx-30*SS,fy-12*SS,fx+30*SS,fy+12*SS],fill=K)
    im.resize((W,H),Image.LANCZOS).save(f"{OUT}/legs/legs_{p['f']:03d}.png")
json.dump(plan,open(OUT+'/plan.json','w'),indent=0); print('frames',len(plan))
