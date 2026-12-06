import cv2,numpy as np,json,sys
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
src=json.load(open('src.json'))
for tag in ('rick_old','rick_new5','ours_gapkits'):
    R=[]
    for f in src[tag]:
        full=cv2.imread(f); H,W=full.shape[:2]; s=540/W; small=cv2.resize(full,(540,960),interpolation=cv2.INTER_AREA)
        for (x,y,w,hh,circ,dk) in heads(small):
            if w<45: continue
            cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s
            y0,y1,x0,x1=int(cy+1.35*r),int(cy+2.2*r),int(cx-0.45*r),int(cx+0.45*r)
            if y1>H or x0<0 or x1>W: continue
            p=full[y0:y1,x0:x1]; lab=cv2.cvtColor(p,cv2.COLOR_BGR2LAB).astype(float)
            L=lab[...,0]*100/255; C=np.hypot(lab[...,1]-128,lab[...,2]-128)
            body=L>20   # exclude ink lines
            if body.mean()<0.6: continue
            g=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY); lap=np.abs(cv2.Laplacian(cv2.resize(g,(64,64)).astype(np.float32),cv2.CV_32F))
            # low-frequency shading: std of a heavily blurred L (gradient) vs high-frequency (pattern) std
            Lb=cv2.GaussianBlur(L,(0,0),max(2,p.shape[1]/8)); lo=float(np.std(Lb[body])); hi=float(np.std((L-Lb)[body]))
            R.append((lo,hi,float(np.median(C[body])),float(lap.mean())))
    R=np.array(R); print(tag,len(R),'torso shading(lowfreq L std) p50 %.2f p75 %.2f | pattern(highfreq) p50 %.2f p75 %.2f | chroma p50 %.1f | lap %.1f'%(np.median(R[:,0]),np.percentile(R[:,0],75),np.median(R[:,1]),np.percentile(R[:,1],75),np.median(R[:,2]),np.median(R[:,3])))
