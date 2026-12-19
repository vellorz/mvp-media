"""1-frame pops (smears, flashes, FX pops): frame f differs from both neighbours while f-1 ~ f+1.
Per pixel-block (8x8 at 135x240) score; pop if max block d(f,f+-1) > 40 and d(f-1,f+1) < 0.4 x that, area >= 2 blocks.
usage: popframes.py OUT.json VIDEO..."""
import numpy as np,subprocess,sys,json,os
W,H=136,240; out=sys.argv[1]; R={}
for vid in sys.argv[2:]:
    p=subprocess.Popen(['ffmpeg','-v','error','-i',vid,'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    fr=[]
    while True:
        b=p.stdout.read(W*H)
        if len(b)<W*H: break
        fr.append(np.frombuffer(b,np.uint8).astype(np.float32).reshape(H//8,8,W//8,8).mean((1,3)))
    pops=[]
    for f in range(1,len(fr)-1):
        a=np.abs(fr[f]-fr[f-1]); c=np.abs(fr[f]-fr[f+1]); n=np.abs(fr[f+1]-fr[f-1])
        m=np.minimum(a,c); hit=(m>40)&(n<0.4*m)
        if hit.sum()>=2 and np.abs(fr[f+1]-fr[f-1]).mean()<6: pops.append((f,int(hit.sum())))
    name=os.path.basename(vid)[:12]; R[name]=dict(n=len(fr),pops=pops)
    print(name,len(fr),'pops',len(pops),'per10s',round(len(pops)/len(fr)*300,2),flush=True)
json.dump(R,open(out,'w'))
