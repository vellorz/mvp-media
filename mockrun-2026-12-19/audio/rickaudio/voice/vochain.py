"""vochain: premium narrator finish, matched to Rick's measured voice (7 videos). In: clean.wav (one-pass rebuild). Out: voice wav."""
import numpy as np, soundfile as sf, scipy.signal as ss, pyloudnorm as pyln, sys, json, glob
SR=48000; NF=2048; HP=256
stft=lambda x: ss.stft(x,SR,nperseg=NF,noverlap=NF-HP)[2]
istft=lambda S,n: np.pad(ss.istft(S,SR,nperseg=NF,noverlap=NF-HP)[1],(0,NF))[:n]
f=np.fft.rfftfreq(NF,1/SR); FC=60*2**(np.arange(0,51)/6)      # 1/6-octave grid 60 Hz .. 19 kHz
BW=np.array([np.exp(-.5*(np.log2(np.maximum(f,1)/c)/(1/8))**2) for c in FC]); BW/=BW.sum(1,keepdims=True)
def split(x):
    """soft voiced/noise weight per frame + band powers of speech-active frames"""
    P=np.abs(stft(x))**2; lo=10*np.log10(P[(f>150)&(f<1000)].sum(0)+1e-14); hi=10*np.log10(P[(f>4500)&(f<10000)].sum(0)+1e-14)
    e=np.maximum(lo,hi); act=e>np.percentile(e,95)-24; w=1/(1+np.exp(-(lo-hi-3)/2.5)); return P,w,act,lo
def curves(x):
    P,w,a,lo=split(x); B=BW@P; v=a&(w>.8)&(lo>np.percentile(lo[a],35)); u=a&(w<.2)
    V=10*np.log10(B[:,v].mean(1)+1e-14); U=10*np.log10(B[:,u].mean(1)+1e-14); r=10*np.log10(np.mean(10**(V[(FC>300)&(FC<1200)]/10)))
    return V-r,U-r
def rick(files):
    c=[curves(sf.read(p,always_2d=True)[0].mean(1)) for p in files]; return np.median([a for a,_ in c],0),np.median([b for _,b in c],0)
def match(x,TV,TU,mx,strength):
    V,U=curves(x); gv=TV-V; gu=TU-U
    lowlim=FC<115; gv[lowlim]=gv[~lowlim][0]-np.log2(115/FC[lowlim])*14        # under the voice Rick has music, not voice
    top=FC>13500; gv[top]=gv[~top][-1]; gu[top]=gu[~top][-1]
    gu[FC<400]=np.minimum(gu[FC<400],0)
    gv=np.clip(gv*strength,-10,mx); gu=np.clip(gu*strength,-10,mx)
    I=lambda g: np.interp(np.log2(np.maximum(f,20)),np.log2(FC),g)
    P,w,a,_=split(x); w=ss.sosfiltfilt(ss.butter(1,18,'lp',fs=SR/HP,output='sos'),w); G=I(gv)[:,None]*w+I(gu)[:,None]*(1-w)
    G=np.apply_along_axis(lambda g:np.convolve(g,np.ones(5)/5,'same'),0,G); return istft(stft(x)*10**(G/20),len(x)),gv,gu
def comp(x,thr,ratio,att,rel,knee=6,det=None):
    d=np.abs(x if det is None else det); aa,ar=np.exp(-1/(att*SR/16)),np.exp(-1/(rel*SR/16)); n=len(x)//16
    lv=20*np.log10(np.sqrt((d[:n*16].reshape(n,16)**2).mean(1))+1e-7); o=lv-thr
    gr=np.where(o<-knee/2,0,np.where(o>knee/2,o*(1/ratio-1),(1/ratio-1)*(o+knee/2)**2/(2*knee))); g=np.empty(n); v=0.
    for i,t in enumerate(gr):
        k=aa if t<v else ar; v=k*v+(1-k)*t; g[i]=v
    return x*10**(np.interp(np.arange(len(x)),np.arange(n)*16+8,g)/20),g
def air(x,db):
    """rebuild the missing top octave: the mp3 take stops near 15 kHz. Harmonics of 6-12 kHz band, only above 13 kHz."""
    h=ss.sosfiltfilt(ss.butter(4,[6500,11500],'bp',fs=SR,output='sos'),x); up=ss.resample_poly(h,2,1); n=np.arange(len(up)); s=up*np.cos(2*np.pi*6500*n/(2*SR))*2
    y=ss.resample_poly(s,1,2)[:len(x)]; y=ss.sosfiltfilt(ss.butter(6,[13300,18500],'bp',fs=SR,output='sos'),y); return x+y*10**(db/20)
def sat(x,dr):
    up=ss.resample_poly(x,4,1); k=10**(dr/20); return ss.resample_poly(np.tanh(up*k+.08)-np.tanh(.08),1,4)[:len(x)]/k
def run(src,dst,TV,TU,cfg):
    x,_=sf.read(src); x=x-x.mean(); lk=lambda y: y*10**((-18-pyln.Meter(SR).integrated_loudness(y))/20)
    x=lk(x); x=ss.sosfilt(ss.butter(2,75,'hp',fs=SR,output='sos'),x)
    x,gv,gu=match(x,TV,TU,cfg['mx'],1.0); x=lk(x)
    x,g1=comp(x,cfg['t1'],cfg['r1'],.012,.16); x,g2=comp(x,cfg['t2'],cfg['r2'],.002,.06); x=lk(x)
    x=sat(x,cfg['sat']); x,_,_=match(x,TV,TU,5,1.0); x,_,_=match(x,TV,TU,3,1.0); x=air(x,cfg['air']); x=lk(x)
    x*=min(1,10**(-2.5/20)/np.abs(x).max()); sf.write(dst,x,SR,subtype='FLOAT'); return dict(gv=np.round(gv,1).tolist(),gr=[float(-np.percentile(g1,5)),float(-np.percentile(g2,5))])
if __name__=='__main__':
    TV,TU=rick(sorted(glob.glob('rick_*.wav'))); np.savez('rick_vu.npz',FC=FC,TV=TV,TU=TU)
    base=dict(mx=16,t1=-20,r1=1.8,t2=-10,r2=2.5,sat=3,air=-15)
    print(run('clean.wav','n1.wav',TV,TU,base))
