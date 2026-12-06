import cv2,numpy as np,sys,glob,os,subprocess,json
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
CROPS=[]
def measure(full):
    H,W=full.shape[:2]; s=540/W; small=cv2.resize(full,(540,960),interpolation=cv2.INTER_AREA)
    out=[]
    for (x,y,w,hh,circ,dk) in heads(small):
        if w<45: continue
        cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s
        g=cv2.cvtColor(full,cv2.COLOR_BGR2GRAY).astype(float); widths=[];cols=[]
        for a in np.linspace(0,2*np.pi,36,endpoint=False):
            if 0.35*np.pi<a<0.65*np.pi: continue   # skip bottom (neck/body)
            prof=[];pts=[]
            for t in np.arange(0.7*r,1.35*r,0.5):
                px,py=int(cx+t*np.cos(a)),int(cy+t*np.sin(a))
                if 0<=px<W and 0<=py<H: prof.append(g[py,px]); pts.append((px,py))
            prof=np.array(prof)
            if len(prof)<10: continue
            dark=prof<70
            if not dark.any(): continue
            i=np.argmax(dark); j=i
            while j<len(dark) and dark[j]: j+=1
            if prof[:i].mean()<160: continue
            widths.append((j-i)*0.5/(2*r)); cols.append(full[pts[min(i+(j-i)//2,len(pts)-1)][1],pts[min(i+(j-i)//2,len(pts)-1)][0]][::-1])
        if len(widths)<8: continue
        # interior shading
        yy,xx=np.mgrid[0:H,0:W]; m=((xx-cx)**2+(yy-cy)**2)<(0.8*r)**2
        lab=cv2.cvtColor(full,cv2.COLOR_BGR2LAB).astype(float); L=lab[...,0][m]*100/255
        fill=L>np.percentile(L,30)  # exclude features
        Lf=L[fill] if fill.any() else L; left=((xx-cx)<-0.3*r)&m; right=((xx-cx)>0.3*r)&m; top=((yy-cy)<-0.3*r)&m; bot=((yy-cy)>0.3*r)&m
        Lr=lambda mm: float(np.median(lab[...,0][mm]*100/255)) if mm.any() else 0.0
        # feature strokes: dark pixels inside 0.8r; stroke width via distance transform
        dm=((g<80)&m).astype(np.uint8); dt=cv2.distanceTransform(dm,cv2.DIST_L2,3); sk=dt[dt>0]
        crop=full[max(0,int(cy-1.3*r)):int(cy+1.3*r),max(0,int(cx-1.3*r)):int(cx+1.3*r)]
        if crop.size: CROPS.append(cv2.resize(crop,(160,160)))
        out.append(dict(hw=round(2*r),ol=round(float(np.median(widths)),4),ol_cv=round(float(np.std(widths)/max(np.mean(widths),1e-6)),2),
            olrgb=[int(v) for v in np.median(np.array(cols),0)],fillL=round(float(np.median(Lf)),1),fillstd=round(float(np.std(Lf)),2),
            lr=round(float(Lr(left)-Lr(right)),1),tb=round(float(Lr(top)-Lr(bot)),1),featfrac=round(float(dm.sum()/m.sum()),3),
            stroke=round(float(2*np.percentile(sk,90)/(2*r)),4) if len(sk) else 0, rgb=[int(v) for v in np.median(full[m][fill[:]] if False else full[m],0)[::-1]]))
    return out
if __name__=='__main__':
    res={}
    for tag,src in json.load(open(sys.argv[1])).items():
        rows=[]
        for f in src: rows+=measure(cv2.imread(f))
        res[tag]=rows
        if CROPS:
            n=min(len(CROPS),24); sh=np.full((160*((n+5)//6),960,3),255,np.uint8)
            for k in range(n): sh[(k//6)*160:(k//6+1)*160,(k%6)*160:(k%6+1)*160]=CROPS[k]
            cv2.imwrite('heads_'+tag+'.jpg',sh)
        CROPS.clear()

        if rows:
            a=lambda k: np.median([r[k] for r in rows])
            print(tag,len(rows),'outline/HW %.4f cv %.2f rgb %s | fill L %.1f std %.2f L-R %.1f T-B %.1f | feat %.3f stroke/HW %.4f'%(a('ol'),a('ol_cv'),np.median([r['olrgb'] for r in rows],0).astype(int),a('fillL'),a('fillstd'),a('lr'),a('tb'),a('featfrac'),a('stroke')))
    json.dump(res,open(sys.argv[2],'w'))
