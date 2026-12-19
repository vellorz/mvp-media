"""Camera move type per frame pair (every 3rd frame, 240x426): fit flow = t + s*(x) + r*(perp) ; classify pan/tilt vs push/pull vs roll/orbit-ish."""
import cv2,numpy as np,sys,os,subprocess,json
vid=sys.argv[1]; W,H=240,426
p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
ys,xs=np.mgrid[0:H:6,0:W:6]; X=(xs-W/2).ravel(); Y=(ys-H/2).ravel()
prev=None;i=0;res=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,np.uint8).reshape(H,W)
    if i%3==0 and prev is not None:
        fl=cv2.calcOpticalFlowFarneback(prev,f,None,0.5,3,15,3,5,1.2,0)[::6,::6].reshape(-1,2)
        u,v=fl[:,0],fl[:,1]
        A=np.zeros((2*len(X),4)); A[0::2,0]=1; A[1::2,1]=1; A[0::2,2]=X; A[1::2,2]=Y; A[0::2,3]=-Y; A[1::2,3]=X
        bb=np.empty(2*len(X)); bb[0::2]=u; bb[1::2]=v
        sol,*_=np.linalg.lstsq(A,bb,rcond=None); tx,ty,s,r=sol
        trans=np.hypot(tx,ty); zoom=abs(s)*W/2; rot=abs(r)*W/2
        res.append((trans,zoom,rot))
    if i%3==0: prev=f
    i+=1
R=np.array(res); mag=R.max(1); mov=mag>0.5
lab=np.argmax(R,1)
out=dict(video=os.path.basename(vid)[:-4],pairs=len(R),moving=float(mov.mean()),pan=float((mov&(lab==0)).mean()),push=float((mov&(lab==1)).mean()),roll=float((mov&(lab==2)).mean()))
print(json.dumps(out),flush=True)
