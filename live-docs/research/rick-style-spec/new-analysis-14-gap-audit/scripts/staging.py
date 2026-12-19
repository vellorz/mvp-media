"""Staging: heads per frame (heads.py, w>=24 px at 540x960) at 2 fps. usage: staging.py OUT.json VIDEO..."""
import numpy as np,subprocess,sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from heads import heads
W,H=540,960; R={}
for vid in sys.argv[2:]:
    p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'fps=2,scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    n=[];ws=[]
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        hs=[h for h in heads(np.frombuffer(b,np.uint8).reshape(H,W,3)) if h[2]>=24]
        n.append(len(hs)); ws.append(sorted([int(h[2]) for h in hs],reverse=True))
    n=np.array(n); name=os.path.basename(vid)[:12]; R[name]=dict(n=n.tolist(),w=ws)
    print(name,'0:',round((n==0).mean(),2),'1:',round((n==1).mean(),2),'2:',round((n==2).mean(),2),'3+:',round((n>=3).mean(),2),'mean',round(n.mean(),2),flush=True)
json.dump(R,open(sys.argv[1],'w'))
