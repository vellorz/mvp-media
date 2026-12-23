# one-pass rebuild: raw take -> same pitch (x0.94) + same word timing as the locked final, no EQ/compression
import numpy as np, soundfile as sf, librosa, subprocess, soxr, sys
SR=48000
R,_=sf.read('raw48.wav',dtype='float64')
Rs=soxr.resample(R,48000,48000/0.94,'VHQ'); sf.write('rs.wav',Rs*.7,SR,subtype='FLOAT')
subprocess.run(['rubberband','-3','-q','--tempo',str(1.05/0.94),'--ignore-clipping','rs.wav','hs.wav'],check=True)
Hs,_=sf.read('hs.wav'); F,_=sf.read('fin48.wav')
tf,tr=np.load('wp.npy')
hop=48  # 1 ms features
import scipy.signal as ss
def env(x):
    out=[]
    for lo,hi in ((150,500),(500,1500),(1500,3500),(3500,8000)):
        y=ss.sosfiltfilt(ss.butter(3,[lo,hi],'bp',fs=SR,output='sos'),x); n=len(y)//hop
        e=np.sqrt(np.convolve(y**2,np.hanning(480)/240,'same')[:n*hop:hop]+1e-12); out.append(20*np.log10(e+1e-6))
    return np.array(out)
eF,eH=env(F),env(Hs)
db=eF[:3].max(0); a=db>np.percentile(db,95)-26
seg=[];i=0
while i<len(a):
    if a[i]:
        j=i
        while j<len(a) and a[j]: j+=1
        seg.append([i,j]); i=j
    else:i+=1
m=[seg[0]]
for s in seg[1:]:
    if s[0]-m[-1][1]<45 or m[-1][1]-m[-1][0]<60: m[-1][1]=s[1]
    else: m.append(s)
off=[]
for s,e in m:
    s0,e0=max(0,s-15),min(eF.shape[1],e+15); X=eF[:,s0:e0]; X=X-X.mean(1,keepdims=True)
    g=int(np.interp((s0+e0)/2000,tf,tr)*1000/1.05-(e0-s0)/2); best=(-9,0)
    for o in range(g-140,g+141):
        if o<0 or o+e0-s0>eH.shape[1]: continue
        Y=eH[:,o:o+e0-s0]; Y=Y-Y.mean(1,keepdims=True); c=(X*Y).sum()/np.sqrt((X**2).sum()*(Y**2).sum()); best=max(best,(c,o))
    off.append(best[1]-s0); print(f'{s/1000:6.2f}-{e/1000:6.2f} off {best[1]-s0:5d} ms corr {best[0]:.3f}')
# assemble: constant offset inside each phrase, switch in the middle of the pause (12 ms crossfade)
N=len(F); out=np.zeros(N); w=np.zeros(N); xf=int(.012*SR)
for k,(s,e) in enumerate(m):
    A=0 if k==0 else (m[k-1][1]+s)//2; B=N//48 if k==len(m)-1 else (e+m[k+1][0])//2
    A,B=A*48,B*48; A2,B2=max(0,A-xf//2),min(N,B+xf//2); o=off[k]*48; idx=np.arange(A2,B2)+o; ok=(idx>=0)&(idx<len(Hs)); y=np.zeros(B2-A2); y[ok]=Hs[idx[ok]]
    g=np.ones(B2-A2); 
    if k: g[:xf]=np.linspace(0,1,xf)
    if k<len(m)-1: g[-xf:]=np.linspace(1,0,xf)
    out[A2:B2]+=y*g
sf.write('clean.wav',out/np.abs(out).max()*.7,SR,subtype='FLOAT')
eC=env(out); d=[]
for t in range(300,eF.shape[1]-300,500):
    X=eF[:,t-250:t+250]; X=X-X.mean(1,keepdims=True); b=(-9,0)
    for o in range(-60,61):
        if t-250+o<0 or t+250+o>eC.shape[1]: continue
        Y=eC[:,t-250+o:t+250+o]; Y=Y-Y.mean(1,keepdims=True); b=max(b,((X*Y).sum()/np.sqrt((X**2).sum()*(Y**2).sum()+1e-9),o))
    d.append(b[1])
d=np.array(d); print('len',len(out)/SR,'timing error ms: median',np.median(np.abs(d)),'max',np.abs(d).max(),'n>16ms',(np.abs(d)>16).sum())
