import sys, os, numpy as np, cv2
sys.path[:0]=['/root/fq','/root/cc/src','/root/cc/kits/c16b','/root/cc/kits/faces154']; os.chdir('/root/cc/src')
os.environ.setdefault('HAIR16','1'); os.environ.setdefault('GLASSES16','1')
import cast, hair16, glasses16, faces152, face2
faces152.apply(cast, chars=tuple(cast.C)); hair16.apply(cast); glasses16.apply(cast); F2=face2.apply(cast)
def arr(im): return np.asarray(im.convert('RGBA')).astype(np.int16)
out=[]
for item in sys.argv[2:]:
    n,fk=item.split(':')
    A=arr(cast.head(n,fk)); sv=face2.build
    def b(key,**P):
        t=sv(key,**P); return dict(t,polys=[dict(p,fill=[250,244,241]) for p in t['polys']]) if t else t
    face2.build=b
    try: B=arr(cast.head(n,fk))
    finally: face2.build=sv
    V=(np.abs(A-B).sum(-1)>60)
    dk=(B[...,:3].sum(-1)<330)&(B[...,3]>128)
    dist=cv2.distanceTransform((~dk).astype(np.uint8),cv2.DIST_L2,3)
    Fe=V&(A[...,:3].sum(-1)<330)
    im=A[...,:3].astype(np.uint8).copy()
    bad=Fe&(dist<6); im[bad]=[255,0,0]
    ys,xs=np.nonzero(bad)
    for y,x in zip(ys[::20],xs[::20]): cv2.circle(im,(int(x),int(y)),25,(255,0,0),3)
    out.append(cv2.resize(im,(im.shape[1]//3,im.shape[0]//3)))
h=max(o.shape[0] for o in out); out=[np.pad(o,((0,h-o.shape[0]),(0,0),(0,0))) for o in out]
cv2.imwrite(sys.argv[1],np.hstack(out)[...,::-1])
