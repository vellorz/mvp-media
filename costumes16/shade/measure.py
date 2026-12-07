"""C16 torso shading probe. Box (window-relative) -> garment base pixels (dominant ab cluster, not ink) -> per-row u across the garment's own extent,
v across the box; L normalised by the torso median (percent). Map 10 u bins x 9 v bins."""
import json,sys,cv2,numpy as np
from PIL import Image
from scipy import ndimage as ndi
NU,NV=10,9
def lab(rgb):
    l=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.float32); return l[...,0]*100/255,l[...,1]-128,l[...,2]-128
def probe(rgb,alpha=None,abtol=26):
    L,a,b=lab(rgb); C=np.hypot(a,b); H,W=L.shape
    valid=np.ones_like(L,bool) if alpha is None else alpha>200
    ink=(L<18)|((L<40)&(C<12)&(np.median(L[valid])>45))
    ok=valid&~ink
    A,B=a[ok],b[ok]; Hh,xe,ye=np.histogram2d(A,B,bins=36,range=[[-90,90],[-90,90]]); i,j=np.unravel_index(Hh.argmax(),Hh.shape)
    a0,b0=(xe[i]+xe[i+1])/2,(ye[j]+ye[j+1])/2
    base=ok&(np.hypot(a-a0,b-b0)<abtol)
    base=ndi.binary_opening(base,iterations=1)
    lbl,n=ndi.label(base)
    if n>1:   # keep components with >=5% of the largest (drop stray background specks)
        sz=ndi.sum(base,lbl,range(1,n+1)); keep=np.isin(lbl,1+np.nonzero(sz>=0.05*sz.max())[0]); base=keep
    med=np.median(L[base]); M=np.full((NV,NU),np.nan); cnt=np.zeros((NV,NU))
    ys=np.nonzero(base.any(1))[0]; ytop,ybot=ys.min(),ys.max()
    acc=[[[] for _ in range(NU)] for _ in range(NV)]
    for y in range(ytop,ybot+1):
        xs=np.nonzero(base[y])[0]
        if len(xs)<8: continue
        xl,xr=xs.min(),xs.max(); u=(xs-xl)/max(1,xr-xl); v=(y-ytop)/max(1,ybot-ytop)
        iv=min(NV-1,int(v*NV)); iu=np.minimum(NU-1,(u*NU).astype(int))
        for k in range(NU): sel=iu==k; acc[iv][k].extend(L[y,xs[sel]].tolist())
    for iv in range(NV):
        for k in range(NU):
            if len(acc[iv][k])>=6: M[iv,k]=(np.median(acc[iv][k])/med-1)*100
    return dict(map=M,med=float(med),chroma=float(np.median(C[base])),a0=float(a0),b0=float(b0),frac=float(base.mean()))
def stats(M):
    lr=np.nanmean(M[:,7:9])-np.nanmean(M[:,1:3]); tb=np.nanmean(M[1:3,2:8])-np.nanmean(M[6:8,2:8])
    edge=np.nanmean(np.r_[M[1:8,0],M[1:8,-1]])-np.nanmean(M[1:8,4:6]); hem=np.nanmean(M[8,2:8])-np.nanmean(M[3:6,2:8])
    top=np.nanmean(M[0,2:8])-np.nanmean(M[3:6,2:8])
    rng=np.nanpercentile(M,95)-np.nanpercentile(M,5)
    return dict(lr=lr,tb=tb,edge=edge,hem=hem,top=top,rng=rng)
if __name__=='__main__':
    S=json.load(open('seeds.json')); B=json.load(open('boxes.json')); WN={}
    res={}
    for k,bx in B.items():
        f=k.split(':')[0]; im=Image.open('rk/%s.png'%f).convert('RGB'); W,H=im.size
        hw,hh=0.22,0.16; X0=max(0,int((S[k][0]-hw)*W)); X1=min(W,int((S[k][0]+hw)*W)); Y0=max(0,int((S[k][1]-hh)*H)); Y1=min(H,int((S[k][1]+hh)*H))
        ww,wh=X1-X0,Y1-Y0; c=im.crop((X0+int(bx[0]*ww),Y0+int(bx[1]*wh),X0+int(bx[2]*ww),Y0+int(bx[3]*wh)))
        c.save('rkcrop/%s.png'%k.replace(':','_'))
        r=probe(np.asarray(c)); r.update(stats(r['map'])); res[k]=r
    json.dump({k:{kk:(vv.tolist() if hasattr(vv,'tolist') else vv) for kk,vv in v.items()} for k,v in res.items()},open('rick_probe.json','w'),indent=0)
    for k,r in res.items(): print('%-12s med %5.1f C %5.1f lr %+5.1f tb %+5.1f edge %+5.1f hem %+5.1f rng %4.1f frac %.2f'%(k,r['med'],r['chroma'],r['lr'],r['tb'],r['edge'],r['hem'],r['rng'],r['frac']))
