# low-end share: energy 40-120 Hz / 40-8000 Hz (dB), and periodicity of the 40-120 Hz envelope (kick grid)
import numpy as np,sys,json; sys.path.insert(0,'.'); from onset import load
p=sys.argv[1]; x,sr=load(p,8000); n=1024; hop=128
fr=np.lib.stride_tricks.sliding_window_view(x,n)[::hop]*np.hanning(n); S=np.abs(np.fft.rfft(fr,axis=1))**2; f=np.fft.rfftfreq(n,1/sr)
lo=S[:,(f>=40)&(f<120)].sum(1); al=S[:,(f>=40)&(f<4000)].sum(1)
share=10*np.log10(lo.sum()/al.sum()); e=np.log1p(lo/np.median(lo)); d=np.maximum(0,np.diff(e)); d-=d.mean(); dt=hop/sr
ac=np.correlate(d,d,'full')[len(d)-1:]; ac/=ac[0]; a,b=int(0.3/dt),int(1.0/dt); pk=[j for j in range(a,b) if ac[j]>ac[j-1] and ac[j]>=ac[j+1]]; i=max(pk,key=lambda j:ac[j]) if pk else a
print(json.dumps(dict(file=p.split('/')[-1][:22],low_share_db=round(float(share),1),kick_period=round(float(ac[i]),3),lag=round(i*dt,3))))
