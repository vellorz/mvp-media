# Rick walk as an adjustable move (G66). usage: gen_walk.py STYLE [N]
# Traced from Rick #07 24.0 s (side brisk walk, 30 fps): 11 f per step, the swing foot kicks HIGH behind (~0.6 leg)
# just after lift-off, passes with the knee up, reaches forward HIGH (~0.4 leg, toe up) and lands; head/hip are
# HIGHEST at the stride (contact) and LOWEST at passing; torso leans ~10 deg; walk on ones.
import json, math, os, sys
from PIL import Image, ImageDraw
HIP0=1.45; ROWS=400.0; HIPROW=425; W,H=800,1050; SS=2
K=(50,28,42,255); LEGC=(78,68,80,255); LW=26; LWI=13
STYLES={
 # P frames/step, S stride HW, kick/reach/knee lift as fraction of leg, A bob HW (high at contact), lean deg, arm swing HW
 'brisk': dict(P=10.7, S=1.25, kick=0.60, reach=0.40, passz=0.32, A=0.09, lean=15, arm=0.16, top='qR', hsq=0.075, htilt=5.0, hlag=0.03, tbody=4.0, hem=0.08, armbent=1, armrick=1, farR=1, feat=1.0),   # head: Rick #07 21.4 s fold (G67)
 'walk':  dict(P=13, S=1.00, kick=0.40, reach=0.25, passz=0.22, A=0.11, lean=5,  arm=0.22, top='qR'),   # inferred between brisk and stroll
 # traced (low confidence, legs dark) from Rick #19 10.6 s policeman: quick SHORT steps ~5-6 f, feet low, head bob ~0.06 HW, upright, arms hang
 'stroll':dict(P=6, S=0.45, kick=0.14, reach=0.07, passz=0.10, A=0.05, lean=0,  arm=0.05, top='qR'),
 'stroll_behind':dict(P=6, S=0.45, kick=0.14, reach=0.07, passz=0.10, A=0.05, lean=0, arm=0.0, top='qR', hands='behind'),   # inferred variant
}
def lerp(a,b,t): return a+(b-a)*t
def ease(t): return t*t*(3-2*t)
def spline(keys,t):   # keys [(t,(x,z)),...] piecewise smoothstep
    for (t0,a),(t1,b) in zip(keys,keys[1:]):
        if t0<=t<=t1:
            u=ease((t-t0)/(t1-t0)) if t1>t0 else 0; return (lerp(a[0],b[0],u),lerp(a[1],b[1],u))
    return keys[-1][1]
def plan_walk(st,N):
    P,S=st['P'],st['S']; Lg=HIP0; v=S/P; out=[]
    for f in range(N):
        u=(f/P)%1.0; step=int(f/P)
        hipz=HIP0-st['A']*(0.5-0.5*math.cos(2*math.pi*u))
        legs={}
        for s in ('L','R'):
            q=((f/P)+(0 if s=='R' else 1))%2.0        # R lands at f=0, L at f=P
            if q<1: fx=lerp(S/2,-S/2,q); fz=0.0; toe=0.0   # stance: planted in world, slides back in local space
            else:
                t=q-1
                fx,fz=spline([(0,(-S/2,0)),(0.22,(-S*0.62,st['kick']*Lg)),(0.45,(-S*0.30,st['kick']*Lg*0.85)),
                              (0.62,(S*0.05,st['passz']*Lg)),(0.82,(S*0.48,st['reach']*Lg)),(0.94,(S*0.52,0.10*st['reach']*Lg)),(1.0,(S/2,0))],t)
                toe=spline([(0,(0,0)),(0.22,(-70,0)),(0.5,(-30,0)),(0.7,(10,0)),(0.85,(28,0)),(1.0,(0,0))],t)[0]
            legs[s]=(fx,fz,toe)
        sw=math.cos(math.pi*(f/P))   # arm swing peaks at contact: the arm opposite the landing leg is forward (contralateral)
        if st.get('hands')=='behind': aL=[-0.32,-0.62]; aR=[-0.30,-0.60]
        elif st.get('armrick'):   # G70 Rick #07 traced arm cycle: near arm drawn over the coat, far arm hidden behind the body; hands dwell at the ends
            s2=math.cos(math.pi*(f/P)-0.37*math.pi); e=math.copysign(abs(s2)**0.6,s2)
            aL=[0.18+0.36*e,-0.44-0.04*(1-e)/2]; aR=[0.18-0.36*e,-0.44-0.04*(1+e)/2]
        elif st.get('armbent'):   # G68 Rick #07: elbows bent, hands at belt height, short fore-aft swing that trails the step ~0.1
            sw2=math.cos(math.pi*(f/P)-0.2*math.pi); A_=st['arm']
            aL=[0.10+A_*sw2,-0.56+0.04*abs(sw2)]; aR=[0.10-A_*sw2,-0.56+0.04*abs(sw2)]
        else: aL=[st['arm']*sw,-0.80+0.06*abs(sw)]; aR=[-st['arm']*sw,-0.80+0.06*abs(sw)]
        hL=hR=[0,0]
        # G67 head physics (Rick #07 fold, period-normalised): squash in phase with the drop (leads the bottom by 0.04),
        # stretch at the top, forward tilt lagging the drop by 0.12 of a step, a little extra drop (neck give) lagging 0.1
        sq=-math.cos(2*math.pi*(u-0.05)); tl=-math.cos(2*math.pi*(u-0.18)); dl=-math.cos(2*math.pi*(u-0.10))
        hq=st.get('hsq',0.0); head=dict(feat=st.get('feat',0.0)*(-math.cos(2*math.pi*(u-0.04))), sx=1+0.92*hq*sq, sy=1-hq*sq, tilt=st.get('htilt',0.0)*tl, dz=-st.get('hlag',0.0)*dl)
        # G68 body: torso pitch ±tb deg (back at the top, forward at the low, 1 f ahead of the head), hem/coat sway
        # (Rick #07 coat panel: ±5 deg / 0.16 HW behind, furthest back ~0-1 f after the head's low)
        tb=st.get('tbody',0.0)*(-math.cos(2*math.pi*(u-0.08))); hem=st.get('hem',0.0)*(-math.cos(2*math.pi*(u-0.55)))
        out.append(dict(f=f,root=[v*f*0.43,0.0],hip=[0.0,hipz],lean=st['lean']+tb,top=st['top'],legs=legs,hL=hL,hR=hR,aL=aL,aR=aR,head=head,body=dict(hem=hem),elb=-1 if st.get('armbent') else 0,far=('R' if st.get('farR') else ''),face='neutral',ball='none'))
    return out
def knee(h,ft,Lt):   # noodle knee: bends FORWARD (+x) when the hip-foot distance is shorter than the leg
    dx,dz=ft[0]-h[0],ft[1]-h[1]; d=math.hypot(dx,dz); mx,mz=(h[0]+ft[0])/2,(h[1]+ft[1])/2
    if d>=Lt*0.98: return (mx,mz)
    b=math.sqrt(max(0,(Lt/2)**2-(d/2)**2)); nx,nz=dz/d,-dx/d   # perpendicular; choose the forward one
    if nx<0: nx,nz=-nx,-nz
    return (mx+nx*b,mz+nz*b)
def cr(P,n=24):
    Q=[P[0]]+P+[P[-1]]; out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for j in range(n):
            t=j/n; t2,t3=t*t,t*t*t
            out.append(tuple(0.5*((2*p1[c])+(-p0[c]+p2[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t2+(-p0[c]+3*p1[c]-3*p2[c]+p3[c])*t3) for c in (0,1)))
    out.append(P[-1]); return out
def draw(plan,OUT):
    os.makedirs(OUT+'/legs',exist_ok=True)
    for p in plan:
        im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im); hx,hz=p['hip']
        def px(pt): return ((400+(pt[0]-hx)*ROWS)*SS,(HIPROW+(hz-pt[1])*ROWS)*SS)
        for s in ('L','R'):   # far leg first
            fx,fz,toe=p['legs'][s]; hipj=(hx+(-0.04 if s=='L' else 0.04),hz+0.02); kn=knee(hipj,(fx,fz),HIP0*0.97)
            C=cr([px(hipj),px(kn),px((fx,fz))])
            col=LEGC if s=='R' else tuple(int(c*0.8) for c in LEGC[:3])+(255,)
            d.line(C,fill=K,width=LW*SS,joint='curve'); d.line(C,fill=col,width=LWI*SS,joint='curve')
            d.ellipse([C[0][0]-LW*SS/2,C[0][1]-LW*SS/2,C[0][0]+LW*SS/2,C[0][1]+LW*SS/2],fill=K)
            # mitten foot: heel at the ankle, toes forward; rotates with the swing (kick = sole up behind, reach = toe up)
            ax,ay=C[-1]; ang=math.radians(toe); a_,b_=30*SS,11*SS; cx,cy=ax+16*SS*math.cos(ang),ay-16*SS*math.sin(ang)
            poly=[(cx+a_*math.cos(w)*math.cos(ang)-b_*math.sin(w)*math.sin(ang),cy-(a_*math.cos(w)*math.sin(ang)+b_*math.sin(w)*math.cos(ang))) for w in [i*2*math.pi/40 for i in range(40)]]
            d.polygon(poly,fill=K)
        im.resize((W,H),Image.LANCZOS).save(f"{OUT}/legs/legs_{p['f']:03d}.png")
    json.dump(plan,open(OUT+'/plan.json','w'),indent=0)
if __name__=='__main__':
    sty=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 48
    OUT=f'/root/g61/seq/outw_{sty}'; pl=plan_walk(STYLES[sty],N); draw(pl,OUT); print(sty,len(pl),'speed HW/s',round(STYLES[sty]['S']/STYLES[sty]['P']*30,2))
