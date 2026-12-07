import numpy as np,cv2,subprocess,glob
def fr(v,t0,n):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',f,'-frames:v',str(n),'-vf','scale=540:960,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,960,540).astype(np.float32)
for v,t,box,n in [('21',18.75,(120,520,420,700),45),('24',51.75,(220,420,340,560),45),('03',29.0,None,45)]:
    a=fr(v,t,n)
    if box is None:
        # whole-frame vertical shift via phase correlation
        ys=[0]
        for i in range(1,n): (dx,dy),_=cv2.phaseCorrelate(a[i-1],a[i]); ys.append(dy)
        print(v,'frame dy',' '.join(f'{y:+.1f}' for y in ys)); continue
    x0,y0,x1,y1=box; T=a[0][y0:y1,x0:x1]; P=[]
    for im in a:
        r=cv2.matchTemplate(im,T,cv2.TM_CCOEFF_NORMED);_,m,_,p=cv2.minMaxLoc(r);P.append((p[0]-x0,p[1]-y0,m))
    P=np.array(P); print(v,'y',' '.join(f'{y:+.0f}' for y in P[:,1]),'| x',' '.join(f'{x:+.0f}' for x in P[::3,0]),'min m %.2f'%P[:,2].min())
