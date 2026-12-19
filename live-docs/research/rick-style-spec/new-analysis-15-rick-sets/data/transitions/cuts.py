import subprocess, numpy as np, sys, json
W,H=90,160
def frames(p):
    cmd=['ffmpeg','-v','error','-i',p,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).astype(np.float32)
import glob,os
V='/mnt/project-files/modern-vista-social/research/rick-style-spec/videos/'
out={}
for vid in ['21','22','23','24','25']:
    p=glob.glob(V+vid+'_*.mp4')[0]
    fps=float(eval(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=r_frame_rate','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip()))
    F=frames(p)
    d=np.abs(F[1:]-F[:-1]).mean(axis=(1,2,3))
    # histogram distance
    def hist(f):
        h,_=np.histogramdd(f.reshape(-1,3)//32,bins=(8,8,8),range=((0,8),)*3); return h.ravel()/h.sum()
    hs=[hist(f) for f in F]
    hd=np.array([0.5*np.abs(hs[i+1]-hs[i]).sum() for i in range(len(hs)-1)])
    np.save(f'd{vid}.npy',np.stack([d,hd]))
    out[vid]=dict(fps=fps,n=len(F))
    print(vid,fps,len(F),np.percentile(d,[50,90,99]).round(1),flush=True)
json.dump(out,open('meta.json','w'))
