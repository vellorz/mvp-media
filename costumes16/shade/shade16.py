"""C16 garment shading (Rick-measured, costume thread Dec 7 2026). Drop-in for cast._shade411(im,gm,c,y0,w0,w1,y1).
MEASURED on 28 Rick torsos (13 videos, #03-#25; probe measure.py; C16_SHADE.md):
  key light from SCREEN-LEFT in 86 % (0 % right): the lit 60 % of the torso is flat (+1..0 % L), then a soft core shadow over the
  right third (-3 % at u .65, -8 % at .75, -19 % at .85, -22 % at .95), a lit left edge (+8..12 % L in the outer 10 %),
  hem darker by ~3-5 %. Ours (_shade411): linear ramp lit from the RIGHT, 19 % total, no edge or hem term, amber rim on the right.
Shading is applied per ROW across the garment's own width (follows the capsule outline = cylinder), in Lab L only (a/b kept, so dark and
saturated clothes keep their colour: rule 603). cast.json "shade16_side":"R" mirrors a card that is always seen mirrored.
Switch: SHADE16=1 in the environment, then shade16.apply(cast) (apply(cast, force=True) ignores the env)."""
import os, numpy as np, cv2
from PIL import Image
P=dict(core=0.25, c0=0.55, c1=0.98, rim=0.12, rimw=0.24, hem=0.045, h0=0.80)
def _ss(e0,e1,x): t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
def profile(u):
    """L multiplier across the garment (u=0 lit edge .. 1 shadow edge)"""
    return 1.0 - P['core']*_ss(P['c0'],P['c1'],u) + P['rim']*(1-_ss(0.0,P['rimw'],u))
def shade16(im,gm,c,y0,w0,w1,y1):
    A=np.asarray(im).copy(); g=np.asarray(gm)>0; H,W=g.shape
    rows=np.nonzero(g.any(1))[0]
    if len(rows)==0: return im
    F=np.ones((H,W),np.float32); side=(c or {}).get('shade16_side',os.environ.get('SHADE16_SIDE','L'))
    yt,yb=rows[0],rows[-1]; xs=np.arange(W)
    for y in rows:
        cx=np.nonzero(g[y])[0]; xl,xr=cx[0],cx[-1]
        if xr-xl<4: continue
        u=np.clip((xs-xl)/(xr-xl),0,1)
        if side=='R': u=1-u
        v=(y-yt)/max(1,yb-yt)
        F[y]=profile(u)*(1-P['hem']*_ss(P['h0'],1.0,v))
    rgb=A[...,:3].astype(np.float32)/255; lab=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB)
    lab[...,0]=np.where(g,np.clip(lab[...,0]*F,0,100),lab[...,0])
    out=np.clip(cv2.cvtColor(lab,cv2.COLOR_LAB2RGB)*255+0.5,0,255).astype(np.uint8)
    A[...,:3]=np.where(g[...,None],out,A[...,:3])
    return Image.fromarray(A,'RGBA')
def apply(cast, force=False):
    if force or os.environ.get('SHADE16')=='1':
        cast._shade411_orig=getattr(cast,'_shade411_orig',cast._shade411); cast._shade411=shade16; return True
    return False
