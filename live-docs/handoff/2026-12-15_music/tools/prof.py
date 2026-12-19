import sys, numpy as np, soundfile as sf, librosa, pyloudnorm as pyln, json, os
def load(p):
    y,sr=sf.read(p); y=y.mean(1) if y.ndim>1 else y; return y,sr
def db(x): return 20*np.log10(np.maximum(x,1e-9))
def prof(name, mix, d):
    y,sr=load(mix); m=pyln.Meter(sr); L=m.integrated_loudness(y)
    st={k:load(f"{d}/{k}.wav")[0] for k in ['vocals','drums','bass','other']}
    bed=st['drums']+st['bass']+st['other']
    hop=int(sr*0.05); fr=lambda x: np.sqrt(np.convolve(x**2,np.ones(hop)/hop,'same')[::hop])
    v=db(fr(st['vocals'])); b=db(fr(bed)); dr=db(fr(st['drums'])); mu=db(fr(st['bass']+st['other']))
    sp=v>np.percentile(v,95)-20
    vo_over_bed=np.median(v[sp]-b[sp])
    S=np.abs(librosa.stft(bed,n_fft=4096))**2; f=librosa.fft_frequencies(sr=sr,n_fft=4096); E=S.sum(1)
    low=E[f<250].sum()/E.sum(); hi=E[f>4000].sum()/E.sum()
    Sm=np.abs(librosa.stft(st['bass']+st['other'],n_fft=4096))**2; cent=float((f[:,None]*Sm).sum()/Sm.sum())
    drums_vs_music=np.median(dr[sp])-np.median(mu[sp])
    tempo=float(np.atleast_1d(librosa.beat.beat_track(y=st['bass']+st['other']+st['drums'],sr=sr)[0])[0])
    # SFX-ish bursts in "other" over rolling median 3s
    o=db(fr(st['other']+st['drums'])); med=np.array([np.median(o[max(0,i-30):i+30]) for i in range(len(o))])
    burst=(o-med>12); ons=np.sum(np.diff(burst.astype(int))==1); dur=len(y)/sr
    # bed swing: p90-p10 of bed level in 1s windows
    bw=db(np.sqrt(np.convolve(bed**2,np.ones(sr)/sr,'valid')[::sr//2])); swing=np.percentile(bw,90)-np.percentile(bw,10)
    chroma=librosa.feature.chroma_cqt(y=st['bass']+st['other'],sr=sr).mean(1); 
    r=dict(name=name,dur=round(dur,1),LUFS=round(L,1),vo_over_bed=round(float(vo_over_bed),1),bed_dbfs=round(float(np.median(b)),1),
      bed_low250=round(float(low),2),bed_hi4k=round(float(hi),3),music_centroid=round(cent),drums_minus_music_db=round(float(drums_vs_music),1),
      tempo=round(tempo),bursts_per_min=round(ons/dur*60,1),bed_swing=round(float(swing),1),
      topchroma=[librosa.midi_to_note(60+i,octave=False) for i in np.argsort(chroma)[::-1][:4]])
    print(json.dumps(r)); return r
if __name__=='__main__':
    prof(sys.argv[1],sys.argv[2],sys.argv[3])
