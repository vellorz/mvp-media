import numpy as np, soundfile as sf, scipy.signal as ss, pyloudnorm as pyln, sys
SR=48000
def bp(x,a,b): return ss.sosfiltfilt(ss.butter(3,[a,b],'bp',fs=SR,output='sos'),x)
def en(x,h=480): n=len(x)//h; return 10*np.log10((x[:n*h].reshape(n,h)**2).mean(1)+1e-12)
for p in sys.argv[1:]:
    x,_=sf.read(p,always_2d=True); x=x.T; m=x.mean(0); s=(x[0]-x[-1])/2; L=pyln.Meter(SR).integrated_loudness(x.T)
    em,es=en(bp(m,1000,4000)),en(bp(s,1000,4000)); act=em>np.percentile(em,95)-12
    # does side follow the voice? regress side envelope on mid envelope in fast detail
    d=lambda e: e-ss.sosfiltfilt(ss.butter(2,1.5,'lp',fs=100,output='sos'),e)
    c=np.corrcoef(d(em),d(es))[0,1]
    # decay after voice drops: mean mid level 30..150 ms after a >15 dB drop in 40 ms
    dr=[]; 
    for i in range(20,len(em)-20):
        if em[i-3:i].max()-em[i+4]>18 and em[i-3:i].max()>np.percentile(em,85): dr.append(em[i+2:i+17]-em[i-3:i].max())
    dr=np.mean(dr,0) if dr else np.zeros(15)
    print(f'{p:12} LUFS {L:6.1f} side1-4k in speech {np.median(es[act]-em[act]):6.1f} corr {c:.2f} drops after 20/40/80/120/160ms',np.round(dr[[0,2,6,10,14]],1))
