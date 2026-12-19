# Rick-style post chain: tighten pauses, optional pitch shift, match-EQ to Rick's long-term spectrum, compress, -14 LUFS
import os,sys,numpy as np,librosa,soundfile as sf,subprocess,glob
src,dst=sys.argv[1],sys.argv[2]; semis=float(sys.argv[3]) if len(sys.argv)>3 else 0.0
sr=44100; y,_=librosa.load(src,sr=sr,mono=True)
# 1 tighten pauses
hop=256; r=librosa.feature.rms(y=y,frame_length=1024,hop_length=hop)[0]; db=20*np.log10(r+1e-9)
sil=db<np.percentile(db,95)-30
segs=[];i=0;n=len(sil)
while i<n:
    j=i
    while j<n and sil[j]==sil[i]: j+=1
    segs.append((sil[i],i*hop,min(j*hop,len(y)))); i=j
out=[];maxg=int(0.14*sr);fade=int(0.01*sr)
for s,a,b in segs:
    seg=y[a:b]
    if s and len(seg)>maxg and a>0 and b<len(y):
        seg=np.concatenate([seg[:maxg//2],seg[-maxg//2:]])
    out.append(seg)
y=np.concatenate(out)
# 2 pitch
if semis: y=librosa.effects.pitch_shift(y,sr=sr,n_steps=semis)
# 3 match EQ
def ltas(x):
    S=np.abs(librosa.stft(x,n_fft=4096,hop_length=1024))**2; e=S.sum(0); m=e>np.percentile(e,40); return S[:,m].mean(1)
ref=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'rick_vo_ltas_4096.npy'))  # Rick VO long-term spectrum, 3 videos, 44.1 kHz n_fft 4096
cur=ltas(y); fr=librosa.fft_frequencies(sr=sr,n_fft=4096)
g=10*np.log10(ref+1e-12)-10*np.log10(cur+1e-12)
# smooth over 1/3 octave, normalise at 500-1k, clamp
sm=np.zeros_like(g)
for k,f in enumerate(fr):
    if f<20: continue
    m=(fr>f/2**(1/6))&(fr<f*2**(1/6)); sm[k]=g[m].mean()
band=(fr>500)&(fr<1000); sm-=sm[band].mean(); sm=np.clip(sm,-9,9); sm[fr<70]=np.minimum(sm[fr<70],-6); sm[fr>12000]=np.minimum(sm[fr>12000],0)
S=librosa.stft(y,n_fft=4096,hop_length=1024); y=librosa.istft(S*(10**(sm/20))[:,None],hop_length=1024,length=len(y))
sf.write('/tmp/rk_pre.wav',y/np.abs(y).max()*0.9,sr)
# 4 compression + loudness
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/rk_pre.wav','-af','highpass=f=80,acompressor=threshold=-24dB:ratio=4:attack=5:release=80:makeup=6dB,alimiter=limit=0.8,loudnorm=I=-14:TP=-2:LRA=3','-ar','44100',dst])
