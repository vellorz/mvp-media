import numpy as np,cv2,json
from PIL import Image
exec(open('/tmp/audit_bodies/landmarks.py').read())
out=[]
for (n,f,cb,hx0,hx1,tx0,tx1,top,hem,foot,g,role) in R:
    a=np.asarray(Image.open(f).convert('RGB')); H,W,_=a.shape
    L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB)[...,0].astype(float)*100/255
    cx0,cx1,cy0,cy1=cb; cw=(cx1-cx0)*W; ch=(cy1-cy0)*H
    X=lambda p: cx0*W+p/100*cw; Y=lambda p: cy0*H+p/100*ch
    HW=(hx1-hx0)/100*cw
    def runs(row,x0,x1,thr):
        seg=row[int(max(0,x0)):int(min(W,x1))]<thr
        r=[];c=0
        for v in seg:
            if v: c+=1
            else:
                if c: r.append(c); c=0
        if c: r.append(c)
        return r
    legw=None
    if foot:
        ws=[]
        for fr in (0.35,0.45,0.55):
            y=int(Y(hem+fr*(foot-hem)))
            rr=[x for x in runs(L[y],X(tx0-5),X(tx1+5),30) if x>=3 and x<0.2*HW]
            ws+=rr
        legw=round(float(np.median(ws))/HW,3) if ws else None
    # outline at torso sides, 3 rows
    ol=[]
    for fr in (0.4,0.5,0.6):
        y=int(Y(top+fr*(hem-top)))
        for xe in (X(tx0),X(tx1)):
            # find dark run nearest xe within +-0.06HW
            w=int(0.08*HW); seg=L[y,int(xe-w):int(xe+w)]<30
            # longest run
            best=0;c=0
            for v in seg:
                c=c+1 if v else 0; best=max(best,c)
            if best>1: ol.append(best)
    olw=round(float(np.median(ol))/HW,3) if ol else None
    out.append((g,n,round(HW),legw,olw))
    print(g,n.ljust(13),round(HW),'leg',legw,'outline',olw)
import statistics as st
for g in 'RO':
    lw=[o[3] for o in out if o[0]==g and o[3]]; ow=[o[4] for o in out if o[0]==g and o[4]]
    print(g,'leg med',round(st.median(lw),3),np.percentile(lw,[25,75]).round(3),len(lw),'outline med',round(st.median(ow),3),np.percentile(ow,[25,75]).round(3),len(ow))
