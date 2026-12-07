import numpy as np,cv2,subprocess,sys
f=sys.argv[1]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
res=[]
for t in np.arange(0.5,dur-2,3.0):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','45','-vf','scale=270:480,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,480,270).astype(np.float32)
    S=1;sp=[]
    for i in range(0,len(a)-3,3):
        w=np.eye(2,3,dtype=np.float32)
        try:_,w=cv2.findTransformECC(a[i],a[i+3],w,cv2.MOTION_AFFINE,(3,60,1e-4),None,3)
        except cv2.error:pass
        S*=np.sqrt(abs(np.linalg.det(w[:,:2])));sp.append(np.hypot(w[0,2],w[1,2])/3/2.7)
    res.append(((S**(30/(len(a)-3))-1)*100,np.median(sp)))
r=np.array(res)
print('windows',len(r),'scale/s med %+.1f%% push>=2%%/s share %.0f%%  speed med %.2f%%W/f'%(np.median(r[:,0]),(r[:,0]>=2).mean()*100,np.median(r[:,1])))
