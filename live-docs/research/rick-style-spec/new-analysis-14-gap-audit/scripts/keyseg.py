import sys, numpy as np, librosa
MAJ=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); MIN=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
PROF=[np.roll(MAJ,i) for i in range(12)]+[np.roll(MIN,i) for i in range(12)]
def key_of(c):
    return int(np.argmax([np.corrcoef(c,p)[0,1] for p in PROF]))
for p in sys.argv[1:]:
    nm=p.split('/')[-2]; y,sr=librosa.load(p,sr=22050); h,_=librosa.effects.hpss(y)
    C=librosa.feature.chroma_cqt(y=h,sr=sr,hop_length=512); fps=sr/512; W=int(5*fps); S=int(1*fps)
    ks=[];tm=[]
    for i in range(0,C.shape[1]-W,S):
        ks.append(key_of(C[:,i:i+W].mean(1)))
        seg=y[int(i/fps*sr):int((i+W)/fps*sr)]
        t,_=librosa.beat.beat_track(y=seg,sr=sr); tm.append(float(np.atleast_1d(t)[0]))
    ks=np.array(ks); tm=np.array(tm)
    # stable segments: runs of the same key >= 5 windows (5 s); count changes between stable runs
    runs=[];i=0
    while i<len(ks):
        j=i
        while j<len(ks) and ks[j]==ks[i]: j+=1
        if j-i>=5: runs.append((i,j,ks[i]))
        i=j
    ch=[(round(b[0]+2.5,1)) for a,b in zip(runs,runs[1:]) if a[2]!=b[2]]
    # tempo stability: share of windows within 4 % of the median tempo (octave-folded)
    med=np.median(tm); f=np.minimum(np.abs(tm/med-1),np.minimum(np.abs(tm*2/med-1),np.abs(tm/2/med-1)))
    print(nm, 'stable key runs',len(runs),'key changes',len(ch),ch,'| keys used',len(set(ks.tolist())),'| tempo med',round(med),'stable share',round(float((f<0.04).mean()),2), flush=True)
