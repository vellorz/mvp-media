import sys, numpy as np, parselmouth, librosa, json
def measure(path, words=None):
    y, sr = librosa.load(path, sr=22050, mono=True)
    snd = parselmouth.Sound(y, sr)
    p = snd.to_pitch_ac(time_step=0.01, pitch_floor=60, pitch_ceiling=500)
    f = p.selected_array['frequency']; f = f[f>0]
    st = 12*np.log2(f/np.median(f))
    # pauses: 25ms RMS frames below -35 dB re p95
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]
    db = 20*np.log10(rms+1e-9); thr = np.percentile(db,95)-30
    sil = db < thr; t = 256/sr
    runs=[]; c=0
    for s in sil:
        if s: c+=1
        else:
            if c: runs.append(c*t); c=0
    gaps=[r for r in runs if r>=0.15]
    # voice spectrum: long-term average, voiced frames only
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))**2
    fr = librosa.fft_frequencies(sr=sr, n_fft=2048)
    loud = librosa.power_to_db(S.sum(0)) > np.percentile(librosa.power_to_db(S.sum(0)), 40)
    ltas = 10*np.log10(S[:,loud].mean(1)+1e-12)
    def band(a,b): m=(fr>=a)&(fr<b); return float(10*np.log10((10**(ltas[m]/10)).mean()))
    b = {k: band(*v) for k,v in {'lo80_250':(80,250),'mid250_1k':(250,1000),'pres2_4k':(2000,4000),'air6_10k':(6000,10000)}.items()}
    ref=b['mid250_1k']
    cent = librosa.feature.spectral_centroid(y=y, sr=sr)[0][loud[:len(librosa.feature.spectral_centroid(y=y,sr=sr)[0])]]
    voiced_dur = len(f)*0.01
    out = dict(file=path.split('/')[-1], dur=round(len(y)/sr,2), f0_median=round(float(np.median(f)),1),
      f0_p5=round(float(np.percentile(f,5)),1), f0_p95=round(float(np.percentile(f,95)),1),
      range_st_p5_p95=round(float(np.percentile(st,95)-np.percentile(st,5)),1), st_sd=round(float(st.std()),2),
      pauses_ge150ms=len(gaps), pause_med=round(float(np.median(gaps)),2) if gaps else 0, pause_p90=round(float(np.percentile(gaps,90)),2) if gaps else 0,
      pause_share=round(sum(gaps)/(len(y)/sr),3),
      tilt_lo_vs_mid=round(b['lo80_250']-ref,1), pres_vs_mid=round(b['pres2_4k']-ref,1), air_vs_mid=round(b['air6_10k']-ref,1),
      centroid_med=round(float(np.median(cent)),0),
      crest_db=round(float(20*np.log10(np.abs(y).max()/(np.sqrt((y**2).mean())+1e-9))),1))
    if words: out['wps']=round(words/out['dur'],2)
    return out
for a in sys.argv[1:]:
    print(json.dumps(measure(a)))
