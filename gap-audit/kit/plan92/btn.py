import sys,glob,subprocess,numpy as np
sys.path.insert(0,'/root/mm/gap-audit/kit/plan92'); from verbplan import load_json3
W,H=90,160
def frames(v):
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0]
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'fps=30,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32)
out=[]
for v in sys.argv[1:]:
    F=frames(v); d1=np.abs(np.diff(F,axis=0)).mean((1,2)); d8=np.abs(F[8:]-F[:-8]).mean((1,2))
    # shot change = hard cut (d1>25) or dissolve (d8>30 while d1 moderate) -> first frame of the change
    w=load_json3(glob.glob(f'/root/gap/rick/{v}_*.json3')[0])
    ends=[(t,x) for t,x in w if x.rstrip('"').endswith(('.','!','?'))]
    for t,x in ends:
        f0=int(t*30)+6   # approx word end
        k=None
        for i in range(f0,min(f0+90,len(d1))):
            if d1[i]>22 or (i+8<len(d8)+8 and i<len(d8) and d8[i]>28): k=i; break
        nxt=[tt for tt,xx in w if tt>t]
        nf=int(nxt[0]*30) if nxt else None
        out.append((v,x,round(t,2),None if k is None else k-f0, None if (k is None or nf is None) else k-nf))
for r in out: print(*r)
hs=[r[3] for r in out if r[3] is not None]; ns=[r[4] for r in out if r[4] is not None]
print('N',len(out),'hold to change f: median',np.median(hs),'IQR',np.percentile(hs,25),np.percentile(hs,75),'| change vs next word f: median',np.median(ns),'IQR',np.percentile(ns,25),np.percentile(ns,75))
