# G156: 8 arm drawings for the in-shot hand-mirror lift (Rick #05 10.20 'mirror': lap -> up IN FRONT of the face -> beside the head,
# 8 f on ones, lands -1 f). Hand targets (px from the shoulder, x outward, z up) are solved with 2-bone IK and drawn with
# cast.pose_arm, so the strokes match every other pose card. Also writes hands156.json (hand px per card, for prop attachment)
# and a stopwatch face card.
import sys, math, json; sys.path.insert(0,'/root/cc/src')
import cast as CA
from PIL import Image, ImageDraw, ImageFont
OUT=sys.argv[1] if len(sys.argv)>1 else '/root/g156/tex/'
U,F=330,372
PATH=[(-290,-250),(-265,-90),(-225,100),(-165,270),(-70,400),(90,480),(285,505),(355,480)]   # f4..f11 (f3 = 'belly' lap card)
def ik(hx,hz,out=1):
    X,Y=hx,-hz; d=min(math.hypot(X,Y),U+F-2); th=math.atan2(X,Y)
    c=(U*U+d*d-F*F)/(2*U*d); al=math.acos(max(-1,min(1,c)))
    best=None
    for s in (1,-1):
        a=th+s*al; ex,ey=U*math.sin(a),U*math.cos(a)
        cc=math.atan2(X-ex,Y-ey)
        # prefer the elbow on the outer/lower side (away from the face)
        score=ey+0.3*ex*out   # elbow hangs below the shoulder-hand line (the arm bows down, never arches over the hand)
        if best is None or score>best[0]: best=(score,math.degrees(a),math.degrees(cc))
    return best[1],best[2]
hands={}
for i,(hx,hz) in enumerate(PATH):
    nm=f'mlift{i}'; a,cc=ik(hx,hz); CA.POSES[nm]=(round(a,1),round(cc,1))
    im=CA.pose_arm('teacher',nm); im.save(f'{OUT}teacher_arm_pose_{nm}.png'); im.transpose(Image.FLIP_LEFT_RIGHT).save(f'{OUT}teacher_arm_pose_{nm}_L.png')
    ex=U*math.sin(math.radians(a)); ey=U*math.cos(math.radians(a)); hx2=ex+F*math.sin(math.radians(cc)); hy2=ey+F*math.cos(math.radians(cc))
    hands[nm]=(round(hx2,1),round(-hy2,1)); print(nm,CA.POSES[nm],hands[nm])
for nm in ('belly','lift','point_out','raise'):
    a,cc=CA.POSES[nm]; ex=U*math.sin(math.radians(a)); ey=U*math.cos(math.radians(a)); hands[nm]=(round(ex+F*math.sin(math.radians(cc)),1),round(-(ey+F*math.cos(math.radians(cc))),1))
json.dump(hands,open(OUT+'hands156.json','w'),indent=1)
# stopwatch face (Rick #02 19.24: white dial, red/pink numerals, ticks)
S=512; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); c=S/2
d.ellipse([8,8,S-8,S-8],fill=(250,250,252,255),outline=(60,40,50,255),width=10)
for k in range(60):
    r=math.radians(k*6); r0=0.40*S if k%5 else 0.36*S; r1=0.46*S
    d.line([c+math.sin(r)*r0,c-math.cos(r)*r0,c+math.sin(r)*r1,c-math.cos(r)*r1],fill=(220,70,110,255),width=6 if k%5==0 else 3)
try: fn=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
except Exception: fn=None
for k,t in enumerate(('60','15','30','45')):
    r=math.radians(k*90); x,y=c+math.sin(r)*0.28*S,c-math.cos(r)*0.28*S; d.text((x,y),t,fill=(220,70,110,255),font=fn,anchor='mm')
d.line([c,c,c+0.30*S*math.sin(math.radians(90)),c-0.30*S*math.cos(math.radians(90))],fill=(60,40,50,255),width=8)
d.ellipse([c-14,c-14,c+14,c+14],fill=(60,40,50,255))
im.save(OUT+'stopwatch_face.png')
# hand mirror glass (pale blue with a white streak)
im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
d.ellipse([10,10,S-10,S-10],fill=(190,220,240,255),outline=(60,40,50,255),width=12)
d.line([150,140,250,90],fill=(255,255,255,255),width=26); d.line([140,220,330,120],fill=(255,255,255,200),width=14)
im.save(OUT+'mirror_face.png')
