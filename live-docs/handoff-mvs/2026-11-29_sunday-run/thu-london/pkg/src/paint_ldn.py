# Painted textures for the London Trafalgar-tree short (thu-london). PIL only, our own designs. Output /root/cc/tex/
# Reuses the generic painter helpers of paint.py / paint_cc.py / paint_bcn.py; every texture here is new for this video.
import sys; sys.path.insert(0,'/root/cc/src')
import paint as P
P.T='/root/cc/tex/'; T=P.T
import paint_cc as PC
PC.T=T
import paint_bcn as PB
PB.T=T
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from paint import wash, strokes, paintdetail, noise, jl, jr, mul, text, font, FS, FSN, INK
FSR='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'; FSB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
FMONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def det(im,base,seed,dens=1.0,K=1): return paintdetail(im,Image.new('L',im.size,255),base,seed,K,dens=dens)

# ---------- London stone facades (Portland stone, sash windows, cornices); night = blackout (only a few dim slits) ----------
def lfacade(name,wall,seed,night=False,blackout=False,W=1024,H=1536,floors=4,cols=4,shop=None):
    r=random.Random(seed); im=wash(W,H,wall,0.06,seed,0.04); d=ImageDraw.Draw(im)
    for j in range(0,H,48): d.line([0,j,W,j],fill=mul(wall,0.92),width=2)
    gf=int(H*0.26); top=H-gf; fh=(top-140)//floors
    for f in range(floors):
        for c in range(cols):
            cx=W*(c+0.5)/cols; y0=130+f*fh+fh*0.14; y1=y0+fh*0.66; wv=W/cols*0.2
            lit=night and not blackout and r.random()<0.6
            glass=(250,210,130) if lit else ((26,28,40) if night else (60,70,86))
            d.rectangle([cx-wv-12,y0-26,cx+wv+12,y0-4],fill=mul(wall,1.12)); jr(d,cx-wv-12,y0-26,cx+wv+12,y0-4,2,seed=f*5+c)
            d.rectangle([cx-wv,y0,cx+wv,y1],fill=glass)
            if blackout and r.random()<0.12: d.rectangle([cx-wv+6,y1-10,cx+wv-6,y1-4],fill=(200,150,80))   # a chink of light
            d.line([cx-wv,(y0+y1)/2,cx+wv,(y0+y1)/2],fill=mul(wall,1.05),width=6); d.line([cx,y0,cx,y1],fill=mul(wall,1.05),width=4)
            if blackout:   # paper tape crosses on the glass (WWII air-raid tape)
                d.line([cx-wv,y0,cx+wv,y1],fill=(170,160,140),width=4); d.line([cx+wv,y0,cx-wv,y1],fill=(170,160,140),width=4)
            jr(d,cx-wv,y0,cx+wv,y1,3,seed=f*7+c)
            d.rectangle([cx-wv-8,y1,cx+wv+8,y1+12],fill=mul(wall,1.1))
    d.rectangle([0,0,W,70],fill=mul(wall,0.8));
    for i in range(0,W,34): d.rectangle([i+6,70,i+22,92],fill=mul(wall,0.7))
    jl(d,[(0,70),(W,70)],3,seed=seed)
    d.rectangle([0,top,W,H],fill=mul(wall,0.86)); jl(d,[(0,top),(W,top)],4,seed=seed+1)
    for c in range(cols):
        cx=W*(c+0.5)/cols; aw=W/cols*0.3
        glass=(250,206,130) if (night and not blackout) else ((22,24,34) if night else (70,80,94))
        d.rectangle([cx-aw,top+70,cx+aw,H-40],fill=glass); jr(d,cx-aw,top+70,cx+aw,H-40,4,seed=c+40)
    d.rectangle([0,H-40,W,H],fill=mul(wall,0.7))
    im=strokes(im,500,mul(wall,0.78),seed,6,20,2,36)
    det(im,wall,seed+900,0.6).save(T+name+'.png')
# ---------- the gallery on the north side of the square: portico, columns, small dome (generic neoclassical, our drawing) ----------
def gallery(name,night=False,W=2048,H=1024,seed=7,dusk=False):
    wall=(206,196,176) if not night else (92,92,108)
    if dusk: wall=(170,160,160)
    im=wash(W,H,wall,0.05,seed); d=ImageDraw.Draw(im); sky=(0,0,0)
    d.rectangle([0,0,W,int(H*0.30)],fill=(0,0,0))   # top cut out later (alpha)
    base_y=int(H*0.30)
    # dome + drum
    d.ellipse([W/2-150,base_y-200,W/2+150,base_y+80],fill=mul(wall,0.95)); d.rectangle([W/2-120,base_y-60,W/2+120,base_y+30],fill=mul(wall,0.9))
    jl(d,[(W/2-150,base_y-60),(W/2,base_y-200),(W/2+150,base_y-60)],4,seed=1)
    # pediment
    d.polygon([(W/2-330,base_y+150),(W/2,base_y+40),(W/2+330,base_y+150)],fill=mul(wall,1.05)); jl(d,[(W/2-330,base_y+150),(W/2,base_y+40),(W/2+330,base_y+150),(W/2-330,base_y+150)],5,seed=2)
    d.rectangle([0,base_y+150,W,base_y+190],fill=mul(wall,0.85)); jl(d,[(0,base_y+190),(W,base_y+190)],4,seed=3)
    for k in range(8):   # portico columns
        x=W/2-300+k*86; d.rectangle([x-20,base_y+190,x+20,H-120],fill=mul(wall,1.08)); d.line([x-20,base_y+190,x-20,H-120],fill=INK,width=3); d.line([x+20,base_y+190,x+20,H-120],fill=INK,width=3)
        d.rectangle([x-28,base_y+190,x+28,base_y+210],fill=mul(wall,0.9))
    win=(250,206,130) if (night and not dusk) else ((240,196,120) if dusk else (60,66,80))
    if night and not dusk: win=(40,40,56)   # 1942 blackout
    for side in (-1,1):
        for k in range(5):
            x=W/2+side*(420+k*130); d.rectangle([x-36,base_y+260,x+36,base_y+420],fill=win); jr(d,x-36,base_y+260,x+36,base_y+420,3,seed=k)
            d.polygon([(x-46,base_y+260),(x,base_y+230),(x+46,base_y+260)],fill=mul(wall,1.1))
    d.rectangle([W/2-260,H-170,W/2+260,H-120],fill=mul(wall,0.92))   # steps
    for k in range(4): d.line([W/2-300+k*10,H-120+k*30,W/2+300-k*10,H-120+k*30],fill=mul(wall,0.75),width=4)
    d.rectangle([0,H-60,W,H],fill=mul(wall,0.8))
    im=strokes(im,600,mul(wall,0.8),seed,6,20,2,30); im=det(im,wall,seed+900,0.5).convert('RGBA')
    a=Image.new('L',im.size,255); ad=ImageDraw.Draw(a); ad.rectangle([0,0,W,base_y+150],fill=0)
    ad.ellipse([W/2-150,base_y-200,W/2+150,base_y+80],fill=255); ad.rectangle([W/2-120,base_y-60,W/2+120,base_y+150],fill=255)
    ad.polygon([(W/2-330,base_y+150),(W/2,base_y+40),(W/2+330,base_y+150)],fill=255)
    im.putalpha(a); im.save(T+name+'.png')
def flags(name='flags',base=(196,190,178),seed=3,W=1024,H=1024):   # big square paving flags
    im=wash(W,H,base,0.06,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for j in range(0,H,128):
        off=64 if (j//128)%2 else 0
        d.line([0,j,W,j],fill=mul(base,0.7),width=4)
        for i in range(-off,W,128): d.line([i,j,i,j+128],fill=mul(base,0.72),width=4)
    for _ in range(80): x,y=r.uniform(0,W),r.uniform(0,H); d.ellipse([x,y,x+r.uniform(4,14),y+r.uniform(3,8)],fill=mul(base,0.85))
    det(im,base,seed+900,0.5).save(T+name+'.png')
def snow(name='snow',base=(236,240,246),seed=4,W=1024,H=1024):
    im=wash(W,H,base,0.04,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(400): x,y=r.uniform(0,W),r.uniform(0,H); L=r.uniform(20,80); d.arc([x,y,x+L,y+L*0.25],200,340,fill=mul(base,0.9),width=3)
    for _ in range(200): x,y=r.uniform(0,W),r.uniform(0,H); d.ellipse([x,y,x+5,y+5],fill=(255,255,255))
    im.save(T+name+'.png')
def bark(name='bark',base=(96,70,52),seed=6,W=512,H=512):
    im=wash(W,H,base,0.1,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(140): x=r.uniform(0,W); y=r.uniform(0,H); d.line([x,y,x+r.uniform(-4,4),y+r.uniform(30,90)],fill=mul(base,0.65),width=3)
    im.save(T+name+'.png')
def needles(name='needles',base=(40,92,62),seed=8,W=1024,H=1024):   # spruce needle texture for the 3D spruce tiers
    im=wash(W,H,base,0.1,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(2600):
        x,y=r.uniform(0,W),r.uniform(0,H); a=r.uniform(0.9,2.2); L=r.uniform(8,22); c=mul(base,r.uniform(0.7,1.35))
        d.line([x,y,x+L*math.cos(a),y+L*math.sin(a)],fill=c,width=3)
    im.save(T+name+'.png')
def text_card(name,lines,bg,fg,W=1024,H=512,f=FSB,border=None,seed=5,wood=False,metal=False):
    PC.card_text(name,lines,bg,fg,W,H,f=f,border=border,seed=seed,wood=wood)
def plaque(name='plaque'):   # bronze plaque at the tree's foot (text quoted from the real plaque, our layout)
    W,H=1600,900; bg=(150,112,60); im=wash(W,H,bg,0.08,9); d=ImageDraw.Draw(im)
    d.rectangle([24,24,W-24,H-24],outline=(214,178,100),width=18); d.rectangle([60,60,W-60,H-60],outline=(110,80,40),width=6)
    L=['This tree is given by the city of Oslo','as a token of Norwegian gratitude','to the people of London','for their assistance during the years 1940-45.','A tree has been given annually since 1947.']
    for i,s in enumerate(L):
        sz=78; ft=font(FSB,sz)
        while d.textlength(s,font=ft)>W-220: sz-=3; ft=font(FSB,sz)
        text(d,(W/2,170+i*140),s,ft,(246,226,170),stroke=2,sf=(90,62,30))
    det(im,bg,90,0.4).save(T+name+'.png')
def tag(name='tag_king'):   # luggage-style gift tag in Norwegian: "TIL KONGEN / God Jul" (to the King / Merry Christmas)
    W,H=1024,640; bg=(236,222,186); im=wash(W,H,bg,0.06,11).convert('RGBA'); d=ImageDraw.Draw(im)
    d.ellipse([60,H/2-40,140,H/2+40],fill=(120,100,80),outline=INK,width=6)
    text(d,(W/2+60,H*0.38),'TIL KONGEN',font(FSB,112),(150,30,40),stroke=3,sf=(80,10,20))
    text(d,(W/2+60,H*0.72),'God Jul!',font('/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',130),(40,60,50))
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(0,H*0.22),(W*0.12,0),(W,0),(W,H),(W*0.12,H),(0,H*0.78)],fill=255)
    im.putalpha(m); im.save(T+name+'.png')
def clock(name,hh,mm,lit=True):
    W=512; im=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse([8,8,W-8,W-8],fill=(250,244,226) if lit else (200,196,186),outline=INK,width=16)
    for k in range(12):
        a=math.radians(k*30); r0,r1=(180,226) if k%3==0 else (200,226)
        d.line([W/2+r0*math.sin(a),W/2-r0*math.cos(a),W/2+r1*math.sin(a),W/2-r1*math.cos(a)],fill=INK,width=12 if k%3==0 else 6)
    ah=math.radians((hh%12)*30+mm*0.5); am=math.radians(mm*6)
    d.line([W/2,W/2,W/2+120*math.sin(ah),W/2-120*math.cos(ah)],fill=INK,width=20); d.line([W/2,W/2,W/2+190*math.sin(am),W/2-190*math.cos(am)],fill=INK,width=12)
    d.ellipse([W/2-18,W/2-18,W/2+18,W/2+18],fill=(150,30,40))
    im.save(T+name+'.png')
def yearsign(name,txt):
    PC.card_text(name,[(txt,300)],(244,236,214),(50,28,42),W=768,H=384,f=FMONO,border=(150,30,40),wood=False)
def bookcover(name,seed):
    r=random.Random(seed); W,H=512,768; bg=r.choice([(30,30,36),(150,30,40),(220,200,150),(40,60,90)]); im=wash(W,H,bg,0.06,seed); d=ImageDraw.Draw(im)
    fg=(236,222,170) if sum(bg)<400 else (40,30,30)
    text(d,(W/2,H*0.22),'SPY',font(FSB,150),fg); text(d,(W/2,H*0.42),'NOVEL',font(FSB,96),fg)
    d.ellipse([W/2-60,H*0.55,W/2+60,H*0.55+120],outline=fg,width=10); d.line([W/2-110,H*0.55+60,W/2+110,H*0.55+60],fill=fg,width=6)   # a plain target, no logo
    jr(d,10,10,W-10,H-10,6,seed=seed); im.save(T+name+'.png')
def warehouse(name='warehouse',seed=21,W=2048,H=1024):   # dock warehouse: brick, big doors, blackout
    base=(96,62,52); im=wash(W,H,base,0.08,seed); d=ImageDraw.Draw(im)
    for j in range(0,H,22):
        off=24 if (j//22)%2 else 0
        d.line([0,j,W,j],fill=mul(base,0.7),width=2)
        for i in range(-off,W,48): d.line([i,j,i,j+22],fill=mul(base,0.72),width=2)
    for k in range(4):
        x=200+k*500; d.rectangle([x,H-520,x+300,H-40],fill=(54,44,40)); jr(d,x,H-520,x+300,H-40,5,seed=k)
        for j in range(5): d.line([x,H-520+j*96,x+300,H-520+j*96],fill=(70,58,52),width=6)
        d.rectangle([x+20,160,x+280,320],fill=(28,28,38)); d.line([x+20,160,x+280,320],fill=(170,160,140),width=5); d.line([x+280,160,x+20,320],fill=(170,160,140),width=5)
    text(d,(W/2,90),'WHARF No. 4',font(FSB,90),(214,200,170),stroke=3,sf=(50,30,30))
    det(im,base,seed+900,0.6).save(T+name+'.png')
def hotel(name='hotel',seed=23,W=2048,H=1536):   # grand hotel front at night, generic: canopy band without a name
    base=(176,166,150); im=wash(W,H,base,0.05,seed); d=ImageDraw.Draw(im)
    for f in range(5):
        for c in range(8):
            x=120+c*250; y=120+f*190; d.rectangle([x,y,x+120,y+130],fill=(30,30,42)); jr(d,x,y,x+120,y+130,3,seed=f*9+c)
            if (f+c)%5==1: d.rectangle([x+10,y+120,x+110,y+128],fill=(220,170,100))
    d.rectangle([0,H-460,W,H],fill=mul(base,0.85))
    d.rectangle([W/2-300,H-420,W/2+300,H-40],fill=(60,40,30)); d.rectangle([W/2-260,H-380,W/2+260,H-40],fill=(230,180,110))   # lit lobby doors (dimmed)
    for k in range(4): d.line([W/2-260+k*173,H-380,W/2-260+k*173,H-40],fill=(120,80,50),width=10)
    det(im,base,seed+900,0.5).save(T+name+'.png')
def oslofac(name,wall,seed,W=1024,H=1536):   # pastel Nordic townhouse with snow on the sills
    lfacade(name+'_tmp',wall,seed,W=W,H=H,floors=3,cols=3)
    im=Image.open(T+name+'_tmp.png'); d=ImageDraw.Draw(im)
    gf=int(H*0.26); top=H-gf; fh=(top-140)//3
    for f in range(3):
        for c in range(3):
            cx=W*(c+0.5)/3; y1=130+f*fh+fh*0.14+fh*0.66; wv=W/3*0.2
            d.rounded_rectangle([cx-wv-10,y1-6,cx+wv+10,y1+14],6,fill=(246,248,252))
    d.rectangle([0,0,W,40],fill=(246,248,252)); im.save(T+name+'.png')
def drawer_wall(name='wall_room'):
    P.wallpaper(name,(150,120,110),(196,160,120)) if hasattr(P,'wallpaper') else None
def crowd_dusk(name='crowd_dusk',W=2048,H=1024,seed=81,rows=2):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(seed); rh=H/rows
    for j in range(rows):
        y=(j+0.92)*rh; x=r.uniform(-30,10)
        while x<W:
            s=rh*r.uniform(0.27,0.31); coat=r.choice([(150,50,50),(60,90,130),(70,110,90),(170,130,60),(110,80,120),(60,60,70),(190,170,140)])
            if r.random()<0.25: d.line([x+s*0.6,y-s*0.8,x+s*1.0,y-s*2.5],fill=(50,28,42,255),width=10); d.ellipse([x+s*0.82,y-s*2.75,x+s*1.18,y-s*2.39],fill=(50,28,42,255))
            d.rounded_rectangle([x-s*0.72,y-s*1.15,x+s*0.72,y+s*0.6],int(s*0.4),fill=coat+(255,),outline=(50,28,42,255),width=6)
            hy=y-s*1.6; d.ellipse([x-s*0.64,hy-s*0.64,x+s*0.64,hy+s*0.64],fill=(246,234,220,255),outline=(50,28,42,255),width=6)
            if r.random()<0.4: d.chord([x-s*0.66,hy-s*0.7,x+s*0.66,hy+s*0.1],180,360,fill=r.choice([(150,40,40),(40,60,110),(220,180,60)])+(255,),outline=(50,28,42,255),width=5)
            d.ellipse([x-s*0.26,hy-s*0.12,x-s*0.1,hy+s*0.12],fill=(50,28,42,255)); d.ellipse([x+s*0.1,hy-s*0.12,x+s*0.26,hy+s*0.12],fill=(50,28,42,255))
            d.chord([x-s*0.3,hy+s*0.08,x+s*0.3,hy+s*0.42],0,180,fill=(120,40,50,255))
            x+=s*r.uniform(1.35,1.6)
    im.save(T+name+'.png')
def gift(name,seed):
    r=random.Random(seed); W=512; c=r.choice([(150,40,50),(40,90,140),(60,120,80),(200,160,60)]); im=wash(W,W,c,0.06,seed); d=ImageDraw.Draw(im)
    d.rectangle([W/2-30,0,W/2+30,W],fill=(240,220,140)); d.rectangle([0,W/2-30,W,W/2+30],fill=(240,220,140)); jr(d,4,4,W-4,W-4,8,seed=seed)
    for _ in range(60): x,y=r.uniform(0,W),r.uniform(0,W); d.ellipse([x,y,x+12,y+8],fill=(190,186,176))   # dust specks
    im.save(T+name+'.png')
def stall(name='stallboard',seed=31,W=1024,H=1024):
    PC.planks(name,(150,104,64),seed,W,H,pw=96,nails=True,vertical=True)
if __name__=='__main__':
    walls=[(214,206,186),(204,196,180),(196,184,166),(220,212,196)]
    for i,w in enumerate(walls): lfacade(f'facL{i}',w,400+i); lfacade(f'facLN{i}',mul(w,0.5),400+i,night=True,blackout=True); lfacade(f'facLD{i}',mul(w,0.72),400+i,night=True)
    gallery('gallery_day'); gallery('gallery_night',night=True); gallery('gallery_dusk',night=True,dusk=True)
    flags(); flags('flagsN',(110,108,110),5); flags('flagsD',(150,146,150),6)
    snow(); bark(); needles(); needles('needlesN',(26,60,44),9)
    PC.sky('sky_blackout',(8,12,30),(30,34,60),41,3,(40,44,70)); PC.sky('sky_dusk',(30,46,110),(150,110,160),42,4,(170,140,170))
    PC.sky('sky_snow',(150,166,186),(226,230,236),43,7,(246,248,250)); PC.sky('sky_sea',(110,146,186),(220,226,230),44,8,(250,250,250))
    PC.water('water_sea',(52,96,126),45); PC.water('water_dock',(20,30,46),46)
    PC.planks('dockboards',(96,76,58),47); warehouse(); hotel()
    for i,w in enumerate([(214,120,96),(236,206,140),(150,180,196)]): oslofac(f'facO{i}',w,500+i)
    plaque(); tag(); clock('clock559',5,59); clock('clock600',6,0)
    for y in (1947,1948,1949,1950,1960,1970,1980,1990,2000,2010,2020,2026): yearsign(f'yr{y}',str(y))
    PC.card_text('sign_jolly',[('JOLLY CHEERY',150),('21 m  ·  Oslo  ·  2026',80)],(40,70,56),(246,236,200),W=1536,H=640,f=FSB,border=(214,180,90),wood=False)
    PC.card_text('sign_1945',[('FRED!',190),('1945',110)],(236,226,200),(150,30,40),W=1024,H=640,f=FSB,border=(40,60,110),wood=False)   # "Peace!" in Norwegian
    for k in range(3): bookcover(f'book{k}',k+60)
    crowd_dusk();
    for k in range(4): gift(f'gift{k}',70+k)
    stall(); P.wallpaper('wall_room',(170,140,120),(200,168,120)) if hasattr(P,'wallpaper') else None
    P.woodfloor('floor_room',seed=98,base=(130,90,60))
    PB.plaster('wall_room2',(196,170,150),(110,76,50),99)
    print('PAINT_OK')
def flags_paving(name='paving',base=(170,168,162),seed=3,W=1024,H=1024):
    """London square: big grey York-stone flags with dark joints and grit"""
    im=wash(W,H,base,0.08,seed); d=ImageDraw.Draw(im); r=random.Random(seed); bh=170
    for j in range(H//bh+1):
        off=r.randint(0,160)
        for i in range(-1,W//256+2):
            x=i*256+off; y=j*bh; c=mul(base,r.uniform(0.86,1.1)); d.rectangle([x+4,y+4,x+252,y+bh-4],fill=c,outline=mul(base,0.55),width=5)
    for _ in range(2400):
        x,y=r.uniform(0,W),r.uniform(0,H); s=r.uniform(1,2.5); d.ellipse([x-s,y-s,x+s,y+s],fill=r.choice([mul(base,0.72),mul(base,1.1)]))
    im=strokes(im,900,mul(base,0.85),seed+3,6,20,2,50); im.save(T+name+'.png')
def blob(name='shadow',W=512,H=256):
    """ground contact blob (rule 367/367a: one per character where no directional shadow is used): soft plum ellipse"""
    a=Image.new('L',(W,H),0); ImageDraw.Draw(a).ellipse([40,40,W-40,H-40],fill=150); a=a.filter(ImageFilter.GaussianBlur(26))
    im=Image.new('RGBA',(W,H),(50,28,42,0)); im.putalpha(a); im.save(T+name+'.png')
if __name__=='__main__': flags_paving(); blob(); print('PAINT2_OK')
