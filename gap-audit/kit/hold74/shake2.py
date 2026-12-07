import numpy as np,cv2,subprocess,glob,sys
def fr(vid,t0,t1):
    f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-vf','scale=540:960,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,960,540).astype(np.float32)
for vid,t0,t1,box in [('25',29.45,30.4,(190,220,340,400)),('25',33.6,34.6,None),('08',50.6,51.8,(130,180,330,400))]:
    a=fr(vid,t0,t1)
    if box is None: continue
    x0,y0,x1,y1=box; T=a[0][y0:y1,x0:x1]
    xs=[];ys=[]
    for im in a:
        r=cv2.matchTemplate(im,T,cv2.TM_CCOEFF_NORMED);_,_,_,p=cv2.minMaxLoc(r)
        # subpixel
        xs.append(p[0]-x0);ys.append(p[1]-y0)
    xs=np.array(xs,float);ys=np.array(ys,float)
    hw=x1-x0
    print(vid,t0,'head x',' '.join(f'{v:+.0f}' for v in xs))
    print('   head y',' '.join(f'{v:+.0f}' for v in ys))
    dx=np.diff(xs); print('   |dx| med %.1f px = %.3f HW; sign flips %d of %d'%(np.median(abs(dx)),np.median(abs(dx))/150,(np.diff(np.sign(dx[dx!=0]))!=0).sum(),len(dx)))
