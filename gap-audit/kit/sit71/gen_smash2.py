# G64 test: Rick #23 'smashes a chunk of wall' built from the GRAMMAR only (mode M2), not traced
import json, math, os
from PIL import Image, ImageDraw
OUT='/root/g61/seq/outs2'; os.makedirs(OUT+'/legs',exist_ok=True)
HIP0=1.45; ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2
K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
def lerp(a,b,t): return a+(b-a)*t
def lv(a,b,t): return [lerp(x,y,t) for x,y in zip(a,b)]
def ease(t): return t*t*(3-2*t)
W0=30   # verb onset frame
# grammar M2: still hold -> wind-up starts ~0.1 s before the word -> peak +0.2 -> contact at +0.25 (median) -> overshoot held 0.4 s -> 0.3 s recover -> hold
# v2 (G71): keys traced from Rick #23 25.7 s, contact still f38 (Rick f21). Raise 5 f eased to OVERHEAD (tool head above the hat),
# moving wind-up hold 7 f (handle wobbles -8/-16 deg, manic grin), 1 swing frame, contact diagonal down to the wall, lean 18, hold, deadpan.
KEYS={ 0:dict(G=[0.30,1.30],ang=8,  lean=0, dip=0.0, face='skeptical@R1'),
      25:dict(G=[0.30,1.30],ang=8,  lean=0, dip=0.0, face='determined@R1'),
      30:dict(G=[0.55,2.45],ang=-6,lean=-4,dip=0.0, face='manic_grin@R1'),
      32:dict(G=[0.56,2.47],ang=-10,lean=-4,dip=0.0, face='manic_grin@R1'),
      34:dict(G=[0.55,2.45],ang=-3, lean=-4,dip=0.0, face='manic_grin@R1'),
      36:dict(G=[0.56,2.47],ang=-9,lean=-5,dip=0.0, face='manic_grin@R1'),
      37:dict(G=[0.62,2.10],ang=60, lean=6, dip=0.03,face='manic_grin@R1'),
      38:dict(G=[0.48,1.78],ang=48,lean=18,dip=0.08,face='cheesy_grin@R1',hit=1),
      41:dict(G=[0.49,1.76],ang=52,lean=19,dip=0.09,face='cheesy_grin@R1'),
      44:dict(G=[0.48,1.78],ang=50,lean=17,dip=0.08,face='cheesy_grin@R1'),
      52:dict(G=[0.48,1.78],ang=50,lean=16,dip=0.08,face='deadpan@R1'),
      72:dict(G=[0.48,1.78],ang=50,lean=16,dip=0.08,face='deadpan@R1')}
N=73; plan=[]; ks=sorted(KEYS)
for f in range(N):
    a=max(k for k in ks if k<=f); b=min([k for k in ks if k>=f] or [a]); A,B=KEYS[a],KEYS[b]
    t=0 if a==b else (f-a)/(b-a); t=(ease(t) if (a==25) else 0.0)
    G=lv(A['G'],B['G'],t); ang=lerp(A['ang'],B['ang'],t); dip=lerp(A['dip'],B['dip'],t)
    hip=[0.0,HIP0-dip*1.0]
    legs={'L':([-0.13,0.72-dip*0.5],[-0.20,0.0]),'R':([0.17,0.72-dip*0.5],[0.26,0.0])}
    ar=math.radians(ang); u=[math.sin(ar),math.cos(ar)]
    hR=G; hL=[G[0]+0.55*u[0],G[1]+0.55*u[1]]   # lower hand at the grip, upper hand 0.24 m up the handle (HW units)
    plan.append(dict(f=f,root=[0,0],hip=hip,lean=lerp(A['lean'],B['lean'],t),top='qR',L=legs['L'],R=legs['R'],hL=hL,hR=hR,face=A['face'],ball='none',G=G,gy=(0.04 if 28<=f<=36 else -0.05),ang=ang,hit=1 if (38<=f<=46) else 0))
# ---- leg textures ----
def cr(P,n=24):   # Catmull-Rom through hip, knee, foot (end points duplicated)
    Q=[P[0]]+P+[P[-1]]; out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(n):
            t=j/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t2+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t3) for c in (0,1)))
    out.append(P[-1]); return out
for p in plan:
    im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    hx,hz=p['hip']
    def px(pt): return ((400+(pt[0]-hx)*ROWS)*SS, (HIPROW+(hz-pt[1])*ROWS)*SS)
    order=['L','R'] if p['top']=='F' else ['L','R']   # far leg (screen left when facing right) first
    for s in order:
        sgn=-1 if s=='L' else 1
        hipj=[hx+sgn*0.07, hz+0.02]; kn,ft=p[s]
        pts=[px(hipj),px(kn),px(ft)]; C=cr(pts)
        col=LEGC if (s=='R' or p['top']=='F') else tuple(int(c*0.8) for c in LEGC[:3])+(255,)
        d.line(C,fill=K,width=LW*SS,joint='curve'); d.line(C,fill=col,width=LWI*SS,joint='curve')
        for q in (C[0],C[-1]): d.ellipse([q[0]-LW*SS/2,q[1]-LW*SS/2,q[0]+LW*SS/2,q[1]+LW*SS/2],fill=K)
        fx,fy=C[-1]
        if p['top']=='F': box=[fx-30*SS,fy-12*SS,fx+30*SS,fy+12*SS]
        elif ft[0] < kn[0]-0.12 and kn[1] < 0.12:   # kneeling leg: knee on the floor, shin runs back, foot lies toes-back (sole up)
            box=[fx-44*SS,fy-10*SS,fx+12*SS,fy+10*SS]
        else: box=[fx-14*SS,fy-12*SS,fx+50*SS,fy+12*SS]   # 3/4 right: toes point right, the shin meets the heel (ankle bend reads)
        if p['top']!='F' and ft[0] < kn[0]-0.05 and kn[1] >= 0.12:   # tip-toe: shin slopes back, heel lifts, toes stay on the floor (Rick's ankle bend)
            ang=math.radians(-35); cx,cy=fx+14*SS,fy-8*SS; a_,b_=30*SS,11*SS
            poly=[(cx+a_*math.cos(u)*math.cos(ang)-b_*math.sin(u)*math.sin(ang), cy-(a_*math.cos(u)*math.sin(ang)+b_*math.sin(u)*math.cos(ang))) for u in [i*2*math.pi/40 for i in range(40)]]
            d.polygon(poly,fill=K)
        else: d.ellipse(box,fill=K)
    im.resize((W,H),Image.LANCZOS).save(f"{OUT}/legs/legs_{p['f']:03d}.png")
json.dump(plan,open(OUT+'/plan.json','w'),indent=0)
print('frames',len(plan))
