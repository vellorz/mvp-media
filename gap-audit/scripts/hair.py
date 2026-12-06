import cv2,numpy as np,json,sys
sys.path.insert(0,'/root/mm/gap-audit/scripts'); from heads import heads
src=json.load(open('src.json'))
for tag in ('rick_new5','ours_gapkits'):
    cols=[]
    for f in src[tag]:
        full=cv2.imread(f); H,W=full.shape[:2]; s=540/W; small=cv2.resize(full,(540,960),interpolation=cv2.INTER_AREA)
        for (x,y,w,hh,circ,dk) in heads(small):
            if w<45: continue
            cx,cy,r=(x+w/2)/s,(y+hh/2)/s,(w/2)/s
            # hair band: from 1.25r above centre to 0.55r above, inner 70% width; exclude near-white (head) and near-black (ink)
            y0,y1=int(cy-1.25*r),int(cy-0.55*r); x0,x1=int(cx-0.6*r),int(cx+0.6*r)
            if y0<0: continue
            p=full[y0:y1,x0:x1].reshape(-1,3).astype(int); L=p.mean(1)
            q=p[(L>15)&(L<170)]
            if len(q)<0.15*len(p): continue
            cols.append(np.median(q,0)[::-1])
    c=np.array(cols); print(tag,len(c),'hair median RGB',np.median(c,0).astype(int),'p25',np.percentile(c,25,0).astype(int),'p75',np.percentile(c,75,0).astype(int))
    hsv=cv2.cvtColor(c.reshape(-1,1,3).astype(np.uint8)[:,:,::-1],cv2.COLOR_BGR2HSV).reshape(-1,3); print('   hue(0-180) median',np.median(hsv[:,0]),' purple-ish share (hue 125-170)',round(((hsv[:,0]>=125)&(hsv[:,0]<=170)).mean(),2),' brown/orange share (hue 5-25)',round(((hsv[:,0]>=5)&(hsv[:,0]<=25)).mean(),2))
