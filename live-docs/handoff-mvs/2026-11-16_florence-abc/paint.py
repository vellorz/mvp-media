# Hand-painted-look textures drawn in code (PIL + numpy). Output: /root/flo/tex/*.png
import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
T='/root/flo/tex/'; INK=(52,40,34)
def noise(w,h,s,seed):
    r=np.random.RandomState(seed); a=r.rand(max(2,h//s),max(2,w//s))
    return np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),np.float32)/255
def wash(w,h,rgb,amp=0.08,seed=0,grad=0.0):
    n=noise(w,h,64,seed)*0.6+noise(w,h,16,seed+1)*0.3+noise(w,h,4,seed+2)*0.1
    g=np.linspace(1+grad,1-grad,h)[:,None]
    a=np.array(rgb,np.float32)[None,None,:]*(1+(n[...,None]-0.5)*2*amp)*g[...,None]
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def strokes(im,n,col,seed,lmin=8,lmax=30,wid=2,alpha=60,ang=None):
    r=random.Random(seed); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for _ in range(n):
        x,y=r.uniform(0,im.width),r.uniform(0,im.height); L=r.uniform(lmin,lmax)
        a=ang if ang is not None else r.uniform(0,math.pi)
        a+=r.uniform(-0.2,0.2)
        d.line([x,y,x+L*math.cos(a),y+L*math.sin(a)],fill=col+(alpha,),width=wid)
    im.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'))
def jline(d,pts,w=3,col=INK,seed=0,j=1.2):
    r=random.Random(seed); q=[(x+r.uniform(-j,j),y+r.uniform(-j,j)) for x,y in pts]; d.line(q,fill=col,width=w,joint='curve')
def jrect(d,x0,y0,x1,y1,w=3,col=INK,seed=0,fill=None):
    if fill: d.rectangle([x0,y0,x1,y1],fill=fill)
    jline(d,[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],w,col,seed)
def shade_edges(im,amt=0.18,width=0.18):
    a=np.asarray(im,np.float32); h,w=a.shape[:2]
    y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None,:]
    v=1-amt*np.clip((width-np.minimum(np.minimum(x,1-x),np.minimum(y,1-y)))/width,0,1)
    return Image.fromarray(np.clip(a*v[...,None],0,255).astype(np.uint8))

# Duomo marble: white panels framed in green, pink inlays. one bay = 256 px wide; 8 bays
def marble(name='marble',W=2048,H=1024,seed=3,windows=True):
    im=wash(W,H,(233,226,208),0.06,seed,0.05); d=ImageDraw.Draw(im); r=random.Random(seed)
    G=(95,125,100); P=(196,150,140)
    for b in range(W//256):
        x0=b*256
        d.rectangle([x0,0,x0+22,H],fill=G); jline(d,[(x0,0),(x0,H)],3,seed=b); jline(d,[(x0+22,0),(x0+22,H)],3,seed=b+50)
        for k,(ya,yb) in enumerate([(40,330),(370,700),(740,990)]):
            jrect(d,x0+50,ya,x0+230,yb,12,G,b*10+k); jrect(d,x0+44,ya-6,x0+236,yb+6,3,seed=b*7+k)
            if k==1:
                jrect(d,x0+80,ya+40,x0+200,yb-40,3,seed=b+k,fill=P)
                if windows:
                    # tall arched blind window
                    d.rectangle([x0+108,ya+90,x0+172,yb-60],fill=(70,62,70)); d.pieslice([x0+108,ya+58,x0+172,ya+122],180,360,fill=(70,62,70))
                    jline(d,[(x0+108,yb-60),(x0+108,ya+90)],3,seed=b); jline(d,[(x0+172,yb-60),(x0+172,ya+90)],3,seed=b+1)
                    d.arc([x0+108,ya+58,x0+172,ya+122],180,360,fill=INK,width=3)
            else:
                d.ellipse([x0+105,(ya+yb)//2-35,x0+175,(ya+yb)//2+35],fill=P,outline=INK,width=3)
        d.rectangle([x0,0,x0+256,14],fill=G); d.rectangle([x0,H-14,x0+256,H],fill=G)
    strokes(im,900,(150,140,120),seed,6,26,2,40); im=im.filter(ImageFilter.GaussianBlur(0.6)); im.save(T+name+'.png')
def drum(W=2048,H=768,seed=5):
    im=wash(W,H,(232,224,206),0.06,seed,0.04); d=ImageDraw.Draw(im); G=(95,125,100)
    for b in range(8):
        x0=b*256
        d.rectangle([x0,0,x0+20,H],fill=G); jline(d,[(x0+20,0),(x0+20,H)],3,seed=b)
        jrect(d,x0+40,40,x0+236,H-40,10,G,b)
        cx,cy=x0+138,H//2; d.ellipse([cx-70,cy-70,cx+70,cy+70],fill=G); d.ellipse([cx-52,cy-52,cx+52,cy+52],fill=(46,40,48)); d.ellipse([cx-70,cy-70,cx+70,cy+70],outline=INK,width=3); d.ellipse([cx-52,cy-52,cx+52,cy+52],outline=INK,width=3)
        d.arc([cx-40,cy-40,cx+30,cy+30],200,260,fill=(150,140,150),width=6)
    strokes(im,500,(150,140,120),seed,6,26,2,40); im.filter(ImageFilter.GaussianBlur(0.6)).save(T+'drum.png')
def tiles(name='tiles',W=1024,H=1024,base=(176,92,62),seed=7,row=48,tw=40):
    im=wash(W,H,base,0.10,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for j in range(H//row+1):
        y=j*row; off=(j%2)*tw//2
        for i in range(-1,W//tw+1):
            x=i*tw+off; c=(lambda k:tuple(int(v*k) for v in base))(r.uniform(0.85,1.12))
            d.chord([x,y-row*0.2,x+tw,y+row*0.9],0,180,fill=c,outline=INK,width=2)
            d.arc([x+6,y,x+tw-6,y+row*0.6],20,160,fill=tuple(min(255,int(v*1.25)) for v in c),width=2)
    im.save(T+name+'.png')
def herring(name='herring',W=1024,H=1024,base=(184,98,64),seed=9):
    im=wash(W,H,(150,120,100),0.05,seed); d=ImageDraw.Draw(im); r=random.Random(seed); L,Wd=96,30
    for j in range(-2,H//L*2+3):
        for i in range(-2,W//(L)+3):
            x=i*L+(j%2)*L//2; y=j*L//2
            for k,(dx,dy) in enumerate([(L,0),(0,L)]):
                c=(lambda k:tuple(int(v*k) for v in base))(r.uniform(0.82,1.12))
                if k==0: d.rectangle([x,y,x+L-3,y+Wd-3],fill=c)
                else: d.rectangle([x,y,x+Wd-3,y+L-3],fill=c)
    strokes(im,600,(120,60,40),seed,5,20,2,50); im=shade_edges(im,0.0); im.filter(ImageFilter.GaussianBlur(0.5)).save(T+name+'.png')
def paving(W=2048,H=2048,seed=11):
    im=wash(W,H,(190,178,160),0.08,seed); d=ImageDraw.Draw(im); r=random.Random(seed); S=128
    for j in range(H//S):
        for i in range(W//S):
            c=(lambda k:tuple(int(v*k) for v in (190,178,160)))(r.uniform(0.88,1.08)); x,y=i*S+(j%2)*S//2,j*S
            jrect(d,x+3,y+3,x+S-3,y+S-3,3,(110,98,86),i*97+j,fill=c)
            if r.random()<0.12: jline(d,[(x+r.uniform(10,60),y+10),(x+r.uniform(30,90),y+60),(x+r.uniform(50,110),y+100)],2,(120,105,90),i+j)
    strokes(im,1500,(140,128,112),seed,6,24,2,45); im.save(T+'paving.png')
def floor(W=1024,H=1024,seed=13):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); S=128; r=random.Random(seed)
    for j in range(H//S):
        for i in range(W//S):
            c=[(226,218,204),(120,128,124),(196,150,140)][(i+j)%2 if (i//2+j//2)%2 else 2]
            d.rectangle([i*S,j*S,i*S+S,j*S+S],fill=c)
            d.polygon([(i*S+S/2,j*S+12),(i*S+S-12,j*S+S/2),(i*S+S/2,j*S+S-12),(i*S+12,j*S+S/2)],outline=INK,width=2)
            d.rectangle([i*S,j*S,i*S+S,j*S+S],outline=INK,width=3)
    a=np.asarray(im,np.float32)*(0.92+0.16*noise(W,H,64,seed)[...,None]); Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(T+'floor.png')
def plaster(name,base,W=1024,H=1024,seed=15,blocks=False):
    im=wash(W,H,base,0.09,seed,0.08); d=ImageDraw.Draw(im); r=random.Random(seed)
    if blocks:
        for j in range(H//64):
            for i in range(W//128+1):
                x=i*128+(j%2)*64; jrect(d,x,j*64,x+128,j*64+64,2,tuple(int(v*0.6) for v in base),i*31+j)
    strokes(im,700,tuple(int(v*0.8) for v in base),seed,8,30,3,40); im.save(T+name+'.png')
def house(name,wall,shut,seed,W=512,H=768,floors=4,cols=3,door=True):
    im=wash(W,H,wall,0.10,seed,0.10); d=ImageDraw.Draw(im); r=random.Random(seed)
    fh=(H-60)//floors
    for f in range(floors):
        for c in range(cols):
            cx=W*(c+0.5)/cols; y0=40+f*fh+fh*0.22; y1=y0+fh*0.5; wv=W/cols*0.34
            if door and f==floors-1 and c==cols//2:
                d.rectangle([cx-wv,y0-10,cx+wv,H],fill=(90,60,45)); jrect(d,cx-wv,y0-10,cx+wv,H,3,seed=c); continue
            d.rectangle([cx-wv*0.55,y0,cx+wv*0.55,y1],fill=(48,44,52))
            for sx in(-1,1):
                xa=cx+sx*wv*0.55; xb=cx+sx*wv*1.05
                d.rectangle([min(xa,xb),y0,max(xa,xb),y1],fill=shut)
                for k in range(5): d.line([min(xa,xb),y0+(y1-y0)*(k+0.5)/5,max(xa,xb),y0+(y1-y0)*(k+0.5)/5],fill=tuple(int(v*0.7) for v in shut),width=2)
                jrect(d,min(xa,xb),y0,max(xa,xb),y1,2,seed=f*9+c+sx)
            jrect(d,cx-wv*0.55,y0,cx+wv*0.55,y1,3,seed=f*7+c)
            d.rectangle([cx-wv*1.1,y1,cx+wv*1.1,y1+8],fill=tuple(min(255,int(v*1.1)) for v in wall)); jline(d,[(cx-wv*1.1,y1+8),(cx+wv*1.1,y1+8)],2,seed=f+c)
            if r.random()<0.35: d.ellipse([cx-wv*0.9,y1-6,cx+wv*0.9,y1+26],fill=(90,140,80),outline=INK,width=2)
    d.rectangle([0,0,W,26],fill=tuple(int(v*0.8) for v in wall)); jline(d,[(0,26),(W,26)],3,seed=seed)
    strokes(im,400,tuple(int(v*0.82) for v in wall),seed,8,30,3,45); shade_edges(im,0.15,0.08).save(T+name+'.png')
def sky(W=1024,H=2048,seed=17):
    y=np.linspace(0,1,H)[:,None,None]; top=np.array([96,142,190],np.float32); bot=np.array([236,214,178],np.float32)
    a=top*(1-y**0.8)+bot*(y**0.8); a=np.repeat(a,W,1); im=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); r=random.Random(seed)
    for k in range(7):
        cx,cy=r.uniform(0,W),r.uniform(H*0.15,H*0.6); s=r.uniform(60,140)
        blob=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(blob)
        for q in range(9):
            ox,oy=r.uniform(-2.2,2.2)*s,r.uniform(-0.5,0.3)*s; rr=s*r.uniform(0.5,0.9)
            bd.ellipse([cx+ox-rr,cy+oy-rr,cx+ox+rr,cy+oy+rr*0.8],fill=(250,246,240,255))
        sh=blob.filter(ImageFilter.GaussianBlur(4)); edge=blob.filter(ImageFilter.FIND_EDGES)
        under=Image.new('RGBA',(W,H),(0,0,0,0)); ud=ImageDraw.Draw(under)
        im=Image.alpha_composite(im,blob);
        tint=Image.new('RGBA',(W,H),(205,190,200,0)); m=np.asarray(blob)[...,3].astype(np.float32)/255
        g=np.clip((np.linspace(0,1,H)[:,None]-(cy/H))*18,0,1)*m*0.55
        t=np.zeros((H,W,4),np.uint8); t[...,0]=200;t[...,1]=186;t[...,2]=200;t[...,3]=(g*255).astype(np.uint8)
        im=Image.alpha_composite(im,Image.fromarray(t))
    im.convert('RGB').save(T+'sky.png')
def city(W=4096,H=1400,seed=19):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(seed)
    # far hills
    for k,(col,base_y,amp) in enumerate([((150,160,150),560,140),((120,140,110),700,110)]):
        pts=[(0,H)]+[(x,base_y-amp*(0.5+0.5*math.sin(x/(380+k*120)+k*2))*(0.8+0.2*math.sin(x/97))) for x in range(0,W+20,20)]+[(W,H)]
        d.polygon(pts,fill=col+(255,)); d.line(pts[1:-1],fill=INK+(255,),width=3)
        for _ in range(140):
            x=r.uniform(0,W); y=base_y-amp*(0.5+0.5*math.sin(x/(380+k*120)+k*2))+r.uniform(10,120)
            d.ellipse([x-9,y-22,x+9,y+4],fill=(70,95,70,255),outline=INK+(255,),width=2)  # cypress
    # rows of houses
    walls=[(222,196,150),(214,170,120),(230,214,180),(205,150,110),(226,190,140)]
    for row,(yb,hmin,hmax,wmin,wmax) in enumerate([(980,120,220,90,160),(1180,150,260,110,190),(1400,180,300,130,220)]):
        x=-20
        while x<W:
            w=r.uniform(wmin,wmax); h=r.uniform(hmin,hmax); c=r.choice(walls); c=tuple(int(v*(0.92+row*0.04)) for v in c)
            d.rectangle([x,yb-h,x+w,yb],fill=c+(255,),outline=INK+(255,),width=3)
            d.polygon([(x-8,yb-h),(x+w+8,yb-h),(x+w*0.7,yb-h-26),(x+w*0.3,yb-h-26)],fill=(170,86,58,255),outline=INK+(255,))
            for fy in range(int((h-30)//48)):
                for fx in range(int(w//40)):
                    wx=x+14+fx*40; wy=yb-h+24+fy*48
                    if wx+14<x+w-6: d.rectangle([wx,wy,wx+14,wy+22],fill=(60,52,58,255))
            x+=w+r.uniform(-6,4)
    # Palazzo Vecchio tower + Giotto-like campanile far
    for tx,th,tw in [(900,520,70),(3100,430,60)]:
        d.rectangle([tx,1000-th,tx+tw,1000],fill=(196,170,130,255),outline=INK+(255,),width=3)
        d.rectangle([tx-10,1000-th-40,tx+tw+10,1000-th],fill=(186,160,120,255),outline=INK+(255,),width=3)
        d.polygon([(tx,1000-th-40),(tx+tw,1000-th-40),(tx+tw/2,1000-th-90)],fill=(170,86,58,255),outline=INK+(255,))
    im=im.filter(ImageFilter.GaussianBlur(0.8)); im.save(T+'city.png')
def wood(W=512,H=512,seed=21,base=(150,104,70)):
    im=wash(W,H,base,0.10,seed); d=ImageDraw.Draw(im)
    for j in range(0,H,64):
        jline(d,[(0,j),(W,j)],3,seed=j)
        for _ in range(6):
            y=j+random.Random(j+_).uniform(8,56); d.line([0,y,W,y+random.Random(_).uniform(-4,4)],fill=tuple(int(v*0.8) for v in base),width=2)
    im.save(T+'wood.png')
def wallpaper(W=1024,H=1024,seed=23):
    im=wash(W,H,(190,200,180),0.05,seed); d=ImageDraw.Draw(im)
    for i in range(0,W,64): d.rectangle([i,0,i+18,H],fill=(176,188,168))
    for j in range(0,H,128):
        for i in range(32,W,128): d.ellipse([i-8+(j//128%2)*64,j+50,i+8+(j//128%2)*64,j+66],fill=(160,120,110))
    strokes(im,500,(150,160,140),seed,8,24,2,40); im.save(T+'wallpaper.png')
def section(W=1024,H=1024,seed=25):
    im=wash(W,H,(168,150,128),0.10,seed); d=ImageDraw.Draw(im); r=random.Random(seed)
    for j in range(H//48):
        x=-r.uniform(0,60)
        while x<W:
            w=r.uniform(50,110); c=(lambda k:tuple(int(v*k) for v in (178,160,136)))(r.uniform(0.85,1.1))
            jrect(d,x,j*48,x+w,j*48+48,2,(90,78,64),int(x)+j,fill=c); x+=w
    im.save(T+'section.png')
def cloud(W=1024,H=512,seed=31):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(seed)
    bl=[(r.uniform(200,824),r.uniform(220,330),r.uniform(90,170)) for _ in range(8)]
    for x,y,rr in bl: d.ellipse([x-rr-6,y-rr*0.8-6,x+rr+6,y+rr*0.8+6],fill=INK+(255,))
    for x,y,rr in bl: d.ellipse([x-rr,y-rr*0.8,x+rr,y+rr*0.8],fill=(250,246,238,255))
    for x,y,rr in bl: d.chord([x-rr*0.9,y-rr*0.7,x+rr*0.9,y+rr*0.75],30,150,fill=(222,214,226,255))
    im.save(T+'cloud.png')
def banner(W=256,H=768,seed=33):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    pts=[(10,10),(246,10),(246,680),(128,760),(10,680)]
    d.polygon(pts,fill=(150,40,40,255)); d.line(pts+[pts[0]],fill=INK+(255,),width=8)
    d.rectangle([30,30,226,660],outline=(214,176,90,255),width=10)
    d.polygon([(128,200),(180,300),(128,400),(76,300)],fill=(214,176,90,255),outline=INK+(255,))
    d.ellipse([98,430,158,490],fill=(214,176,90,255),outline=INK+(255,),width=4); im.save(T+'banner.png')
def fresco(W=1024,H=768,seed=35):
    im=wash(W,H,(214,190,150),0.10,seed,0.06); d=ImageDraw.Draw(im)
    d.rectangle([60,400,W-60,H-60],fill=(150,170,120)); d.ellipse([60,300,W-60,520],fill=(150,170,120))
    for k in range(5):
        x=140+k*180; d.ellipse([x-80,170,x+80,330],outline=(220,180,70),width=8); d.ellipse([x-50,250,x+50,350],fill=(240,230,215),outline=INK,width=6)
        d.polygon([(x-70,560),(x+70,560),(x+50,350),(x-50,350)],fill=[(120,50,50),(70,80,120),(150,110,60),(90,110,80),(140,70,90)][k],outline=INK)
    d.rectangle([20,20,W-20,H-20],outline=(120,60,40),width=24)
    strokes(im,600,(120,100,80),seed,8,26,3,40); im.save(T+'fresco.png')
if __name__=='__main__':
    marble(); drum(); tiles(); herring(); paving(); floor()
    plaster('plaster',(226,206,170),seed=15); plaster('stone',(180,168,150),seed=16,blocks=True)
    for i,(w,s) in enumerate([((222,190,140),(90,120,90)),((214,160,118),(110,80,60)),((232,214,178),(80,110,120)),((205,150,110),(120,90,70)),((226,200,150),(70,100,80))]): house(f'house{i}',w,s,30+i,floors=3+i%2)
    sky(); city(); wood(); wallpaper(); section(); cloud(); banner(); fresco()
    print('PAINT_OK')
