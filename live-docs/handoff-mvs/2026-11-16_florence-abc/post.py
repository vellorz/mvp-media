import numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/root/proof'); from grade import grade
V=sys.argv[1]; F0,F1=int(sys.argv[2]),int(sys.argv[3])
FR=f'/root/flo/frames/{V}'; OUT=f'/root/flo/final/{V}'; os.makedirs(OUT,exist_ok=True)
def ld(cam,f): return np.asarray(Image.open(f'{FR}/{cam}/f_{f:04d}.png').convert('RGB'),dtype=np.float32)/255
def ss(a): return a*a*(3-2*a)
segs=[('camA',0,98),('camB',84,152),('camC',136,262),('camD',248,314)]
dis=[(84,98,'camA','camB'),(136,152,'camB','camC'),(248,262,'camC','camD')]
def base(f):
    for a,b,c1,c2 in dis:
        if a<=f<=b:
            t=ss((f-a)/(b-a)); return (1-t)*ld(c1,f)+t*ld(c2,f), (t if c2=='camD' else 0.0)
    for cam,a,b in segs:
        if a<=f<=b: return ld(cam,f),(1.0 if cam=='camD' else 0.0)
# captions: phrase groups, VO sits at +0.10 s in the mix
caps=[(0.10,'Florence built'),(0.90,'a cathedral'),(1.52,'with a hole'),(2.34,'in the roof.'),(3.10,'Nobody'),(3.40,'could close it.'),
      (4.56,'Then a goldsmith'),(5.44,'stacked'),(5.80,'four million'),(6.78,'bricks,'),(7.18,'with no support!'),
      (8.72,'Florence.'),(9.44,'On your wall.')]
CEND=10.35
font=ImageFont.truetype('/root/mvp-media/engine/cartoon-3d/project/public/havasu/fonts/Montserrat.ttf',104)
try: font.set_variation_by_name('ExtraBold')
except Exception as e: print('font var',e)
def caption(f):
    t=f/30+2/30; cur=None
    for s,tx in caps:
        if t>=s: cur=tx
    return None if t>CEND else cur
for f in range(F0,F1+1):
    img,dw=base(f); g=grade(img)
    if dw>0:  # poster shot stays colour-true (vignette only)
        H,W=img.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2*0.85+((yy-H/2)/(H/2))**2)
        gd=np.clip(img*(1-0.22*np.clip(r-0.45,0,1)**1.6)[...,None],0,1); g=(1-dw)*g+dw*gd
    im=Image.fromarray((g*255+0.5).astype(np.uint8)); tx=caption(f)
    if tx:
        d=ImageDraw.Draw(im); W,H=im.size; y=int(H*(0.90 if f>=248 else 0.717))
        d.text((W//2,y),tx,font=font,fill=(255,255,255),stroke_width=9,stroke_fill=(0,0,0),anchor='ms')
    im.save(f'{OUT}/f_{f:04d}.png',compress_level=1)
print('POST_DONE',V,F0,F1)
