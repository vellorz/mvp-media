# G160 cards. usage: python3 gen160.py OUTDIR
# (1) sneak v2: one front-view creep legs drawing per frame (plan160: planted feet fixed in world, projected onto the card),
#     bent knees bowed a little outward, the swing foot drawn as a short toe-down foot.
# (2) catch v1: 6 IK arm drawings (left arm, screen-left) from the catch point under the falling phone up to the chest,
#     plus a seated legs card (thighs end-on under the hem, short shins) for the split rig.
import sys, os, math, json; sys.path.insert(0,'/root/cc/src'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # G164: plan160 from this kit folder (was /root/g160/kit)
import cast as CA, plan160 as P
from PIL import Image, ImageDraw
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/g160/tex/'
c=CA.C['teacher']; legc=CA.dk(tuple(c.get('legs',(40,36,40))),0.8); K=CA.K; SS=CA.SS; LW=14
S=lambda pts:[(x*SS,y*SS) for x,y in pts]
def bez(a,ctl,b,n=30): return [((1-t)**2*a[0]+2*(1-t)*t*ctl[0]+t*t*b[0],(1-t)**2*a[1]+2*(1-t)*t*ctl[1]+t*t*b[1]) for t in [i/n for i in range(n+1)]]
def m(px): return ((px[0]-400)*0.001,(1026-px[1])*0.001075)          # px -> metres (card space)
def px(mm): return (400+mm[0]*1000,1026-mm[1]/0.001075)
# G164: knees bend toward the travel (screen right, Rick #25 f24-41: both knees point the same way, legs stay parallel and close)
# instead of bowing out to their own sides; bow 0.8 -> 0.5 of the slack (G160 bowed ~0.17 m per knee in the squat).
BOW_DIR=1
def legs_img(spec,bowk=0.5):
    im=Image.new('RGBA',(800*SS,1050*SS),(0,0,0,0)); d=ImageDraw.Draw(im)
    for s in (-1,1):
        sp=spec[s]; h=m(sp['hip']); fb=m(sp['foot']); a=(fb[0],fb[1]+0.014)
        ch=math.hypot(a[0]-h[0],a[1]-h[1]); bow=bowk*math.sqrt(max(0.0,(P.LEG_L/2)**2-(ch/2)**2))
        if sp['lift']: bow*=1.15
        mx,mz=(h[0]+a[0])/2,(h[1]+a[1])/2; tx,tz=(a[0]-h[0])/ch,(a[1]-h[1])/ch; nx,nz=-tz,tx
        if nx*BOW_DIR<0: nx,nz=-nx,-nz                                  # G164: both knees toward the travel side (was outward, nx*s)
        kn=(mx+nx*bow,mz+nz*bow); ctl=(2*kn[0]-mx,2*kn[1]-mz)
        pts=[px(p) for p in bez(h,ctl,a)]
        d.line(S(pts),fill=K,width=LW*SS,joint='curve'); d.line(S(pts),fill=legc,width=(LW-10)*SS,joint='curve')
        fx,fy=sp['foot']
        if sp['lift']: d.ellipse([SS*(fx-17+s*4),SS*(fy-24),SS*(fx+17+s*4),SS*(fy)],fill=K)            # toe-down foot in the air
        else: d.ellipse([SS*(fx-27+s*9),SS*(fy-22),SS*(fx+27+s*9),SS*(fy)],fill=K)                       # front-view shoe, flat
    return im.resize((800,1050),Image.LANCZOS)
done={}
for f in range(P.N):
    k=P.key(f)
    if k in done: continue
    legs_img(P.legs_spec(f)).save(f'{OUT}teacher_blegs{k}.png'); done[k]=f
json.dump({f:P.key(f) for f in range(P.N)},open(OUT+'sneak_legs160.json','w'))
print('sneak legs drawings',len(done))
if len(sys.argv)>2 and sys.argv[2]=='sneak': sys.exit(0)   # G164: 'gen160.py OUTDIR sneak' writes the sneak legs only
# ---- catch: IK arm cards (same build as gen159.card), hand px relative to the shoulder pivot (x outward, z up) ----
U,F=330,372
def ik(hx,hz,out=1):
    X,Y=hx,-hz; d=min(math.hypot(X,Y),U+F-2); th=math.atan2(X,Y)
    cc_=(U*U+d*d-F*F)/(2*U*d); al=math.acos(max(-1,min(1,cc_))); best=None
    for s_ in (1,-1):
        a=th+s_*al; ex,ey=U*math.sin(a),U*math.cos(a); cc=math.atan2(X-ex,Y-ey)
        score=ey+0.3*ex*out
        if best is None or score>best[0]: best=(score,math.degrees(a),math.degrees(cc))
    return best[1],best[2]
def card(nm,hx,hz,out=1):
    a,cc=ik(hx,hz,out); CA.POSES[nm]=(round(a,1),round(cc,1)); im=CA.pose_arm('teacher',nm)
    im.save(f'{OUT}teacher_arm_pose_{nm}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{OUT}teacher_arm_pose_{nm}_L.png')
    ex=U*math.sin(math.radians(a)); ey=U*math.cos(math.radians(a))
    return (round(ex+F*math.sin(math.radians(cc)),1),round(-(ey+F*math.cos(math.radians(cc))),1))
hands=json.load(open(OUT+'hands159.json'))
# K1: hand pops in under the phone (low, out to the side), then a 5 f lift on ones to the chest (hand crosses in front of the torso)
CATCH=[(330,-560),(280,-520),(200,-470),(110,-420),(30,-385),(-20,-370)]
for i,(hx,hz) in enumerate(CATCH): hands[f'catch{i}']=card(f'catch{i}',hx,hz)
json.dump(hands,open(OUT+'hands160.json','w'),indent=1); print({k:v for k,v in hands.items() if k.startswith('catch')})
# ---- seated legs for the split rig: knee ovals (thighs seen end-on) under the hem, short shins to the floor ----
DROP_PX=205   # the scene lowers the character 0.22 m (205 rows): hips onto a 0.45 m seat
def sit_legs():
    im=Image.new('RGBA',(800*SS,1050*SS),(0,0,0,0)); d=ImageDraw.Draw(im); fy=1026-DROP_PX; ky=P.HIP_ROW+20
    for s in (-1,1):
        kx=400+s*62
        d.line(S([(kx,ky+30),(kx+s*6,fy-8)]),fill=K,width=LW*SS); d.line(S([(kx,ky+30),(kx+s*6,fy-8)]),fill=legc,width=(LW-10)*SS)
        d.ellipse([SS*(kx-46),SS*(ky-28),SS*(kx+46),SS*(ky+40)],fill=K); d.ellipse([SS*(kx-37),SS*(ky-20),SS*(kx+37),SS*(ky+31)],fill=legc)
        d.ellipse([SS*(kx+s*6-27+s*9),SS*(fy-22),SS*(kx+s*6+27+s*9),SS*fy],fill=K)
    return im.resize((800,1050),Image.LANCZOS)
sit_legs().save(OUT+'teacher_blegsXsit.png')
# phone (screen glow) texture
im=Image.new('RGBA',(256,512),(20,20,28,255)); d=ImageDraw.Draw(im); d.rounded_rectangle([14,20,242,492],18,fill=(120,170,255,255))
for i in range(5): d.rounded_rectangle([34,60+i*80,222,110+i*80],10,fill=(235,240,255,255) if i%2 else (255,150,200,255))
im.save(OUT+'phone_screen.png'); print('ok')
