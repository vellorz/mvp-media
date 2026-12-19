import sys,numpy as np,soundfile as sf,librosa
mix,sr=sf.read(sys.argv[1]); bed,_=sf.read(sys.argv[2]); sfx,_=sf.read(sys.argv[3])
n=min(len(mix),len(bed),len(sfx)); mix,bed,sfx=mix[:n],bed[:n],sfx[:n]
vo=mix-bed-sfx; nov=bed+sfx
m=lambda x:x.mean(1) if x.ndim>1 else x
v,b=m(vo),m(nov); print('resid check vo rms',np.sqrt((v**2).mean()),'mix rms',np.sqrt((m(mix)**2).mean()))
hop=int(sr*0.1); db=lambda x:20*np.log10(np.maximum(x,1e-6))
rv=librosa.feature.rms(y=v,frame_length=hop*2,hop_length=hop)[0]; rb=librosa.feature.rms(y=b,frame_length=hop*2,hop_length=hop)[0]
sp=db(rv)>db(rv).max()-25; M={}
M['audio_vo_minus_bed_med']=float(np.median(db(rv[sp])-db(rb[sp])))
bw=np.array([db(np.sqrt(np.mean(rb[i:i+10]**2))) for i in range(0,len(rb)-10,10)]); M['audio_bed_range_p5_p95']=float(np.percentile(bw,95)-np.percentile(bw,5))
S_=np.abs(librosa.stft(b,n_fft=4096,hop_length=2048))**2; fr=librosa.fft_frequencies(sr=sr,n_fft=4096)
M['audio_bed_low250']=float(S_[fr<250].sum()/S_.sum()); M['audio_bed_hi4k']=float(S_[fr>4000].sum()/S_.sum())
oe=librosa.onset.onset_strength(y=b,sr=sr,hop_length=512); on=librosa.onset.onset_detect(onset_envelope=oe,sr=sr,hop_length=512,wait=4)
M['audio_strong_onsets_per10s']=len([o for o in on if oe[o]>oe.mean()+3*oe.std()])/(n/sr)*10
M['audio_tempo']=float(np.atleast_1d(librosa.beat.beat_track(y=b,sr=sr)[0])[0])
import json;B=json.load(open(sys.argv[4]))
for k,x in M.items(): lo,md,hi=B[k]; print(f'{k:28s} {x:8.3f}  Rick {lo:.3f}/{md:.3f}/{hi:.3f}  {"PASS" if lo<=x<=hi else "FAIL"}')
