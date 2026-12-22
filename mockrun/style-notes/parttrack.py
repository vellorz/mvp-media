"""parttrack.py VIDEO SPEC.json OUT.json [SHEET.jpg]
Follows named body parts (hat, head, torso, bg...) through a shot, frame to frame, with a
similarity transform per part (LK optical flow + RANSAC, points re-seeded each frame).
SPEC: {"start":f0,"end":f1,"parts":{"hat":[x0,y0,x1,y1],...}} pixels of frame f0 at full res."""
import sys,json,cv2,numpy as np
vid,spec,out=sys.argv[1:4]; S=json.load(open(spec)); f0,f1=S['start'],S['end']
import subprocess
W,H=1080,1920
p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{(f0-.5)/30 if f0 else 0:.4f}','-i',vid,'-frames:v',str(f1-f0+1),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
fr=[]
for _ in range(f1-f0+1):
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3:break
    fr.append(np.frombuffer(b,np.uint8).reshape(H,W,3))
g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in fr]
lk=dict(winSize=(25,25),maxLevel=4,criteria=(3,40,.01))
R={};
for n,(x0,y0,x1,y1) in S['parts'].items():
    q=np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]]); M=np.eye(3); L=[]
    for i in range(len(g)):
        if i:
            m=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(m,cur.astype(np.int32),255)
            m[1310:1400,60:1020]=0
            pt=cv2.goodFeaturesToTrack(g[i-1],250,.005,5,mask=m); ok=0
            if pt is not None:
                nx,st,_=cv2.calcOpticalFlowPyrLK(g[i-1],g[i],pt,None,**lk); bk,s2,_=cv2.calcOpticalFlowPyrLK(g[i],g[i-1],nx,None,**lk)
                k=(st[:,0]==1)&(np.abs(bk-pt).max(axis=(1,2))<1.5)
                if k.sum()>=5:
                    A,inl=cv2.estimateAffinePartial2D(pt[k],nx[k],ransacReprojThreshold=2.0)
                    if A is not None: M=np.vstack([A,[0,0,1]])@M; ok=int(inl.sum())
        cur=(np.c_[q,np.ones(4)]@M.T)[:,:2]; c=cur.mean(0)
        L.append(dict(f=f0+i,x=round(float(c[0]),1),y=round(float(c[1]),1),rot=round(float(np.degrees(np.arctan2(M[1,0],M[0,0]))),2),s=round(float(np.hypot(M[0,0],M[1,0])),4),n=ok if i else -1,q=cur.round(1).tolist()))
    R[n]=L
json.dump(R,open(out,'w'))
if len(sys.argv)>4:
    C=[(0,0,255),(0,200,0),(255,0,0),(0,200,255),(255,0,255)];T=[]
    for i in range(0,len(fr),max(1,len(fr)//16)):
        im=fr[i].copy()
        for c,(n,L) in zip(C,R.items()): cv2.polylines(im,[np.int32(L[i]['q'])],True,c,6)
        im=cv2.resize(im,(216,384));cv2.putText(im,str(f0+i),(5,20),0,.6,(0,0,255),2);T.append(im)
    while len(T)%9:T.append(np.zeros_like(T[0]))
    cv2.imwrite(sys.argv[4],np.vstack([np.hstack(T[k:k+9]) for k in range(0,len(T),9)]))
