"""Rick-style head turn in-betweens: treat the front and back head textures as the two hemispheres of a sphere and
rotate it about the vertical axis (orthographic). Front features slide + compress toward the far edge while the back
(hair) hemisphere wipes in from the near edge with an elliptical terminator, as in Rick #11 8.6 s and #13 0.7 s.
usage: python3 sphere.py FRONT.png BACK.png OUT_PREFIX deg1,deg2,...   (positive deg = turns to screen right)"""
import sys,numpy as np
from PIL import Image
F=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32)
B=np.asarray(Image.open(sys.argv[2]).convert('RGBA').resize((F.shape[1],F.shape[0]))).astype(np.float32)
H,W=F.shape[:2]; cx,cy,rx,ry=512*W/1024,540*H/1024,405*W/1024,391*H/1024
inset=float(sys.argv[5]) if len(sys.argv)>5 else 26*W/1024   # ink ring kept from the front texture
rx,ry=rx-inset,ry-inset
yy,xx=np.mgrid[0:H,0:W]; X=(xx-cx)/rx; Y=(yy-cy)/ry; R2=X**2+Y**2
inner=R2<1
Z=np.sqrt(np.clip(1-R2,0,1))
from PIL import ImageFilter
def shadefield(T):
    L=T[...,:3].mean(-1); ch=T[...,:3].max(-1)-T[...,:3].min(-1); sk=(L>170)&(ch<40)&inner
    ref=np.percentile(L[sk],98); f=np.where(sk,L/ref,np.nan)
    # fill non-skin with the row/column-smoothed skin factor
    from scipy.ndimage import uniform_filter
    a=uniform_filter(np.nan_to_num(f,nan=0).astype(np.float32),51); b=uniform_filter(sk.astype(np.float32),51)
    g=np.where(b>0.02,a/np.maximum(b,1e-3),1.0); return np.where(sk,f,g).clip(0.6,1.0)
SF=shadefield(F); SB=shadefield(B)
F[...,:3]=F[...,:3]/SF[...,None]; B[...,:3]=B[...,:3]/SB[...,None]
for d in sys.argv[4].split(','):
    t=np.radians(float(d)); c,s=np.cos(t),np.sin(t)
    # view point (X,Y,Z) on the turned sphere -> body coords: rotate back by -t about Y
    Xb=np.clip(X*c+Z*s,-0.985,0.985); Zb=-X*s+Z*c
    front=Zb>=0
    rr=np.sqrt(Xb**2+Y**2)+1e-6; rs=np.where(rr<0.86,rr,0.86+(rr-0.86)*0.45); Xb=Xb*rs/rr; Ys=Y*rs/rr
    # front texture: orthographic, sample at (Xb,Y); back texture is drawn as seen from behind (mirror x)
    sxF=np.clip(cx+Xb*rx,0,W-1); sxB=np.clip(cx-Xb*rx,0,W-1); sy=np.clip(cy+Ys*ry,0,H-1)
    def samp(T,sx):
        x0=np.floor(sx).astype(int); fx=(sx-x0)[...,None]; x1=np.clip(x0+1,0,W-1); y0=np.round(sy).astype(int)
        return T[y0,x0]*(1-fx)+T[y0,x1]*fx
    O=F.copy(); m=inner&front; O[m]=samp(F,sxF)[m]; m2=inner&~front; O[m2]=samp(B,sxB)[m2]; O[...,:3]*=SF[...,None]
    # soft terminator: back pixels that are cream stay cream; nothing else to do (Rick draws no line on the terminator)
    Image.fromarray(O.clip(0,255).astype(np.uint8)).save(f'{sys.argv[3]}_{int(float(d)):+04d}.png')
print('ok')
