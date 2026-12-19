import json,glob,subprocess,numpy as np
V='/mnt/project-files/modern-vista-social/research/rick-style-spec/videos/'
R=json.load(open('ev.json'));out={}
for v,e in R.items():
    p=glob.glob(V+v+'_*.mp4')[0];W,H=90,160
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)
    res=[]
    for c in e['soft']:
        best=None
        for k in (8,12,16):
            a0,b0=max(c-k,0),min(c+k,len(F)-1);A,B=F[a0],F[b0];D=(B-A).ravel()
            al=[];rr=[]
            for t in range(a0,b0+1):
                x=(F[t]-A).ravel();a=float(np.clip(x@D/(D@D+1e-6),0,1));al.append(a);rr.append(np.abs(x-a*D).mean())
            al=np.array(al);n=int(((al>.08)&(al<.92)).sum());r=float(np.mean(rr))
            if best is None or r<best[1]: best=(n,r,k)
        res.append((round(c/30,1),best[0],round(best[1],1)))
    out[v]=res;print(v,res)
json.dump(out,open('dlen.json','w'))
