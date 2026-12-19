# sth r4b (rules 399/413 HEAVY COMIC tier, matrix rows 7/8/27): set textures rebuilt with traced dark ink (plum 46,28,54) on
# plank seams, wood grain, knots, cobble joints, stone-block seams, wallpaper motifs and panels; speckle grain removed (inked tier = no grain).
# Originals kept in /root/cc/tex_pre436/.
import numpy as np, random, math, cv2
from PIL import Image, ImageDraw, ImageFilter
T='/root/cc/tex/'; O='/root/cc/tex_pre436/'; INK=(46,28,54)
def shade(c,k): return tuple(int(max(0,min(255,v*k))) for v in c)
def ink_trace(im, lo=40, hi=110, w=3, a=0.85, med=5):
    """median-clean the painting (kills speckle), then trace its structural edges as ink lines"""
    x=np.asarray(im.convert('RGB')); x=cv2.medianBlur(x,med); g=cv2.cvtColor(x,cv2.COLOR_RGB2GRAY)
    e=cv2.Canny(cv2.GaussianBlur(g,(0,0),1.2),lo,hi); e=cv2.dilate(e,np.ones((w,w),np.uint8))>0
    out=x.astype(np.float32); out[e]=out[e]*(1-a)+np.array(INK,np.float32)*a; return Image.fromarray(out.astype(np.uint8))
def planks(name, base, n=7, seed=1, W=1024, sw=12):
    r=random.Random(seed); im=Image.new('RGB',(W,W),base); d=ImageDraw.Draw(im); pw=W/n
    for i in range(n):
        x0=int(i*pw); c=shade(base,r.uniform(0.86,1.12)); y=-r.randint(0,400)
        while y<W:
            L=r.randint(280,620); c=shade(base,r.uniform(0.84,1.14)); d.rectangle([x0,y,int(x0+pw),y+L],fill=c)
            for k in range(r.randint(5,8)):   # grain: wavy lines along the board
                gx=x0+r.uniform(6,pw-6); ph=r.uniform(0,6.28); amp=r.uniform(2,6); pts=[(gx+amp*math.sin(ph+t/37),y+t) for t in range(0,L,6)]
                d.line(pts,fill=shade(c,0.62),width=5)
            if r.random()<0.5:   # knot
                kx,ky=x0+r.uniform(15,pw-15),y+r.uniform(40,L-40); d.ellipse([kx-14,ky-20,kx+14,ky+20],outline=INK,width=7,fill=shade(c,0.7))
            d.line([(x0,y),(x0+pw,y)],fill=INK,width=sw); y+=L
        d.line([(x0,0),(x0,W)],fill=INK,width=sw)
    im.save(T+name+'.png')
def cobbles(name, base=(150,146,150), W=1024, seed=3):
    r=np.random.RandomState(seed); pts=[]
    for j in range(9):   # r7: bigger stones (row 7 coverage 17 %)
        for i in range(7): pts.append(((i+0.5+(0.5 if j%2 else 0))*W/7+r.uniform(-14,14),(j+0.5)*W/9+r.uniform(-10,10)))
    yy,xx=np.mgrid[0:W,0:W]; P=np.array(pts); best=np.full((W,W),1e9); sec=np.full((W,W),1e9); lab=np.zeros((W,W),int)
    for k,(px,py) in enumerate(P):
        for ox in (-W,0,W):
            for oy in (-W,0,W):
                dd=np.hypot(xx-(px+ox),yy-(py+oy)); m=dd<best; sec=np.where(m,best,np.minimum(sec,dd)); lab=np.where(m,k,lab); best=np.where(m,dd,best)
    edge=(sec-best)<10; img=np.zeros((W,W,3),np.float32); tone=r.uniform(0.82,1.15,len(P))
    for c in range(3): img[...,c]=base[c]*tone[lab]
    hl=np.clip(1.0+0.25*(1-best/45.0),0.85,1.2); img*=hl[...,None]   # domed stones
    img[edge]=INK; Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(T+name+'.png')
def snowtex(name, W=1024, seed=5):
    r=random.Random(seed); im=Image.new('RGB',(W,W),(236,242,250)); d=ImageDraw.Draw(im)
    for k in range(26):   # soft drift bands (flat steps) with a thin ink contour on one side
        x=r.uniform(0,W); y=r.uniform(0,W); w=r.uniform(120,260); h=r.uniform(26,50)
        d.ellipse([x,y,x+w,y+h],fill=(206,218,240)); d.arc([x,y,x+w,y+h],200,340,fill=(90,80,130),width=8)
    for k in range(40):   # footprints
        x=r.uniform(0,W); y=r.uniform(0,W); d.ellipse([x,y,x+20,y+32],fill=(190,204,230),outline=(80,72,120),width=5)
    im.save(T+name+'.png')
def stoneblocks(im, wall_rgb_min=150, bh=84, bw=210, a=0.32, sw=4):   # r7: bigger blocks, thinner lighter seams (row 7 coverage)
    """facade: ink stone-block seams on the plain wall areas (pixels near the wall colour), outline windows by edge trace"""
    x=np.asarray(ink_trace(Image.fromarray(cv2.medianBlur(np.asarray(im.convert('RGB')),7)),lo=50,hi=130,w=4)).astype(np.float32); H,W_=x.shape[:2]   # r9: speckle removed before the trace (row 7: S05 coverage 13 %)
    g=np.asarray(cv2.medianBlur(np.asarray(im.convert('RGB')),7)).astype(np.float32); wall=(g.min(-1)>wall_rgb_min)&((g.max(-1)-g.min(-1))<70)
    wall=cv2.erode(wall.astype(np.uint8),np.ones((9,9),np.uint8))>0
    seam=np.zeros((H,W_),bool)
    for y in range(0,H,bh): seam[y:y+sw]=True
    for j,y in enumerate(range(0,H,bh)):
        off=(bw//2) if j%2 else 0
        for xx_ in range(off,W_,bw): seam[y:y+bh,xx_:xx_+sw]=True
    m=seam&wall; x[m]=x[m]*(1-a)+np.array(INK,np.float32)*a; return Image.fromarray(x.astype(np.uint8))
if __name__=='__main__':
    planks('wood_sth',(176,118,70),seed=1); planks('wood_dark',(120,78,48),seed=2); planks('lab_wall',(196,180,148),n=5,seed=4,sw=6)   # r7 (row 7 thin-ink coverage 9.3 % > Rick p95 6.8 %): fewer, thinner seams
    cobbles('cobbles_sth'); snowtex('snow')
    for n in ('wp_parlour','wp_talks','wp_hall','wp_club'): ink_trace(Image.open(O+n+'.png'),lo=30,hi=90,w=7,med=9).save(T+n+'.png')
    for n in ('facP0','facP1','facP2','facS0','facS1','facS2','facS3','facS4'): stoneblocks(Image.open(O+n+'.png'),wall_rgb_min=(120 if n.startswith('facS') else 150)).save(T+n+'.png')
    # sky (matrix row 4): saturated zenith blue to warm horizon, compressed into rows 0.2-0.6 that the street cameras see above the roofs
    for n in ('sky_paris','sky_sth'):
        H_=1024; W_=2048; a=np.zeros((H_,W_,3),np.float32); y=np.linspace(0,1,H_)[:,None]
        top=np.array([52,96,196],np.float32); mid=np.array([128,170,226],np.float32); hz=np.array([248,206,160],np.float32) if n=='sky_sth' else np.array([236,214,184],np.float32)
        t1=np.clip((y-0.15)/0.25,0,1); t2=np.clip((y-0.40)/0.22,0,1)
        col=top*(1-t1[...,None])+mid*t1[...,None]; col=col*(1-t2[...,None])+hz*t2[...,None]; a[:]=col
        im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(9)
        for k in range(9):   # flat inked cloud shapes (stepped, plum contour)
            cx=r.uniform(100,W_-100); cy=r.uniform(150,420); w=r.uniform(160,320)
            for j in range(4): ox=cx+(j-1.5)*w*0.28; d.ellipse([ox-w*0.22,cy-w*0.16,ox+w*0.22,cy+w*0.12],fill=(250,246,240),outline=(90,80,130),width=6)
            d.rectangle([cx-w*0.55,cy,cx+w*0.55,cy+w*0.12],fill=(250,246,240))
        im.save(T+n+'.png')
    print('INKTEX_OK')
