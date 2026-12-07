# G159 cards: (1) 9 crank-arm drawings (right arm turning a brace drill, 40 deg/f = 9 f/rev, Rick #22 0.0) + a left 'knob' arm
# crossing the belly; hands159.json = hand px per card. (2) 4 creep leg drawings (sidling tiptoe, bent knees, Rick #25 26.2).
# (3) drilled box face (82 holes), sweat drop (fx116 style).  usage: python3 gen159.py OUTDIR
import sys, math, json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,'/root/mm/gap-audit/kit/fx116')
import cast as CA
from PIL import Image, ImageDraw
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/g159/tex/'
U,F=330,372; Q=0.0005642; ZC=0.011102; PIVZ=0.8996; PIVX=0.125
ZA=0.70; R=0.075; XH=0.33; XK=0.12          # drill axis height, crank radius, grip x, knob x (world, root at 0)
def ik(hx,hz,out=1):
    X,Y=hx,-hz; d=min(math.hypot(X,Y),U+F-2); th=math.atan2(X,Y)
    c=(U*U+d*d-F*F)/(2*U*d); al=math.acos(max(-1,min(1,c))); best=None
    for s in (1,-1):
        a=th+s*al; ex,ey=U*math.sin(a),U*math.cos(a); cc=math.atan2(X-ex,Y-ey)
        score=ey+0.3*ex*out
        if best is None or score>best[0]: best=(score,math.degrees(a),math.degrees(cc))
    return best[1],best[2]
def card(nm,hx,hz,out=1):
    a,cc=ik(hx,hz,out); CA.POSES[nm]=(round(a,1),round(cc,1)); im=CA.pose_arm('teacher',nm)
    im.save(f'{OUT}teacher_arm_pose_{nm}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{OUT}teacher_arm_pose_{nm}_L.png')
    ex=U*math.sin(math.radians(a)); ey=U*math.cos(math.radians(a))
    return (round(ex+F*math.sin(math.radians(cc)),1),round(-(ey+F*math.cos(math.radians(cc))),1))
hands={}
for k in range(9):
    th=math.radians(40*k); hz=(ZA+R*math.cos(th)-PIVZ-ZC)/Q; hx=(XH-PIVX)/Q
    hands[f'crank{k}']=card(f'crank{k}',hx,hz)
hands['reachdn']=card('reachdn',420,-565)
hands['reachmid']=card('reachmid',140,-600)
hands['knob']=card('knob',-(XK+PIVX)/Q,(ZA-PIVZ-ZC)/Q,out=1)
for nm in ('belly','reach'):
    a,cc=CA.POSES[nm]; ex=U*math.sin(math.radians(a)); ey=U*math.cos(math.radians(a)); hands[nm]=(round(ex+F*math.sin(math.radians(cc)),1),round(-(ey+F*math.cos(math.radians(cc))),1))
json.dump(hands,open(OUT+'hands159.json','w'),indent=1); print(hands)
# ---- creep legs (standard leg stroke: cast row-28 LW 14, hips at 400 +-62) ----
c=CA.C['teacher']; kind=c.get('body','tall'); y1=CA._sil(kind)[4]; legc=CA.dk(tuple(c.get('legs',(40,36,40))),0.8)
SS=CA.SS; s_=lambda v:int(v*SS); K=CA.K; LW=14
def legs(spec):
    im=Image.new('RGBA',(800*SS,CA.H1*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    for sx,(knee,foot,lift) in zip((-1,1),spec):
        h0=(400+sx*62,y1-120); cpt=(2*knee[0]-(h0[0]+foot[0])/2,2*knee[1]-(h0[1]+foot[1])/2)
        P=[((1-t)**2*h0[0]+2*(1-t)*t*cpt[0]+t*t*foot[0],(1-t)**2*h0[1]+2*(1-t)*t*cpt[1]+t*t*foot[1]) for t in [i/28 for i in range(29)]]
        P=CA._LP(P); d.line(CA._S(P),fill=K,width=s_(LW),joint='curve'); d.line(CA._S(P),fill=legc,width=s_(LW-10),joint='curve')
        fx,fy=P[-1]
        if lift: d.ellipse([s_(fx-14),s_(fy-12),s_(fx+30),s_(fy+10)],fill=K)      # tiptoe: short, tilted foot
        else: d.ellipse([s_(fx-26+sx*8),s_(fy-10),s_(fx+30+sx*8),s_(fy+12)],fill=K)
    return im.resize((800,CA.H1),Image.LANCZOS)
FY=1040; Y=y1
CREEP={ # travel = screen right (+x). (knee, foot, lifted) for (left leg, right leg); knees bowed OUT (Rick #25 26.4 crouched creep)
 'C1':[((225,Y+240),(250,FY),0),((630,Y+170),(665,FY-26),1)],   # lead (right) leg reaches out on tiptoe
 'C2':[((215,Y+250),(255,FY),0),((645,Y+240),(600,FY),0)],      # wide, both planted, knees bent low
 'C3':[((320,Y+170),(410,FY-26),1),((610,Y+250),(560,FY),0)],    # trail leg lifts and pulls in
 'C4':[((250,Y+235),(335,FY),0),((550,Y+235),(465,FY),0)],      # together, crouched, knees out
 'C5':[((150,Y+170),(255,FY-112),0),((580,Y+150),(490,FY-112),0)],   # deep squat for the pick-up (card drops 0.12 m: feet drawn 112 px higher)
}
for k,v in CREEP.items(): legs(v).save(f'{OUT}teacher_blegsX{k}.png')
print('y1',y1)
# ---- box face with drilled holes, and a sweat drop ----
im=Image.new('RGBA',(512,512),(214,160,70,255)); d=ImageDraw.Draw(im)
for i in range(0,512,48): d.line([(0,i+10),(512,i+4)],fill=(190,135,55,255),width=3)
import random; random.seed(159)
for r_ in range(9):
    for c_ in range(9):
        if (r_*9+c_)<82: x=40+c_*54+random.randint(-4,4); y=40+r_*54+random.randint(-4,4); d.ellipse([x-13,y-13,x+13,y+13],fill=(30,18,10,255))
im.save(OUT+'boxholes.png')
import headfx; headfx.sweat().save(OUT+'fx_sweatblue.png')
