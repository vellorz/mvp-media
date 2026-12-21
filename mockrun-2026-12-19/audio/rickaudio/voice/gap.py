import numpy as np, soundfile as sf, scipy.signal as ss, sys
SR=48000; C=[63,125,250,500,1000,2000,4000,8000,12000]
for p in sys.argv[1:]:
    x=sf.read(p,always_2d=True)[0].mean(1); f,t,S=ss.stft(x,SR,nperseg=2048,noverlap=1536); P=np.abs(S)**2; e=10*np.log10(P[(f>200)&(f<4000)].sum(0)+1e-14); hi=np.percentile(e,95)
    lo,up=np.percentile(e,3),np.percentile(e,12); g=(e>=lo)&(e<=up); print(p.ljust(14),np.round([10*np.log10(np.median(P[(f>=c/1.41)&(f<c*1.41)][:,g].sum(0))+1e-14)-hi for c in C],1))
