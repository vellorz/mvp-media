"""G63 location runs: shots per location. Shots = cuts where frame-to-frame grey diff jumps (> 30/255 mean abs at 180x320)
or a dissolve (sustained mix); each shot's mean HSV histogram; consecutive shots whose histograms are close
(Bhattacharyya < T) are one location run. Prints shots, runs, shots/run, run length (s).
usage: locruns.py TAG video [TAG video ...]"""
import sys,cv2,numpy as np
T=0.30
def run(tag,p):
    c=cv2.VideoCapture(p); fps=c.get(5); prev=None; i=0; cuts=[0]; H=[]; cur=[]
    while True:
        ok,f=c.read()
        if not ok: break
        s=cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(np.float32)
        hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); h=cv2.calcHist([hsv],[0,1,2],None,[12,6,6],[0,180,0,256,0,256]); cv2.normalize(h,h)
        if prev is not None:
            d=np.abs(g-prev).mean()
            if d>30 and i-cuts[-1]>6: cuts.append(i); H.append(np.mean(cur,0)); cur=[]
        cur.append(h); prev=g; i+=1
    H.append(np.mean(cur,0)); cuts.append(i); n=len(H)
    runs=[[0]]
    for k in range(1,n):
        dist=cv2.compareHist(H[k-1].astype(np.float32),H[k].astype(np.float32),cv2.HISTCMP_BHATTACHARYYA)
        # also compare with the run's first shot (cut back to the same place)
        d0=min(cv2.compareHist(H[j].astype(np.float32),H[k].astype(np.float32),cv2.HISTCMP_BHATTACHARYYA) for j in runs[-1])
        if min(dist,d0)<T: runs[-1].append(k)
        else: runs.append([k])
    dur=i/fps; rl=[(cuts[r[-1]+1]-cuts[r[0]])/fps for r in runs]
    print(f"{tag:8s} {dur:5.1f}s shots {n:3d} ({10*n/dur:.1f}/10s) location runs {len(runs):3d} shots/run {n/len(runs):.2f} run len p50 {np.median(rl):.1f}s max {max(rl):.1f}s",flush=True)
a=sys.argv[1:]
for k in range(0,len(a),2): run(a[k],a[k+1])
