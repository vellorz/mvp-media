# Draws the cast in code. A: full 2D cut-out parts (thick ink like Rick's characters).
# Heads (with hats/hair) are shared by A and B (flat drawn face card). C uses feature-only decals.
from PIL import Image, ImageDraw
import math
T='/root/flo/tex/'; K=(24,18,16,255); SK=(250,246,238,255); OUT=26
def new(w,h): im=Image.new('RGBA',(w,h),(0,0,0,0)); return im,ImageDraw.Draw(im)
def dk(c,f=0.75): return tuple(int(v*f) for v in c[:3])+(255,)
# ---------- face features (head canvas 1024, face centre 512,560) ----------
def eyes(d,kind,cy=520,gap=130,glasses=False):
    for sx in(-1,1):
        x=512+sx*gap
        if kind=='dot': d.ellipse([x-26,cy-34,x+26,cy+34],fill=K)
        elif kind=='wide': d.ellipse([x-54,cy-54,x+54,cy+54],fill=(255,255,255,255),outline=K,width=14); d.ellipse([x-20,cy-20,x+20,cy+20],fill=K)
        elif kind=='up': d.ellipse([x-26,cy-44,x+26,cy+24],fill=K)
        elif kind=='squeeze': d.line([x-40*sx,cy-32,x+36*sx,cy],fill=K,width=20); d.line([x+36*sx,cy,x-40*sx,cy+32],fill=K,width=20)
        elif kind=='half': d.chord([x-38,cy-38,x+38,cy+38],0,180,fill=K); d.line([x-48,cy,x+48,cy],fill=K,width=16)
        elif kind=='happy': d.arc([x-50,cy-26,x+50,cy+56],200,340,fill=K,width=18)
        elif kind=='closed': d.line([x-46,cy+4,x+46,cy+4],fill=K,width=18)
        elif kind=='wink':
            if sx<0: d.line([x-46,cy+4,x+46,cy+4],fill=K,width=18)
            else: d.ellipse([x-26,cy-34,x+26,cy+34],fill=K)
        if glasses: d.ellipse([x-78,cy-70,x+78,cy+70],outline=K,width=12)
    if glasses: d.line([512-52,cy-10,512+52,cy-10],fill=K,width=12)
def brows(d,kind,cy=410,gap=130):
    for sx in(-1,1):
        x=512+sx*gap
        if kind=='flat': d.line([x-55,cy,x+55,cy],fill=K,width=22)
        elif kind=='angry': d.line([x-55*sx,cy-22,x+55*sx,cy+22],fill=K,width=24)
        elif kind=='up': d.line([x-55,cy-34,x+55,cy-34],fill=K,width=20)
        elif kind=='worry': d.line([x-55*sx,cy+18,x+55*sx,cy-24],fill=K,width=22)
        elif kind=='raise': yy=cy-(48 if sx>0 else 0); d.line([x-55,yy+(8 if sx<0 else -8),x+55,yy],fill=K,width=22)
def mouth(d,kind,cy=720,cx=512):
    if kind=='line': d.line([cx-55,cy,cx+55,cy],fill=K,width=18)
    elif kind=='smile': d.arc([cx-85,cy-66,cx+85,cy+46],25,155,fill=K,width=18)
    elif kind=='smirk': d.arc([cx-85,cy-76,cx+65,cy+28],20,110,fill=K,width=18)
    elif kind=='O': d.ellipse([cx-42,cy-50,cx+42,cy+50],fill=(90,20,25,255),outline=K,width=14)
    elif kind=='wavy': d.line([(cx-70,cy),(cx-35,cy-16),(cx,cy),(cx+35,cy-16),(cx+70,cy)],fill=K,width=16,joint='curve')
    elif kind=='grit':
        d.rounded_rectangle([cx-100,cy-40,cx+100,cy+40],18,fill=(255,255,255,255),outline=K,width=14)
        for i in range(-2,3): d.line([cx+i*36,cy-40,cx+i*36,cy+40],fill=K,width=9)
    elif kind=='laugh':
        d.chord([cx-110,cy-80,cx+110,cy+100],0,180,fill=(110,25,30,255),outline=K,width=14)
        d.rectangle([cx-86,cy+12,cx+86,cy+36],fill=(255,255,255,255)); d.ellipse([cx-40,cy+46,cx+40,cy+86],fill=(220,90,100,255))
    elif kind=='frown': d.arc([cx-80,cy-6,cx+80,cy+90],205,335,fill=K,width=18)
def sweat(d): d.polygon([(790,330),(760,410),(820,410)],fill=(120,190,255,255)); d.ellipse([758,380,822,442],fill=(120,190,255,255),outline=K,width=8)
def blush(d):
    for x in(340,684): d.ellipse([x-62,620,x+62,666],fill=(240,120,130,140))
# ---------- characters ----------
C={
 'priest':dict(robe=(56,58,70),trim=(240,240,236),body='tall',
     faces={'neutral':('dot','flat','line'),'up':('up','up','O'),'shock':('wide','up','O'),'blink':('closed','flat','line')},glasses=True),
 'elder':dict(robe=(150,52,46),trim=(214,176,90),body='tall',
     faces={'neutral':('dot','flat','line'),'up':('up','worry','wavy'),'confused':('dot','raise','wavy'),'squint':('squeeze','angry','grit'),'blink':('closed','worry','wavy')}),
 'banker':dict(robe=(78,112,84),trim=(220,200,140),body='round',
     faces={'neutral':('dot','flat','smile'),'up':('up','worry','O'),'confused':('dot','worry','frown'),'blink':('closed','worry','frown')},sweat=['confused']),
 'smith':dict(robe=(120,82,52),trim=(160,112,72),body='short',
     faces={'neutral':('dot','flat','smile'),'effort':('squeeze','angry','grit'),'proud':('half','raise','smirk'),'wink':('wink','raise','smirk'),'laugh':('happy','up','laugh'),'blink':('closed','flat','smile')}),
}
def head(name,fk,feat,decal=False):
    im,d=new(1024,1024); c=C[name]
    if not decal:
        # back-of-head accessories
        if name=='elder': d.pieslice([170,150,854,700],180,360,fill=(150,52,46,255),outline=K,width=OUT)
        d.ellipse([112,160,912,960],fill=SK,outline=K,width=OUT)
        if name=='smith':  # bald with ear-to-ear fringe + stubble
            for sx in(-1,1): d.chord([512+sx*400-110,420,512+sx*400+110,700],90 if sx>0 else 270,270 if sx>0 else 450,fill=(70,52,40,255))
        if name=='banker':
            for sx in(-1,1): d.ellipse([512+sx*370-70,420,512+sx*370+70,600],fill=(200,200,200,255),outline=K,width=14)
    e,b,m=feat
    eyes(d,e,glasses=c.get('glasses',False)); brows(d,b); mouth(d,m)
    if name in('smith','banker','priest'): d.ellipse([462,560,562,650],fill=(242,214,200,255),outline=K,width=12) if name!='priest' else None
    if fk in c.get('sweat',[]) or fk in('effort',): sweat(d)
    if fk=='laugh': blush(d)
    if not decal:
        if name=='elder':
            d.polygon([(330,760),(694,760),(600,1010),(512,1020),(424,1010)],fill=(236,236,232,255),outline=K)
            d.line([(330,760),(424,1010),(512,1020),(600,1010),(694,760)],fill=K,width=18); mouth(d,m,cy=780)
            # cappuccio (Florentine hood-hat) over the brows
            d.chord([150,90,874,520],180,360,fill=(150,52,46,255),outline=K,width=OUT); d.rectangle([150,300,874,350],fill=(130,44,40,255)); d.line([150,350,874,350],fill=K,width=18); d.line([150,300,874,300],fill=K,width=14)
            d.polygon([(820,320),(960,420),(930,720),(860,700)],fill=(150,52,46,255),outline=K)
        if name=='priest':
            d.ellipse([20,250,1004,400],fill=(40,40,48,255),outline=K,width=OUT); d.chord([240,80,784,420],180,360,fill=(40,40,48,255),outline=K,width=OUT)
            d.arc([240,120,784,400],200,250,fill=(120,120,140,255),width=14)
        if name=='banker':
            d.ellipse([300,140,724,300],fill=(70,100,74,255),outline=K,width=20)  # small round cap
        if name=='smith':
            d.arc([380,170,644,320],200,340,fill=(255,255,255,200),width=16)  # head shine
    return im
def body(name):
    c=C[name]; im,d=new(800,1100); R=c['robe']+(255,); kind=c['body']
    # legs + shoes (stick legs like Rick)
    for sx in(-1,1):
        x=400+sx*95; d.line([x,760,x,1010],fill=K,width=30)
        d.ellipse([x-80+sx*30,985,x+60+sx*30,1060],fill=(40,30,26,255),outline=K,width=14)
    if kind=='tall': pts=[(250,60),(550,60),(640,820),(160,820)]
    elif kind=='round': pts=None
    else: pts=[(230,120),(570,120),(630,800),(170,800)]
    if pts:
        d.polygon(pts,fill=R); d.line(pts+[pts[0]],fill=K,width=OUT,joint='curve')
        for i in range(4): d.ellipse([388,180+i*130,412,204+i*130],fill=dk(R,0.6))
    else:
        d.ellipse([140,80,660,860],fill=R,outline=K,width=OUT); d.line([400,150,400,820],fill=dk(R,0.7),width=10)
    if name=='priest': d.rectangle([330,48,470,92],fill=c['trim']+(255,),outline=K,width=10); d.line([400,92,400,820],fill=dk(R,0.6),width=12)
    if name=='elder': d.rectangle([180,430,620,480],fill=c['trim']+(255,),outline=K,width=10)
    if name=='banker': d.rectangle([150,470,650,520],fill=c['trim']+(255,),outline=K,width=10); d.ellipse([360,474,440,516],fill=(230,190,60,255),outline=K,width=8)
    if name=='smith':
        d.polygon([(280,300),(520,300),(560,790),(240,790)],fill=c['trim']+(255,)); d.line([(280,300),(520,300),(560,790),(240,790),(280,300)],fill=K,width=16)
        d.line([280,300,230,120],fill=K,width=10); d.line([520,300,570,120],fill=K,width=10)
        d.rectangle([330,520,470,600],outline=K,width=10)  # apron pocket
    # soft one-tone shading on the left third (light from the right), like Rick's fills
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh); sd.rectangle([0,0,300,1100],fill=(20,10,30,55))
    a=im.split()[3]; shm=Image.composite(sh,Image.new('RGBA',im.size,(0,0,0,0)),a); im=Image.alpha_composite(im,shm)
    return im
def arm(name,prop=None):
    c=C[name]; im,d=new(400,900); R=c['robe']+(255,)
    d.rounded_rectangle([150,20,250,320],48,fill=R,outline=K,width=20)   # sleeve
    d.line([200,300,200,700],fill=K,width=30)                             # forearm stick
    d.ellipse([150,680,250,780],fill=SK,outline=K,width=16)               # hand
    if prop=='brick': d.rectangle([110,760,300,850],fill=(184,98,64,255),outline=K,width=14); d.line([110,790,300,790],fill=(150,80,50,255),width=6)
    if prop=='trowel': d.polygon([(200,770),(330,860),(200,890)],fill=(170,170,176,255),outline=K); d.line([200,730,200,780],fill=(110,70,40,255),width=24)
    if prop=='bucket': d.polygon([(110,770),(290,770),(270,890),(130,890)],fill=(140,110,80,255),outline=K); d.arc([110,690,290,850],180,360,fill=K,width=10)
    return im
def decal_head_c(name,fk,feat):  # features only for 3D head (C)
    return head(name,fk,feat,decal=True)
if __name__=='__main__':
    prev=[]
    for n,c in C.items():
        for fk,feat in c['faces'].items():
            h=head(n,fk,feat); h.save(f'{T}{n}_h_{fk}.png'); decal_head_c(n,fk,feat).save(f'{T}{n}_d_{fk}.png'); prev.append(h)
        body(n).save(f'{T}{n}_body.png')
    arm('priest').save(T+'priest_arm.png'); arm('elder').save(T+'elder_arm.png')
    arm('banker').save(T+'banker_arm.png'); arm('banker','bucket').save(T+'banker_arm_bucket.png')
    arm('smith','brick').save(T+'smith_arm_brick.png'); arm('smith','trowel').save(T+'smith_arm_trowel.png')
    # preview: each character assembled
    pv=Image.new('RGBA',(2000,1300),(236,230,218,255))
    for i,n in enumerate(C):
        b=Image.open(f'{T}{n}_body.png'); h=Image.open(f'{T}{n}_h_neutral.png').resize((560,560))
        x=i*500; pv.alpha_composite(b.resize((400,550)),(x+50,650)); pv.alpha_composite(h.resize((380,380)),(x+60,330))
    sheet=Image.new('RGBA',(150*len(prev),150),(236,230,218,255))
    for i,h in enumerate(prev): sheet.alpha_composite(h.resize((150,150)),(i*150,0))
    pv.alpha_composite(sheet.resize((min(2000,sheet.width),150)),(0,0))
    pv.convert('RGB').resize((1000,650)).save('/root/flo/cast_preview.jpg'); print('CAST_OK',len(prev))
