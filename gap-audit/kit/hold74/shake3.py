import numpy as np,cv2,subprocess,glob
def fr(vid,t0,t1):
    f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t1-t0),'-i',f,'-vf','scale=540:960,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,960,540).astype(np.float32)
for vid,t0,t1,box in [('07',15.35,16.5,(170,160,320,320)),('04',14.0,15.5,(20,360,170,500))]:
    a=fr(vid,t0,t1); x0,y0,x1,y1=box; T=a[0][y0:y1,x0:x1]
    xs=[];ys=[];cc=[]
    for im in a:
        r=cv2.matchTemplate(im,T,cv2.TM_CCOEFF_NORMED);_,m,_,p=cv2.minMaxLoc(r);xs.append(p[0]-x0);ys.append(p[1]-y0);cc.append(m)
        T=im[p[1]:p[1]+(y1-y0),p[0]:p[0]+(x1-x0)]; x0,y0=p; x1,y1=x0+box[2]-box[0],y0+box[3]-box[1]
    print(vid,'dx',' '.join(f'{v:+d}' for v in xs)); print('   dy',' '.join(f'{v:+d}' for v in ys)); print('   cc min %.2f'%min(cc))
