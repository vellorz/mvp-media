# Parametric pick-up (owner 06:52Z): retarget the traced Rick #25 pick-up to any prop size/shape/weight.
# usage: python3 gen_param.py name shape w h grip weight   (HW units; shape sphere|box|cyl; grip top|sides|one; weight light|heavy)
import json, sys, copy, os
name,shape,w,h,grip,weight=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6]
P=json.load(open('/root/g61/seq/out/plan.json'))   # traced r10 plan (ball w=h=0.37)
OUT=f'/root/g61/seq/outp_{name}'; os.makedirs(OUT,exist_ok=True)
def lerp(a,b,t): return a+(b-a)*t
cx=0.574+w/2                                    # keep the near edge where Rick's ball edge was
if grip=='top':   G=[[cx-min(0.08,w/3),h+0.01],[cx+min(0.08,w/3),h+0.01]]
elif grip=='sides': G=[[cx-w/2-0.02,h*0.55],[cx+w/2+0.02,h*0.55]]
else:             G=[None,[cx,h+0.01]]
T0=[[0.66,0.37],[0.82,0.38]]                    # traced hand targets at contact (f38)
gz=(sum(g[1] for g in G if g)/len([g for g in G if g])); dz=gz-0.375
gx=(sum(g[0] for g in G if g)/len([g for g in G if g])); dx=gx-0.74
def k(f):
    if f<=31: return 0.0
    if f<=35: return (f-31)/4.0
    if f<=42: return 1.0
    if f<=47: return (47-f)/5.0
    return 0.0
size=max(w,h)
Q=[]
for p in P:
    p=copy.deepcopy(p); f=p['f']; kk=k(f)
    if kk>0:
        hz0=p['hip'][1]; hz=min(1.45,hz0+dz*kk); r=hz/hz0
        p['hip'][1]=hz
        for s in 'LR': p[s][0][1]=p[s][0][1]*r          # knees ride up with the hip, feet stay planted
        st=max(0.0,min(1.0,(hz-0.9)/0.5))                 # high grips: legs blend back to Rick's standing legs (f30)
        if st>0:
            for s in 'LR':
                for j in (0,1):
                    p[s][j]=[lerp(p[s][j][0],P[30][s][j][0]+p['hip'][0]-P[30]['hip'][0],st),lerp(p[s][j][1],P[30][s][j][1],st)]
            p['top']='qR'
        p['lean']=max(8.0*kk if dz>0.3 else 0.0, p['lean']*min(1.0,(1.45-hz)/(1.45-hz0+1e-6)))
        p['hL'][0]+=dx*kk; p['hR'][0]+=dx*kk; p['hL'][1]+=dz*kk; p['hR'][1]+=dz*kk
    if 36<=f<=42:
        if G[0]: p['hL']=list(G[0])
        p['hR']=list(G[1])
    held=f>=36
    # carry by size (Rick: small at the hip in one hand #06, medium at the belly in both #25, big hugged in front of the chest #19, heavy leans back #15/#16)
    if f>=48:
        u=min(1.0,(f-48)/6.0); src=P[min(f,52)]
        p['hip']=list(src['hip']); p['L']=copy.deepcopy(src['L']); p['R']=copy.deepcopy(src['R']); p['top']='F'
        if size<=0.32:
            tgtR=[src['hip'][0]+0.60,1.22]; tgtL=[src['hip'][0]-0.45,1.40]   # small: one hand at the hip side, arm hanging out (Rick #06 dome held at his side)
        elif size<=0.7:
            tgtL=src['hL']; tgtR=src['hR']
        else:
            zc=1.50; tgtL=[0.30-w/2-0.02,zc]; tgtR=[0.30+w/2+0.02,zc]
        p['hL']=[lerp(P[48]['hL'][0],tgtL[0],u),lerp(P[48]['hL'][1],tgtL[1],u)]
        p['hR']=[lerp(P[48]['hR'][0],tgtR[0],u),lerp(P[48]['hR'][1],tgtR[1],u)]
        p['lean']=(-12.0 if weight=='heavy' else (-6.0 if size>0.7 else 0.0))*u
        p['face']=('squeeze' if weight=='heavy' else src['face']) if f<54 else ('squeeze' if weight=='heavy' else 'skeptical')
    # prop centre (root-local HW) while held
    if held:
        if size>0.7 and f>=48: pc=[(p['hL'][0]+p['hR'][0])/2,(p['hL'][1]+p['hR'][1])/2]; yo=-0.14
        elif grip=='sides': pc=[(p['hL'][0]+p['hR'][0])/2,(p['hL'][1]+p['hR'][1])/2-h*0.05]; yo=-0.02
        elif grip=='one' or size<=0.32: pc=[p['hR'][0],p['hR'][1]-h/2]; yo=-0.02
        else: pc=[(p['hL'][0]+p['hR'][0])/2,(p['hL'][1]+p['hR'][1])/2-h/2]; yo=-0.02
        pc[1]=max(h/2,pc[1]); p['pc']=pc; p['yo']=yo; p['ball']='held'
    else: p['ball']='ground'
    Q.append(p)
from PIL import Image, ImageDraw
import math
os.makedirs(OUT+'/legs',exist_ok=True)
HIP0=1.45; ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2
K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
# ---- leg textures ----
def cr(P,n=24):   # Catmull-Rom through hip, knee, foot (end points duplicated)
    Q=[P[0]]+P+[P[-1]]; out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(n):
            t=j/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t2+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t3) for c in (0,1)))
    out.append(P[-1]); return out
for p in Q:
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
json.dump(dict(spec=dict(name=name,shape=shape,w=w,h=h,grip=grip,weight=weight,cx=cx),plan=Q),open(OUT+'/plan.json','w'))
print(name,'grip z',round(gz,2),'dz',round(dz,2),'hip@38',round(Q[38]['hip'][1],2),'lean@38',round(Q[38]['lean'],1))
