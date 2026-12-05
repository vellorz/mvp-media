# Trace Rick's face features (eyes, brows, mouth + their inner colours) into head-normalised vector contours.
import cv2, json, numpy as np, sys, os
from scipy import ndimage
B=json.load(open('/root/cc/faces/tr/boxes.json'))
RC='/mnt/project-files/modern-vista-social/research/rick-style-spec/expression-library/ref-crops'
OUT={}
# our head canvas: width 796 centred x 512, chin at 540+410=950, H/W 0.965 -> top 950-768
OW=796; OCX=512; OCHIN=950; HW=0.965
def trace(name,info):
    F=cv2.imread(info['frame']); x,y,s=info['x'],info['y'],info['side']
    if info['score']<0.8:   # fall back to the 240 px ref crop upscaled
        F=cv2.resize(cv2.imread(f'{RC}/{name}.png'),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); x,y,s=0,0,720
    C=F[max(0,y):y+s,max(0,x):x+s].copy(); h,w=C.shape[:2]
    rgb=C[:,:,::-1].astype(int); L=rgb.mean(2); sat=rgb.max(2)-rgb.min(2)
    ink=(L<float(os.environ.get("THR","110")))
    # head interior: bright, low-saturation region connected to the crop centre area
    skin=(L>150)&(sat<70)
    lab,_=ndimage.label(skin); cy,cx=h//2,w//2
    ids=np.bincount(lab[cy-h//8:cy+h//8,cx-w//8:cx+w//8].ravel()); ids[0]=0; k=int(np.argmax(ids))
    if k==0: return None
    head=ndimage.binary_fill_holes(ndimage.binary_closing(lab==k,iterations=4))
    rows=np.nonzero(head.any(1))[0]; widths=head.sum(1); Wd=int(widths.max())
    if Wd<40: return None
    chin=rows[-1]; r_w=int(np.argmax(widths)); cols=np.nonzero(head[r_w])[0]; hcx=(cols[0]+cols[-1])/2
    inner=ndimage.binary_erosion(head,iterations=max(2,int(Wd*float(os.environ.get('ERO','0.035')))))
    feat=ink&inner
    feat=ndimage.binary_opening(feat,iterations=1)
    lab2,n=ndimage.label(feat); keep=np.zeros_like(feat)
    for i in range(1,n+1):
        m=lab2==i; a=m.sum()
        if a<Wd*Wd*0.0004: continue
        med=np.median(rgb[m],0); 
        if med.max()-med.min()>float(os.environ.get('SATX','38')) and med.mean()>40: continue   # brown/coloured = facial hair or props, not ink features
        keep|=m
    # dark features plus the enclosed non-skin regions (eye whites, mouth interior, teeth) as holes
    filled=ndimage.binary_fill_holes(keep)
    sc=OW/(Wd*1.0)   # outer width ~ inner width + 2 ink; inner measured -> scale to our inner width ~ 0.93*796
    sc=(OW*0.932)/Wd
    def tx(px,py): return [round(OCX+(px-hcx)*sc,1), round(OCHIN-(chin+Wd*0.034-py)*sc,1)]
    cs,hier=cv2.findContours(filled.astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    polys=[]
    holes=filled&~keep
    hl,hn=ndimage.label(holes)
    for i in range(1,hn+1):
        m=hl==i
        if m.sum()<Wd*Wd*0.0002: continue
        col=np.median(rgb[m],0).astype(int).tolist()
        hc,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for c in hc:
            c=cv2.approxPolyDP(c,0.6,True)[:,0]
            if len(c)>=3: polys.append({'fill':col,'pts':[tx(*p) for p in c],'z':1})
    for c in cs:
        c=cv2.approxPolyDP(c,0.6,True)[:,0]
        if len(c)>=3 and cv2.contourArea(c)>Wd*Wd*0.0004: polys.append({'fill':'K','pts':[tx(*p) for p in c],'z':0})
    solid=keep&~ndimage.binary_dilation(holes,iterations=1)
    sl,sn=ndimage.label(keep)
    for i in range(1,sn+1):
        m=sl==i
        if (ndimage.binary_fill_holes(m)&~m).sum()>0: continue   # rings: already drawn
        cc,_=cv2.findContours(m.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for c in cc:
            c=cv2.approxPolyDP(c,0.6,True)[:,0]
            if len(c)>=3: polys.append({'fill':'K','pts':[tx(*p) for p in c],'z':2})
    polys.sort(key=lambda p:p['z'])
    return dict(src=name,score=info['score'],head_w_px=Wd,polys=polys)
for n,i in B.items():
    try: r=trace(n,i)
    except Exception as e: print('ERR',n,e); r=None
    if r: OUT[n]=r
json.dump(OUT,open('/root/cc/faces/tr/traces.json','w'))
print(len(OUT),'traced of',len(B))
