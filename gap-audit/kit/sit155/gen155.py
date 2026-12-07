# G155 leg drawings per frame (system python3, PIL). Keys in head widths (HW=0.43 m), hip z 1.45 = standing (sit71 convention).
# Clip 'sit': Rick #02 48.20-50.30 (stand on "he's", seat lands on 'open'); clip 'fall': Rick #24 34.50-35.70 (profile seat, rigid tip).
import json, os, sys
from PIL import Image, ImageDraw
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2; K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
STAND=dict(hip=1.45,L=([-0.12,0.72],[-0.20,0]),R=([0.12,0.72],[0.20,0]))
SEAT =dict(hip=0.80,L=([-0.26,0.76],[-0.22,0]),R=([0.26,0.76],[0.22,0]))     # front seat: thighs foreshortened toward the lens, shins hang
def K_(hip,kx,kz,fx=0.20): return dict(hip=hip,L=([-kx,kz],[-fx,0]),R=([kx,kz],[fx,0]))
# R2 stand-up: rise starts ON "he's" (f4), torso and legs straighten together, standing at +4 f (f8); legs ~1 f behind (knees stay wide/low a frame)
# R1 sit-down (calm 5 f): f43 standing | f44 torso 1/3 down, legs straight | f45 2/3, legs straight | f46 seated torso, legs half folded | f47-48 seated, legs forward; lands f48 = 'open'
SIT={0:SEAT,4:K_(0.98,0.25,0.76,0.22),5:K_(1.20,0.21,0.74,0.21),6:K_(1.36,0.16,0.73),7:K_(1.43,0.13,0.72),8:STAND,
     44:K_(1.25,0.12,0.66),45:K_(1.04,0.13,0.56),46:K_(0.80,0.20,0.66,0.21),47:SEAT}
# profile seat (facing screen right): thigh forward along the seat, shin down to the floor (near leg + far leg 0.05 behind)
PROF=dict(hip=0.80,prof=1,hjz=-0.22,L=([0.60,0.60],[0.64,0]),R=([0.66,0.60],[0.72,0]))   # thighs leave the capsule BOTTOM (0.27 HW under the hip row), Rick #24
FALL={0:PROF}
def plan(keys,n):
    ks=sorted(keys); return [keys[max(k for k in ks if k<=f)] for f in range(n)]
def cr(P,n=24):
    Q=[P[0]]+P+[P[-1]]; out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(n):
            t=j/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t2+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t3) for c in (0,1)))
    out.append(P[-1]); return out
def draw(p,fn):
    im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im); hz=p['hip']; prof=p.get('prof',0)
    def px(pt): return ((400+pt[0]*ROWS)*SS,(HIPROW+(hz-pt[1])*ROWS)*SS)
    for s in (('R','L') if prof else ('L','R')):   # profile: far leg (R key = drawn first, darker) behind the near leg
        sgn=-1 if s=='L' else 1; hipj=[(0.0 if prof else sgn*0.07),hz+p.get('hjz',0.02)]; kn,ft=p[s]
        C=cr([px(hipj),px(kn),px(ft)]); far=(s=='R') if prof else (s=='L')
        col=tuple(int(c*0.85) for c in LEGC[:3])+(255,) if far else LEGC
        d.line(C,fill=K,width=LW*SS,joint='curve'); d.line(C,fill=col,width=LWI*SS,joint='curve')
        for q in (C[0],C[-1]): d.ellipse([q[0]-LW*SS/2,q[1]-LW*SS/2,q[0]+LW*SS/2,q[1]+LW*SS/2],fill=K)
        fx,fy=C[-1]
        if prof: d.ellipse([fx-14*SS,fy-12*SS,fx+50*SS,fy+12*SS],fill=K)
        else: d.ellipse([fx-30*SS,fy-12*SS,fx+30*SS,fy+12*SS] if True else None,fill=K)
    im.resize((W,H),Image.LANCZOS).save(fn)
for name,keys,n in (('sit',SIT,63),('fall',FALL,36)):
    P=plan(keys,n); os.makedirs(f'{OUT}/{name}',exist_ok=True); uniq={}
    for f,p in enumerate(P):
        k=json.dumps(p,sort_keys=True)
        if k not in uniq: uniq[k]=len(uniq); draw(p,f'{OUT}/{name}/legs_{uniq[k]:03d}.png')
        P[f]=dict(p,card=uniq[k])
    json.dump(P,open(f'{OUT}/{name}/plan.json','w'),indent=0); print(name,n,'frames',len(uniq),'drawings')
