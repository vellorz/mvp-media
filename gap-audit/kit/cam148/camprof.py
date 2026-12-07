# G148 Rick camera easing: per-frame similarity transform between consecutive frames (ORB + RANSAC), speed profile of each camera move
import cv2, numpy as np, glob, sys, json, random, subprocess
A='/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-14-gap-audit/motion/catalog/ALL.tsv'
rows=[l.rstrip('\n').split('\t') for l in open(A) if l.strip() and not l.startswith('vid')]
rows=[r for r in rows if len(r)>7 and any(k in r[7] for k in ('push-in','pull-back','crane','pan','track'))]
random.seed(148); random.shuffle(rows); rows=rows[:int(sys.argv[1]) if len(sys.argv)>1 else 40]
orb=cv2.ORB_create(1500); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def frames(vid,t0,dur):
    f=glob.glob(f'/root/gap/rick/{vid}_*.mp4')[0]
    cmd=['ffmpeg','-v','error','-ss',str(max(0,t0)),'-t',str(dur),'-i',f,'-vf','fps=30,scale=270:480,format=gray','-f','rawvideo','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    n=len(raw)//(270*480); return np.frombuffer(raw[:n*270*480],np.uint8).reshape(n,480,270)
out=[]
for r in rows:
    vid,t0,t1=r[0],float(r[1]),float(r[2]); a=t0-1.0; F=frames(vid,a,(t1-t0)+2.5)
    prev=None; rec=[]
    for i,g in enumerate(F):
        g=g.copy(); g[400:]=0   # drop the caption band
        kp,de=orb.detectAndCompute(g,None)
        if prev is not None and de is not None and prev[1] is not None and len(kp)>20:
            m=bf.match(prev[1],de)
            if len(m)>=12:
                p0=np.float32([prev[0][x.queryIdx].pt for x in m]); p1=np.float32([kp[x.trainIdx].pt for x in m])
                M,inl=cv2.estimateAffinePartial2D(p0,p1,ransacReprojThreshold=2.0)
                if M is not None and inl.sum()>=10:
                    s=float(np.hypot(M[0,0],M[1,0])); rec.append(dict(i=i,t=round(a+i/30,3),s=s,tx=float(M[0,2]),ty=float(M[1,2]),inl=int(inl.sum()),frac=float(inl.mean())))
                else: rec.append(dict(i=i,t=round(a+i/30,3),cut=1))
            else: rec.append(dict(i=i,t=round(a+i/30,3),cut=1))
        prev=(kp,de)
    out.append(dict(vid=vid,t0=t0,t1=t1,cam=r[7],desc=r[5][:80],rec=rec))
    print(vid,t0,r[7],len(rec),flush=True)
json.dump(out,open('/root/g148/prof.json','w'))
