# per-frame plan + leg textures for the Rick #25 pick-up rebuild (G61 round 2)
import json, math, os, sys
sys.path.insert(0,'/root/g61/seq'); from pick_keys import KEYS, WALK_FACES
from PIL import Image, ImageDraw
OUT='/root/g61/seq/out'; os.makedirs(OUT+'/legs',exist_ok=True)
HIP0=1.45; ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2
K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
def lerp(a,b,t): return a+(b-a)*t
def lv(a,b,t): return [lerp(x,y,t) for x,y in zip(a,b)]
def ease(t): return t*t*(3-2*t)
N=73; plan=[]
# ---- walk-in f0..29 ----
k30=KEYS[30]; PER=7.0
HOLD=6   # Rick holds the startled pose ~6 f before the creep starts
for f in range(0,30):
    fw=max(0.0,(f-HOLD)*30.0/(30-HOLD)); ph=(fw+3)/PER if f>=HOLD else 0.0; step=int(ph); t=ph-step; swing='R' if step%2==0 else 'L'
    bob=0.07*(1-math.sin(math.pi*t)) if f>=HOLD else 0.0          # low at contact, high at passing
    hipx=0.04*(1 if swing=='L' else -1)*math.sin(math.pi*t)   # weight over the stance leg
    hip=[hipx, HIP0-bob]
    legs={}
    for s in ('L','R'):
        sgn=-1 if s=='L' else 1
        x0=sgn*0.13; D=0.15   # feet planted in world: the root drifts right ~0.3 HW per step, so the stance foot slides back in local space
        if f<HOLD: fx=sgn*0.22; fz=0.0; kx=sgn*0.16; kz=0.70
        elif s==swing:   # swing leg: long reaching step, foot skims the ground, knee bows out
            fx=x0+lerp(-D,D,ease(t)); fz=0.12*math.sin(math.pi*t)
            kx=lerp(hip[0]+sgn*0.08,fx,0.5)+sgn*0.10*math.sin(math.pi*t); kz=lerp(hip[1],fz,0.5)+0.08*math.sin(math.pi*t)
        else:
            fx=x0+lerp(D,-D,t); fz=0.0
            kx=lerp(hip[0]+sgn*0.08,fx,0.5)+sgn*0.07; kz=lerp(hip[1],0,0.5)
        legs[s]=([kx,kz],[fx,fz])
    if f<8: hL=[hip[0]-0.30,hip[1]-0.05]; hR=[hip[0]+0.33,hip[1]+0.95]
    elif f<13: tt=ease((f-8)/5); hL=lv([hip[0]-0.30,hip[1]-0.05],[hip[0]-0.22,hip[1]+0.42],tt); hR=lv([hip[0]+0.33,hip[1]+0.95],[hip[0]+0.22,hip[1]+0.42],tt)
    else: hL=[hip[0]-0.22,hip[1]+0.42+0.02*math.sin(f)]; hR=[hip[0]+0.22,hip[1]+0.44]
    face=[v for k,v in sorted(WALK_FACES.items()) if k<=f][-1]
    u=ease(fw/30.0)*0.85+0.15*fw/30.0; root=[lerp(-0.42,0.0,u), lerp(0.60,0.0,u)]
    plan.append(dict(f=f,root=root,hip=hip,lean=0,top='F',L=legs['L'],R=legs['R'],hL=hL,hR=hR,face=face,ball='ground'))
# blend the last walk frames into the traced f30 key
for f in range(26,30):
    t=(f-25)/5.0; p=plan[f]
    p['hip']=lv(p['hip'],k30['hip'],t)
    for s in 'LR': p[s]=(lv(p[s][0],k30[s][0],t),lv(p[s][1],k30[s][1],t))
# ---- traced part f30..72 ----
ks=sorted(KEYS)
for f in range(30,N):
    a=max(k for k in ks if k<=f); b=min([k for k in ks if k>=f] or [a]); A,B=KEYS[a],KEYS[b]; t=0 if a==b else (f-a)/(b-a)
    p=dict(f=f,root=[0.0,0.0],hip=lv(A['hip'],B['hip'],t),lean=lerp(A['lean'],B['lean'],t),top=A['top'],
           L=(lv(A['L'][0],B['L'][0],t),lv(A['L'][1],B['L'][1],t)),R=(lv(A['R'][0],B['R'][0],t),lv(A['R'][1],B['R'][1],t)),
           hL=lv(A['hL'],B['hL'],t),hR=lv(A['hR'],B['hR'],t),face=A['face'],ball=A.get('ball','ground'))
    plan.append(p)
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
