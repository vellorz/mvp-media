import sys, numpy as np, librosa
# 24 triad templates
T=[];names=[]
for r in range(12):
    for q,iv in (('M',(0,4,7)),('m',(0,3,7))):
        v=np.zeros(12); v[[(r+i)%12 for i in iv]]=1; T.append(v/np.linalg.norm(v)); names.append(f'{r}{q}')
T=np.array(T)
for p in sys.argv[1:]:
    nm=p.split('/')[-2]; y,sr=librosa.load(p,sr=22050); h,_=librosa.effects.hpss(y)
    C=librosa.feature.chroma_cqt(y=h,sr=sr,hop_length=512); fps=sr/512
    # half-second chord frames
    W=int(0.5*fps); n=C.shape[1]//W
    ch=[];conf=[]
    for i in range(n):
        c=C[:,i*W:(i+1)*W].mean(1); c=c/(np.linalg.norm(c)+1e-9); s=T@c; ch.append(int(np.argmax(s))); conf.append(float(s.max()))
    ch=np.array(ch); conf=np.array(conf)
    # median-filter chord labels over 3 frames (1.5 s) to drop SFX blips
    sm=ch.copy()
    for i in range(1,n-1):
        w=ch[i-1:i+2]; v,c_=np.unique(w,return_counts=True); sm[i]=v[np.argmax(c_)]
    chg=int((np.diff(sm)!=0).sum()); dur=len(y)/sr
    uniq=len(set(sm.tolist()))
    # loop repetition: self-similarity of 4 s chroma blocks; share of blocks with a near-identical earlier block
    B=int(4*fps); blocks=[C[:,i:i+B].flatten() for i in range(0,C.shape[1]-B,B)]
    rep=0
    for i,b in enumerate(blocks):
        if i and max(np.corrcoef(b,blocks[j])[0,1] for j in range(i))>0.9: rep+=1
    print(nm,'chord changes/10s',round(chg/dur*10,2),'distinct chords',uniq,'mean fit',round(conf.mean(),2),'4s-block repeats',f'{rep}/{len(blocks)}',flush=True)
