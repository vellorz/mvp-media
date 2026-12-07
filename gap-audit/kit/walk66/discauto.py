# discauto.py LABEL : after autohead.py, segment the head disc each frame by its own skin colour (adaptive), fill holes,
# measure disc width (max row extent), bottom y, top y. Width is robust to expressions and turns (a disc stays a disc),
# so width change = real squash/stretch. Writes LABEL_disc.json, prints width stats over the confident run.
import sys,json,glob,numpy as np
from PIL import Image
from scipy import ndimage as ndi
lab=sys.argv[1]; D=f'/root/g61/heads/{lab}'; d=json.load(open(D+'_hs.json')); T=d['track']; W0=d['box'][2]
fs=sorted(glob.glob(D+'/*.png')); out=[]
for o in T:
    a=np.asarray(Image.open(fs[o['f']]).convert('RGB')).astype(np.float32); H_,W_,_=a.shape
    x,y=int(o['x']),int(o['y']); r=int(W0*0.5*np.sqrt(o['sx']*o['sy']))
    y0,y1,x0,x1=max(0,y-2*r),min(H_,y+2*r),max(0,x-2*r),min(W_,x+2*r); sub=a[y0:y1,x0:x1]
    cy,cx=y-y0,x-x0; core=sub[max(0,cy-r//3):cy+r//3,max(0,cx-r//3):cx+r//3].reshape(-1,3)
    br=core.sum(1); col=np.median(core[br>=np.percentile(br,50)],0)
    m=np.sqrt(((sub-col)**2).sum(2))<42
    m=ndi.binary_opening(m,iterations=1); lab_,n=ndi.label(m)
    if n==0: out.append(None); continue
    # component with most pixels inside the central circle
    yy,xx=np.ogrid[:sub.shape[0],:sub.shape[1]]; ring=(yy-cy)**2+(xx-cx)**2<(0.6*r)**2
    cnt=np.bincount(lab_[ring].ravel(),minlength=n+1); cnt[0]=0; k=int(np.argmax(cnt))
    if cnt[k]==0: out.append(None); continue
    c=ndi.binary_fill_holes(lab_==k); ys,xs=np.nonzero(c)
    rows=[(xs[ys==v].max()-xs[ys==v].min()) for v in range(ys.min(),ys.max()+1) if (ys==v).any()]
    w=float(np.percentile(rows,97)); out.append(dict(f=o['f'],w=w,wz=w/np.sqrt(o['sx']*o['sy']),top=int(ys.min()+y0),bot=int(ys.max()+y0),s=o['s']))
json.dump(out,open(D+'_disc.json','w'))
R=d.get('run',[0,len(out)]); ok=[v for v in out[R[0]:R[1]] if v]
w=np.array([v['w'] for v in ok]);
if len(w)>5:
    wn=w/np.median(w); t=np.arange(len(w)); wd=wn-np.polyval(np.polyfit(t,wn,1),t)+1
    print(f'{lab}: disc width median {np.median(w):.0f}px  detrended min {wd.min():.3f} max {wd.max():.3f} std {wd.std():.3f}  |  frames {len(w)}')
