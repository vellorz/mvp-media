import cv2,numpy as np,glob,os,json,sys
def heads(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=((hsv[...,2]>170)&(hsv[...,1]<90)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m); dark=(hsv[...,2]<100); out=[]
    for i in range(1,n):
        x,y,w,h,a=[int(v) for v in st[i]]
        if a<8000 or w<110 or w>640 or not(0.75<w/h<1.35 and a/(w*h)>0.55): continue
        sub=(lab[y:y+h,x:x+w]==i)
        hull=cv2.convexHull(cv2.findNonZero(sub.astype(np.uint8))); hm=np.zeros(sub.shape,np.uint8); cv2.fillConvexPoly(hm,hull,1)
        hm=cv2.erode(hm,np.ones((9,9),np.uint8))
        fd=(dark[y:y+h,x:x+w]&(hm>0)&(~sub)).astype(np.uint8)
        out.append((x,y,w,h,fd))
    return out
def measure(fd,w,h):
    n,lab,st,cen=cv2.connectedComponentsWithStats(fd); comps=[]
    for i in range(1,n):
        x,y,cw,ch,a=[int(v) for v in st[i]]
        if a<0.0004*w*w: continue
        comps.append(dict(x=x/w,y=y/h,w=cw/w,h=ch/w,a=a/(w*w),cx=(x+cw/2)/w,cy=(y+ch/2)/h))
    r={}
    # eyes: two compact comps, similar cy (within 0.06), cy 0.25-0.6, aspect 0.4-2.5, separated 0.12-0.5
    cand=[c for c in comps if 0.2<c['cy']<0.62 and 0.35<c['w']/max(c['h'],1e-3)<2.6 and 0.025<c['w']<0.25]
    best=None
    for i in range(len(cand)):
        for j in range(i+1,len(cand)):
            a,b=cand[i],cand[j]
            if abs(a['cy']-b['cy'])<0.06 and 0.12<abs(a['cx']-b['cx'])<0.5 and 0.6<a['a']/max(b['a'],1e-6)<1.6:
                s=a['a']+b['a']
                if best is None or s>best[0]: best=(s,a,b)
    if best:
        _,a,b=best; r['eye_w']=(a['w']+b['w'])/2; r['eye_h']=(a['h']+b['h'])/2; r['eye_gap']=abs(a['cx']-b['cx']); r['eye_cy']=(a['cy']+b['cy'])/2
        # brows: elongated comps above the eyes
        br=[c for c in comps if c['cy']<r['eye_cy']-0.04 and c['w']>1.8*c['h'] and c['w']>0.06]
        if len(br)>=2: br.sort(key=lambda c:-c['w']); r['brow_w']=(br[0]['w']+br[1]['w'])/2; r['brow_h']=(br[0]['h']+br[1]['h'])/2
        # mustache: widest comp below the eyes, wider than tall, above the mouth region
        mu=[c for c in comps if c['cy']>r['eye_cy']+0.1 and c['w']>0.15 and c['w']>1.5*c['h'] and c['a']>0.006]
        if mu: mu.sort(key=lambda c:-c['a']); r['stache_w']=mu[0]['w']; r['stache_h']=mu[0]['h']
    return r
if __name__=='__main__':
    allr=[]
    for p in sorted(glob.glob('samp/*.png')):
        im=cv2.imread(p)
        for (x,y,w,h,fd) in heads(im):
            r=measure(fd,w,h)
            if r: r['f']=os.path.basename(p); allr.append(r)
    json.dump(allr,open('feat.json','w'))
    for k in ('eye_w','eye_h','eye_gap','eye_cy','brow_w','brow_h','stache_w','stache_h'):
        v=np.array([r[k] for r in allr if k in r]); print(k,len(v),'median %.3f p25 %.3f p75 %.3f'%(np.median(v),np.percentile(v,25),np.percentile(v,75)))
