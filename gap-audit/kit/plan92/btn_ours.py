import json,subprocess,numpy as np
W,H=90,160
r=subprocess.run(['ffmpeg','-loglevel','error','-i','/root/gap/ours/rvk4c.mp4','-vf',f'fps=30,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,H,W).astype(np.float32); d1=np.abs(np.diff(F,axis=0)).mean((1,2)); d8=np.abs(F[8:]-F[:-8]).mean((1,2))
J=json.load(open('/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/audio/vo_final.words.json'))
ws=J['words'] if isinstance(J,dict) else J
w=[(x[1],x[0]) for x in ws]
hs=[];ns=[]
for j,(t,x) in enumerate(w):
    if not str(x).rstrip('"').endswith(('.','!','?')): continue
    f0=int(t*30)+6; k=None
    for i in range(f0,min(f0+90,len(d1))):
        if d1[i]>22 or (i<len(d8) and d8[i]>28): k=i; break
    if k is None or j+1>=len(w): continue
    hs.append(k-f0); ns.append(k-int(w[j+1][0]*30)); print(x,round(t,2),k-f0,k-int(w[j+1][0]*30))
print('OURS N',len(hs),'hold median',np.median(hs),'IQR',np.percentile(hs,[25,75]),'| change vs next word median',np.median(ns),'IQR',np.percentile(ns,[25,75]))
