# G71 flop onto a couch, keys traced by eye from Rick #13 56.45 s at 30 fps (research probe, not a video render)
import json, math, os, sys
from PIL import Image, ImageDraw
OUT=os.environ.get('PD','/root/g61/seq/outf'); os.makedirs(OUT+'/legs',exist_ok=True)
ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2; K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
SIGN=float(os.environ.get('LSIGN','1'))
def lerp(a,b,t): return a+(b-a)*t
def lv(a,b,t): return [lerp(x,y,t) for x,y in zip(a,b)]
# key: f -> hip[x,z] (HW), lean deg (+ = falls back to screen left), knee/foot per leg (x,z HW, root frame), hands, face
ST=dict(hip=[0,1.45],lean=0,L=([-0.12,0.72],[-0.20,0]),R=([0.12,0.72],[0.20,0]),hL=[-0.34,1.0],hR=[0.34,1.0])
KEYS={0:dict(ST,face='happy'),2:dict(ST,face='happy'),3:dict(ST,lean=3,face='neutral'),
 4:dict(hip=[-0.02,1.30],lean=15,L=([0.08,0.72],[0.20,0.02]),R=([0.25,0.74],[0.38,0.04]),hL=[-0.50,1.05],hR=[0.30,1.0],face='neutral'),
 5:dict(hip=[-0.05,1.06],lean=30,L=([0.36,0.86],[0.66,0.42]),R=([0.46,0.92],[0.80,0.52]),hL=[-0.70,1.0],hR=[0.22,0.98],face='smug'),
 6:dict(hip=[-0.06,0.95],lean=38,L=([0.48,0.92],[0.92,0.70]),R=([0.56,0.98],[1.02,0.80]),hL=[-0.78,0.95],hR=[0.22,0.92],face='smug'),
 7:dict(hip=[-0.06,0.98],lean=33,L=([0.48,0.94],[0.90,0.74]),R=([0.56,1.00],[1.00,0.84]),hL=[-0.76,0.97],hR=[0.22,0.95],face='smug'),
 8:dict(hip=[-0.06,0.96],lean=35,L=([0.48,0.93],[0.91,0.72]),R=([0.56,0.99],[1.01,0.82]),hL=[-0.77,0.96],hR=[0.22,0.93],face='smug'),
 23:dict(hip=[-0.06,0.96],lean=35,L=([0.48,0.93],[0.91,0.72]),R=([0.56,0.99],[1.01,0.82]),hL=[-0.77,0.96],hR=[0.22,0.93],face='smug')}
N=24; KEYS={(k+1 if 3<=k<23 else k):v for k,v in KEYS.items()}; ks=sorted(KEYS); plan=[]   # v2: Rick's drop starts 1 f later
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
