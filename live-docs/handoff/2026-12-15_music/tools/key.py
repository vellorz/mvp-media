import sys, json, numpy as np, librosa
maj=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); mi=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
N=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B']
out={}
for p in open(sys.argv[1]).read().split('\n'):
    if not p: continue
    try:
        y,sr=librosa.load(p,sr=22050,mono=True,duration=60)
        c=librosa.feature.chroma_cqt(y=y,sr=sr).mean(1)
        best=max(((np.corrcoef(np.roll(t,k),c)[0,1],N[k]+('m' if t is mi else '')) for t in (maj,mi) for k in range(12)))
        tempo=float(np.atleast_1d(librosa.beat.beat_track(y=y,sr=sr)[0])[0])
        S=np.abs(librosa.stft(y,n_fft=4096))**2; f=librosa.fft_frequencies(sr=sr,n_fft=4096); E=S.sum(1)
        out[p]=dict(key=best[1],kc=round(float(best[0]),2),tempo=round(tempo),low250=round(float(E[f<250].sum()/E.sum()),2),hi4k=round(float(E[f>4000].sum()/E.sum()),3),dur=round(librosa.get_duration(path=p)))
    except Exception as e: out[p]=dict(err=str(e))
json.dump(out,open(sys.argv[2],'w'),indent=0)
