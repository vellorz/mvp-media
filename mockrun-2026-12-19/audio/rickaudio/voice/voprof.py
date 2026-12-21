import numpy as np, soundfile as sf, sys, scipy.signal as ss, pyloudnorm as pyln
SR=48000
C=[63,80,100,125,160,200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000,6300,8000,10000,12500,16000]
def prof(p):
    x,sr=sf.read(p,always_2d=True); x=x.T; m=x.mean(0); assert sr==SR
    m=m*10**((-14-pyln.Meter(SR).integrated_loudness(m))/20)
    f,t,S=ss.stft(m,SR,nperseg=4096,noverlap=3072); P=np.abs(S)**2; e=10*np.log10(P[(f>200)&(f<4000)].sum(0)+1e-15)
    a=e>np.percentile(e,95)-15            # speech-active frames
    def tb(P): return np.array([10*np.log10(P[(f>=c/2**(1/6))&(f<c*2**(1/6))].sum()+1e-15) for c in C])
    L=tb(P[:,a].mean(1)); ref=10*np.log10(np.mean(10**(L[(np.array(C)>=400)&(np.array(C)<=1250)]/10))); L=L-ref
    # voiced/unvoiced dynamics
    n=960; r=20*np.log10(np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1))+1e-9)
    hi=np.percentile(r,95); act=r[r>hi-20]
    d=dict(crest=20*np.log10(np.abs(m).max()/np.sqrt((m**2).mean())), p95_p50=np.percentile(act,95)-np.percentile(act,50), p50_p10=np.percentile(act,50)-np.percentile(act,10), floor=hi-np.percentile(r,5))
    # 4-8k burstiness (presence transient): p95-p50 of band envelope in active frames
    B=10*np.log10(P[(f>5000)&(f<9000)].sum(0)+1e-15)[a]; d['sib_p95_vs_body']=np.percentile(B,95)-np.percentile(e[a],50); d['hf_p50_vs_body']=np.percentile(B,50)-np.percentile(e[a],50)
    s=(x[0]-x[-1])/2; d['side_mid']=20*np.log10((np.sqrt((s**2).mean())+1e-9)/(np.sqrt((x.mean(0)**2).mean())+1e-9))
    return L,d
if __name__=='__main__':
    R={}
    for p in sys.argv[1:]: R[p]=prof(p)
    ks=list(R); print('Hz    '+' '.join(k[:-4][-8:].rjust(8) for k in ks))
    for i,c in enumerate(C): print(f'{c:<6}'+' '.join(f'{R[k][0][i]:8.1f}' for k in ks))
    for q in R[ks[0]][1]: print(f'{q[:14]:<15}'+' '.join(f'{R[k][1][q]:.1f}'.rjust(7) for k in ks))
