import numpy as np, subprocess, glob, sys, json
out={}
for v in sys.argv[1:]:
    f=glob.glob(f'/root/gap/rick/{v}_*.mp4')[0] if v!='rvk' else '/root/gap/ours/rvk4c.mp4'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=30,scale=90:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=len(raw)//(90*160*3); F=np.frombuffer(raw[:n*90*160*3],np.uint8).reshape(n,160,90,3).astype(np.float32)
    F[:,128:]=0
    d=np.abs(np.diff(F,axis=0)).mean((1,2,3))
    med=np.convolve(d,np.ones(15)/15,mode='same')
    cuts=[i+1 for i in range(1,len(d)-1) if d[i]>max(5,2.2*med[i]) and d[i]>=d[i-1] and d[i]>=d[i+1]]
    out[v]=[round(c/30,3) for c in cuts]; print(v,len(cuts))
json.dump(out,open('/root/g149/cuts.json','w'))
