import numpy as np,subprocess,glob,os,sys
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32)
def gaps(x,sr=16000):
    hop=160; e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')[::hop]+1e-12); db=20*np.log10(e)
    act=db>np.percentile(db[db>-80],90)-22
    idx=np.where(act)[0]; a,b=idx[0],idx[-1]; act=act[a:b+1]; dur=len(act)*hop/sr
    # silent runs
    runs=[];c=0
    for v in act:
        if not v: c+=1
        else:
            if c: runs.append(c*hop/sr); c=0
    runs=np.array(runs)
    return dur,(runs>0.20).sum()/dur*10,(runs>0.55).sum()/dur*10,float(np.median(runs[runs>0.20])) if (runs>0.2).any() else 0, (runs[runs>0.12]).sum()/dur
rows=[]
for d in sorted(glob.glob('/root/gap/sep/htdemucs/*/vocals.wav')):
    r=gaps(load(d)); rows.append((d.split('/')[-2][:2],)+r)
r=gaps(load('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/audio/vo_final.wav')); rows.append(('rvk',)+r)
for q in rows: print(q[0],' dur %.1f  gaps>0.30/10s %.2f  gaps>0.55/10s %.2f  median gap %.2f  silent share %.2f'%q[1:])
