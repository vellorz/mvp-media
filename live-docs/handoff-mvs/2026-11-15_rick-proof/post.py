import numpy as np, os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/root/proof'); from grade import grade
FR='/root/proof/frames'; OUT='/root/proof/final'; os.makedirs(OUT,exist_ok=True)
def ld(cam,f): return np.asarray(Image.open(f'{FR}/{cam}/f_{f:04d}.png').convert('RGB'),dtype=np.float32)/255
def ss(a): return a*a*(3-2*a)
segs=[('camA',0,94),('camC',86,158),('camB',150,232),('camD',222,299)]
dis=[(86,94,'camA','camC'),(150,158,'camC','camB'),(222,232,'camB','camD')]
def base(f):
    for a,b,c1,c2 in dis:
        if a<=f<=b:
            t=ss((f-a)/(b-a)); return (1-t)*ld(c1,f)+t*ld(c2,f), (c2 if t>0.5 else c1), t if c2=='camD' else (1.0 if c1=='camD' else 0.0)
    for cam,a,b in segs:
        if a<=f<=b and not any(x<=f<=y for x,y,_,_ in dis): return ld(cam,f),cam,(1.0 if cam=='camD' else 0.0)
    raise Exception(f)
# captions: (start_s, text) shown from 2 frames before the word
caps=[(0.15,'Venice built'),(0.77,'this church'),(1.27,'on a million'),(2.05,'tree trunks,'),(3.15,'hammered'),(3.49,'straight into'),(4.27,'the mud.'),(5.15,'Centuries'),(5.53,'later?'),(6.51,'Still standing.'),(7.83,'Venice.'),(8.45,'Now on'),(9.05,'your wall.')]
CEND=9.75
font=ImageFont.truetype('/root/mvp-media/engine/cartoon-3d/project/public/havasu/fonts/Montserrat.ttf',104)
try: font.set_variation_by_name('ExtraBold')
except Exception as e: print('font var',e)
def caption(f):
    t=f/30+2/30; cur=None
    for s,tx in caps:
        if t>=s: cur=tx
    if t>CEND: cur=None
    return cur
for f in range(0,300):
    img,cam,dw=base(f)
    g=grade(img)
    if dw>0:  # poster shot: keep the product colour-true (vignette only)
        H,W=img.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2*0.85+((yy-H/2)/(H/2))**2)
        gd=np.clip(img*(1-0.22*np.clip(r-0.45,0,1)**1.6)[...,None],0,1)
        g=(1-dw)*g+dw*gd
    im=Image.fromarray((g*255+0.5).astype(np.uint8))
    tx=caption(f)
    if tx:
        d=ImageDraw.Draw(im); W,H=im.size
        y=int(H*(0.885 if f>=222 else 0.717))
        d.text((W//2,y),tx,font=font,fill=(255,255,255),stroke_width=9,stroke_fill=(0,0,0),anchor='ms')
    im.save(f'{OUT}/f_{f:04d}.png',compress_level=1)
print('post done')
