"""python3 measure_asset.py out.exr -> per-material lit/shade metrics (same metric as Rick patches).
Simulates the YouTube path: render 720x1280 -> JPEG q85 before measuring."""
import os as _os; W=_os.environ.get('ALIB_WORK','/home/user/alib'); RK=_os.environ.get('RICK_FRAMES','/home/user/rk')
import sys,json,numpy as np,cv2,OpenEXR
sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__))); from patchmeas import meas
def load(exr):
    f=OpenEXR.File(exr); ch=f.parts[0].channels
    g=lambda k: np.asarray(ch['ViewLayer.'+k].pixels)
    idx=g('IndexMA.X'); n=np.stack([g('Normal.X'),g('Normal.Y'),g('Normal.Z')],-1)
    png=cv2.imread(exr[:-4]+'.png'); ok,enc=cv2.imencode('.jpg',png,[cv2.IMWRITE_JPEG_QUALITY,85]); img=cv2.imdecode(enc,1)
    sd,names=open(exr+'.sun').read().split('\n')[:2]; sd=np.array(list(map(float,sd.split())))
    names=dict(x.split(':',1) for x in names.split()); return img,idx,n,sd,names
def run(exr):
    img,idx,n,sd,names=load(exr); out={}
    ndl=(n*sd).sum(-1)
    for k,nm in names.items():
        k=int(k)
        if nm.startswith('ld_'): continue
        m=np.round(idx)==k
        m=cv2.erode(m.astype(np.uint8),np.ones((5,5),np.uint8))>0
        for side,sel in (('lit',ndl>0.35),('shade',ndl<0.0)):
            mm=m&sel
            if mm.sum()<400: continue
            ys,xs=np.where(mm)
            # measure on largest-content rectangle approx: use masked stats directly
            sub=img.copy(); res=masked(img,mm)
            res['px']=int(mm.sum()); out[f'{nm}|{side}']=res
    return out
def masked(img,mm):
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    L=lab[...,0]*100/255; a=lab[...,1]-128; b=lab[...,2]-128; C=np.sqrt(a*a+b*b)
    gimg=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(np.float32)
    hfm=np.abs(gimg-cv2.GaussianBlur(gimg,(0,0),2)); mfm=np.abs(cv2.GaussianBlur(gimg,(0,0),2)-cv2.GaussianBlur(gimg,(0,0),8))
    inner=cv2.erode(mm.astype(np.uint8),np.ones((17,17),np.uint8))>0   # keep filters off the edges
    if inner.sum()<200: inner=mm
    Lm=L[mm]
    return dict(L=float(np.median(Lm)),C=float(np.median(C[mm])),Lsd=float(L[inner].std()),hf=float(hfm[inner].mean()),mf=float(mfm[inner].mean()),
                spec=float((Lm>np.percentile(Lm,50)+25).mean()),hue=float(np.degrees(np.arctan2(np.median(b[mm]),np.median(a[mm])))))
if __name__=='__main__':
    print(json.dumps(run(sys.argv[1]),indent=1))
