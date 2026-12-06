import librosa,numpy as np,glob,sys
rows=[]
fs=sorted(glob.glob('/root/gap/sep/htdemucs/*/vocals.wav'))+['/mnt/project-files/modern-vista-social/handoff/2026-11-29_sunday-run/wed-reykjavik/audio/vo_final.wav']
for p in fs:
    y,sr=librosa.load(p,sr=16000,mono=True,duration=60)
    f0,v,pr=librosa.pyin(y,fmin=60,fmax=500,sr=sr,frame_length=1024,hop_length=320)
    f=f0[v&(pr>0.5)]; st=12*np.log2(f/np.median(f))
    # per-second mean pitch movement (intonation swing), loudness emphasis: RMS dB std over voiced frames
    rms=librosa.feature.rms(y=y,frame_length=1024,hop_length=320)[0][:len(f0)]; db=20*np.log10(rms+1e-6); vd=db[v&(pr>0.5)]
    d=np.abs(np.diff(st)); 
    rows.append((p.split('/')[-2][:6] if 'htdemucs' in p else 'rvk_vo',round(float(np.median(f)),0),round(float(np.percentile(st,95)-np.percentile(st,5)),1),round(float(np.std(st)),2),round(float(np.std(vd)),2)))
    print(*rows[-1],flush=True)
