# coarse alpha grids (GX x GY cells, cell opaque if >=25% of its pixels alpha>128) for every card texture -> alphagrid.json
import glob,os,json,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
GX,GY=32,32
def one(f):
    try:
        a=np.asarray(Image.open(f).getchannel('A'))>128
    except Exception: return None
    H,W=a.shape; g=np.zeros((GY,GX),bool)
    ys=np.linspace(0,H,GY+1).astype(int); xs=np.linspace(0,W,GX+1).astype(int)
    for j in range(GY):
        r=a[ys[j]:ys[j+1]]
        for i in range(GX):
            c=r[:,xs[i]:xs[i+1]]; g[j,i]=c.mean()>=0.25 if c.size else False
    return os.path.basename(f), ''.join('1' if v else '0' for v in g.ravel())
fs=sorted(glob.glob('/root/cc/tex/*.png'))
out={}
with ProcessPoolExecutor(4) as ex:
    for r in ex.map(one,fs,chunksize=64):
        if r: out[r[0]]=r[1]
json.dump({'GX':GX,'GY':GY,'g':out},open('/root/cc/clipchk/alphagrid.json','w')); print(len(out))
