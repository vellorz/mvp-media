# London row 25 remix (Stockholm recipe, Dec 1): bed gets a STATIC -7 dB scoop in 250-3500 Hz (no ducking, no pumping);
# SFX -16 dB and VO breath -14 dB only inside VO gap interiors (40 ms in from the word edges); bed 15 dB under VO.
import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
A='/root/ldn/r3/audio_bak/'; O=sys.argv[1]
v,sr=sf.read(A+'vo_st.wav'); b,_=sf.read(A+'bed.wav'); s,_=sf.read(A+'sfx_lev.wav')
n=max(len(v),len(b),len(s)); pad=lambda x:np.pad(x,((0,n-len(x)),(0,0)))
v,b,s=pad(v),pad(b),pad(s)
sos=butter(4,[250,3500],btype='band',fs=sr,output='sos'); bb=sosfiltfilt(sos,b,axis=0)
b=b-(1-10**(-7/20))*bb
def rms(x): return np.sqrt((x**2).mean()+1e-12)
def actrms(x):
    f=int(sr*0.4); m=len(x)//f; e=np.sqrt((x[:m*f]**2).reshape(m,f,-1).mean((1,2))); return np.sqrt(np.mean(e[e>e.max()*0.1]**2))
gv=actrms(v); b*=gv/actrms(b)*10**(-15/20); s*=gv/actrms(s)*10**(-16/20)
words=json.load(open('/root/ldn/style/audio/vo_trim.wav.words.json'))
# vo_st vs vo_trim offset: align by envelope
from scipy.signal import correlate
vt,_=sf.read('/root/ldn/style/audio/vo_trim.wav')
def env(x):
    x=x.mean(1) if x.ndim>1 else x; h=int(sr*0.02); m=len(x)//h; return np.sqrt((x[:m*h].reshape(m,h)**2).mean(1))
lag=0.0   # pausedet aligns vo_trim to vo_st at 0.00 s (band-envelope xcorr); plain-envelope xcorr gave a false 4.24 s
print('vo_trim offset in vo_st %.2f s'%lag)
g=np.ones(n); gv_=np.ones(n)
for w0,w1 in zip(words[:-1],words[1:]):
    t0,t1=w0['e']+lag+0.04,w1['s']+lag-0.04
    if t1-t0<0.15: continue
    i0,i1=int(t0*sr),int(t1*sr); r=int(0.02*sr)
    ramp=np.ones(i1-i0)
    if len(ramp)>2*r: ramp[:r]=np.linspace(1,0,r); ramp[-r:]=np.linspace(0,1,r)
    else: ramp[:]=0
    g[i0:i1]=np.minimum(g[i0:i1],1-(1-10**(-16/20))*(1-ramp)); gv_[i0:i1]=np.minimum(gv_[i0:i1],1-(1-10**(-14/20))*(1-ramp))
mix=v*gv_[:,None]+b+s*g[:,None]
pk=np.abs(mix).max(); mix*=10**(-2/20)/pk
sf.write(O,mix,sr); print('wrote',O)
