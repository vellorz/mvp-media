import cv2,numpy as np,glob,os,json
res=[]
for p in sorted(glob.glob('samp/*.png')):
    im=cv2.imread(p); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    # looser skin mask: bright, low-mid saturation, hue in red/orange range or very low sat
    m=((hsv[...,2]>170)&(hsv[...,1]<90)).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m); dark=(hsv[...,2]<90)
    for i in range(1,n):
        x,y,w,h,a=[int(v) for v in st[i]]
        if a<8000 or w<110 or w>640 or not(0.75<w/h<1.35 and a/(w*h)>0.55): continue
        sub=(lab[y:y+h,x:x+w]==i)
        hull=cv2.convexHull(cv2.findNonZero(sub.astype(np.uint8))); hm=np.zeros(sub.shape,np.uint8); cv2.fillConvexPoly(hm,hull,1)
        feat=(dark[y:y+h,x:x+w]&(hm>0)&(~sub)).sum()/max(1,hm.sum())
        if not(0.012<feat<0.25): continue
        # skin colour = median of the inner 60% of the blob
        er=cv2.erode(sub.astype(np.uint8),np.ones((15,15),np.uint8))>0
        px=im[y:y+h,x:x+w][er]; 
        if len(px)<500: continue
        b,g,r=np.median(px,0); res.append(dict(f=os.path.basename(p),w=w,r=int(r),g=int(g),b=int(b),feat=round(float(feat),3)))
json.dump(res,open('skin.json','w'))
R=np.array([[d['r'],d['g'],d['b']] for d in res])
print(len(res),'heads'); print('median RGB',np.median(R,0),'p25',np.percentile(R,25,0),'p75',np.percentile(R,75,0))
print('r-b median',np.median(R[:,0]-R[:,2]), 'share r>b+8', np.mean(R[:,0]>R[:,2]+8))
