# G160 SNEAK v2 plan (pure python, shared by gen160.py and t160sneak.py): Rick #25 25.80 'One guy creeps over, picks'.
# The creep comes TOWARD the lens on a diagonal (screen left -> centre-right, figure grows ~1.4x), bent knees, hands at the belly,
# freeze f0-f11 + sweat drop f3, creep ON 'creeps' (f12), head glides (no bob), steps quicken 7 -> 6 -> 5 f, travel stops f30,
# reach-bend forward + right f31-f35, contact ON 'picks' (f36).
# Every frame's legs drawing is computed here: planted feet are fixed in WORLD and projected through the camera onto the
# character card plane, so they never slide; the swing foot arcs 7 cm high.
import math
N=42; CREEPS=12; STOP=30; PICKS=36
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def lerp(a,b,u): return tuple(a[i]+(b[i]-a[i])*u for i in range(len(a)))
# ---- camera: slow eased push-in + pan after him over the whole shot ----
# Rick #25: camera near belly height, ~8 deg down (horizon ~0.42 H), figure 0.2 W head at f0 -> ~0.28 W at f30
C0=(0.00,-1.60,0.74); T0=(-0.16,0.60,0.42)
C1=(0.06,-1.45,0.72); T1=(0.10,0.60,0.40)
def camT(f): u=ease(f/(N-1)); return lerp(C0,C1,u),lerp(T0,T1,u)
# ---- root path: glide that speeds up (Rick head 4-6 -> 8-9 -> 10-13 px/f) ----
R0=(-0.50,0.30); DIRV=(0.85,-0.60); _l=math.hypot(*DIRV); DIR=(DIRV[0]/_l,DIRV[1]/_l)
V0,V1=0.016,0.046
def _speed(f): return V0+(V1-V0)*(f-CREEPS)/(STOP-1-CREEPS)
# BODY = where the feet are planted around; ROOT (the card plane) sits AHEAD by FWD along the travel so no foot is ever in front
# of the card plane (a foot drawn below the floor line on the card would be hidden by the ground)
FWD=0.10
BODY={}; ROOT={}
_p=R0
for f in range(N):
    BODY[f]=_p
    _C=lerp(C0,C1,ease(f/(N-1))); _n=(_C[0]-_p[0],_C[1]-_p[1]); _nl=math.hypot(*_n)
    ROOT[f]=(_p[0]+_n[0]/_nl*FWD,_p[1]+_n[1]/_nl*FWD)      # straight toward the lens: no sideways shift of the card
    if CREEPS<=f<STOP: v=_speed(f); _p=(_p[0]+DIR[0]*v,_p[1]+DIR[1]*v)
# ---- body: card drop (bent knees), lean in the card plane (+ = toward screen right), pitch toward the lens ----
def drop(f):
    if f<11: return 0.0
    if f==11: return 0.035
    if f<=STOP: return 0.07
    if f<PICKS: return 0.07+0.09*ease((f-STOP)/(PICKS-1-STOP))
    return 0.16
def lean(f):
    if f<11: return 0.0
    if f==11: return 3.0
    if f<=STOP: return 6.0
    if f<PICKS: return 6.0+22.0*ease((f-STOP)/(PICKS-1-STOP))
    return 28.0
def pitch(f):
    if f<=STOP: return 0.0
    if f<PICKS: return 34.0*ease((f-STOP)/(PICKS-1-STOP))
    return 34.0
# ---- camera geometry ----
def sub(a,b): return tuple(a[i]-b[i] for i in range(3))
def dot(a,b): return sum(a[i]*b[i] for i in range(3))
def card_axes(f):
    C,_=camT(f); R=ROOT[f]; n=(C[0]-R[0],C[1]-R[1]); l=math.hypot(*n); n=(n[0]/l,n[1]/l)
    return (n[0],n[1],0.0),(-n[1],n[0],0.0)     # normal (toward camera), x axis (screen right)
def project(f,P):
    """world point P -> card-local (u right, z up) in metres on the card plane through the root (card not dropped)"""
    C,_=camT(f); R=ROOT[f]; n,x=card_axes(f); R3=(R[0],R[1],0.0)
    d=sub(P,C); t=dot(n,sub(R3,C))/dot(n,d); Q=tuple(C[i]+t*d[i] for i in range(3))
    return dot(sub(Q,R3),x), Q[2]
# ---- feet (world, planted) ----
STANCE=0.065
def lat(f): return card_axes(f)[1]
def add2(p,v,s): return (p[0]+v[0]*s,p[1]+v[1]*s)
def hv(a,b): return 0.5*math.hypot(b[0]-a[0],b[1]-a[1])
FEET0={-1:add2(BODY[0],lat(0),-STANCE),1:add2(BODY[0],lat(0),STANCE)}
# steps quicken: 7, 6, 5 f (Rick: creep steps 6-10 f; travel speeds up over the phrase)
# sidling diagonal (Rick: 'long sideways steps'): the lead (right) foot steps OUT wide toward the travel, the trail foot closes in
# G164: Rick #25 f24-41 keeps the bent legs close together (feet about hip width, never splayed). G160 stepped the lead foot
# 0.16 m out to the side and brought the trail foot up 0.12 m wide for the squat, so at f28-35 the feet were 0.21-0.31 m apart
# (card px 251-311 vs 565) under hips 0.12 m apart. Now each step lands a little AHEAD on the path (the card keeps gliding, so a
# foot planted at the current body falls behind), the lead foot only 0.08 m out and the trail foot 0.04 m in; steps 7, 6, 3, 4 f
# (the last shuffle closes the feet under the hips for the squat: 0.08 m apart from f32).
LEAD_OUT,TRAIL_IN=0.08,-0.04
STEPS=[(1,12,19,add2(BODY[23],lat(23),LEAD_OUT)),
       (-1,19,25,add2(BODY[25],lat(25),TRAIL_IN)),
       (1,25,28,add2(BODY[28],lat(28),LEAD_OUT)),
       (-1,28,32,add2(BODY[29],lat(29),TRAIL_IN))]      # trail foot closes in under the hip for the squat (bend f31-f35)
LIFT=0.07
def feet(f):
    """{side: (x, y, z)} world foot-bottom points at frame f, plus a flag for the swinging foot"""
    pos={s:(FEET0[s][0],FEET0[s][1],0.0) for s in (-1,1)}; sw=None
    for s,a,b,tgt in STEPS:
        if f>=b: pos[s]=(tgt[0],tgt[1],0.0)
        elif f>a:
            u=(f-a)/(b-a); st=pos[s]; e=ease(u)
            pos[s]=(st[0]+(tgt[0]-st[0])*e,st[1]+(tgt[1]-st[1])*e,LIFT*math.sin(math.pi*u)); sw=s
    return pos,sw
# ---- card pixels (legs texture 800 x 1050: 1 mm per column, 1.075 mm per row, foot bottom row 1026 = floor) ----
def to_px(u,z): return 400+u*1000.0, 1026-(z-0.001)/0.001075
HIP_ROW=425; HIP_DX=60; LEG_L=0.655
def legs_spec(f):
    """per side: hip px, foot px (bottom centre), lifted flag, foot z (m) — in the card's own drawing space (drop removed)"""
    pos,sw=feet(f); out={}
    for s in (-1,1):
        u,z=project(f,pos[s]); z+=drop(f)   # the card is lowered by drop: a world point sits higher on it
        out[s]=dict(hip=(400+s*HIP_DX,HIP_ROW),foot=to_px(u,z),lift=(s==sw and pos[s][2]>0.01))
    return out
def key(f):
    """drawing id: identical drawings share a card"""
    sp=legs_spec(f); return 'X'+'_'.join(f"{int(round(sp[s]['foot'][0]))}.{int(round(sp[s]['foot'][1]))}.{int(sp[s]['lift'])}" for s in (-1,1))
