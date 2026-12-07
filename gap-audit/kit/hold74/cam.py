import numpy as np,cv2,subprocess,glob
def fr(v,t,n=45):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v',str(n),'-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,480,270).astype(np.float32)
L=[('03',31.5),('07',18.0),('08',13.0),('09',14.0),('10',5.0),('11',12.5),('17',16.0),('08',50.2),('11',40.5),('22',49.2),('25',29.4),('25',33.6)]
for v,t in L:
    a=fr(v,t); S=1;X=0;Y=0;sp=[]
    for i in range(0,len(a)-3,3):
        w=np.eye(2,3,dtype=np.float32)
        try:_,w=cv2.findTransformECC(a[i],a[i+3],w,cv2.MOTION_AFFINE,(3,60,1e-4),None,3)
        except cv2.error:pass
        s=np.sqrt(abs(np.linalg.det(w[:,:2])));S*=s;X+=w[0,2];Y+=w[1,2];sp.append(np.hypot(w[0,2],w[1,2])/3)
    print(f'#{v} {t}: scale/s {(S**(30/(len(a)-3))-1)*100:+5.1f}%  pan/s x {X/270*100*30/(len(a)-3):+5.1f}%W y {Y/270*100*30/(len(a)-3):+5.1f}%W  med speed {np.median(sp)/2.7:.2f}%W/f')
