import sys, numpy as np, librosa, json, os
def ana(p, sr=22050):
    y,_=librosa.load(p,sr=sr,mono=True); h,pc=librosa.effects.hpss(y)
    hop=512; fps=sr/hop
    C=librosa.feature.chroma_cqt(y=h,sr=sr,hop_length=hop)
    M=librosa.feature.mfcc(y=y,sr=sr,hop_length=hop,n_mfcc=13)[1:]
    rms=librosa.feature.rms(y=h,hop_length=hop)[0]; db=20*np.log10(rms+1e-6)
    W=int(3.0*fps); n=C.shape[1]; nov=np.zeros(n); novm=np.zeros(n)
    for i in range(W,n-W):
        a=C[:,i-W:i].mean(1); b=C[:,i:i+W].mean(1)
        nov[i]=1-np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-9)
        ma=M[:,i-W:i].mean(1); mb=M[:,i:i+W].mean(1); sd=M[:,i-W:i+W].std(1)+1e-6
        novm[i]=np.mean(np.abs(ma-mb)/sd)
    # music dropouts: harmonic level 15 dB under its median for >= 0.3 s
    med=np.median(db); low=db<med-15; drops=[]; i=0
    while i<n:
        if low[i]:
            j=i
            while j<n and low[j]: j+=1
            if (j-i)/fps>=0.3 and i/fps>1 and j/fps<len(y)/sr-1: drops.append(round(i/fps,2))
            i=j
        else: i+=1
    return dict(dur=len(y)/sr, nov=nov, novm=novm, fps=fps, drops=drops)
def peaks(x,fps,th,mind=4.0):
    pk=[];i=0
    order=np.argsort(-x)
    for k in order:
        if x[k]<th: break
        if all(abs(k-q)>mind*fps for q in pk): pk.append(k)
    return sorted(pk)
out={}
for p in sys.argv[1:]:
    nm=p.split('/')[-2]; r=ana(p); out[nm]=r
    np.save(f'/root/gap/music/{nm}.npy',np.vstack([r['nov'],r['novm']]))
    print(nm, round(r['dur'],1), 'chroma nov p50/p95/max', np.round(np.percentile(r['nov'][r['nov']>0],[50,95]),3), round(r['nov'].max(),3), 'mfcc nov p95/max', round(np.percentile(r['novm'][r['novm']>0],95),2), round(r['novm'].max(),2), 'drops', r['drops'], flush=True)
