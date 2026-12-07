"""G71 back-of-head hair mass (Rick #11 8.8 s, #12 16.5 s, #19 34 s, #01 61.7 s): a haired character seen from behind shows the hair
colour over the back of the head down to a style line; bald / hat-only characters stay a plain disc (#04 chef and captain, #23 top hat).
Patch for cast.py's 'backview' head (round 6), applied to the finished back image. Texture frame: egg centre (512,540), r 405x391 in 1024.
usage: python3 backhair71.py IN.png OUT.png R,G,B STYLE     STYLE = crop|full|long|bun|bald"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
STYLE_LINE={'crop':0.10,'full':0.62,'long':0.95,'bun':0.62,'bald':None}   # lower edge of the hair mass, in disc radii below the centre
def paint(im,hair,style,gloss=True):
    if STYLE_LINE.get(style) is None: return im
    W,H=im.size; s=W/1024; cx,cy,rx,ry=512*s,540*s,405*s,391*s
    A=np.asarray(im.convert('RGBA')).astype(np.float32)
    L=A[...,:3].mean(-1); a=A[...,3]
    yy,xx=np.mgrid[0:H,0:W]; X=(xx-cx)/rx; Y=(yy-cy)/ry; inside=(X**2+Y**2)<0.93**2   # stay inside the ink ring
    skin=inside&(L>150)&(a>200)
    yl=STYLE_LINE[style]
    if style in ('full','bun','long'):   # rounded nape: the edge dips at the centre like Rick #19
        edge=yl+0.12*(1-np.clip(np.abs(X)/0.8,0,1)**2)
    else: edge=np.full_like(X,yl)        # crop: straight line (Rick #12)
    m=skin&(Y<edge)
    hc=np.array(hair[:3],np.float32); sh=hc*0.80
    f=np.clip((X+0.9)/1.4,0,1)[...,None]; col=sh+(hc-sh)*f   # soft shadow toward the left, like the face disc ramp
    A[...,:3]=np.where(m[...,None],col,A[...,:3])
    out=Image.fromarray(A.clip(0,255).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(out)
    # ink line along the hair edge (Rick draws it), and a soft gloss arc near the crown (#11, #19)
    ys=cy+edge*ry
    pts=[(x,float(ys[int(min(H-1,max(0,ys[0,int(x)]))),int(x)])) for x in np.linspace(cx-rx,cx+rx,90)]
    pts=[(x,y) for x,y in pts if ((x-cx)/rx)**2+((y-cy)/ry)**2<0.93**2]
    # no ink on the hair edge: Rick #12/#19 show only the colour boundary
    if gloss:
        g=tuple(int(min(255,c*1.35+40)) for c in hair[:3])+(255,)
        d.arc([cx-rx*0.62,cy-ry*0.78,cx+rx*0.30,cy-ry*0.05],200,250,fill=g,width=max(2,int(16*s)))
    if style=='bun':
        r=rx*0.30; d.ellipse([cx-r,cy-ry*1.02-r*1.4,cx+r,cy-ry*1.02+r*0.6],fill=tuple(hair[:3])+(255,),outline=(36,25,30,255),width=max(2,int(14*s)))
    return out
def hair_from_front(front):
    """sample the drawn hair colour from the front head texture (cast.json 'hair' can differ from what the trace painted: teacher
    json (70,48,32) vs drawn (35,32,38)); top band of the disc, dark opaque pixels"""
    A=np.asarray(Image.open(front).convert('RGBA')).astype(int); W=A.shape[1]; s=W/1024
    r=A[int(160*s):int(260*s),int(350*s):int(700*s)]; m=(r[...,3]>200)&(r[...,:3].max(-1)<200)&((r[...,:3].max(-1)-r[...,:3].min(-1))>4)
    return [int(v) for v in np.median(r[m][:,:3],0)] if m.sum()>50 else None
if __name__=='__main__':
    im=Image.open(sys.argv[1]); col=sys.argv[3]
    hc=hair_from_front(col[5:]) if col.startswith('auto:') else [int(v) for v in col.split(',')]
    print('hair',hc); paint(im,hc,sys.argv[4]).save(sys.argv[2])
