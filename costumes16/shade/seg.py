import cv2,numpy as np
from scipy import ndimage as ndi
def lab(rgb):
    l=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.float32); return l[...,0]*100/255,l[...,1]-128,l[...,2]-128
def segment(rgb,seed,abtol=22,close=5):
    L,a,b=lab(rgb); C=np.hypot(a,b); H,W=L.shape; sx,sy=seed
    ys,xs=slice(max(0,sy-6),sy+7),slice(max(0,sx-6),sx+7)
    Ls,as_,bs=np.median(L[ys,xs]),np.median(a[ys,xs]),np.median(b[ys,xs])
    ink=(L<16)|((L<0.55*Ls)&(C<16))
    ok=(~ink)&(np.hypot(a-as_,b-bs)<abtol)&(np.abs(L-Ls)<40)
    ok=ndi.binary_opening(ok,iterations=1)
    lbl,n=ndi.label(ok); k=lbl[sy,sx]
    if k==0:
        d=ndi.distance_transform_edt(lbl==0,return_indices=True)[1]; k=lbl[d[0][sy,sx],d[1][sy,sx]]
    base=lbl==k
    r=ndi.binary_closing(base,structure=np.ones((3,3)),iterations=close); r=ndi.binary_fill_holes(r)
    base=r&ok
    return r,base
