# for each novelty peak: does the tonal centre change? (chroma profile corr 6 s before vs after) -> cue swap vs section
import sys,re,ast,numpy as np,librosa
rows=[l.split(' ',3) for l in open(sys.argv[1]) if l.strip()]
base=sys.argv[2]; out=[]
for nm,d,n,pk in rows:
    pk=[t for t,s in ast.literal_eval(pk)]
    y,sr=librosa.load(f'{base}/{nm}/music.wav',sr=22050); C=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=2205)  # 0.1 s
    sw=[]
    for t in pk:
        i=int(t*10); a=C[:,max(0,i-60):i-5].mean(1); b=C[:,i+5:i+60].mean(1)
        sw.append(round(float(np.corrcoef(a,b)[0,1]),2))
    ns=sum(c<0.8 for c in sw); out.append((nm,float(d),len(pk),ns)); print(nm,len(pk),'swaps(corr<.8)',ns,sw)
D=np.array([o[1] for o in out]); P=np.array([o[2] for o in out]); S=np.array([o[3] for o in out])
print('per min: changes med',round(np.median(P/D*60),1),'IQR',np.percentile(P/D*60,[25,75]).round(1),' tonal swaps med',round(np.median(S/D*60),1),'IQR',np.percentile(S/D*60,[25,75]).round(1))
